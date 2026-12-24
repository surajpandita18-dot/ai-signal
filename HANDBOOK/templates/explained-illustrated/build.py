#!/usr/bin/env python3
"""explained-illustrated: the @oddarchive_101 "DUNE EXPLAINED" look (r29, QA 8.4 PASS, owner loved it).
One AI illustration per narration line (2D hand-inked chibi comic art), slow push/drift + a punch-in on a word start
inside any still longer than ~3.9 s, fixed centred header (@handle / tracked TITLE / yellow EXPLAINED), red place chips
top-left, 1-3 word karaoke captions (spoken word turns yellow), drifting embers on desert/fire shots, grain + vignette,
dark cinematic drone bed, boom on the twist line, "PART TWO IS NEXT" end card + series chip.

Reel folder = lines.json + shots.json + characters.json + assets/img/sNN.(png|jpg). See TEMPLATE.md.
Usage:
  python3 build.py <reel-dir> --init                 copy the sample (Dune Part One) to start from
  python3 build.py <reel-dir> --stage prompts        characters.json + shots[].scene -> shots[].prompt + out/PROMPTS.md
  python3 build.py <reel-dir> --stage overlays       header / chips / series chip / end card PNGs (assets/ov/)
  python3 build.py <reel-dir> --stage voice          Kokoro voice + word times (reelkit --only voice,words)
  python3 build.py <reel-dir> --stage gen            timeline.json from the word times (seconds; no render)
  python3 build.py <reel-dir> --stage cover          out/cover.png (3:4-grid safe) + out/cover_check.jpg
  python3 build.py <reel-dir>                        overlays -> voice -> gen -> cover -> 540p draft
  python3 build.py <reel-dir> --full                 same, then the 1080p render + IG encode (scratch then mv)
  python3 build.py <reel-dir> --stage preflight [--full]
Renders and whisper go through the mac-guard lock (one heavy job at a time)."""
import argparse, fcntl, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))            # ~/Projects/ai-signal
REELKIT = os.path.join(ROOT, 'tools', 'reelkit', 'reelkit')
PREFLIGHT = os.path.join(ROOT, 'tools', 'preflight', 'preflight.py')
PIL_PY = os.path.join(ROOT, 'scripts', 'ai-data-heist', 'tts', '.venv', 'bin', 'python')   # has PIL + soundfile
LOCK = os.path.expanduser('~/.cache/voice-job.lock')
SF = '/System/Library/Fonts/Supplemental/'

# ------------------------------------------------------------------ show defaults (override in shots.json "show")
SHOW = {
    'handle': '@thinksafari', 'title': 'DUNE', 'kicker': 'EXPLAINED',
    'series': 'DUNE EXPLAINED', 'ep': 1,
    'endcard': ['PART TWO', 'IS NEXT'],             # null = no end card (then the last line keeps captions)
    'yellow': '#F7CF46', 'chip_red': [224, 72, 72],
    'voice': {'voice': 'am_fenrir', 'speed': 1.02, 'start': 0.05, 'hold': 0.6, 'breath': [0, 0], 'auto_speed': False,
              'max_pause': 0.3, 'gaps': {'sentence': 0.32, 'line': 0.4, 'idea': 0.4},
              'af': 'equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3'},
    'line_gap': 0.42, 'beat_gap': 0.6,               # beat_gap: lines listed in show.beats get a longer pause after them
    'beats': [], 'slow': [],                         # slow: twist lines voiced at 0.96
    'music': {'file': 'space-tension/ES_Signs - Lennon Hutton.mp3', 'bpm': 88, 'under_db': 19, 'min_under_db': 18,
              'duck_db': 2, 'ride': True, 'sections': [{'at': 0, 'until': '@end', 'from': 0.0, 'fi': 0.05, 'fo': 1.2}]},
    'boom': [],                                      # line ids that open on a low boom (the twist, the last line)
    'whoosh': [],                                    # line ids with a soft whoosh into the cut
    'max_hold': 3.9,                                 # preflight K5: punch in before a still holds longer than this
    'caption': {'size': 70, 'x': 500, 'y': 1226, 'maxW': 740},   # ref height (y 1245); x 500 keeps clear of the IG rail
}
BOOM = 'sfx/ES_Designed, Boom, Impact, Dark, Cinematic, Low HIt - Epidemic Sound.mp3'
WHOOSH = 'sfx/ES_Swooshes, Whoosh, Soft, Clean - Epidemic Sound.mp3'
STYLE_FILE = os.path.join(HERE, 'STYLE.md')

def jload(p): return json.load(open(p, encoding='utf-8'))
def jdump(o, p): json.dump(o, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
def deep(a, b):
    out = dict(a)
    for k, v in (b or {}).items(): out[k] = deep(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out

def load(R):
    S = jload(f'{R}/shots.json')
    if isinstance(S, list): S = {'shots': S}
    S['show'] = deep(SHOW, S.get('show'))
    L = jload(f'{R}/lines.json'); L = L['lines'] if isinstance(L, dict) else L
    ids = [l['id'] for l in L]
    for k, s in enumerate(S['shots']):
        s.setdefault('id', f's{k + 1:02d}')
        if 'line' not in s: s['line'] = ids[k]   # more shots than lines is fine when every shot names its line
        assert s['line'] in ids, f"shot {s['id']}: line {s['line']} not in lines.json"
    return S, L

def style_block():
    t = open(STYLE_FILE, encoding='utf-8').read()
    return re.search(r'<!-- STYLE -->\s*(.+?)\s*<!-- /STYLE -->', t, re.S).group(1).strip()

def locked(label, cmd, **kw):
    """run cmd holding the mac-guard heavy-job lock (waits its turn), release right after"""
    fd = os.open(LOCK, os.O_RDWR | os.O_CREAT)
    while True:
        try: fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB); break
        except BlockingIOError: print(f'[guard] waiting: {open(LOCK).read().strip()}', flush=True); time.sleep(15)
    os.ftruncate(fd, 0); os.write(fd, f'pid {os.getpid()}: {label}'.encode())
    try: return subprocess.run(cmd, **kw).returncode
    finally: fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)

# ------------------------------------------------------------------ stage: prompts
def st_prompts(R):
    S, L = load(R); C = jload(f'{R}/characters.json'); ST = style_block()
    C = {k: (v['text'] if isinstance(v, dict) else v) for k, v in C.items() if not k.startswith('_')}
    md = ['# Image prompts (paste each into Canva generate-image, PORTRAIT_9_16; see IMAGES.md)\n']
    for s in S['shots']:
        if 'scene' in s:
            miss = set(re.findall(r'\{(\w+)\}', s['scene'])) - set(C)
            assert not miss, f"{s['id']}: unknown character key(s) {miss}"
            s['prompt'] = s['scene'].format(**C).rstrip('. ') + '. ' + ' '.join(s.get('add', [])) + (' ' if s.get('add') else '') + ST
        if s.get('prompt'): md.append(f"## {s['id']} ({s['line']})\n{s['prompt']}\n")
    jdump(S, f'{R}/shots.json'); os.makedirs(f'{R}/out', exist_ok=True)
    open(f'{R}/out/PROMPTS.md', 'w').write('\n'.join(md)); print(f"prompts: {sum(1 for s in S['shots'] if s.get('prompt'))} -> out/PROMPTS.md")

# ------------------------------------------------------------------ stage: overlays (PIL, run in the venv python)
OVERLAY_CODE = r'''
import json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R, show, chips = sys.argv[1], json.loads(sys.argv[2]), json.loads(sys.argv[3])
W, H = 1080, 1920; O = R + '/assets/ov/'; SF = '/System/Library/Fonts/Supplemental/'
fut = lambda s: ImageFont.truetype(SF + 'Futura.ttc', s, index=0)
din = lambda s: ImageFont.truetype(SF + 'DIN Condensed Bold.ttf', s)
hnb = lambda s: ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc', s, index=1)
mono = lambda s: ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', s, index=0)
Y = tuple(int(show['yellow'][i:i + 2], 16) for i in (1, 3, 5)) + (255,)
def shadowed(base, fn, blur=10, alpha=150):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(sh), (0, 0, 0, alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(base), None)
def tw(d, t, f, tr): return sum(d.textlength(c, font=f) for c in t) + tr * (len(t) - 1)
def tracked(d, t, f, cx, y, tr, fill, sw=0):
    x = cx - tw(d, t, f, tr) / 2
    for c in t: d.text((x, y), c, font=f, fill=fill, stroke_width=sw, stroke_fill=(20, 14, 8, 235) if sw else None); x += d.textlength(c, font=f) + tr
def fit(t, size, tr, maxw):   # shrink a long title (OPENAI, CROWDSTRIKE) until it fits
    d = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    while size > 40 and tw(d, t, fut(size), tr * size / 100) > maxw: size -= 4
    return size, tr * size / 100
def header(scale, y0, name):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sz, tr = fit(show['title'], int(100 * scale), 30, 940)
    def dr(d, sc):
        tracked(d, show['handle'], hnb(int(30 * scale)), 540, y0 + int(138 * scale), 0, sc or (235, 235, 235, 200))
        tracked(d, show['title'], fut(sz), 540, y0 + int(188 * scale), int(tr), sc or (255, 255, 255, 255))
        tracked(d, show['kicker'], din(int(42 * scale)), 540, y0 + int(188 * scale + 1.28 * sz), int(2 * scale), sc or Y, sw=0 if sc else 2)
    shadowed(im, dr, 9, 170); im.save(O + name + '.png')
def chip(name, title, sub, x=55, y=395):
    sp = int(show.get('chip_sub_px', 24)); h = 82 + sp   # chip_sub_px: sub-line size (r43 QC: >= 32 reads on a phone); 24 = r29/r31 look
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ft, fs = hnb(44), mono(sp)
    w = max(d.textlength(title, font=ft), d.textlength(sub, font=fs)) + 52
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x, y + 6, x + w, y + h + 6), 12, fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), 12, fill=tuple(show['chip_red']) + (240,))
    d.text((x + 26, y + 14), title, font=ft, fill='white'); d.text((x + 26, y + 66), sub, font=fs, fill=(255, 235, 235, 235)); im.save(O + name + '.png')
def series(name, text, y):
    parts = [(t, Y if c == 'Y' else (255, 255, 255, 255)) for t, c in text] if isinstance(text, list) else [(text, Y)]   # list = [text, "Y"/"W"] parts (r43)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = hnb(40); w = sum(d.textlength(t, font=f) for t, _ in parts) + 48; x = 55
    d.rounded_rectangle((x, y, x + w, y + 66), 33, fill=(10, 10, 10, 190), outline=Y, width=3)
    xx = x + 24
    for t, c in parts: d.text((xx, y + 10), t, font=f, fill=c); xx += d.textlength(t, font=f)
    im.save(O + name + '.png')
def endcard(a, b):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    def dr(d, sc): tracked(d, a, din(150), 540, 1020, 6, sc or (255, 255, 255, 255), 0 if sc else 4); tracked(d, b, din(150), 540, 1170, 6, sc or Y, 0 if sc else 5)
    shadowed(im, dr, 14, 200); im.save(O + 'endcard.png')
header(1.0, 0, 'header')
ep = int(show['ep']); hook = show.get('cover_hook')
if hook:   # big-number cover (r36): small header, then the hook in giant DIN (line 1 white, line 2 yellow), chip under it
    header(1.0, 170, 'header_cover')       # handle y~308, kicker ends ~y 500
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d0 = ImageDraw.Draw(im)
    hs = 230
    while hs > 120 and max(tw(d0, t, din(hs), 4) for t in hook) > 960: hs -= 6
    def dr(d, sc):
        for k, t in enumerate(hook): tracked(d, t, din(hs), 540, 530 + k * int(hs * 0.92), 4, sc or ((255, 255, 255, 255) if k == 0 else Y), 0 if sc else 6)
    shadowed(im, dr, 16, 210); im.save(O + 'cover_hook.png')
    series('series_cover', show.get('series_chip') or f"{show['series']} · {ep:02d}", 545 + len(hook) * int(hs * 0.92))
else:
    header(1.35, 125, 'header_cover')      # cover: handle at y~311, kicker ends ~y 610 -> inside the IG 3:4 grid crop (y 240-1680)
    series('series_cover', show.get('series_chip') or f"{show['series']} · {ep:02d}", 680)
series('series_next', show.get('end_chip') or f"{show['series']} · {ep + 1:02d} NEXT", 395)
if show.get('endcard'): endcard(*show['endcard'])
for k, (t, s) in chips.items(): chip('chip_' + k, t, s)
print('overlays', 4 + len(chips))
'''
def st_overlays(R):
    S, _ = load(R); os.makedirs(f'{R}/assets/ov', exist_ok=True)
    chips = {s['id']: s['chip'] for s in S['shots'] if s.get('chip')}
    subprocess.run([PIL_PY, '-c', OVERLAY_CODE, R, json.dumps(S['show']), json.dumps(chips)], check=True)

# ------------------------------------------------------------------ stage: voice
def st_voice(R):
    S, L = load(R); sh = S['show']
    for l in L:
        l['gap'] = sh.get('gap_after', {}).get(l['id']) or (sh['beat_gap'] if l['id'] in sh['beats'] else sh['line_gap'])   # gap_after: room for a source bite
        l['speed'] = sh.get('speeds', {}).get(l['id']) or (0.96 if l['id'] in sh['slow'] else sh['voice']['speed'])
        l.setdefault('say', l['text'])
    jdump({'lines': L}, f'{R}/lines.json')
    tl = jload(f'{R}/timeline.json') if os.path.exists(f'{R}/timeline.json') else {}
    tl.update({'name': os.path.basename(R.rstrip('/')), 'style': 'metro-doc', 'fps': 30, 'variants': ['ig', 'yt'], 'voice': sh['voice']})
    tl.setdefault('scenes', [{'id': 'bg', 'from': 0, 'to': '@end', 'components': [{'type': 'bg.fill', 'color': '#000000'}]}])
    jdump(tl, f'{R}/timeline.json')
    subprocess.run([REELKIT, 'build', R, '--only', 'voice,words', '--no-voice-check'], check=True)

# ------------------------------------------------------------------ stage: gen (timeline from word times)
# default camera moves, cycled per shot: (s0, s1, x0, y0, x1, y1) = push-ins, drifts and tilts, 5-10 % as in the ref
MOVES = [(1.0, 1.07, .5, .55, .5, .55), (1.04, 1.1, .45, .5, .55, .5), (1.0, 1.08, .5, .55, .5, .55), (1.06, 1.06, .5, .62, .5, .42),
         (1.0, 1.08, .45, .6, .45, .6), (1.06, 1.06, .58, .55, .42, .55), (1.0, 1.1, .5, .5, .5, .5), (1.06, 1.06, .42, .55, .58, .55)]
PUNCH = [(1.16, .5, .62), (1.08, .44, .55), (1.2, .56, .6)]      # hard reframe onto the characters, then a slow push
def kb(m): s0, s1, x0, y0, x1, y1 = m; return {'from': {'s': s0, 'x': x0, 'y': y0}, 'to': {'s': s1, 'x': x1, 'y': y1}, 'ease': 'io'}
STILL = {'from': {'s': 1}, 'to': {'s': 1}}
def ov(n, **k): return dict({'type': 'bg.plate', 'src': f'assets/ov/{n}.png', 'kb': STILL}, **k)
def img_of(R, s):
    if s.get('img'): return s['img']
    for ext in ('jpg', 'png'):
        if os.path.exists(f"{R}/assets/img/{s['id']}.{ext}"): return f"assets/img/{s['id']}.{ext}"
    raise SystemExit(f"missing image for {s['id']} (assets/img/{s['id']}.jpg)")

def st_gen(R):
    S, L = load(R); sh = S['show']; RES = jload(f'{R}/build/resolved.json')
    LN = {l['id']: l for l in RES['lines']}; DUR = float(RES['dur']); ids = [l['id'] for l in L]
    shots = S['shots']; N = len(shots)
    def words(lid):
        ws = LN[lid]['words']; return json.loads(ws.replace("'", '"')) if isinstance(ws, str) else ws
    def off(i):   # a shot can start mid-line: "at_word" (cut 0.05 s before that word) or "off" (s after the line starts)
        s = shots[i]
        if s.get('at_word'):
            key = re.sub(r'[^a-z0-9]', '', s['at_word'].lower()); lt0 = float(LN[s['line']]['t0'])
            for w in words(s['line']):
                if re.sub(r'[^a-z0-9]', '', w['w'].lower()) == key: return max(0.0, w['t0'] - lt0 - 0.05)
            raise SystemExit(f"{s['id']}: at_word {s['at_word']!r} not in {s['line']}")
        return float(s.get('off', 0))
    anc = lambda i: '@' + shots[i]['line'] + (f'+{off(i):.2f}' if off(i) else '')
    start = lambda i: 0 if i == 0 else anc(i)
    end = lambda i: '@end' if i == N - 1 else anc(i + 1)
    def t_of(i): return float(LN[shots[i]['line']]['t0']) + off(i)
    def cuts_in(i):
        """punch-in points (abs s) inside shot i, on word starts (commas / sentence ends preferred), so no still holds > max_hold"""
        t0, t1 = t_of(i), (t_of(i + 1) if i < N - 1 else DUR); mh = sh['max_hold']
        lids = ids[ids.index(shots[i]['line']):(ids.index(shots[i + 1]['line']) if i < N - 1 else len(ids))] or [shots[i]['line']]   # next shot on the same line
        ws = [w for lid in lids for w in words(lid)]
        cand = [(w['t0'] - 0.04, ws[k - 1]['w'][-1:] in ',.?!;') for k, w in enumerate(ws) if k > 0]
        out, s = [], t0
        while t1 - s > mh:
            win = [c for c in cand if s + 1.8 <= c[0] <= s + mh - 0.3 and t1 - c[0] >= 1.4]
            if not win: break
            pref = [c for c in win if c[1] and c[0] >= s + 2.2]
            c = pref[-1][0] if pref else max(win)[0]; out.append(c); s = c
        return out
    scenes, nseg = [], 0
    for i, s in enumerate(shots):
        m = tuple(s['kb']) if s.get('kb') else MOVES[i % len(MOVES)]
        cs = [] if s.get('no_punch') else cuts_in(i); t0 = t_of(i); src = None if s.get('media') else img_of(R, s)
        anchor = '@' + s['line']; lt0 = float(LN[s['line']]['t0'])
        bounds = [start(i)] + [f'{anchor}+{c - lt0:.2f}' for c in cs] + [end(i)]
        for k in range(len(bounds) - 1):
            if k == 0: k_ = kb(m)
            else:   # punch-in: cycle order matches r29
                p, x, y = PUNCH[(k + i) % len(PUNCH)]; p *= m[1]; k_ = kb((p, p + 0.035, x, y, x, y))
            if s.get('kbs', {}).get(chr(97 + k)): k_ = kb(tuple(s['kbs'][chr(97 + k)]))   # per-framing override (r43 QC: keep faces clear of the header)
            pl = {'type': 'bg.plate', 'media': s['media'], 'kb': k_} if s.get('media') else {'type': 'bg.plate', 'src': src, 'kb': k_}
            scenes.append({'id': f"{s['id']}{chr(97 + k)}", 'from': bounds[k], 'to': bounds[k + 1], 'components': [pl]})
            nseg += 1
    for i, s in enumerate(shots):
        comps = []
        if s.get('embers'): comps.append({'type': 'fx.embers', 'n': int(s['embers']), 'speed': 45})
        if s.get('chip'): comps.append(ov('chip_' + s['id'], fi=0.25))
        if comps: scenes.append({'id': 'o' + s['id'][1:], 'from': s.get('ov_from') or start(i), 'to': end(i), 'components': comps})   # ov_from: chip earlier than the cut
    scenes += S.get('scenes_extra', [])   # hand-placed overlay scenes (r43 sticker gag), under header + captions
    COVER_T = float(sh.get('cover_t', 1.0)); last = ids[-1]; hook = sh.get('cover_hook')   # cover_t: frame-0 cover length (fo 0.35 inside it)
    cov = ['header_cover', 'series_cover'] + (['cover_hook'] if hook else [])
    scenes += [
        {'id': 'finish', 'from': 0, 'to': '@end', 'components': [{'type': 'fx.vignette', 'amount': 0.35}, {'type': 'fx.grain', 'amount': 0.05}]},
        {'id': 'header', 'from': COVER_T - 0.35, 'to': '@end', 'components': [ov('header', fi=0.35)]},
        # frame 0 = the cover (same layout as out/cover.png, 3:4-grid safe), held ~1 s with the voice under it, then dissolves
        {'id': 'cover0', 'from': 0, 'to': COVER_T, 'components': ([{'type': 'bg.plate', 'src': S['cover']['bg'], 'kb': STILL, 'fo': 0.35}] if S.get('cover', {}).get('bg') else [])
                                                               + [ov(n, fo=0.35) for n in cov]},
        {'id': 'caps', 'from': 0, 'to': '@end', 'components': [dict({
            'type': 'captions', 'mode': 'chunk', 'role': 'title', 'maxWords': 3, 'color': 'white', 'activeColor': sh['yellow'],
            'stroke': {'w': 9, 'color': '#141210'}, 'shadow': {'color': 'rgba(0,0,0,.6)', 'blur': 12, 'y': 3}, 'pop': 'scale',
            'from': COVER_T - 0.1, 'skip': [last] if sh.get('endcard') else []}, **sh['caption'])]},
        {'id': 'cover', 'cover': True, 'from': 0, 'to': 0.01, 'components': [
            {'type': 'bg.plate', 'src': S.get('cover', {}).get('bg') or img_of(R, shots[0]), 'kb': {'from': {'s': 1.0, 'x': .5, 'y': .55}, 'to': {'s': 1.0}}},
            {'type': 'fx.vignette', 'amount': 0.35}] + [ov(n) for n in cov]}]
    if sh.get('endcard'):
        scenes.append({'id': 'end', 'from': f'@{last}+0.2', 'to': '@end', 'components': [
            ov('series_next', fi=0.3), dict(ov('endcard', fi=0.4), kb={'from': {'s': 1}, 'to': {'s': 1.03}})]})
    elif sh.get('end_chip'):   # no end card: the series chip (no NEXT promise) sits on the last line, captions stay on
        scenes.append({'id': 'end', 'from': sh.get('end_from') or f'@{last}', 'to': '@end', 'components': [ov('series_next', fi=0.3)]})
    cues = [({'at': f'@{l}-0.1', 'type': 'file', 'file': BOOM, 'g': -9, 'dur': 2.5} if l == last else   # the last line: longer, softer tail
             {'at': f'@{l}-0.05', 'type': 'file', 'file': BOOM, 'g': -8, 'dur': 2.0}) for l in sh['boom']]
    cues += [{'at': f'@{l}-0.35', 'type': 'file', 'file': WHOOSH, 'g': -22, 'dur': 1.0} for l in sh['whoosh']]
    cues += S.get('cues', [])
    tl = jload(f'{R}/timeline.json')
    tl.update({'scenes': scenes, 'cues': cues, 'mix': {'master': {'ceil_db': -2.0}}, 'music': sh['music'], 'voice': sh['voice']})
    med = {s['media']: S['media'][s['media']] for s in shots if s.get('media')}   # code-drawn clips (diagram), declared in shots.json "media"
    if med: tl['media'] = med
    jdump(tl, f'{R}/timeline.json'); print(f'gen: {N} shots, {nseg} framings, {len(cues)} cues, voice {DUR:.1f} s')
    if DUR > 179.5: print('WARNING: over 179.5 s, IG/YT Shorts cap is 3 min: trim lines or raise voice speed')

# ------------------------------------------------------------------ stage: cover
COVER_CODE = r'''
import sys
from PIL import Image
R, img = sys.argv[1], sys.argv[2]
b = Image.open(R + '/' + img).convert('RGBA').resize((1080, 1920), Image.LANCZOS)
import os
for n in ('header_cover', 'series_cover', 'cover_hook'):
    if n != 'cover_hook' or os.path.exists(R + '/assets/ov/cover_hook.png'): b.alpha_composite(Image.open(R + '/assets/ov/' + n + '.png'))
b.convert('RGB').save(R + '/out/cover.png')
g = b.crop((0, 240, 1080, 1680)).convert('RGB').resize((540, 720))   # what the IG profile grid shows (3:4)
s = Image.new('RGB', (540 + 20 + 360, 720), (20, 20, 20)); s.paste(g, (0, 0)); s.paste(b.convert('RGB').resize((360, 640)), (560, 40))
s.save(R + '/out/cover_check.jpg', quality=90); print('cover: out/cover.png + out/cover_check.jpg (left = 3:4 grid crop)')
'''
def st_cover(R):
    S, _ = load(R); os.makedirs(f'{R}/out', exist_ok=True)
    c = S.get('cover', {}); img = c.get('bg') or c.get('img') or img_of(R, S['shots'][0]).replace('.jpg', '.png')
    if not os.path.exists(f'{R}/{img}'): img = img_of(R, S['shots'][0])
    subprocess.run([PIL_PY, '-c', COVER_CODE, R, img], check=True)

# ------------------------------------------------------------------ render / encode / preflight
def st_render(R, full):
    rc = subprocess.run([REELKIT, 'build', R] + ([] if full else ['--draft'])).returncode   # reelkit waits on the guard itself
    if rc: raise SystemExit(rc)
    if full: st_encode(R)
def st_encode(R):
    """IG copy <= 90 MB: encode in a temp dir, then mv over the hardlinked -ig variant (never write through a hardlink)"""
    name = os.path.basename(R.rstrip('/')); src = f'{R}/out/{name}.mp4'; tmp = tempfile.mkdtemp(prefix='ei-')
    rc = locked(f'{name} ig encode', ['ffmpeg', '-v', 'error', '-y', '-i', src, '-c:v', 'libx264', '-preset', 'slow', '-crf', '20',
              '-maxrate', '4M', '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', '30', '-c:a', 'aac', '-b:a', '192k',
              '-ar', '48000', '-movflags', '+faststart', f'{tmp}/ig.mp4'])
    if rc: raise SystemExit(rc)
    shutil.move(f'{tmp}/ig.mp4', f'{R}/out/{name}-ig.mp4'); shutil.rmtree(tmp, ignore_errors=True)
    print(f"ig: out/{name}-ig.mp4 {os.path.getsize(f'{R}/out/{name}-ig.mp4') / 1e6:.0f} MB")
def st_preflight(R, full):
    name = os.path.basename(R.rstrip('/'))
    if full: locked(f'{name} preflight', ['python3', PREFLIGHT, f'{R}/out/{name}-ig.mp4', '--max-dur', '180'])
    else: subprocess.run(['python3', PREFLIGHT, R, '--draft', '--max-dur', '180'])

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('reel'); ap.add_argument('--init', action='store_true')
    ap.add_argument('--stage', choices=['prompts', 'overlays', 'voice', 'gen', 'cover', 'render', 'encode', 'preflight'])
    ap.add_argument('--full', action='store_true'); a = ap.parse_args(); R = os.path.abspath(a.reel)
    if a.init:
        os.makedirs(f'{R}/assets/img', exist_ok=True)
        for f in ('lines.json', 'shots.json', 'characters.json'):
            if not os.path.exists(f'{R}/{f}'): shutil.copy(f'{HERE}/sample/{f}', f'{R}/{f}')
        print(f'init: {R} (sample = Dune Part One; edit lines.json, characters.json, shots.json)'); return
    st = {'prompts': lambda: st_prompts(R), 'overlays': lambda: st_overlays(R), 'voice': lambda: st_voice(R), 'gen': lambda: st_gen(R),
          'cover': lambda: st_cover(R), 'render': lambda: st_render(R, a.full), 'encode': lambda: st_encode(R), 'preflight': lambda: st_preflight(R, a.full)}
    if a.stage: st[a.stage](); return
    st_overlays(R); st_voice(R); st_gen(R); st_cover(R); st_render(R, a.full)

if __name__ == '__main__':
    main()

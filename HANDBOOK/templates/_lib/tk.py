#!/usr/bin/env python3
"""tk.py: the shared engine behind every series/ig-studio/templates/<format>/build.py.

A reel made from a template is one folder (anywhere) holding:
  script.json   the lines (what is said) + per line the shots (beat type, numbers, asset paths) + cover/sfx/music
  assets/       photos, clips, cut-outs, receipts (paths in script.json are relative to the reel folder)

build.py <reel-dir> runs three stages (each can be run alone with --stage):
  1. inputs  script.json -> lines.json + a base timeline.json (style, voice, music presets from the format)
  2. voice   reelkit build <dir> --only voice,words  -> build/resolved.json (line + word times; Kokoro, cached per line)
  3. gen     the format's beats -> scenes, cameras, captions, SFX cues, music -> timeline.json
  4. render  reelkit build <dir> --draft (540x960, every 3rd frame) or --full (1080x1920 30 fps + gates)

Anchors (anywhere a time is expected, in shots and inside component params):
  "@b3"            start of line b3 (minus the format's line lead)
  "@b3.end"        end of line b3
  "@b3:kensho"     the word "kensho" in line b3 (minus the word lead, 0.06 s); "@b10:link#2" = 2nd "link"
  "@end"           end of the reel
  any of these + "+0.2" / "-0.1"   (an offset in seconds)
Inside a shot's components an anchor becomes seconds RELATIVE TO THE SHOT START (what components expect);
a shot's own "at" is absolute. Numbers pass through untouched.

Pseudo components (expanded here, so script.json never needs ffprobe sizes or media ids):
  {"type": "@clip", "file": "assets/stock/x.mp4", "trim": 1.0, "fxp": 0.5, "s": 1.0, "push": 0.06, ...}  -> doc.media (video)
  {"type": "@photo", "file": "assets/photos/x.jpg", "fxp": 0.5, "fy": 0.5, "s": 1.02, "s2": 1.08, ...}  -> doc.media (still)
  {"type": "@pic", "file": ...}  -> @clip for .mp4, else @photo
Everything else is a plain reelkit component (tools/reelkit/COMPONENTS.md; snapshot in _lib/reelkit-snapshot/).

Reelkit itself is imported, never edited: it renders from tools/reelkit. Our own reel-side code (gen helpers, cover
recipes, props, voicefit) lives in templates/, so deleting a reel folder never breaks a template."""
import argparse, json, os, re, shutil, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(TPL, '..', '..', '..'))          # ~/Projects/ai-signal
REELKIT = os.path.join(ROOT, 'tools', 'reelkit', 'reelkit')
LEMO_PY = '/Users/surajpandita/lemo-opuscar/.venv/bin/python'        # PIL for covers / props

# ---------------------------------------------------------------- presets shared by the formats
# r15 winner voice (LEARNINGS section 13): Kokoro am_fenrir 1.2x, max pause 0.28, sentence gap 0.22, EQ -2 dB @250 / +3.5 dB >3.5 kHz
VOICE_FENRIR = {'voice': 'am_fenrir', 'start': 0.1, 'hold': 0.8, 'breath': [0, 0], 'auto_speed': False, 'max_pause': 0.28,
                'gaps': {'sentence': 0.22}, 'af': 'equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3.5'}
GRADE_DOC = {'preset': 'attention-doc', 'toe': 0.11, 'sat': 0.95, 'mid': 0.15, 'vignette': 0.35, 'shoulder': 0.95}

# Epidemic SFX used across r13-r23 (files in ~/Projects/ai-signal/assets/epidemic/library/sfx/)
SFX = {
    'WH': 'Swooshes, Whoosh, Fast, Close, Airy, Zoom 01', 'WHS': 'Swooshes, Whoosh, Soft, Clean',
    'POP': 'Cartoon, Pop, Small Lid', 'CASH': 'Cash Register, Kaching, Money',
    'SHUT': 'Communications, Camera, Digital Camera, Canon EOS 5D, Shutter', 'STAMP': 'Office Supplies, Rubber Stamp, Document 01',
    'TYPE': 'Computers, Keyboard & Mouse, Keyboard, Typing, Fast', 'CLICK': 'User Interface, Click, UI Buttons, Simple, Select',
    'PING': 'User Interface, Alert, Notifications, Notification, Ping, Gentle', 'BOOM': 'Designed, Boom, Impact, Dark, Cinematic, Low HIt',
    'GLITCH': 'User Interface, Glitch, Glitch Data Processing 02', 'RISER': 'Designed, Riser, Short Riser, Dramatic',
    'ERR': 'User Interface, Beep, Error, Fail, Tonal, Negative', 'STATIC': 'Communications, Static, Radio Tuning, Interference',
    'SWIPE': 'User Interface, Motion, Swipe 08', 'TICK': 'Clocks, Tick, Wooden Wall Clock, Ticking',
}
SFX['WHOOSH'] = SFX['WH']; SFX['SHUTTER'] = SFX['SHUT']; SFX['TYPEF'] = SFX['TYPE']
def sfx_file(n):
    if n in SFX: return f'sfx/ES_{SFX[n]} - Epidemic Sound.mp3'
    return n   # a path (relative to the reel dir or to the Epidemic library) or an absolute file

LINE_KEYS = ('id', 'text', 'say', 'speed', 'gap', 'pause', 'pre', 'split', 'role', 'voice', 'dir', 'say_deva')
TEXT_KEYS = {'text', 'head', 'query', 'caption', 'label', 'sub', 'title', 'tagline', 'meta', 'foot', 'kicker', 'bodyText', 'merged', 'names', 'words'}

def deep_merge(a, b):
    out = dict(a)
    for k, v in (b or {}).items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out

def probe(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f],
                       capture_output=True, text=True).stdout
    j = json.loads(o); s = j['streams'][0]; return float(j['format']['duration']), s['width'], s['height']

def png_size(f):
    b = open(f, 'rb').read(24)
    if b[:8] == b'\x89PNG\r\n\x1a\n': return struct.unpack('>II', b[16:24])
    from PIL import Image   # jpg etc. (only when PIL is there)
    return Image.open(f).size

AN = re.compile(r'^@(?P<lid>[A-Za-z0-9_]+)(?:(?P<end>\.end)|:(?P<w>.+?)(?:#(?P<n>\d+))?)?(?P<off>[+-]\d*\.?\d+)?$')
def norm(w): return w.lower().strip('.,?!:;"“”')


class Reel:
    """Resolved timing + the scene/cue/media lists a format fills in."""
    def __init__(self, rdir, S, lead=0.0, wlead=0.06):
        self.dir, self.S = os.path.abspath(rdir), S
        self.RT = json.load(open(os.path.join(self.dir, 'build', 'resolved.json')))
        self.dur = self.RT['dur']; self.lines = {l['id']: l for l in self.RT['lines']}
        self.lead, self.wlead = lead, wlead
        self.media, self.cues, self.scenes, self.cams = {}, [], [], {}
        self.end = round(self.dur, 2)

    # ---------------- timing
    def L0(self, lid, d=None): return round(self.lines[lid]['t0'] - (self.lead if d is None else d), 2)
    def L1(self, lid): return round(self.lines[lid]['t1'], 2)
    def w(self, lid, word, n=1, d=None):
        k = 0
        for x in self.lines[lid]['words']:
            if norm(x['w']) == norm(word):
                k += 1
                if k == n: return round(x['t0'] - (self.wlead if d is None else d), 2)
        raise KeyError(f'word "{word}" #{n} not in line {lid}: ' + ' '.join(x['w'] for x in self.lines[lid]['words']))
    def is_anchor(self, x):
        if not isinstance(x, str) or not x.startswith('@'): return False
        if x == '@end' or x.startswith('@end+') or x.startswith('@end-'): return True
        m = AN.match(x); return bool(m and m.group('lid') in self.lines)
    def t(self, x):
        """anchor or number -> absolute seconds"""
        if isinstance(x, (int, float)): return x
        if x.startswith('@end'): return round(self.end + float(x[4:] or 0), 3)
        m = AN.match(x)
        if not m or m.group('lid') not in self.lines: raise ValueError(f'bad anchor {x!r}')
        lid = m.group('lid')
        base = self.L1(lid) if m.group('end') else self.w(lid, m.group('w'), int(m.group('n') or 1)) if m.group('w') else self.L0(lid)
        return round(base + float(m.group('off') or 0), 3)
    def rel(self, obj, t0, key=None):
        """resolve every anchor inside obj to seconds relative to t0 (text fields are left alone)."""
        if key in TEXT_KEYS: return obj
        if isinstance(obj, dict): return {k: self.rel(v, t0, k) for k, v in obj.items()}
        if isinstance(obj, list): return [self.rel(v, t0, key) for v in obj]
        if self.is_anchor(obj): return round(self.t(obj) - t0, 3)
        return obj
    def span(self, a, b): return [round(self.t(a), 2), round(self.t(b), 2)]

    # ---------------- media + component helpers (the doc.* kit used by r13-r18)
    def path(self, f): return f if os.path.isabs(f) else os.path.join(self.dir, f)
    def have(self, *fs):
        for f in fs:
            if f and os.path.exists(self.path(f)): return f
        return None
    def MK(self, f):
        k = os.path.splitext(os.path.basename(f))[0]
        if k not in self.media:
            d, w, h = probe(self.path(f)); self.media[k] = {'file': f, 'in': 0, 'out': round(d, 2), 'w': w, 'h': h}
        return k
    def clip(self, f, trim=1.0, fxp=0.5, s=1.0, push=0.04, clamp=None, **k):
        kk = self.MK(f)
        if clamp is not None: trim = round(max(0.0, min(trim, self.media[kk]['out'] - clamp)), 2)
        kb = k.pop('kb', None) or {'from': {'s': s, 'x': fxp}, 'to': {'s': s * (1 + push), 'x': fxp}}
        return dict(type='doc.media', media=kk, trim=trim, kb=kb, **k)
    def photo(self, f, fxp=0.5, s=1.02, s2=None, fy=None, mul=1.06, **k):
        a, b = {'s': s, 'x': fxp}, {'s': s2 or round(s * mul, 6), 'x': fxp}
        if fy is not None: a['y'] = fy; b['y'] = fy
        return dict(type='doc.media', src=f, kb={'from': a, 'to': b}, **k)
    def pic(self, f, trim=1.0, fxp=0.5, **k):
        if not f: return fill('#0B0B0C')
        if f.endswith('.mp4'): return self.clip(f, trim, fxp, **k)
        return self.photo(f, fxp, **{kk: v for kk, v in k.items() if kk not in ('push', 'clamp')})
    def expand(self, comps, defaults=None):
        """pseudo types (@clip/@photo/@pic) -> doc.media; per-type defaults (a format's helper defaults) filled in."""
        out = []
        for c in comps:
            c = dict(c); ty = c.get('type')
            if defaults and ty in defaults: c = {**defaults[ty], **c}
            if ty in ('@clip', '@photo', '@pic'):
                f = c.pop('file'); c.pop('type')
                if ty == '@clip' or (ty == '@pic' and f.endswith('.mp4')):
                    for k in ('s2', 'fy', 'mul'): c.pop(k, None)   # photo-only keys (from shared defaults)
                    out.append(self.clip(f, c.pop('trim', 1.0), c.pop('fxp', 0.5), c.pop('s', 1.0), c.pop('push', 0.04), c.pop('clamp', None), **c))
                else:
                    for k in ('push', 'clamp', 'trim'): c.pop(k, None)   # clip-only keys
                    out.append(self.photo(f, c.pop('fxp', 0.5), c.pop('s', 1.02), c.pop('s2', None), c.pop('fy', None), c.pop('mul', 1.06), **c))
                continue
            out.append(c)
        return out

    # ---------------- sound
    def fx(self, t, f, g=-12, dur=1.4, **k):
        self.cues.append({'at': round(self.t(t), 2), 'type': 'file', 'file': sfx_file(f), 'g': g, 'dur': round(dur, 2), **k})
    def sfx_list(self, rows, gdef=-12, ddef=1.4):
        for r in rows or []:
            if isinstance(r, dict): self.fx(r['at'], r['sfx'], r.get('g', gdef), r.get('dur', ddef), **{k: v for k, v in r.items() if k not in ('at', 'sfx', 'g', 'dur')})
            else: self.fx(r[0], r[1], r[2] if len(r) > 2 else gdef, r[3] if len(r) > 3 else ddef)

    # ---------------- music: script "music" (or the format preset) with anchors in sections resolved
    def music(self, M):
        M = json.loads(json.dumps(M))
        for s in M.get('sections', []):
            for k in ('at', 'until'):
                if k in s: s[k] = round(self.t(s[k]), 2)
        return M


# ---------------------------------------------------------------- small pure helpers (doc.* look)
def fill(c): return dict(type='bg.fill', color=c)
def word(text, at=0.0, x=540, y=960, size=150, color='#FFFFFF', **k): return dict(type='doc.word', text=text, at=at, x=x, y=y, size=size, color=color, **k)
def trans(kind, at, dur=0.12, **k): return dict(type='doc.trans', kind=kind, at=round(at, 2) if isinstance(at, (int, float)) else at, dur=dur, **k)
def spans_without(nocap, end):
    """caption spans = the whole reel minus the (a, b) spans where big words already carry the voice."""
    spans, cur = [], 0.0
    for a, b in sorted(nocap):
        if a > cur: spans.append((cur, a))
        cur = max(cur, b)
    if cur < end: spans.append((cur, end))
    return spans


# ---------------------------------------------------------------- pipeline
def load_script(rdir):
    p = os.path.join(rdir, 'script.json')
    if not os.path.exists(p): raise SystemExit(f'no script.json in {rdir} (run build.py {rdir} --init to start from the format sample)')
    return json.load(open(p))

def write_inputs(rdir, S, P):
    """script.json -> lines.json + base timeline.json (scenes empty until gen)."""
    lines = []
    for l in S['lines']:
        d = {k: l[k] for k in LINE_KEYS if k in l}
        for k, v in (P.get('line_defaults') or {}).items(): d.setdefault(k, v)
        lines.append(d)
    json.dump({'lines': lines}, open(os.path.join(rdir, 'lines.json'), 'w'), indent=1)
    tp = os.path.join(rdir, 'timeline.json')
    tl = {'name': S['name'], 'style': S.get('style', P.get('style', 'metro-doc')), 'fps': 30, 'variants': ['ig', 'yt'],
          'voice': deep_merge(P.get('voice', VOICE_FENRIR), S.get('voice')), 'scenes': [], 'media': {}, 'cues': []}
    for k in ('workers', 'vsref', 'cover_at'):
        if k in S: tl[k] = S[k]
    json.dump(tl, open(tp, 'w'), indent=1)
    return tl

def reelkit(rdir, *args):
    cmd = [REELKIT, 'build', rdir, *args]
    print('$', ' '.join(cmd), flush=True)
    r = subprocess.run(cmd)
    if r.returncode: raise SystemExit(f'reelkit failed ({r.returncode})')

def house_bed(rdir, M):
    """the music bed level from series/ig-studio/rules.json (22 Dec 2026): a script or preset with no level gets
    bed.template_under_db / template_min_under_db; a level outside the house band (18-22 dB under the voice) is kept but
    flagged, because preflight K9 will WARN/FAIL on it (a remake that matches its reference sets bed.mode "remake" in
    rules.local.json)."""
    M = dict(M or {})
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'tools', 'preflight'))
        import rules as RULES
        B = RULES.load(rdir)['bed']
    except Exception:
        return M
    M.setdefault('under_db', B.get('template_under_db', 19)); M.setdefault('min_under_db', B.get('template_min_under_db', 16))
    lo, hi = B.get('under_db', [18, 22])
    if B.get('mode') != 'remake' and not (lo - 1 <= M['under_db'] <= hi):
        print(f"WARN music under_db {M['under_db']} is outside the house bed {lo}-{hi} dB (rules.json): preflight K9 will flag it")
    return M

def finish_timeline(rdir, reel, S, P, scenes, extra=None):
    tp = os.path.join(rdir, 'timeline.json'); tl = json.load(open(tp))
    tl['scenes'] = scenes; tl['cues'] = sorted(reel.cues, key=lambda c: c['at']); tl['media'] = reel.media
    if reel.cams: tl['cameras'] = reel.cams
    else: tl.pop('cameras', None)
    tl['music'] = reel.music(house_bed(rdir, S.get('music') or P['music']))
    pg = S.get('post_grade', P.get('post_grade'))
    if pg: tl['post_grade'] = pg
    else: tl.pop('post_grade', None)
    for k, v in (extra or {}).items(): tl[k] = v
    json.dump(tl, open(tp, 'w'), indent=1)
    return tl

def make_cover(rdir, S):
    """script "cover": {"recipe": ...} -> out/cover.png via _lib/cover.py (PIL, lemo venv). Skipped when no recipe."""
    C = S.get('cover') or {}
    if not C.get('recipe'): return
    os.makedirs(os.path.join(rdir, 'out'), exist_ok=True)
    py = LEMO_PY if os.path.exists(LEMO_PY) else sys.executable
    r = subprocess.run([py, os.path.join(HERE, 'cover.py'), rdir])
    if r.returncode: raise SystemExit('cover.py failed')

def main(fmt):
    """fmt: the format module (build.py) with NAME, SAMPLE, PRESET and gen(reel) -> (scenes, extra_timeline_keys)."""
    ap = argparse.ArgumentParser(description=f'{fmt.NAME} template builder')
    ap.add_argument('reel_dir')
    ap.add_argument('--init', action='store_true', help='copy the sample script.json + empty asset folders into reel_dir, then stop')
    ap.add_argument('--stage', default='all', choices=['all', 'inputs', 'voice', 'gen', 'render', 'cover'],
                    help='all = inputs+voice+cover+gen+render; or one stage')
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--full', action='store_true', help='full 1080x1920 30 fps build with all gates (default: --draft 540p)')
    g.add_argument('--no-render', action='store_true', help='stop after gen (timeline.json written)')
    ap.add_argument('--reelkit-args', default='--allow-check', help='extra args for the render call')
    a = ap.parse_args()
    rdir = os.path.abspath(a.reel_dir)
    if a.init:
        os.makedirs(rdir, exist_ok=True)
        dst = os.path.join(rdir, 'script.json')
        if os.path.exists(dst): raise SystemExit(f'{dst} exists; not overwriting')
        shutil.copy(fmt.SAMPLE, dst)
        for d in getattr(fmt, 'ASSET_DIRS', ('photos', 'footage', 'stock', 'cut', 'cards')): os.makedirs(os.path.join(rdir, 'assets', d), exist_ok=True)
        print(f'wrote {dst}: edit the lines, shots and asset paths (see {os.path.dirname(fmt.SAMPLE)}/TEMPLATE.md + assets.md)'); return
    S = load_script(rdir); P = fmt.PRESET
    st = a.stage
    if st in ('all', 'inputs'): write_inputs(rdir, S, P); print('inputs: lines.json + timeline.json')
    if st in ('all', 'voice'): reelkit(rdir, '--only', 'voice,words', '--no-voice-check')   # the whisper check runs with --full
    if st in ('all', 'cover'): make_cover(rdir, S)
    if st in ('all', 'gen'):
        reel = Reel(rdir, S, P.get('lead', 0.0), P.get('wlead', 0.06))
        scenes, extra = fmt.gen(reel)
        tl = finish_timeline(rdir, reel, S, P, scenes, extra)
        print(f"gen: {len(tl['scenes'])} scenes, {len(tl['media'])} clips, {len(tl['cues'])} cues, end {reel.end}")
    if st in ('all', 'render') and not a.no_render:
        reelkit(rdir, *(([] if a.full else ['--draft']) + a.reelkit_args.split()))

# reelkit timeline: places the voiced lines (assemble) and resolves timeline.json into build/resolved.json.
# Every time in timeline.json can be a number or an anchor expression, so scenes follow the voice automatically:
#   "@s4"                 start of line s4            "@s4.end"            end of line s4
#   "@s4:nudges"          start of the word "nudges"  "@s7:next#2.end"     end of the 2nd "next" in s7
#   "@scene:net"          start of scene net          "@scene:net.end"     its end
#   "@land"               a mark (timeline "marks")   "@end"               film end (the seam)
#   "@s4:that's+0.45", "max(@hook1:little+0.15, 2.6)", "min(@a, @b)-0.1"
# Inside a scene, every resolved time becomes scene-local seconds (abs - scene start). Plain numbers inside a scene are
# already scene-local. Camera keys, cues, music sections and marks are absolute.
import json, os, re, subprocess, hashlib
import numpy as np, soundfile as sf

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
TEXT_KEYS = {'text', 'label', 'tex', 'src', 'caption', 'title', 'sub', 'chip', 'file', 'media', 'type', 'id', 'role', 'name', 'format', 'note'}
TAG = re.compile(r'\[\[([\w\-]+)\]\]')
plain = lambda s: re.sub(r'\*\*|\*|\[|\]', '', TAG.sub('', s)).strip()
def tokens(text):
    """on-screen tokens + the sentence tag that starts at each token: "[[s1]] Step one. [[s2]] Add" -> toks, {0: 's1', 2: 's2'}"""
    toks, starts, pend = [], {}, None
    for tk in text.split():
        m = TAG.fullmatch(tk)
        if m: pend = m.group(1); continue
        if pend: starts[len(toks)] = pend; pend = None
        toks.append(TAG.sub('', tk))
    return toks, starts
def norm(w): return re.sub(r"[^a-z0-9'\-]", '', plain(w).lower().replace('’', "'"))
def em_of(tok):
    if tok.startswith('**'): return 'b'
    if tok.startswith('*'): return 'i'
    if tok.startswith('['): return 'box'
    return None

def spans(toks):
    """per token: 'i' / 'b' when it sits inside a multi-word *serif* or **bold** span that an earlier token opened, else None."""
    out, cur = [], None
    for tk in toks:
        core = tk.rstrip('.,!?;:"\')')
        if cur: out.append(cur)
        else: out.append(None)
        if not cur and tk.startswith('**') and not (len(core) > 2 and core.endswith('**')): cur = 'b'
        elif not cur and tk.startswith('*') and not tk.startswith('**') and not (len(core) > 1 and core.endswith('*')): cur = 'i'
        elif cur and core.endswith('*'): cur = None
    return out

def lufs(a, tmp):
    try:   # in process (loud.py, BS.1770, same result as ffmpeg ebur128 within 0.05 LU); ffmpeg only as a fallback
        import loud; return loud.lufs(a, SR)
    except ImportError: pass
    p = f'{tmp}/meas.wav'; sf.write(p, np.tile(a, 3) if len(a) < 3 * SR else a, SR)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])

def load_lines(R):
    L = json.load(open(f'{R}/lines.json')); return L['lines'] if isinstance(L, dict) else L

# ---------------------------------------------------------------- voice plan: speed and gap per line
# style.voice: {voice, speed, speeds: {hook, complex, list, normal}, gaps: {line, sentence, idea}, wps, auto_speed}
# timeline.voice overrides the style; a line's own speed/gap wins. Line roles: "hook", "complex" (slower), "list";
# "idea": true puts the longer idea pause after it; a line ending . ? ! gets the sentence gap, a comma/fragment the line gap.
def voice_cfg(R, TL):
    st = load_style(R, TL).get('voice', {})
    return deep_merge(st, TL.get('voice', {}))
def voice_plan(R, TL):
    VC = voice_cfg(R, TL); G = {'line': 0.13, 'sentence': 0.3, 'idea': 0.55, **VC.get('gaps', {})}
    if 'gap' in VC: G = {k: VC['gap'] for k in G} | {'idea': VC.get('gaps', {}).get('idea', VC['gap'])}
    SP = VC.get('speeds', {}); out = []
    # voice.by_line {id: {role, speed, gap, ...}} sets line fields from the timeline without editing lines.json.
    # voice.gap_floor {sentence, question, group, max}: the gap after a line is at least `sentence` when it ends a sentence,
    # `question` when it ends in '?', `group` when the next line starts a new lines.json group (a beat change); never above max.
    BL = VC.get('by_line', {}); GF = VC.get('gap_floor') or {}
    LL = [l for l in load_lines(R) if not l.get('silent')]
    for n, l in enumerate(LL):
        l = {**l, **BL.get(l['id'], {})}
        role = l.get('role', 'normal')
        sp = l.get('speed', SP.get(role, VC.get('speed', 1.2)))
        gap = l['gap'] if 'gap' in l else l['pause'] if 'pause' in l else G['idea'] if l.get('idea') else G['sentence'] if re.search(r'[.?!]["”]?$', plain(l['text'])) else G['line']
        if GF and 'gap' not in BL.get(l['id'], {}):
            end = plain(l['text']).rstrip('"” ')
            if re.search(r'[.?!]$', end): gap = max(gap, GF.get('sentence', 0))
            if end.endswith('?'): gap = max(gap, GF.get('question', 0))
            if n + 1 < len(LL) and LL[n + 1].get('group') != l.get('group'): gap = max(gap, GF.get('group', 0))
            gap = min(gap, GF.get('max', 9))
        out.append({**l, 'say': l.get('say') or l['text'], 'voice': l.get('voice', VC.get('voice', 'am_michael')), 'speed': sp,
                    'auto_speed': l.get('auto_speed', VC.get('auto_speed', True) and 'speed' not in l and role == 'normal'), '_gap': gap})
    return out

# ---------------------------------------------------------------- assemble: voice wavs -> one voice track + absolute word times
def assemble(R, TL, log=print):
    VC = {'start': 0.15, 'hold': 0.45, 'breath': [0.22, 0.12], **voice_cfg(R, TL)}
    B = f'{R}/build'; tmp = f'{B}/tmp'; os.makedirs(tmp, exist_ok=True)
    L = voice_plan(R, TL)
    WD = json.load(open(f'{B}/voice/words.json')) if os.path.exists(f'{B}/voice/words.json') else None
    have = WD is not None and all(os.path.exists(f"{B}/voice/lines/{l['id']}.wav") and l['id'] in WD for l in L)
    out, segs, t, notes = [], [], VC['start'], []
    for l in L:
        gap = l['_gap']
        toks, starts = tokens(l['text'])
        if have:
            a, sr = sf.read(f"{B}/voice/lines/{l['id']}.wav", dtype='float32'); a = a.mean(1) if a.ndim > 1 else a
            a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32)
            a = a * 10 ** ((-16 - lufs(a, tmp)) / 20)
            words = [dict(w) for w in WD[l['id']]['words']]
            a, words = breathe(a, words, *VC['breath'])
            d = len(a) / SR; segs.append((t, a))
        else:   # planned timing until the voice exists: 2.9 words/s
            d = len(toks) / 2.9
            words = [{'w': w, 't0': k * d / len(toks), 't1': (k + 0.85) * d / len(toks)} for k, w in enumerate(toks)]
        ws = [{'w': plain(tk), 't0': round(t + w['t0'], 3), 't1': round(t + w['t1'], 3), **({'em': em_of(tk)} if em_of(tk) else {})} for tk, w in zip(toks, words)]
        for w, sp in zip(ws, spans(toks)):   # words inside a multi-word *serif* / **bold** span (em marks only the first): 'sp'
            if sp and not w.get('em'): w['sp'] = sp
        sents, cur = [], None
        for k, w in enumerate(ws):
            if k in starts: cur = {'id': starts[k], 'w0': k}; sents.append(cur)
            if cur: cur['w1'] = k
        for q in sents: q['t0'], q['t1'] = ws[q['w0']]['t0'], ws[q['w1']]['t1']; q['words'] = ws[q['w0']:q['w1'] + 1]
        out.append({'id': l['id'], 't0': round(t, 3), 't1': round(t + d, 3), 'text': plain(l['text']), 'words': ws, 'sentences': sents})
        t += d + gap
    dur = out[-1]['t1'] + 0.05 + VC['hold']
    if have:
        buf = np.zeros(int((dur + 0.1) * SR), np.float32)
        for t0, a in segs: s = int(t0 * SR); buf[s:s + len(a)] += a
        sf.write(f'{B}/voice.wav', buf[:int(dur * SR)], SR)
    log(('voiced' if have else 'PLANNED (no voice yet, 2.9 w/s)') + f' dur {dur:.2f} | ' + ' '.join(f"{o['id']}@{o['t0']:.2f}" for o in out))
    return out, round(dur, 3), have

def breathe(a, words, min_gap=0.22, max_add=0.12):
    """At each comma, add a short breath so the pause is at least min_gap (adds at most max_add), cut in the quietest spot."""
    words = [dict(w) for w in words]
    for j in range(len(words) - 1):
        w, nx = words[j], words[j + 1]
        if not w['w'].endswith(','): continue
        extra = min(max_add, max(0.0, min_gap - (nx['t0'] - w['t1'])))
        if extra < 0.02: continue
        lo, hi = int(max(w['t1'] + 0.04, nx['t0'] - 0.10) * SR), int((nx['t0'] - 0.005) * SR)
        fr = [np.sqrt(np.mean(a[s:s + 480] ** 2)) for s in range(lo, max(lo + 1, hi - 480), 120)]
        cut = lo + 120 * int(np.argmin(fr)) + 240 if fr else int(w['t1'] * SR)
        f = 144; a = a.copy(); a[cut - f:cut] *= np.linspace(1, 0, f); a[cut:cut + f] *= np.linspace(0, 1, f)
        a = np.concatenate([a[:cut], np.zeros(int(extra * SR), np.float32), a[cut:]])
        for q in words[j + 1:]: q['t0'] += extra; q['t1'] += extra
    return a, words

# ---------------------------------------------------------------- anchors
class Anchors:
    def __init__(self, lines, dur, scenes_raw, marks):
        self.LN = {l['id']: l for l in lines}; self.dur = dur
        self.SN = {q['id']: q for l in lines for q in l.get('sentences', [])}; self.marks_raw = marks or {}; self.marks = {}
        self.scenes_raw = scenes_raw; self.scenes = {}; self.stack = set()
    def word(self, lid, w, n, end):
        l = self.LN.get(lid) or self.SN.get(lid)       # @line:word or @sentence:word
        if l is None: raise KeyError(f'no line or sentence "{lid}"')
        w = norm(w); hits = [x for x in l['words'] if norm(x['w']) == w] or [x for x in l['words'] if norm(x['w']).startswith(w)]
        if not hits: raise KeyError(f'no word "{w}" in {lid}: {" ".join(x["w"] for x in l["words"])}')
        h = hits[min(n, len(hits) - 1)]; return h['t1'] if end else h['t0']
    def frac(self, sid, phi):
        q = self.SN.get(sid) or self.LN.get(sid)
        if q is None: raise KeyError(f'no sentence or line "{sid}" (tag sentences in lines.json as [[{sid}]])')
        t1 = q['t1'] if 'w1' in q else q['words'][-1]['t1']
        return q['t0'] + float(phi) * (t1 - q['t0'])
    def name(self, s):
        m = re.fullmatch(r"([\w\-]+)~(\d*\.?\d+)", s)
        if m: return self.frac(m.group(1), m.group(2))
        m = re.fullmatch(r"scene:([\w\-]+)(\.end|\.start)?", s)
        if m: return self.scene_t(m.group(1))[1 if m.group(2) == '.end' else 0]
        if s == 'end': return self.dur
        if s in self.marks_raw and s not in self.LN:
            if s not in self.marks:
                if s in self.stack: raise ValueError(f'mark {s} refers to itself')
                self.stack.add(s); self.marks[s] = self.ev(self.marks_raw[s]); self.stack.discard(s)
            return self.marks[s]
        m = re.fullmatch(r"([\w\-]+)(?::([^#.]+?)(?:#(\d+))?)?(\.end|\.start)?", s)
        if not m: raise ValueError(f'bad anchor @{s}')
        lid, w, n, se = m.groups()
        if w is None:
            l = self.LN.get(lid) or self.SN.get(lid)
            if l is None: raise KeyError(f'no line, sentence or mark "{lid}"')
            return l['t1'] if se == '.end' else l['t0']
        return self.word(lid, w, int(n) - 1 if n else 0, se == '.end')
    def scene_t(self, sid):
        if sid in self.scenes: return self.scenes[sid]
        idx = next((i for i, s in enumerate(self.scenes_raw) if s['id'] == sid), None)
        if idx is None: raise KeyError(f'no scene "{sid}"')
        if sid in self.stack: raise ValueError(f'scene {sid} refers to itself')
        self.stack.add(sid); s = self.scenes_raw[idx]
        t0 = self.ev(s.get('from', 0))
        if 'to' in s: t1 = self.ev(s['to'])
        elif idx + 1 < len(self.scenes_raw) and not s.get('cover'): t1 = self.scene_t(self.scenes_raw[idx + 1]['id'])[0]
        else: t1 = self.dur
        self.stack.discard(sid); self.scenes[sid] = (t0, t1); return t0, t1
    # expression: term (+|- number|term)* ; term: @name | max(e, e) | min(e, e) | number
    def ev(self, x):
        if isinstance(x, (int, float)): return float(x)
        if isinstance(x, dict): return self.frac(x['s'], x.get('phi', 0)) + float(x.get('d', 0))
        s = str(x).replace(' ', '')
        def term(i):
            if s.startswith(('max(', 'min('), i):
                f = max if s[i:i + 3] == 'max' else min; i += 4; args = []
                while True:
                    v, i = expr(i); args.append(v)
                    if s[i] == ',': i += 1; continue
                    if s[i] == ')': return f(args), i + 1
                    raise ValueError(f'bad expression {x}')
            if s[i] == '@':
                m = re.match(r"@(\w+~\d*\.?\d+|\w+(?::[^+\-,()#.~]+(?:#\d+)?)?(?:\.end|\.start)?)", s[i:])
                if s.startswith('@scene:', i): m = re.match(r"@(scene:\w+(?:\.end|\.start)?)", s[i:])
                return self.name(m.group(1)), i + m.end()
            m = re.match(r"-?\d+(?:\.\d+)?", s[i:]); return float(m.group(0)), i + m.end()
        def expr(i):
            v, i = term(i)
            while i < len(s) and s[i] in '+-':
                sg = 1 if s[i] == '+' else -1; w, i = term(i + 1); v += sg * w
            return v, i
        v, i = expr(0)
        if i != len(s): raise ValueError(f'bad expression "{x}" (stopped at {s[i:]})')
        return v
def is_expr(v): return (isinstance(v, str) and (v.startswith('@') or v.startswith('max(') or v.startswith('min('))) or (isinstance(v, dict) and isinstance(v.get('s'), str) and set(v) <= {'s', 'phi', 'd'})

def deep_merge(a, b):
    out = dict(a)
    for k, v in (b or {}).items(): out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out
def load_style(R, TL):
    st = TL.get('style', 'graduate_ml')
    if isinstance(st, dict): return st
    for p in (f'{R}/{st}.json', f'{R}/styles/{st}.json', f'{KIT}/styles/{st}.json'):
        if os.path.exists(p): return deep_merge(json.load(open(p)), TL.get('style_overrides'))
    raise FileNotFoundError(f'style "{st}" not found in the reel dir or {KIT}/styles')

# ---------------------------------------------------------------- resolve
def resolve(R, TL, lines, dur, media=None):
    if 'dur' in TL: dur = None
    A = Anchors(lines, dur or 0, TL['scenes'], TL.get('marks'))
    if 'dur' in TL: A.dur = A.ev(TL['dur'])
    def walk(v, t0, key=None):
        if is_expr(v) and key not in TEXT_KEYS: return round(A.ev(v) - t0, 4)
        if isinstance(v, dict): return {k: walk(x, t0, k) for k, x in v.items()}
        if isinstance(v, list): return [walk(x, t0, key) for x in v]
        if is_expr(v) and key not in TEXT_KEYS: return round(A.ev(v) - t0, 4)
        return v
    scenes = []
    for s in TL['scenes']:
        t0, t1 = A.scene_t(s['id'])
        o = {k: walk(v, t0, k) for k, v in s.items() if k not in ('from', 'to')}
        o['t0'], o['t1'] = round(t0, 4), round(t1, 4); scenes.append(o)
    cams = {n: [[round(A.ev(k[0]), 4), k[1]] + k[2:] for k in K] for n, K in (TL.get('cameras') or {}).items()}
    cues = []
    for c in TL.get('cues', []):
        c = dict(c); c['t'] = round(A.ev(c.pop('at')), 4)
        for k in ('t1', 'until'):
            if k in c: c[k] = round(A.ev(c[k]), 4)
        cues.append(c)
    music = walk(TL.get('music'), 0) if TL.get('music') else None
    marks = {k: round(A.name(k), 4) for k in (TL.get('marks') or {})}
    return {**({'float': TL['float']} if 'float' in TL else {}),   # camera drift floor override (runtime/boot.js); false = static cameras
            'style': load_style(R, TL), 'fps': TL.get('fps', 30), 'dur': round(A.dur, 4), 'lines': lines, 'cameras': cams,
            'scenes': scenes, 'media': media or {}, 'cues': sorted(cues, key=lambda c: c['t']), 'music': music, 'marks': marks,
            'mix': walk(TL.get('mix', {}), 0), 'srt': TL.get('srt', {})}

def srt_cues(lines, cfg):
    """Sentence-level subtitle cues (same words and times as the on-screen captions)."""
    rep = cfg.get('replace', {}); cues = []
    for l in lines:
        if l['id'] in cfg.get('skip', []): continue
        cur = []
        for j, w in enumerate(l['words']):
            cur.append(w)
            if re.search(r'[.?!:]$', w['w']) or (re.search(r',$', w['w']) and len(cur) >= 6) or j == len(l['words']) - 1:
                txt = ' '.join(rep.get(x['w'], x['w']) for x in cur)
                cues.append({'t0': round(cur[0]['t0'] - 0.04, 3), 't1': round(cur[-1]['t1'] + 0.35, 3), 'text': txt}); cur = []
    for k in range(len(cues) - 1): cues[k]['t1'] = min(cues[k]['t1'], cues[k + 1]['t0'])
    return cues
def write_srt(cues, path):
    def fmt(s):
        ms = int(round(max(0, s) * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    open(path, 'w').write('\n'.join(f"{k + 1}\n{fmt(c['t0'])} --> {fmt(c['t1'])}\n{c['text']}\n" for k, c in enumerate(cues)))

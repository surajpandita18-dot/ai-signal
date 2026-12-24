# reelkit render cache keys: one hash per piece of <= 90 frames, from ONLY what can change that piece's pixels.
#   - global: runtime/boot.js, core.js, page.html, the style, media table, fps (a change here re-renders everything)
#   - per piece: the scenes on screen in it, with each scene's components cut to those whose in/out window touches the piece
#     (node and wire geometry, which other parts attach to, is always kept), the camera keys around the piece, the source
#     files (and their imports) of the component types used, and only when a used component reads them: the voice lines near
#     the piece (captions) and the film duration (seam, progress).
# So a strip word, a caption fix or a retime late in the film leaves every earlier piece cached; a component file edit
# re-renders only the pieces that use a type from that file. Which exported functions read R.lines / R.dur / R.RT is found by
# scanning the component sources, so new component files work without registering anything here.
import glob, hashlib, json, os, re

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RTD = f'{KIT}/runtime'
_SRC = {}

def _read(p):
    st = os.stat(p); k = (p, st.st_mtime_ns, st.st_size)
    if k not in _SRC: _SRC[k] = open(p, 'rb').read()
    return _SRC[k]

def _blocks(src):
    """top-level declarations of a component file: name -> body text (column-0 function/const/let starts a block)"""
    out, name, buf = {}, None, []
    for ln in src.splitlines():
        m = re.match(r'(?:export\s+)?(?:async\s+)?(?:function\*?\s+([\w$]+)|(?:const|let|var)\s+([\w$]+))', ln)
        if m:
            if name: out[name] = '\n'.join(buf)
            name, buf = m.group(1) or m.group(2), [ln]
        elif name: buf.append(ln)
    if name: out[name] = '\n'.join(buf)
    return out

def registry():
    """type -> (component file, function name, deps) from components/index.js; deps ⊆ {lines, dur, rt} by source scan."""
    idx = _read(f'{RTD}/components/index.js').decode()
    alias = {a: f for a, f in re.findall(r"import\s+\*\s+as\s+(\w+)\s+from\s+'\./([\w.\-]+)'", idx)}
    files = {}
    for a, f in alias.items():
        p = f'{RTD}/components/{f}'
        if not os.path.exists(p): continue
        src = _read(p).decode()
        code = re.sub(r"//[^\n]*|'(?:[^'\\\n]|\\.)*'|\"(?:[^\"\\\n]|\\.)*\"", ' ', src)   # no comments or string literals
        B = _blocks(code); Braw = _blocks(src)   # deps are read from the raw text (never missed), helper references from the stripped
        direct = {n: {d for d, pat in (('lines', r'\bR\.lines\b|\bRT\.lines\b'), ('dur', r'\bR\.dur\b|\bRT\.dur\b'), ('rt', r'\bR\.RT\b|\bR\.replay\b'), ('abs', r'\bR\.abs\b'))
                      if re.search(pat, Braw.get(n, body))} for n, body in B.items()}
        for n in set(Braw) - set(B): direct[n] = {'lines', 'dur', 'rt', 'abs'}; B[n] = Braw[n]   # a block the strip lost: assume everything
        deps = {n: set(v) for n, v in direct.items()}
        for _ in range(6):   # helpers called from an exported function pass their deps up (fixpoint, a few levels)
            ch = False
            for n, body in B.items():
                for m in B:
                    if m != n and deps[m] - deps[n] and re.search(r'(?<![\w$.])' + re.escape(m) + r'\b', body): deps[n] |= deps[m]; ch = True
            if not ch: break
        imps = re.findall(r"from\s+'\./([\w.\-]+)'", src)
        files[a] = (f, deps, imps)
    reg = {}
    body = idx[idx.find('REG'):]
    for ty, a, fn in re.findall(r"'([\w.\-]+)'\s*:\s*(\w+)\.(\w+)", body):
        if a in files: f, deps, imps = files[a]; reg[ty] = (f, fn, deps.get(fn, set()), imps)
    return reg

def _file_hash(f, seen=None):
    seen = seen or set()
    if f in seen: return b''
    seen.add(f); p = f'{RTD}/components/{f}'
    if not os.path.exists(p): return b''
    src = _read(p); out = hashlib.sha1(src).digest()
    for g in re.findall(rb"from\s+'\./([\w.\-]+)'", src): out += _file_hash(g.decode(), seen)
    return out

def _cam_slice(K, a, b):
    """camera keys that can affect times in [a, b]: the key before a, every key inside, the key after b (and the first two,
    which camAt extrapolates before the first key)"""
    if not K: return K
    ts = [k[0] for k in K]
    i0 = max([i for i, t in enumerate(ts) if t <= a] or [0]); i1 = min([i for i, t in enumerate(ts) if t >= b] or [len(K) - 1])
    keep = sorted(set(range(i0, i1 + 1)) | ({0, 1} & set(range(len(K))) if a < ts[0] else set()))
    return [K[i] for i in keep]

def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None

def _active(c, la, lb):
    """component window (scene-local in/out, fade-out fo) touches [la, lb]? Keyed or missing in/out count as always."""
    if c.get('type') in ('node', 'wire') and c.get('id'): return True   # geometry other parts attach to
    if c.get('type') == 'seam': return True
    i, o = _num(c.get('in')), _num(c.get('out')); fo = _num(c.get('fo')); fo = 0.25 if fo is None else fo
    if c.get('in') is not None and i is None: return True
    if c.get('out') is not None and o is None: return True
    if i is not None and i > lb + 0.04: return False
    if o is not None and o + fo < la - 0.04: return False
    return True

STYLE_AUDIO = ('name', 'about', 'music', 'voice')   # style keys that never reach the picture (22 Dec 2026: no longer in the key)
ALL = {'lines', 'dur', 'rt', 'abs'}

def _media_used(obj, M, out):
    """names of media-table entries a component (or anything nested in it) refers to"""
    if isinstance(obj, dict):
        for v in obj.values(): _media_used(v, M, out)
    elif isinstance(obj, list):
        for v in obj: _media_used(v, M, out)
    elif isinstance(obj, str) and obj in M: out.add(obj)
    return out

def _media_id(m):
    """what can change a clip's pixels: its frame dir (the build names it by source file + mtime + trim + fps + scale), frames, size"""
    return [os.path.basename(str(m.get('dir', ''))), m.get('n'), m.get('fps'), m.get('w'), m.get('h')]

def _float_on(RT):
    f = RT['float'] if 'float' in RT else ((RT.get('style') or {}).get('motion') or {}).get('float')
    if f is False: return False
    return not (isinstance(f, dict) and not f.get('r', 3))

TKEYS = ('t0', 't1', 's', 'e', 'start', 'end', 't')

def _shift_times(o, d):
    """a copy of voice lines (with their sentences and words) with every absolute time moved by -d s (rounded to 1 us)"""
    if isinstance(o, list): return [_shift_times(v, d) for v in o]
    if isinstance(o, dict): return {k: (round(v - d, 6) if k in TKEYS and isinstance(v, (int, float)) and not isinstance(v, bool) else _shift_times(v, d)) for k, v in o.items()}
    return o

def chunks(RT, fps, piece=90, every=1, extra_key=None):
    """22 Dec 2026 keys (v3). Changes from v2:
    - the media table is no longer global: a piece hashes only the media entries its components use (a photo swap re-renders
      only the pieces that show it; r24 reused 0/32 after one swap);
    - style keys that never reach the picture (name, about, music, voice) are out of the key;
    - extra_key (the in-chunk grade and the IG encode settings) is in the key, so a graded chunk is cached with its grade;
    - "scene-local" keys: when nothing in a piece reads absolute time (no R.abs / R.dur / R.RT component, no seam replay, no
      camera float drift), the piece is keyed by times relative to its scene cut, and its segment file is named by the hash
      alone, so a re-voice that shifts later scenes by whole frames reuses their pieces. The float drift (on by default) moves
      the camera by absolute time, so with it on a shifted piece is re-rendered, as before."""
    TOTAL = round(RT['dur'] * fps); cut = {0, TOTAL}
    for s in RT['scenes']:
        if s.get('cover'): continue
        for t in (s['t0'], s['t1'] + s.get('fo', 0)): cut.add(min(TOTAL, max(0, round(t * fps))))
    core = hashlib.sha1(b''.join(_read(f'{RTD}/{f}') for f in ('boot.js', 'core.js', 'page.html'))).hexdigest()
    style = {k: v for k, v in (RT.get('style') or {}).items() if k not in STYLE_AUDIO} if isinstance(RT.get('style'), dict) else RT.get('style')
    G = json.dumps(['v3', core, style, fps] + ([RT['float']] if 'float' in RT else []) + ([extra_key] if extra_key else []), sort_keys=True)
    M = RT.get('media') or {}; flt = _float_on(RT)
    reg = registry(); fh = {}
    byid = {s['id']: s for s in RT['scenes']}; lines = RT['lines']; out = []
    cut = sorted(cut)
    for A, B in zip(cut, cut[1:]):
        if B <= A: continue
        act = [s for s in RT['scenes'] if not s.get('cover') and s['t0'] * fps < B and (s['t1'] + s.get('fo', 0)) * fps > A]
        extra = [byid[i] for s in act for c in s['components'] if c.get('type') == 'seam' for i in c.get('replay', []) if i in byid]
        for f in range(A, B, piece):
            f1 = min(B, f + piece); ta, tb = f / fps, f1 / fps
            sl, types = [], set()
            for s in act:
                la, lb = ta - s['t0'], tb - s['t0']
                comps = [c for c in s['components'] if _active(c, la, lb)]
                types |= {c.get('type') for c in comps}
                sl.append({**{k: v for k, v in s.items() if k != 'components'}, 'components': comps})
            for s in extra:   # replayed whole, at the seam clock
                types |= {c.get('type') for c in s['components']}; sl.append(s)
            deps = set().union(*[reg.get(t, ('', '', ALL, []))[2] for t in types]) if types else set()
            names = {s.get('camera') for s in sl} | {c.get('camera') for s in sl for c in s['components']}
            cams = {n: _cam_slice(RT['cameras'][n], ta, tb) for n in sorted(x for x in names if isinstance(x, str) and x in RT['cameras'])}
            code = []
            for t in sorted(x for x in types if x):
                r = reg.get(t)
                if r is None: code.append([t, 'unknown']); continue
                if r[0] not in fh: fh[r[0]] = hashlib.sha1(_file_hash(r[0])).hexdigest()
                code.append([t, r[0], r[1], fh[r[0]]])
            near = None
            if 'lines' in deps or 'rt' in deps:   # captions: lines on screen near the piece, plus the next one (it ends a card)
                near = [l for l in lines if l['t1'] >= ta - 2.5 and l['t0'] <= tb + 2.5]
                after = [l for l in lines if l['t0'] > tb + 2.5][:1]; near += after
            used = sorted(M) if 'rt' in deps else sorted(_media_used([s['components'] for s in sl], M, set()))
            med = {k: _media_id(M[k]) for k in used}
            local = not (deps & {'dur', 'rt', 'abs'}) and not extra and not (flt and cams)
            if local:   # times relative to this piece's first frame; the frame phase decides which frames a draft samples
                d = f / fps
                slk = [{**x, 't0': round(x['t0'] - d, 6), 't1': round(x['t1'] - d, 6)} for x in sl]
                camk = {n: [[round(k[0] - d, 6), *k[1:]] for k in K] for n, K in cams.items()}
                neark = None if near is None else _shift_times(near, d)
                key = ['local', f1 - f, every, f % max(1, every), slk, camk, code, neark, med]
            else:
                key = [sl, cams, code, near, RT['dur'] if ('dur' in deps or 'rt' in deps or extra) else None, med]
            h = hashlib.sha1((G + json.dumps(key, sort_keys=True)).encode()).hexdigest()[:14]
            c = {'f0': f, 'f1': f1, 'hash': h}
            if local: c['seg'] = f'{h}_L{f1 - f}.mp4'
            out.append(c)
    return out

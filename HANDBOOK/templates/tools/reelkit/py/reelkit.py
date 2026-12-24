# reelkit: one command from lines.json + timeline.json to a finished, checked reel.
#   reelkit build <reel-dir> [--draft] [--force-voice] [--allow-check] [--skip a,b] [--only a,b]
#        [--grade-pass] (old separate grade pass) [--ig-copy] (ig = clone of the final) [--no-lint] (draft: skip the lint)
#   IG Studio finals are gated: lint passed on these inputs + taste/APPROVED.json (first final); see README 'Cheap finals and gates'
#   reelkit check <reel-dir>               box check at 8 Hz (no pixel render): safe zones, overlaps, text < 28 px, off-frame
#   reelkit teardown <video | frames-dir> [--out dir] [--transcript]
# Steps (build): plan voice words retime media check render mix mux srt cover sheets attention loop vsref.
# Every step logs its wall-clock to out/build.log; voice and render wait for the Mac guard first.
# Overlap: the whisper accuracy check runs beside retime/render (timing comes from Kokoro, not whisper); the box check runs
# beside the render (a failed check stops the render); srt, cover, sheets, attention, loop and vsref run together at the end.
import concurrent.futures as CF, hashlib, json, os, re, shutil, subprocess, sys, threading, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import timeline as TLM

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEMO = os.environ.get('LEMO_LIB', '/Users/surajpandita/lemo-opuscar')
KOKORO_PY = os.path.expanduser('~/Projects/ai-signal/scripts/ai-data-heist/tts/.venv/bin/python')
GUARD = 'clone.py|render.mjs|remotion/compositor|voice_kokoro.py|reelkit/py/words.py'
PY = sys.executable

def _mine(): return _tree([os.getpid()])
def _tree(roots):
    """pids of these processes and everything they started (a build's own background check must never make it wait)"""
    if not roots: return set()
    o = subprocess.run(['ps', '-A', '-o', 'pid=,ppid='], capture_output=True, text=True).stdout.split()
    kids = {}
    for a, b in zip(o[::2], o[1::2]): kids.setdefault(int(b), []).append(int(a))
    out, st = set(), list(roots)
    while st:
        x = st.pop()
        if x not in out: out.add(x); st += kids.get(x, [])
    return out

# Priority: a production build lists its pid in PROD_LOCK while it waits or runs; a benchmark (`--bench`) lists its pid in
# BENCH_LOCK, waits for PROD_LOCK to clear before every heavy step, and its render pauses between chunks while PROD_LOCK is held.
# A production guard never waits for a bench build's processes. Dead pids in either file are ignored (a crash never blocks).
PROD_LOCK, BENCH_LOCK = '/tmp/reelkit-prod.lock', '/tmp/reelkit-bench.lock'
_LLK = threading.Lock()
def _alive(pid):
    try: os.kill(pid, 0); return True
    except ProcessLookupError: return False
    except PermissionError: return True
def lock_pids(path):
    try: return [int(x) for x in open(path).read().split() if x.isdigit() and _alive(int(x))]
    except FileNotFoundError: return []
def lock_set(path, on):
    with _LLK:
        P = [x for x in lock_pids(path) if x != os.getpid()] + ([os.getpid()] if on else [])
        if P: open(path + '.tmp', 'w').write(' '.join(map(str, P))); os.replace(path + '.tmp', path)
        elif os.path.exists(path):
            try: os.remove(path)
            except FileNotFoundError: pass
def wait_prod(log):
    """bench runs: wait while any production build holds PROD_LOCK"""
    w = 0
    while lock_pids(PROD_LOCK):
        if w == 0: log(f'bench: a production build is waiting or running ({" ".join(map(str, lock_pids(PROD_LOCK)))}), waiting for it...')
        time.sleep(10); w += 10
    if w: log(f'bench: waited {w} s for production')
    return w

def guard(log, bench=False):
    """Mac guard: one heavy job at a time (renders, voice, whisper of other builds). This build's own children are ignored,
    and so are shells that only wait in a `while pgrep ...` loop or wrap an agent command (their heavy child is what counts).
    ps lines are parsed safely: a multi-line heredoc command spills extra lines that do not start with a pid."""
    waited = 0
    def busy():
        ps = subprocess.run(['ps', '-axww', '-o', 'pid=,command='], capture_output=True, text=True).stdout.splitlines()
        mine = _mine() | (set() if bench else _tree(lock_pids(BENCH_LOCK))); hits = []   # production never waits for a bench
        for l in ps:
            m = re.match(r'\s*(\d+)\s+(.*)', l)
            if not m or int(m.group(1)) in mine or not re.search(GUARD, m.group(2)): continue
            full = subprocess.run(['ps', '-ww', '-o', 'command=', '-p', m.group(1)], capture_output=True, text=True).stdout
            if not full.strip() or 'pgrep' in full or re.match(r'(/bin/)?(zsh|bash|sh) -c ', full): continue   # waiting loops / agent shells
            hits.append(l)
        return hits
    if bench: waited += wait_prod(log)
    while busy():
        if waited == 0: log('mac guard: another heavy job is running, waiting...')
        time.sleep(10 if bench else 30); waited += 10 if bench else 30
        if bench: waited += wait_prod(log)
    if waited: log(f'mac guard: waited {waited} s')
    return waited

class Log:
    def __init__(self, path): self.path = path; self.lines = []; self.steps = []; self.t0 = time.time(); self.lk = threading.Lock(); self.at = {}
    def __call__(self, s):
        with self.lk: print(s, flush=True); self.lines.append(s)
    def step(self, name, fn, *a, **k):
        t = time.time(); self(f'── {name}')
        r = fn(*a, **k); d = time.time() - t
        with self.lk: self.steps.append((name, d)); self.at[name] = round(t - self.t0, 1)
        self(f'   {name}: {d:.1f} s'); return r
    def save(self, extra=''):
        tot = time.time() - self.t0
        tab = '\n'.join(f'{n:10s} {d:7.1f} s' + (f'   (from {self.at[n]:.1f} s)' if n in self.at else '') for n, d in self.steps) + f'\n{"TOTAL":10s} {tot:7.1f} s'
        open(self.path, 'w').write('\n'.join(self.lines) + '\n\nper-step wall-clock\n' + tab + '\n' + extra)
        return tab

def run(cmd, log, cwd=None, ok=(0,)):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    out = (p.stdout + p.stderr).strip()
    if out: log('\n'.join('   ' + l for l in out.splitlines()[-40:]))
    if p.returncode not in ok: raise SystemExit(f'step failed ({p.returncode}): {" ".join(map(str, cmd))[:200]}')
    return p

def node(args, log, ok=(0,)): return run(['node', f'{KIT}/engine/render.mjs', *args], log, ok=ok)

# ---------------------------------------------------------------- check (box analysis)
def check(R, log, hz=8):
    node(['boxes', R, '--hz', str(hz), '--out', f'{R}/build/boxes.json'], log)
    return check_boxes(R, log, hz)

def check_boxes(R, log, hz=8):
    B = json.load(open(f'{R}/build/boxes.json')); S = B['safe']; issues = {}
    RL = house_rules(R)   # 22 Dec 2026: an IG Studio reel is checked against series/ig-studio/rules.json; the style's own
    if RL:                # (narrower) zone is then only a warning
        sf, px = RL['safe'], RL['text_px']
        HZ = {'bottom': sf['bottom_y'], 'top': sf['top_y'], 'rail_x': sf['rail_x'], 'rail_y': sf['rail_y'], 'minPx': px['any']}
    step = 1.0 / hz; TRANS = max(1, int(round(0.25 * hz)))   # runs up to 0.25 s are slide-ins / camera moves
    def add(kind, sev, who, t, box):          # one entry per contiguous run of samples
        runs = issues.setdefault((kind, who), [])
        if not runs or t - runs[-1]['t1'] > step * 1.5: runs.append({'kind': kind, 'sev': sev, 'what': who, 't0': t, 't1': t, 'box': box, 'n': 0})
        runs[-1]['t1'] = t; runs[-1]['n'] += 1
    for smp in B['samples']:
        t, bx = smp['t'], smp['boxes']
        for b in bx:
            who = f"{b['scene']}/{b['type']} \"{b['label']}\""; box = [round(b['x0']), round(b['y0']), round(b['x1']), round(b['y1'])]
            if b['x0'] < -1 or b['y0'] < -1 or b['x1'] > 1081 or b['y1'] > 1921: add('off-frame', 'error', who, t, box)
            elif RL:
                if b['x1'] > HZ['rail_x'] + 0.5 and b['y1'] > HZ['rail_y']: add(f"in the IG button rail (x > {HZ['rail_x']}, y > {HZ['rail_y']})", 'error', who, t, box)
                elif b['x1'] > S['right'] + 0.5: add(f"right of the style's x {S['right']}", 'warn', who, t, box)
            elif b['x1'] > S['right'] + 0.5: add('right of x 888', 'error', who, t, box)
            if RL:
                if b['y1'] > HZ['bottom'] + 0.5: add(f"below y {HZ['bottom']}", 'error', who, t, box)
                elif b['y1'] > S['bottom'] + 0.5: add(f"below the style's y {S['bottom']}", 'warn', who, t, box)
                if b['y0'] < HZ['top'] - 0.5: add(f"above y {HZ['top']}", 'error', who, t, box)
                if b.get('px') and b['px'] < HZ['minPx'] - 0.05: add(f"text {b['px']} px < {HZ['minPx']}", 'error', who, t, box)
            else:
                if b['y1'] > S['bottom'] + 0.5: add('below y 1248', 'error', who, t, box)
                if b['y0'] < S['top'] - 0.5: add('above y 240', 'error', who, t, box)
                if b.get('px') and b['px'] < S.get('minPx', 28) - 0.05: add(f"text {b['px']} px < {S.get('minPx', 28)}", 'error', who, t, box)
        T = [b for b in bx if b.get('px')]
        for i in range(len(bx)):
            for j in range(i + 1, len(bx)):
                a, c = bx[i], bx[j]
                if a['comp'] == c['comp'] or a.get('overlap') or c.get('overlap'): continue
                if not (a.get('px') or c.get('px')): continue
                ix = max(0, min(a['x1'], c['x1']) - max(a['x0'], c['x0'])); iy = max(0, min(a['y1'], c['y1']) - max(a['y0'], c['y0']))
                if ix * iy <= 0: continue
                small = min((a['x1'] - a['x0']) * (a['y1'] - a['y0']), (c['x1'] - c['x0']) * (c['y1'] - c['y0'])) or 1
                r = ix * iy / small
                if r < 0.2: continue
                both = a.get('px') and c.get('px')
                add('text overlaps text' if both else 'text overlaps a shape', 'error' if both else 'warn',
                    f"{a['scene']}/{a['type']} \"{a['label']}\" × {c['scene']}/{c['type']} \"{c['label']}\"", t, None)
    L = [e for runs in issues.values() for e in runs]
    for e in L:                                # a single 1/8 s sample is a transition (a slide-in, a cross-fade): warn, don't block
        if e['n'] <= TRANS and e['sev'] == 'error': e['sev'] = 'warn'; e['kind'] += f" ({e['n']} sample, transition)"
    L = sorted(L, key=lambda e: (e['sev'] != 'error', e['t0']))
    json.dump(L, open(f'{R}/build/check.json', 'w'), indent=1)
    err = [e for e in L if e['sev'] == 'error']
    for e in L[:40]: log(f"   {e['sev'].upper():5s} {e['kind']}: {e['what']} at {e['t0']:.2f}-{e['t1']:.2f} s" + (f" box {e['box']}" if e.get('box') else ''))
    log(f"check: {len(B['samples'])} samples at {hz} Hz, {len(err)} error(s), {len(L) - len(err)} warning(s) -> build/check.json")
    return err, L

# ---------------------------------------------------------------- chunks: re-render only what changed
def chunks(RT, fps, piece=90, every=1, extra_key=None):   # per-piece cache keys: see render_cache.py
    import render_cache; return render_cache.chunks(RT, fps, piece, every=every, extra_key=extra_key)

def chunks_v1(RT, fps, piece=90):   # the old keys (whole lines.json, runtime JS and duration in every hash), kept for reference
    TOTAL = round(RT['dur'] * fps); cut = {0, TOTAL}
    for s in RT['scenes']:
        if s.get('cover'): continue
        for t in (s['t0'], s['t1'] + s.get('fo', 0)): cut.add(min(TOTAL, max(0, round(t * fps))))
    import glob as G
    code = hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(G.glob(f'{KIT}/runtime/**/*.js', recursive=True)) + [f'{KIT}/runtime/page.html'])).hexdigest()
    cut = sorted(cut); glob = json.dumps([code, RT['style'], RT['lines'], RT['media'], RT['dur']], sort_keys=True)   # a kit code change re-renders everything
    def cams(sc):   # only the cameras these scenes use go into the hash, so a camera edit re-renders only its scenes
        names = {s.get('camera') for s in sc} | {c.get('camera') for s in sc for c in s['components']}
        return {n: RT['cameras'][n] for n in sorted(x for x in names if isinstance(x, str) and x in RT['cameras'])}
    byid = {s['id']: s for s in RT['scenes']}; out = []
    for a, b in zip(cut, cut[1:]):
        if b <= a: continue
        act = [s for s in RT['scenes'] if not s.get('cover') and s['t0'] * fps < b and (s['t1'] + s.get('fo', 0)) * fps > a]
        extra = [byid[i] for s in act for c in s['components'] if c.get('type') == 'seam' for i in c.get('replay', []) if i in byid]
        h = hashlib.sha1((glob + json.dumps([act + extra, cams(act + extra)], sort_keys=True)).encode()).hexdigest()[:14]
        for f in range(a, b, piece): out.append({'f0': f, 'f1': min(b, f + piece), 'hash': h})
    return out

# ---------------------------------------------------------------- media: footage frames for clips (cached by params)
def media(R, TL, fps, scale, log):
    M = TL.get('media') or {}; res = {}
    for mid, m in M.items():
        f = m['file'] if os.path.isabs(m['file']) else f'{R}/{m["file"]}'
        w = round((m.get('w', 1080)) * scale); h = round((m.get('h', 1920)) * scale)
        key = hashlib.sha1(json.dumps([f, os.path.getmtime(f), m, fps, scale]).encode()).hexdigest()[:10]
        d = f'build/media/{mid}_{key}'; D = f'{R}/{d}'
        if not os.path.exists(f'{D}/done'):
            os.makedirs(D, exist_ok=True)
            cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(m.get('in', 0))] + (['-t', str(m['out'] - m.get('in', 0))] if 'out' in m else []) + \
                  ['-i', f, '-vf', f'fps={fps},scale={w}:{h}:force_original_aspect_ratio=increase', '-q:v', '3', f'{D}/f_%05d.jpg']
            run(cmd, log); open(f'{D}/done', 'w').write('1')
        res[mid] = {'dir': d, 'n': len([x for x in os.listdir(D) if x.startswith('f_')]), 'fps': fps}
        log(f'   media {mid}: {res[mid]["n"]} frames')
    return res

def per_line_under(R, RT):
    """dB the music sits under the voice on each line (RMS over the line's span, voice stem vs music stem)."""
    import numpy as np, soundfile as sf
    v, sr = sf.read(f'{R}/out/stem_voice.wav', dtype='float32'); m, _ = sf.read(f'{R}/out/stem_music.wav', dtype='float32')
    v, m = v.mean(1), m.mean(1); out = {}
    for l in RT['lines']:
        a, b = int(l['t0'] * sr), int(l['t1'] * sr)
        rv = np.sqrt(np.mean(v[a:b] ** 2)) + 1e-9; rm = np.sqrt(np.mean(m[a:b] ** 2)) + 1e-9
        out[l['id']] = round(20 * np.log10(rv / rm), 1)
    return out

def sheet(files, out, cols, w, labels=None):
    from PIL import Image, ImageDraw
    im0 = Image.open(files[0]); h = w * im0.height // im0.width; rows = (len(files) + cols - 1) // cols
    S = Image.new('RGB', (cols * w, rows * (h + 24)), (20, 20, 24)); d = ImageDraw.Draw(S)
    for k, f in enumerate(files):
        x, y = (k % cols) * w, (k // cols) * (h + 24); S.paste(Image.open(f).convert('RGB').resize((w, h)), (x, y + 24))
        d.text((x + 6, y + 6), labels[k] if labels else os.path.basename(f), fill=(235, 235, 235))
    S.save(out, quality=88); return out

def grab(video, t, path, w=None):
    vf = ['-vf', f'scale={w}:-2'] if w else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1', *vf, '-q:v', '3', path], check=True)

# ---------------------------------------------------------------- build
def voice_needs_uv(R, VC):
    """timing from Kokoro needs only numpy (this python); whisper timing (old voicings, or voice.timing "whisper") needs uv"""
    if VC.get('timing', 'kokoro') == 'whisper': return True
    man = f'{R}/build/voice/manifest.json'; M = json.load(open(man)) if os.path.exists(man) else {}
    return any('kw' not in M.get(l['id'], {}) for l in TLM.voice_plan(R, json.load(open(f'{R}/timeline.json'))) if not l.get('silent'))

UV = ['uv', 'run', '--offline', '--with', 'faster-whisper', '--with', 'librosa', 'python']

def vcheck_cached(R, VC):
    """True when words_check.json already holds every voiced line at its current wav and check model (same hash as words.py --check),
    so a rebuild does not start whisper at all"""
    wc = f'{R}/build/voice/words_check.json'
    if not os.path.exists(wc): return False
    W = json.load(open(wc)); WH = {'model': 'small', 'lang': 'en', **(VC.get('whisper') or {})}; m = WH.get('check_model') or WH['model']
    L = json.load(open(f'{R}/lines.json')); L = L['lines'] if isinstance(L, dict) else L
    for l in L:
        if l.get('silent'): continue
        p = f"{R}/build/voice/lines/{l['id']}.wav"
        if not os.path.exists(p): return False
        h = hashlib.sha1(open(p, 'rb').read()).hexdigest()[:12] + hashlib.sha1((l['text'] + WH['lang'] + m).encode()).hexdigest()[:6]
        if W.get(l['id'], {}).get('hash') != h: return False
    return True

PREFLIGHT_DIR = os.path.join(os.path.dirname(KIT), 'preflight')   # tools/preflight: rules.py (rules.json loader), lint.py

def _pf(mod):
    """tools/preflight/<mod>.py, imported by path (None if the folder is missing: reelkit still works outside this repo)"""
    p = os.path.join(PREFLIGHT_DIR, mod + '.py')
    if not os.path.exists(p): return None
    import importlib.util
    if PREFLIGHT_DIR not in sys.path: sys.path.insert(0, PREFLIGHT_DIR)
    sp = importlib.util.spec_from_file_location('pf_' + mod, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

def house_rules(R):
    """series/ig-studio/rules.json (+ the reel's rules.local.json) for an IG Studio reel, else None"""
    RU = _pf('rules')
    if not RU or not RU.find_reel_root(R): return None
    return RU.load(R)

def final_gates(R, name, log):
    """22 Dec 2026: an IG Studio reel's full (1080p) render is refused unless (1) the pre-QA lint passed on these exact inputs
    (tools/preflight/lint.py, run on the 540p draft) and (2) Suraj signed off on the taste gate (taste/APPROVED.json). A
    re-final of a reel that already has a final is exempt from (2). Waive either in rules.local.json "waive" with a reason:
    {"waive": {"G-lint": "why", "T-taste": "why"}}."""
    RL = house_rules(R)
    if RL is None: return
    RU = _pf('rules'); LI = _pf('lint')
    if LI and not RU.waived(RL, 'G-lint'):
        if LI.gate(R, quiet=True) != 0:
            LI.gate(R)   # prints the reason
            log.save(); raise SystemExit('final render refused by the lint gate (see above); run the 540p draft (it runs the lint), fix, then the final')
        log('── gate: pre-QA lint passed on these inputs')
    elif LI: log(f"── gate: lint WAIVED ({RU.waived(RL, 'G-lint')})")
    if not os.path.exists(f'{R}/taste/APPROVED.json') and not os.path.exists(f'{R}/out/{name}.mp4'):
        why = RU.waived(RL, 'T-taste')
        if not why:
            log.save(); raise SystemExit('final render refused: no taste/APPROVED.json. Run tools/tastegate/tastegate.py on this reel, send Suraj '
                                         'taste/sheet.jpg + taste/animatic.mp4, then tastegate.py --approve "his words" (or waive T-taste in rules.local.json)')
        log(f'── gate: taste gate WAIVED ({why})')
    else: log('── gate: taste gate signed off' if os.path.exists(f'{R}/taste/APPROVED.json') else '── gate: taste gate n/a (re-final of an existing reel)')

def clone_or_copy(src, dst):
    """an APFS clone (no extra disk, and writing one never changes the other), else a copy. Never a hardlink: r27's IG encode
    written onto a hardlinked variant overwrote the final."""
    tmp = dst + '.part'
    if os.path.exists(tmp): os.remove(tmp)
    if subprocess.run(['cp', '-c', src, tmp], capture_output=True).returncode: shutil.copyfile(src, tmp)
    os.replace(tmp, dst)

def build(R, opts):
    R = os.path.abspath(R); os.makedirs(f'{R}/build/voice', exist_ok=True); os.makedirs(f'{R}/out', exist_ok=True)
    draft = '--draft' in opts or '--preview' in opts
    log = Log(f'{R}/out/{"draft" if draft else "build"}.log')
    TL = json.load(open(f'{R}/timeline.json')); name = TL.get('name', os.path.basename(R.rstrip('/')))
    fps = TL.get('fps', 30); scale, every = (0.5, 3) if draft else (1, 1)
    def lst(flag):   # "--only voice,words" and "--only=voice,words" both work
        v = [o.split('=', 1)[1] for o in opts if o.startswith(flag + '=')] + [opts[k + 1] for k, o in enumerate(opts) if o == flag and k + 1 < len(opts)]
        return set(','.join(v).split(',')) - {''}
    skip, only = lst('--skip'), lst('--only')
    want = lambda s: (not only or s in only) and s not in skip
    bench = '--bench' in opts
    log(f'reelkit build {R} ({"draft: 540x960, every 3rd frame" if draft else "full: 1080x1920 30 fps"}{", bench: yields to production" if bench else ""})')
    lock_set(BENCH_LOCK if bench else PROD_LOCK, True)
    import atexit; atexit.register(lock_set, BENCH_LOCK if bench else PROD_LOCK, False)
    if not draft and want('render') and not bench: final_gates(R, name, log)

    plan = TLM.voice_plan(R, TL); VC = TLM.voice_cfg(R, TL); WHC = (VC.get('whisper') or {})
    json.dump({'voice': VC, 'lines': plan}, open(f'{R}/build/voice/plan.json', 'w'), indent=1)
    if want('voice'): log.step('guard', guard, log, bench); log.step('voice', run, [KOKORO_PY, f'{KIT}/py/voice_kokoro.py', R] + (['--force'] if '--force-voice' in opts else []), log)
    if want('words'):
        uv = voice_needs_uv(R, VC)
        log.step('words', run, (UV if uv else [PY]) + [f'{KIT}/py/words.py', R], log)
    # whisper accuracy check: beside the render (niced), only for lines whose wav changed (cached by wav hash)
    chk_mode = 'off' if (draft and '--check-voice' not in opts) else WHC.get('check', 'background')
    if '--no-voice-check' in opts: chk_mode = 'off'
    vcheck = None
    if want('words') and chk_mode != 'off' and VC.get('timing', 'kokoro') != 'whisper' and vcheck_cached(R, VC):
        log('── vcheck: every line already checked at this wav (words_check.json), skipped')
        wj, W = f'{R}/build/voice/words.json', json.load(open(f'{R}/build/voice/words_check.json'))   # what whisper heard -> words.json (as words.py --check does)
        if os.path.exists(wj):
            WJ = json.load(open(wj))
            for k, v in W.items():
                if k in WJ and WJ[k]['hash'][:12] == v['hash'][:12]:
                    WJ[k].setdefault('align_acc', WJ[k].get('acc')); WJ[k]['acc'] = v['acc']; WJ[k]['heard'] = v['heard']
            json.dump(WJ, open(wj, 'w'), indent=1)
    elif want('words') and chk_mode != 'off' and VC.get('timing', 'kokoro') != 'whisper':
        cmd = ['nice', '-n', '5'] + UV + [f'{KIT}/py/words.py', R, '--check']
        if chk_mode == 'inline': log.step('vcheck', run, cmd, log)
        else:
            t_vc = time.time(); log('── vcheck (whisper accuracy check, in the background)')
            vcheck = (subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True), t_vc)
            import atexit; atexit.register(lambda p=vcheck[0]: p.poll() is None and p.terminate())   # a failed build leaves no orphan

    def retime():
        lines, dur, voiced = TLM.assemble(R, TL, log)
        md = media(R, TL, fps // every if draft else fps, scale, log)
        RT = TLM.resolve(R, TL, lines, dur, md)
        json.dump(RT, open(f'{R}/build/resolved.json', 'w'))
        json.dump(TLM.srt_cues(lines, RT['srt']), open(f'{R}/build/srt_cues.json', 'w'), indent=1)
        log(f"   {len(RT['scenes'])} scenes, {sum(len(s['components']) for s in RT['scenes'])} components, {len(RT['cues'])} sound cues, dur {RT['dur']:.2f} s")
        return RT, voiced
    RT, voiced = log.step('retime', retime)

    vid = f'{R}/out/{"draft_video" if draft else "video"}.mp4'
    final = f'{R}/out/{"draft" if draft else name}.mp4'
    pool = CF.ThreadPoolExecutor(4)
    # the mix needs only the voice and the resolved timeline: it runs beside the box check and the render
    def do_mix():
        import mix as MX
        rep = MX.mix(R, RT, name, log); under = per_line_under(R, RT); low = min(under.values())
        need = (RT.get('music') or {}).get('min_under_db', 18)
        if low < need and RT.get('music'):      # one automatic correction: lower the bed until every line clears the floor
            RT['music']['under_db'] = RT['music'].get('under_db', 19) + (need - low) + 0.3
            log(f'   music only {low} dB under on the worst line: lowering the bed to {RT["music"]["under_db"]:.1f} dB and mixing again')
            rep = MX.mix(R, RT, name, log); under = per_line_under(R, RT)
        log('   music under voice per line (dB): ' + ' '.join(f'{k} {v}' for k, v in under.items()))
        return rep, under
    fmix = pool.submit(log.step, 'mix', do_mix) if (want('mix') and voiced) else None

    # 22 Dec 2026: the post_grade runs inside the chunk encodes (cached with each chunk) unless --grade-pass asks for the old
    # separate whole-reel pass; a full build of a reel with an "ig" variant writes the IG picture in the same pass (out/video_ig.mp4)
    PG = TL.get('post_grade'); RL0 = house_rules(R)
    GP_IN = None
    if PG and '--grade-pass' not in opts:
        import grade as GR
        GP_IN = GR.preset(PG) if isinstance(PG, dict) else GR.preset(str(PG))
    IG_PIC = f'{R}/out/video_ig.mp4' if (not draft and 'ig' in TL.get('variants', []) and '--ig-copy' not in opts) else None
    rproc = {}
    if want('check'):
        def chk():
            err, L = check(R, log)
            if err and '--allow-check' not in opts and rproc.get('p'): rproc['p'].terminate()
            return err
        fchk = pool.submit(log.step, 'check', chk)
    else: fchk = None
    if want('render'):
        log.step('guard', guard, log, bench)
        if fchk and '--allow-check' not in opts and fchk.done() and fchk.result():
            pass
        else:
            res = f'{int(1080 * scale)}x{int(1920 * scale)}e{every}'
            gx = []; ek = None
            if GP_IN:   # the grade runs inside every chunk's encode (cached with the chunk)
                import grade as GR
                w, h = int(1080 * scale), int(1920 * scale); gj = f'{R}/build/grade_{res}.json'
                mask = GR.make_mask(w, h, GP_IN, f'{R}/build/grade_mask_{w}x{h}.png') if GP_IN['vignette'] > 0.001 else None
                json.dump({'graph': GR.graph(w, h, GP_IN), 'mask': mask, 'P': GP_IN}, open(gj, 'w')); gx = ['--grade', gj]; ek = {'grade': GP_IN}
                if not draft:   # grain is costly at crf 14 (r26: 568 MB); crf 18 = the old grade pass's setting, now from lossless frames
                    gx += ['--crf', str(TL.get('graded_crf', 18))]; ek['crf'] = TL.get('graded_crf', 18)
            C = chunks(RT, fps, every=every, extra_key=ek); json.dump({'chunks': C}, open(f'{R}/build/chunks.json', 'w'))
            if IG_PIC:
                E = (RL0 or {}).get('encode_ig', {})
                gx += ['--ig', IG_PIC, '--ig-crf', str(E.get('crf', 19)), '--ig-maxrate', str(E.get('maxrate', '12M')), '--ig-bufsize', str(E.get('bufsize', '24M')),
                       '--ig-preset', str(E.get('preset', 'medium'))]
            wk = str(TL.get('workers', 3))
            def rnd():
                cmd = ['node', f'{KIT}/engine/render.mjs', 'video', R, '--out', vid, '--fps', str(fps), '--workers', wk, '--scale', str(scale),
                       '--every', str(every), '--chunks', f'{R}/build/chunks.json', '--cache', f'{R}/build/chunks/{res}v3'] + gx + (['--yield-lock', PROD_LOCK] if bench else [])
                p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True); rproc['p'] = p
                if fchk and fchk.done() and fchk.result() and '--allow-check' not in opts: p.terminate()
                out = p.communicate()[0].strip()
                if out: log('\n'.join('   ' + l for l in out.splitlines()[-12:]))
                if p.returncode and not (fchk and fchk.result()): raise SystemExit(f'render failed ({p.returncode})')
                if not p.returncode: open(vid + '.grade', 'w').write(json.dumps(GP_IN, sort_keys=True) if GP_IN else 'none')
            log.step('render', rnd)
    if fchk:
        err = fchk.result()
        if err and '--allow-check' not in opts:
            log.save(); raise SystemExit(f'check failed: {len(err)} error(s), see {R}/build/check.json (fix the timeline, or --allow-check to render anyway)')
    # timeline "post_grade": "attention-doc" | {"preset", "strength", ...}: one global ffmpeg grade on the picture before the mux
    # (py/grade.py). Cached by the rendered file + preset values; off when the key is absent, so older reels are untouched.
    # the picture is graded already only if THIS render graded it in the chunks (marker); else (old video, --skip render) the old pass
    in_chunks = bool(GP_IN) and os.path.exists(vid + '.grade') and open(vid + '.grade').read() == json.dumps(GP_IN, sort_keys=True)
    if PG and not in_chunks and os.path.exists(vid):
        import grade as GR
        GP = GR.preset(PG) if isinstance(PG, dict) else GR.preset(str(PG))
        log('── grade: the picture was not graded in its chunks: one whole-reel grade pass')
        gvid = vid[:-4] + '_graded.mp4'; gk = GR.key(vid, GP)
        if not (os.path.exists(gvid) and os.path.exists(gvid + '.key') and open(gvid + '.key').read() == gk):
            log.step('grade', GR.grade, vid, gvid, GP, 23 if draft else 18, 'veryfast' if draft else 'faster')
            open(gvid + '.key', 'w').write(gk)
        else: log('── grade: cached (out/' + os.path.basename(gvid) + ')')
        vid = gvid
        if not fmix: final = vid
    if fmix:
        mixrep, under = fmix.result()
        if draft:
            log.step('mux', run, ['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', f'{R}/out/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', final], log)
        elif '--lemo-mux' in opts:   # the old two-pass loudnorm + re-encode (kept for comparison)
            log.step('mux', run, ['sh', f'{LEMO}/core/render/mux.sh', vid, f'{R}/out/mix.wav', final, str(fps), '0'], log)
            for v in TL.get('variants', []): clone_or_copy(final, f'{R}/out/{name}-{v}.mp4')
        else:
            import mux as MUX
            igp = IG_PIC if IG_PIC and os.path.exists(IG_PIC) else None
            log.step('mux', MUX.mux, vid, f'{R}/out/mix.wav', final, [f'{R}/out/{name}-{v}.mp4' for v in TL.get('variants', []) if not (igp and v == 'ig')], log,
                     ig=(igp, f'{R}/out/{name}-ig.mp4') if igp else None, max_mb=((RL0 or {}).get('encode_ig') or {}).get('max_mb', 90))
    else: under = {}; final = vid

    # ---------------- deliverables and gates, all at once (each reads the finished file)
    jobs = {}
    if want('srt'):
        def srt(): TLM.write_srt(json.load(open(f'{R}/build/srt_cues.json')), f'{R}/out/subtitles_en.srt'); log('   out/subtitles_en.srt')
        jobs['srt'] = srt
    if want('cover') and not draft:
        def cover():
            has = any(s.get('cover') for s in RT['scenes'])
            node(['still', R, '--t', str(TL.get('cover_at', 0)), '--out', f'{R}/build/stills', '--prefix', 'cover_'] + (['--q', 'cover=1'] if has else []), log)
            run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/build/stills/cover_{TL.get("cover_at", 0)}.jpg', '-q:v', '2', f'{R}/out/cover.jpg'], log)
        jobs['cover'] = cover
    if want('sheets') and os.path.exists(final):
        def sheets():
            d = f'{R}/build/sheet'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
            dur = RT['dur']; ts = [round(x * 2.0, 2) for x in range(int(dur / 2.0) + 1)]
            vis = [s for s in RT['scenes'] if not s.get('cover') and not s.get('hud') and 0.6 < s['t1'] - s['t0'] < 0.8 * RT['dur']]
            mids = sorted({round((s['t0'] + s['t1']) / 2, 2) for s in vis})
            if len(mids) > 9: mids = [mids[round(i * (len(mids) - 1) / 8)] for i in range(9)]
            while len(mids) < 9: mids = sorted(set(mids) | {round(dur * (len(mids) + 0.5) / 9, 2)})
            G = [(min(t, dur - 0.05), f'{d}/c_{t:06.2f}.jpg', 270) for t in ts] + [(t, f'{d}/r_{t:06.2f}.jpg', 360) for t in mids[:9]]
            with CF.ThreadPoolExecutor(6) as ex: list(ex.map(lambda g: grab(final, *g), G))   # every chunk is a GOP: each seek is short
            sheet([g[1] for g in G[:len(ts)]], f'{R}/out/contact.jpg', 8, 270, [f'{t:.1f}s' for t in ts])
            lab = [' + '.join([s['id'] for s in sorted(vis, key=lambda s: s['t1'] - s['t0']) if s['t0'] <= t < s['t1']][:2]) + f' {t:.1f}s' for t in mids[:9]]
            sheet([g[1] for g in G[len(ts):]], f'{R}/out/review9.jpg', 3, 360, lab); log('   out/contact.jpg (every 2 s), out/review9.jpg (9 frames)')
        jobs['sheets'] = sheets
    if want('attention') and not draft and os.path.exists(final):
        jobs['attention'] = lambda: run([PY, f'{KIT}/py/attention_check.py', final, f'{R}/out/attention.json'], log)
    if want('loop') and os.path.exists(final):
        def loopck():
            a, b = f'{R}/build/loop_first.png', f'{R}/build/loop_last.png'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', final, '-frames:v', '1', a], check=True)
            # the last frame: decode only the last second (was: count every frame of the film, then select it)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-1', '-i', final, '-an', '-update', '1', b], check=True)
            e = subprocess.run(['ffmpeg', '-hide_banner', '-i', a, '-i', b, '-lavfi', 'ssim', '-f', 'null', '-'], capture_output=True, text=True).stderr
            m = re.search(r'All:([\d.]+)', e); v = float(m.group(1)) if m else None
            log(f'   loop seam: SSIM(last frame, frame 0) = {v} ({"matches" if v and v > 0.9 else "CHECK: the seam jumps"})'); return v
        jobs['loop'] = loopck
    if want('vsref') and os.path.isdir(f'{R}/ref') and os.path.exists(final):
        def vsref():
            # timeline "vsref": {"dir": "ref/frames", "pairs": [[ref file, our anchor], ...]} compares matching beats (the remake's
            # timing differs from the reference's); otherwise up to 8 ref/*.jpg named by seconds are compared at the same seconds.
            VS = TL.get('vsref') or {}
            if VS.get('pairs'):
                A = TLM.Anchors(RT['lines'], RT['dur'], TL['scenes'], TL.get('marks')); dref = VS.get('dir', 'ref')
                refs = [f'{dref}/{f}' for f, _ in VS['pairs']]; ts = [A.ev(a) for _, a in VS['pairs']]
                lab = [os.path.basename(f).rsplit('.', 1)[0] for f in refs]
            else:
                refs = ['ref/' + f for f in sorted(f for f in os.listdir(f'{R}/ref') if f.lower().endswith(('.jpg', '.jpeg', '.png')) and 'contact' not in f.lower())[:8]]
                ts = []; lab = None
            if not refs: return
            for k, f in enumerate(refs if not VS.get('pairs') else []):
                m = re.search(r'(\d+(?:\.\d+)?)s?\.(?:jpe?g|png)$', f); ts.append(float(m.group(1)) if m else RT['dur'] * (k + 0.5) / len(refs))
            d = f'{R}/build/vsref'; os.makedirs(d, exist_ok=True)
            ours = [f'{d}/o_{k}.jpg' for k in range(len(ts))]
            with CF.ThreadPoolExecutor(6) as ex: list(ex.map(lambda k: grab(final, min(ts[k], RT['dur'] - 0.05), ours[k], 270), range(len(ts))))
            cols = min(len(refs), 6); rows = [list(range(i, min(i + cols, len(refs)))) for i in range(0, len(refs), cols)]
            files = [x for rw in rows for x in [f'{R}/{refs[k]}' for k in rw] + [ours[k] for k in rw]]
            labels = [x for rw in rows for x in [f'ref {lab[k] if lab else refs[k]}' for k in rw] + [f'ours {ts[k]:.1f}s' for k in rw]]
            sheet(files, f'{R}/out/vs-reference.jpg', cols, 270, labels)
            log('   out/vs-reference.jpg (reference row over ours)')
        jobs['vsref'] = vsref
    futs = {n: pool.submit(log.step, n, fn) for n, fn in jobs.items()}
    res = {n: f.result() for n, f in futs.items()}
    pool.shutdown()
    att = json.load(open(f'{R}/out/attention.json')) if 'attention' in res else None
    loop = res.get('loop')
    vacc = None
    if vcheck:
        p, t_vc = vcheck; out = p.communicate()[0]; d = time.time() - t_vc
        with log.lk: log.steps.append(('vcheck', d)); log.at['vcheck'] = round(t_vc - log.t0, 1)
        tail = [l for l in out.splitlines() if l.startswith(('whisper ', 'REDO', 'timing:'))]
        log('\n'.join('   ' + l for l in tail) + f'\n   vcheck: {d:.1f} s (background, overlapped)')
    wc = f'{R}/build/voice/words_check.json'
    if (vcheck or chk_mode != 'off') and os.path.exists(wc):
        W = json.load(open(wc)); MIN = WHC.get('min_acc', 0.9 if WHC.get('lang', 'en') == 'en' else 0.8)
        vacc = {'min': min((v['acc'] for v in W.values()), default=None), 'redo': [k for k, v in W.items() if v['acc'] < MIN]}
    rep = {'final': final, 'dur': RT['dur'], 'music_under_db_per_line': under, 'loop_ssim': loop, 'attention': att and att.get('verdict'),
           'attention_fails': att and att.get('fails'), 'voice_check': vacc, 'steps': {n: round(d, 1) for n, d in log.steps}}
    if draft and os.path.exists(final) and '--no-lint' not in opts and house_rules(R) is not None and os.path.exists(f'{PREFLIGHT_DIR}/lint.py'):
        # the pre-QA lint (zones, text px, read time, SFX onsets, the draft preflight incl. the music bed): its out/lint.json is
        # what the full build's gate reads. It never fails the draft build; it reports.
        t_l = time.time(); p = subprocess.run(['python3', f'{PREFLIGHT_DIR}/lint.py', R], capture_output=True, text=True)
        log('── lint\n' + '\n'.join('   ' + l for l in (p.stdout + p.stderr).strip().splitlines()[-8:]))
        with log.lk: log.steps.append(('lint', time.time() - t_l))
        rep['lint'] = 'PASS' if p.returncode == 0 else 'FAIL (the final render is blocked until out/LINT.md has 0 errors)'
    json.dump(rep, open(f'{R}/out/report.json', 'w'), indent=1, default=lambda o: round(float(o), 2))
    tab = log.save(json.dumps(rep, indent=1, default=lambda o: round(float(o), 2))); print('\n' + tab); print(f'\n{final}')

def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('build', 'check', 'teardown'):
        print(__doc__ if __doc__ else '', open(__file__).read().split('\n')[1:5], sep='\n'); sys.exit(2)
    cmd, R, opts = a[0], a[1], a[2:]
    if cmd == 'build': build(R, opts)
    elif cmd == 'check':
        R = os.path.abspath(R); TL = json.load(open(f'{R}/timeline.json')); log = Log(f'{R}/build/check.log')
        lines, dur, _ = TLM.assemble(R, TL, log); RT = TLM.resolve(R, TL, lines, dur, media(R, TL, TL.get('fps', 30), 1, log))
        json.dump(RT, open(f'{R}/build/resolved.json', 'w')); err, _ = check(R, log); sys.exit(3 if err else 0)
    elif cmd == 'teardown':
        import teardown; teardown.main(R, opts)
if __name__ == '__main__': main()

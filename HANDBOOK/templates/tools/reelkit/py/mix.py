# reelkit mix: voice (light compression, -16 LUFS) + one Epidemic music file arranged in sections + SFX (code-made or files).
# Music sits `under_db` (default 19, i.e. 18-20) under the voice, measured while the voice speaks; ducked `duck_db` under speech
# (attack 30 ms, release 300 ms); optional drop-outs. The mix is mastered here, once: -14 LUFS integrated, true peak <= -1.5 dBTP
# (loud.master, 4x-oversampled look-ahead limiter), so the mux only copies the picture and encodes AAC (no loudnorm passes).
# Loudness is measured in process (loud.py, BS.1770, matches ffmpeg ebur128 within 0.05 LU); stems are written un-mastered.
# Generalised from addition-to-chatgpt/reel/mix.py and robot-fire-evacuation/reel/mix.py.
import json, os, re, subprocess
import numpy as np, soundfile as sf
import loud

SR = 48000
db = lambda x: 10 ** (x / 20)
EPI = os.path.expanduser('~/Projects/ai-signal/assets/epidemic/library')

def lufs(a, tmp=None):   # mono BS.1770 integrated loudness, in process (was one ffmpeg ebur128 run per call)
    a = a if a.ndim == 1 else a.mean(1)
    return loud.lufs(a, SR) if len(a) else -70.0
from scipy.ndimage import uniform_filter1d
def movavg(x, n):   # = np.convolve(x, np.ones(n) / n, 'same') (zero padded), in O(N) instead of O(N n)
    return uniform_filter1d(np.asarray(x, np.float32), int(n), mode='constant')
_DEC = {}
def dec(src, ss, d, tmp, af=None, whole_af=None):
    """Decode `d` (+0.5) s of src from ss. Each file is decoded once per process (whole, mono, 48 kHz) and sliced, instead of
    one ffmpeg run per cue (a 3-minute reel had 100+ SFX cues)."""
    if af is None:   # whole_af: a filter run once over the whole file (e.g. music.smooth), cached with it
        k = (src, whole_af)
        if k not in _DEC:
            p = subprocess.run(['ffmpeg', '-v', 'error', '-i', src] + (['-af', whole_af] if whole_af else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                               capture_output=True, check=True)
            _DEC[k] = np.frombuffer(p.stdout, np.float32)
        a = _DEC[k]; s0 = int(round(max(0, ss) * SR)); return a[s0:s0 + int(round((d + 0.5) * SR))].copy()
    p = f'{tmp}/m.wav'
    cmd = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', '-ss', f'{max(0, ss):.4f}', '-t', f'{d + 0.5:.4f}', '-i', src] + (['-af', af] if af else []) + ['-ac', '1', '-ar', str(SR), p]
    subprocess.run(cmd, check=True); a, _ = sf.read(p, dtype='float32'); return a
def fade(a, fi, fo):
    a = a.copy(); i, o = min(len(a), int(fi * SR)), min(len(a), int(fo * SR))
    if i > 0: a[:i] *= np.linspace(0, 1, i)
    if o > 0: a[-o:] *= np.linspace(1, 0, o)
    return a
def put(buf, a, t, g=1.0):
    s = int(round(t * SR))
    if s < 0: a = a[-s:]; s = 0
    e = min(len(buf), s + len(a))
    if e > s: buf[s:e] += a[:e - s] * g

# ---------------------------------------------------------------- code-made SFX (from the ChatGPT reel)
rng = np.random.default_rng(7)
def tone(fr, d, partials=((1, 1.0),), fall=0.0, att=0.003, dec_=None):
    n = int(d * SR); t = np.arange(n) / SR; f = fr * (1 - fall * t / d); ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(a * np.sin(ph * k) for k, a in partials); e = np.minimum(1, t / att) * np.exp(-t / (dec_ or d / 4)); return (s * e).astype(np.float32)
SYN = {
    'blip': lambda c: tone(1200 * c.get('p', 1.0), 0.06, ((1, 1.0), (2, 0.35)), fall=0.04, dec_=0.02),
    'tick': lambda c: (lambda x: x * np.exp(-np.arange(len(x)) / (0.002 * SR)) * 0.5)(np.convolve(rng.standard_normal(int(0.012 * SR)).astype(np.float32), [1, -1], 'same')),
    'sweep': lambda c: (lambda n: (np.sin(2 * np.pi * np.cumsum(np.linspace(1800, 700, n)) / SR) * np.sin(np.pi * np.arange(n) / SR / 0.3) ** 2).astype(np.float32))(int(0.3 * SR)),
    'chime': lambda c: tone(1320, 0.9, ((1, 1.0), (1.5, 0.5), (2, 0.25)), dec_=0.25),
    'bass': lambda c: tone(110, 1.4, ((1, 1.0), (2, 0.6), (3, 0.35), (4, 0.15)), att=0.01, dec_=0.5),
}
SYN['type'] = SYN['tick']
def swell():
    from scipy.signal import butter, sosfilt
    n = int(1.2 * SR); x = rng.standard_normal(n).astype(np.float32); x = sosfilt(butter(2, [1000, 5000], 'band', fs=SR, output='sos'), x).astype(np.float32)
    t = np.arange(n) / SR; return x * np.where(t < 0.8, t / 0.8, np.maximum(0, 1 - (t - 0.8) / 0.4)) ** 1.5
DEF_GAIN = {'blip': -20, 'tick': -28, 'type': -26, 'sweep': -24, 'chime': -20, 'swell': -24, 'bass': -20, 'file': -18}

def duck_env(duck, aa, ar):
    """Attack/release follower of a piecewise-constant target (attack coefficient aa when falling, ar when rising), run by run:
    inside a run of constant target x the state moves monotonically toward x, so y = x + (y0 - x) c^k. Same output as the
    per-sample loop it replaces, without a Python loop over every sample."""
    N = len(duck); out = np.empty(N, np.float32)
    if not N: return out
    b = np.flatnonzero(np.diff(duck)) + 1; starts = np.concatenate([[0], b]); ends = np.concatenate([b, [N]]); y = 1.0
    for s, e in zip(starts, ends):
        x = float(duck[s]); c = aa if x < y else ar; k = np.arange(1, e - s + 1)
        seg = x + (y - x) * np.power(c, k); out[s:e] = seg; y = float(seg[-1])
    return out

def mix(R, RT, name, log=print):
    B = f'{R}/build'; tmp = f'{B}/tmp'; os.makedirs(tmp, exist_ok=True); O = f'{R}/out'; os.makedirs(O, exist_ok=True)
    DUR = RT['dur']; N = int(DUR * SR); M = RT.get('mix') or {}
    v, _ = sf.read(f'{B}/voice.wav', dtype='float32'); v = v if v.ndim == 1 else v.mean(1)
    VAF = (json.load(open(f'{R}/timeline.json')).get('voice') or {}).get('af')   # optional voice EQ, e.g. presence shelf (default off)
    if VAF: v = dec(f'{B}/voice.wav', 0, len(v) / SR, tmp, whole_af=VAF)[:len(v)]
    env = np.sqrt(movavg(v ** 2, 480)) + 1e-6
    gr = movavg(np.minimum(1, (env / db(-24)) ** (1 / 2.5 - 1)), 960)
    voice = np.zeros(N, np.float32); vv = (v * gr)[:N]; voice[:len(vv)] = vv
    voice *= db(-16 - lufs(voice, tmp)); VL = -16.0
    speaking = np.zeros(N, np.float32)
    for l in RT['lines']:
        for w in l['words']: speaking[int(w['t0'] * SR):int(w['t1'] * SR)] = 1
    mask = speaking > 0

    # ---------------- music
    music = np.zeros(N, np.float32); MU = RT.get('music') or (RT['style'].get('music') or None)
    secs_log = []
    if MU and MU.get('file'):
        src = MU['file']; src = src if os.path.isabs(src) else (os.path.expanduser(src) if src.startswith('~') else (f'{R}/{src}' if os.path.exists(f'{R}/{src}') else f'{EPI}/{src}'))
        if not os.path.exists(src): raise FileNotFoundError(f'music file not found: {src}')
        bar = 60 / MU['bpm'] * 4 if MU.get('bpm') else None
        # music.smooth: tame drum transients under the voice before ducking (band-limit, fast compressor, limiter; cuts drum hits
        # from ~5-7 dB to under 3 dB). Default on for the lineart-black and studio-dark styles; true/false in timeline or style music.
        sty = json.load(open(f'{R}/timeline.json')).get('style')
        SMOOTH = 'highpass=f=150,lowpass=f=7000,acompressor=threshold=-30dB:ratio=10:attack=0.5:release=250:makeup=4,alimiter=limit=0.7'
        smooth = MU.get('smooth', sty in ('lineart-black', 'studio-dark'))
        wf = (smooth if isinstance(smooth, str) else SMOOTH) if smooth else None
        secs = MU.get('sections') or [{'at': 0, 'until': DUR, 'from': MU.get('start', 0), 'fo': MU.get('tail', 0.4)}]
        def rsrc(f): return f if os.path.isabs(f) else (f'{R}/{f}' if os.path.exists(f'{R}/{f}') else f'{EPI}/{f}')
        for s in secs:   # a section may name its own file (s['file']): a second track for an act change
            t0, t1 = s['at'], s.get('until', DUR); ss = s['bar'] * bar if 'bar' in s and bar else s.get('from', 0)
            a = fade(dec(rsrc(s['file']) if s.get('file') else src, ss, t1 - t0, tmp, whole_af=s.get('af', wf))[:int((t1 - t0) * SR)], s.get('fi', 0), s.get('fo', 0.15))
            put(music, a * db(s.get('gain', 0) - lufs(a, tmp) - 20), t0); secs_log.append(round(t0, 2))
        duck = np.where(speaking > 0, db(-MU.get('duck_db', 6)), 1.0).astype(np.float32)
        music *= duck_env(duck, np.exp(-1 / (0.03 * SR)), np.exp(-1 / (0.3 * SR)))
        for a, b in MU.get('dropouts', []): music[int(a * SR):int(b * SR)] = 0
        music *= db((VL - MU.get('under_db', 19)) - lufs(music[mask] if mask.any() else music, tmp))
        if MU.get('ride'):   # ride the bed line by line so every line sits under_db (+-1) under the voice, not just the average;
            # music.ride_lift {line id: dB} lets chosen lines sit that much closer to the voice (key beats; optional, r31)
            tgt = MU.get('under_db', 19); G = np.ones(N, np.float32); pts = []
            for l in RT['lines']:
                a, b = int(l['t0'] * SR), int(l['t1'] * SR); rv = np.sqrt(np.mean(voice[a:b] ** 2)) + 1e-9; rm = np.sqrt(np.mean(music[a:b] ** 2)) + 1e-9
                if rm < 1e-6: continue
                g = float(np.clip(20 * np.log10(rv / rm) - (tgt - MU.get('ride_lift', {}).get(l.get('id'), 0)), -MU.get('ride_max', 8), MU.get('ride_max', 8))); pts.append(((l['t0'] + l['t1']) / 2, g, l['t0'], l['t1']))
            if pts:
                xs = [0.0]; ys = [pts[0][1]]
                for c, g, t0, t1 in pts: xs += [t0 + 0.05, t1 - 0.05]; ys += [g, g]
                xs.append(DUR); ys.append(pts[-1][1]); order = np.argsort(xs, kind='stable')
                curve = np.interp(np.arange(N) / SR, np.array(xs)[order], np.array(ys)[order]); G = db(movavg(curve, 4800)).astype(np.float32)
                music *= G

    # ---------------- SFX: cues [{t, type, g, p, file}] (type "file" plays a library/reel file)
    sfx = np.zeros(N, np.float32)
    def at(a, t, gdb): a = a / (np.sqrt(np.mean(a ** 2)) + 1e-9); put(sfx, a, t, db(VL - 3 + gdb))
    for c in RT.get('cues', []):
        ty = c['type']; g = DEF_GAIN.get(ty, -24) + c.get('g', 0)
        if ty in SYN: at(SYN[ty](c), c['t'], g)
        elif ty == 'swell': at(swell(), c['t'] - 0.2, g)
        elif ty == 'shimmer':   # a cloud of tiny blips: rate0 -> rate1 per second between t and t1
            t, t1 = c['t'], c['t1']
            while t < t1:
                k = (t - c['t']) / max(1e-6, t1 - c['t']); rate = c.get('rate0', 10) + (c.get('rate1', 40) - c.get('rate0', 10)) * k
                at(SYN['blip']({'p': 1.0 + 0.6 * rng.random()}), t, c.get('g', -30) + rng.uniform(-3, 0)); t += rng.exponential(1 / max(1, rate))
        elif ty == 'file':
            f = c['file']; f = f if os.path.isabs(f) else (f'{R}/{f}' if os.path.exists(f'{R}/{f}') else f'{EPI}/{f}')
            a = dec(f, c.get('from', 0), c.get('dur', 3), tmp); put(sfx, a * db(c.get('g', 0) + VL - 3 - lufs(a, tmp) + 3), c['t'] - c.get('lead', 0))
    if M.get('silent_tail', 0.5): sfx[int((DUR - M.get('silent_tail', 0.5)) * SR):] *= 0   # frame 0 carries its own hit

    # ---------------- room tone (matched at 0 s and at the seam so the loop is seamless)
    room = np.zeros(N, np.float32)
    if M.get('room', True) is not False:
        rc = M.get('room') if isinstance(M.get('room'), dict) else {}
        noise = movavg(rng.standard_normal(N).astype(np.float32), 24); noise *= db(VL + rc.get('db', -34) - lufs(noise, tmp))
        rt = np.ones(N, np.float32)
        for a, b, g in rc.get('boost', []): rt[int(a * SR):int(b * SR)] = db(g)
        room = noise * movavg(rt, 4800); room[:2400] = noise[:2400]; room[-2400:] = noise[-2400:]
    mixed = voice + music + sfx + room
    MS = M.get('master', {}) if isinstance(M.get('master'), dict) else {}
    st, mrep = loud.master(np.stack([mixed, mixed], 1), MS.get('lufs', -14.0), MS.get('ceil_db', -1.5), SR, log) if M.get('master', True) is not False else (np.stack([mixed, mixed], 1), None)
    sf.write(f'{O}/mix.wav', st, SR)
    for nm, a in (('stem_music', music), ('stem_voice', voice), ('stem_sfx', sfx)):
        sf.write(f'{O}/{nm}.wav', np.stack([a, a], 1), SR)
    rep = {'voice': round(lufs(voice, tmp), 1), 'music_speaking': round(lufs(music[mask], tmp), 1) if music.any() else None,
           'music_under_db': round(lufs(voice, tmp) - lufs(music[mask], tmp), 1) if music.any() else None, 'sfx': round(lufs(sfx, tmp), 1) if sfx.any() else None, 'sections_at': secs_log, 'master': mrep}
    log(f"mix: voice {rep['voice']} LUFS, music {rep['music_under_db']} dB under the voice while speaking, sfx {rep['sfx']}, sections at {secs_log}")
    return rep

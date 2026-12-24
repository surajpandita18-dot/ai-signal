# painting-decode audio: Kokoro voice (reelkit voice_kokoro.py, cached per line) -> word-timed caption chunks -> voice stem
# -> calm music bed 18-22 dB under the voice -> master -14 LUFS / -1.5 dBTP. Runs in the Kokoro venv:
#   ~/Projects/ai-signal/scripts/ai-data-heist/tts/.venv/bin/python pd_audio.py <reel-dir> voice|timing|mix
# voice : build/voice/plan.json from episode.json lines, then voice_kokoro.py (HEAVY: run it under the mac-guard lock)
# timing: build/timing.json (lines, caption chunks, duration), lines.json (for preflight), out/subtitles_en.srt
# mix   : out/stem_voice.wav, out/stem_music.wav, build/mix.wav (48 kHz stereo, mastered)
# Line text: "|" splits a line into caption chunks (2-6 words each, like the ref). "tts" = respelling for Kokoro only.
# "gap" = silence after the line (default voice.line_gap). "hide": [k,...] hides chunk k's caption (over the cover).
import json, os, re, subprocess, sys, difflib
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

R = os.path.abspath(sys.argv[1]); STAGE = sys.argv[2]
E = json.load(open(f'{R}/episode.json'))
KIT = os.path.expanduser('~/Projects/ai-signal/tools/reelkit/py'); sys.path.insert(0, KIT)
import loud
SR = 48000
VO = {'voice': 'bm_george', 'speed': 1.0, 'auto_speed': True, 'wps': [2.3, 2.7], 'max_pause': 0.4,
      'gaps': {'sentence': 0.32}, 'line_gap': 0.42, 'lead': 0.15, 'tail': 0.75, 'threads': 2, 'say_field': 'tts',
      'speed_range': [0.8, 1.25], **E.get('voice', {})}
LINES = E['lines']
plain = lambda s: s.replace('|', ' ').replace('  ', ' ').strip()
os.makedirs(f'{R}/build/voice', exist_ok=True); os.makedirs(f'{R}/out', exist_ok=True)

if STAGE == 'voice':
    plan = {'voice': VO, 'lines': [{'id': l['id'], 'text': plain(l['text']), 'say': plain(l['text']),
                                    'tts': plain(l.get('tts', l['text'])), 'pre': l.get('pre', 0.08),
                                    **({'speed': l['speed']} if 'speed' in l else {}),
                                    **({'split': l['split']} if 'split' in l else {}),
                                    **({'auto_speed': l['auto_speed']} if 'auto_speed' in l else {})} for l in LINES]}
    json.dump(plan, open(f'{R}/build/voice/plan.json', 'w'), indent=1)
    r = subprocess.call([sys.executable, f'{KIT}/voice_kokoro.py', R] + sys.argv[3:])
    sys.exit(r)

norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
MAN = json.load(open(f'{R}/build/voice/manifest.json'))

def stale_check():
    # timing.json must be rebuilt after ANY voice change (r37 v2: picture and captions ran on old word times)
    tj, mj = f'{R}/build/timing.json', f'{R}/build/voice/manifest.json'
    newest = max([os.path.getmtime(mj)] + [os.path.getmtime(f'{R}/build/voice/lines/{l["id"]}.wav') for l in LINES])
    if not os.path.exists(tj) or os.path.getmtime(tj) < newest:
        sys.exit('timing.json is older than the voice: run `build.py <reel> timing` first')

for l in LINES:   # word times must sit inside their clip (catches a wrong sample rate in the aligner)
    m = MAN[l['id']]
    if m.get('kw') and m['kw'][-1]['t1'] > m['dur'] + 0.15:
        sys.exit(f"{l['id']}: word times run to {m['kw'][-1]['t1']:.2f} s in a {m['dur']:.2f} s clip: re-run the aligner")

if STAGE == 'timing':
    t = VO['lead']; tl_lines, chunks, words_all = [], [], []
    for l in LINES:
        m = MAN[l['id']]; d = m['dur']; kw = m.get('kw') or []
        parts = [p.strip() for p in l['text'].split('|') if p.strip()]
        tw = [(k, w) for k, p in enumerate(parts) for w in p.split()]          # text words with their chunk index
        a = [norm(w) for _, w in tw]; b = [norm(x['w']) for x in kw]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False); amap = {}
        for blk in sm.get_matching_blocks():
            for j in range(blk.size): amap[blk.a + j] = blk.b + j
        def wtime(ix):   # start time of text word ix (nearest matched word at or after it, else before)
            for k in list(range(ix, len(a))) + list(range(ix - 1, -1, -1)):
                if k in amap: return kw[amap[k]]['t0'] if k >= ix else kw[amap[k]]['t1']
            return 0.0
        starts, ix, cw = [], 0, []
        for k, p in enumerate(parts):
            starts.append(max(0.0, wtime(ix) - float(VO.get('cap_lead', 0.12))))   # every caption starts on its first word (r37: line-start cues ran 0.4 s early)
            cw.append([{'w': w, 't': round(t + wtime(ix + j), 3)} for j, w in enumerate(p.split())])
            ix += len(p.split())
        hide = set(l.get('hide', []))
        for k, p in enumerate(parts):
            c0 = t + starts[k]; c1 = t + (starts[k + 1] if k + 1 < len(parts) else d + 0.12)
            cap = re.sub(r'[,.;:—–-]+$', '', p).strip().strip('"“”')
            chunks.append({'id': f"{l['id']}.{k}", 'line': l['id'], 'text': p, 'caption': cap,
                           't0': round(c0, 3), 't1': round(c1, 3), 'words': cw[k], **({'hide': True} if k in hide or l.get('hide_all') else {})})
        for x in kw: words_all.append({'w': x['w'], 't0': round(t + x['t0'], 3), 't1': round(t + x['t1'], 3)})
        tl_lines.append({'id': l['id'], 't0': round(t, 3), 't1': round(t + d, 3), 'text': plain(l['text'])})
        t += d + float(l.get('gap', VO['line_gap']))
    t -= float(LINES[-1].get('gap', VO['line_gap']))
    dur = round(t + VO['tail'], 3)
    # a caption never runs into the next line's first caption
    for c, n in zip(chunks, chunks[1:]): c['t1'] = round(min(c['t1'], n['t0'] - 0.02), 3)
    json.dump({'duration': dur, 'lines': tl_lines, 'chunks': chunks, 'words': words_all}, open(f'{R}/build/timing.json', 'w'), indent=1)
    json.dump([{'id': l['id'], 'text': plain(l['text']), 'say': plain(l['text']), 'gap': l.get('gap', VO['line_gap']),
                **({'names_ok': l['names_ok']} if l.get('names_ok') else {})} for l in LINES],
              open(f'{R}/lines.json', 'w'), indent=1)
    def ts(x): h, r_ = divmod(x, 3600); m_, s_ = divmod(r_, 60); return f'{int(h):02d}:{int(m_):02d}:{s_:06.3f}'.replace('.', ',')
    with open(f'{R}/out/subtitles_en.srt', 'w') as f:
        for k, c in enumerate([c for c in chunks], 1): f.write(f"{k}\n{ts(c['t0'])} --> {ts(c['t1'])}\n{c['caption']}\n\n")
    wps = sum(len(plain(l['text']).split()) for l in LINES) / max(0.1, sum(MAN[l['id']]['dur'] for l in LINES))
    print(f'timing: {dur:.2f} s, {len(chunks)} caption chunks, speaking pace {wps:.2f} words/s (voiced time)')
    sys.exit(0)

if STAGE == 'mix':
    stale_check()
    def mavg(x, k):   # fast moving average (np.convolve with long kernels takes minutes on 6M samples)
        c = np.cumsum(np.concatenate([np.zeros(1, np.float64), x.astype(np.float64)])); h = k // 2
        i = np.arange(len(x)); a_, b_ = np.clip(i - h, 0, len(x)), np.clip(i + h + 1, 0, len(x))
        return ((c[b_] - c[a_]) / np.maximum(1, b_ - a_)).astype(np.float32)
    TM = json.load(open(f'{R}/build/timing.json')); N = int(TM['duration'] * SR)
    v = np.zeros(N, np.float32)
    for l in TM['lines']:
        a, sr = sf.read(f"{R}/build/voice/lines/{l['id']}.wav", dtype='float32')
        if a.ndim > 1: a = a.mean(1)
        a = resample_poly(a, SR, sr).astype(np.float32); s = int(l['t0'] * SR); a = a[:max(0, N - s)]; v[s:s + len(a)] += a
    v *= 10 ** ((-16 - loud.lufs(v, SR)) / 20)
    v += np.random.default_rng(1).normal(0, 10 ** (-88 / 20), N).astype(np.float32)   # no digital zero between lines
    M = E['music']; tmp = f'{R}/build/music_src.wav'
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', str(M.get('start', 0)), '-i', os.path.expanduser(M['file']),
                           '-t', str(TM['duration'] + 1), '-ac', '2', '-ar', str(SR), tmp])
    mu, _ = sf.read(tmp, dtype='float32')
    if len(mu) < N and M.get('loop_from') is not None:   # a short track loops back to loop_from (s into the file) with a 2 s crossfade
        seg, _ = sf.read(os.path.expanduser(M['file']), dtype='float32') if M['file'].endswith('.wav') else (None, None)
        if seg is None:
            subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-ss', str(M['loop_from']), '-i', os.path.expanduser(M['file']),
                                   '-ac', '2', '-ar', str(SR), tmp + '.loop.wav'])
            seg, _ = sf.read(tmp + '.loop.wav', dtype='float32'); os.remove(tmp + '.loop.wav')
        xf = int(2 * SR); cut = len(mu) - int(1.5 * SR)
        while len(mu) < N:
            r_ = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
            head = mu[:cut]; tail = mu[cut:cut + xf]; tail = np.concatenate([tail, np.zeros((xf - len(tail), 2), np.float32)])
            mu = np.concatenate([head, tail * (1 - r_) + seg[:xf] * r_, seg[xf:]]); cut = len(mu) - int(1.5 * SR)
    if len(mu) < N: mu = np.concatenate([mu, np.zeros((N - len(mu), 2), np.float32)])
    mu = mu[:N]
    CW = {c['id']: c for c in TM['chunks']}
    def at(x):   # a time in s, or a word anchor 'l22.2:more' (+ optional offset after '@', e.g. 'l23.0:skull@-0.2')
        if isinstance(x, (int, float)): return float(x)
        spec, _, off = x.partition('@'); cid, _, w = spec.partition(':'); ws = CW[cid]['words']
        nw = lambda y: re.sub(r'[^a-z0-9]', '', y.lower())
        t_ = ws[0]['t'] if not w else next((y['t'] for y in ws if nw(y['w']) == nw(w)), None)
        if t_ is None: sys.exit(f'no word {w} in {cid}')
        return t_ + float(off or 0)
    # level: music `under_db` (default 20) under the voice, measured over voiced windows only
    on = np.zeros(N, bool)
    for l in TM['lines']: on[int(l['t0'] * SR):int(l['t1'] * SR)] = True
    lv = loud.lufs(v[on], SR); lm = loud.lufs(mu[on], SR)
    under = float(M.get('under_db', 20)); g = 10 ** ((lv - under - lm) / 20)
    env = np.ones(N, np.float32)
    lift = 10 ** (float(M.get('gap_lift_db', 2.5)) / 20)   # the bed breathes up a little in pauses >= 0.6 s
    gl = np.where(on, 1.0, lift).astype(np.float32)
    gl = mavg(gl, int(0.25 * SR))
    fi, fo = int(M.get('fade_in', 0.8) * SR), int(M.get('fade_out', 1.6) * SR)
    env[:fi] *= np.linspace(0, 1, fi); env[-fo:] *= np.linspace(1, 0, fo)
    for d in M.get('dips', []):   # [t, seconds, dB] or {"from": anchor, "to": anchor, "db": -30}: the bed drops out (twist, reveal)
        if isinstance(d, dict): d = [at(d['from']), at(d['to']) - at(d['from']), d.get('db', -30)]
        s0, s1 = int(d[0] * SR), int((d[0] + d[1]) * SR); r_ = int(0.08 * SR)
        dip = np.ones(N, np.float32); dip[s0:s1] = 10 ** (-abs(d[2]) / 20)
        env *= mavg(dip, r_)
    for d in M.get('lifts', []):  # {"from": anchor, "to": anchor, "db": 3}: the bed comes UP where the track itself goes thin (r39 QC)
        s0, s1 = int(at(d['from']) * SR), int(at(d['to']) * SR); r_ = int(0.25 * SR)
        lift = np.ones(N, np.float32); lift[s0:s1] = 10 ** (abs(float(d.get('db', 3))) / 20)
        env *= mavg(lift, r_)
    mu = mu * (g * env * gl)[:, None]
    # floor: a pause must never fall to dead air when the track itself rests (r37 QA2: 13.9-14.7 s, 115-116 s). Where the
    # bed's short-term level drops more than `floor_db` (default 30) under the voice, soft brown room tone fills the gap.
    fdb = float(M.get('floor_db', 30))
    if fdb > 0:
        e = np.sqrt(mavg((mu ** 2).mean(1), int(0.2 * SR)))
        tgt = 10 ** ((lv - fdb) / 20)
        rn = np.cumsum(np.random.default_rng(3).normal(0, 1, (N, 2)).astype(np.float32), 0)   # brown noise = soft room tone
        rn = rn - np.stack([mavg(rn[:, 0], SR), mavg(rn[:, 1], SR)], 1)
        rn *= 10 ** ((lv - fdb - loud.lufs(rn, SR)) / 20)
        need = mavg(np.clip(1.5 - 1.5 * e / max(1e-9, tgt), 0, 1).astype(np.float32), int(0.3 * SR))
        need[env < 0.5] = 0   # the planned drop-out (the skull) stays silent on purpose
        mu = mu + rn * need[:, None]
        print(f'floor: room tone in {np.mean(need > 0.05) * 100:.1f}% of the reel')
    sf.write(f'{R}/out/stem_voice.wav', v, SR); sf.write(f'{R}/out/stem_music.wav', mu, SR)
    fx = np.zeros((N, 2), np.float32)
    for h in M.get('sfx', []):   # {"file", "at": anchor, "db": level vs the voice (LUFS-ish, peak-normalised), "len": s}: hits like a low boom
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', os.path.expanduser(h['file']), '-t', str(h.get('len', 6)),
                               '-ac', '2', '-ar', str(SR), tmp + '.fx.wav'])
        a, _ = sf.read(tmp + '.fx.wav', dtype='float32'); os.remove(tmp + '.fx.wav')
        a *= 10 ** ((lv + float(h.get('db', -6)) - loud.lufs(a, SR)) / 20)
        fo_ = int(0.3 * SR); a[-fo_:] *= np.linspace(1, 0, fo_, dtype=np.float32)[:, None]
        s0 = int(at(h['at']) * SR); a = a[:max(0, N - s0)]; fx[s0:s0 + len(a)] += a
        print(f"sfx {os.path.basename(h['file'])[:40]} at {at(h['at']):.2f} s")
    mu = mu + fx
    mix = np.stack([v, v], 1) * 0.7071 + mu
    mix, rep = loud.master(mix, -14.0, -2.0, SR)
    sf.write(f'{R}/build/mix.wav', mix.astype(np.float32), SR, subtype='PCM_24')
    print(f'mix: voice {lv:.1f} LUFS, bed {under:.0f} dB under, master {loud.lufs(mix, SR):.2f} LUFS, '
          f'TP {loud.true_peak_db(mix, SR):.2f} dBTP -> build/mix.wav')
    sys.exit(0)
sys.exit(f'unknown stage {STAGE}')

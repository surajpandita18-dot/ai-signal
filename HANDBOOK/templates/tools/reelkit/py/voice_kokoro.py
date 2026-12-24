# reelkit voice step: Kokoro-82M (Apache 2.0), one wav per line, cached by (text, voice, speed).
# Runs in the Kokoro venv: ~/Projects/ai-signal/scripts/ai-data-heist/tts/.venv/bin/python voice_kokoro.py <reel-dir>
# Per line: speed (default voice.speed ≈1.2), edges trimmed to 30 ms of silence, inner silences capped (voice.max_pause),
# 8 ms fades, peak 0.5. With voice.auto_speed (default on) a line outside voice.wps [3.0, 3.4] words/s is re-made once at
# the speed that lands it near the middle of the band, clipped to voice.speed_range (default [0.85, 1.5]).
# Other languages: voice.lang is Kokoro's lang_code ('a' American, 'h' Hindi G2P, ...); voice.say_field names the line field
# that is spoken (e.g. "say_deva" for Hinglish in Devanagari), falling back to say, then text. Sentences split at . ? ! and ।;
# voice.gaps.sentence joins them, voice.gaps.question_inner (default = sentence) follows a sentence that ends in '?'.
# Word times come from Kokoro itself (its predicted phoneme durations; English through KPipeline token timestamps, other
# languages by splitting the phoneme string at spaces) and follow every trim, pause cap and sentence join, so words.py can
# place every word without running whisper (voice.timing "kokoro", the default). They are stored per line in manifest "kw".
import concurrent.futures as CF, hashlib, json, os, re, sys, threading, types
os.environ.setdefault('HF_HUB_OFFLINE', '1')   # never fetch: voices come from the local HF cache
import numpy as np, soundfile as sf

R = os.path.abspath(sys.argv[1]); SR = 24000
B = f'{R}/build/voice'; os.makedirs(f'{B}/lines', exist_ok=True)
# build/voice/plan.json (written by reelkit.py): {"voice": {...merged style + timeline voice...}, "lines": [{id, text, say, voice, speed, auto_speed}]}
PLAN = json.load(open(f'{B}/plan.json')); VC = {'voice': 'am_michael', 'speed': 1.2, 'auto_speed': True, 'wps': [3.0, 3.4], 'max_pause': 0.45, **PLAN['voice']}
L = PLAN['lines']
plain = lambda s: re.sub(r'\*\*|\*|\[|\]', '', re.sub(r'\[\[[\w\-]+\]\]\s*', '', s))
MAN_P = f'{B}/manifest.json'; MAN = json.load(open(MAN_P)) if os.path.exists(MAN_P) else {}
force = '--force' in sys.argv

def words_of(s): return len(plain(s).split())
def trim(a, with_map=False, pre=0.03):
    """edges to 30 ms of silence, inner silences capped at max_pause, 8 ms fades, peak 0.5. with_map also returns, for every
    output sample, the input sample it came from (so word times can follow the cuts)."""
    env = np.convolve(np.abs(a), np.ones(240) / 240, 'same'); on = np.where(env > 0.01 * env.max())[0]
    s, e = max(0, on[0] - int(pre * SR)), min(len(a), on[-1] + int(0.03 * SR)); a = a[s:e]; idx = np.arange(s, e)
    mp = VC.get('max_pause')
    if mp:   # cap long inner pauses (Kokoro sometimes leaves 0.6 s+ at a full stop); runs found with np.diff, not per sample
        env = np.convolve(np.abs(a), np.ones(480) / 480, 'same'); quiet = env < 0.01 * env.max(); n = len(a)
        ch = np.flatnonzero(np.diff(quiet.astype(np.int8))) + 1; st = np.concatenate([[0], ch]); en = np.concatenate([ch, [n]])
        keepi = []
        for i, j in zip(st, en):
            if quiet[i] and (j - i) / SR > mp:
                k = int(mp * SR); keepi.append(np.arange(i, i + k // 2)); keepi.append(np.arange(j - (k - k // 2), j))
            else: keepi.append(np.arange(i, j))
        sel = np.concatenate(keepi) if keepi else np.arange(n); a = a[sel]; idx = idx[sel]
    a = a.copy(); f = int(0.008 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    a = (a * (0.5 / max(1e-6, np.abs(a).max()))).astype(np.float32)
    return (a, idx) if with_map else a
def remap(words, idx):
    """word times (s, in the untrimmed audio) -> times in the trimmed audio"""
    out = []
    for w in words:
        t0 = np.searchsorted(idx, w['t0'] * SR) / SR; t1 = np.searchsorted(idx, w['t1'] * SR) / SR
        out.append({**w, 't0': round(float(t0), 3), 't1': round(float(max(t0, t1)), 3)})
    return out
def span(a):
    env = np.convolve(np.abs(a), np.ones(240) / 240, 'same'); on = np.where(env > 0.02 * env.max())[0]
    return (on[-1] - on[0]) / SR if len(on) else len(a) / SR

pipe = None
SPLIT = VC.get('split_sentences', True); SGAP = VC.get('gaps', {}).get('sentence', 0.3)
LANG = VC.get('lang', 'a'); QGAP = VC.get('gaps', {}).get('question_inner', SGAP)
SPLIT_RE = r'(?<=[.?!])\s+(?=[A-Z"“\d])' if LANG in ('a', 'b') else r'(?<=[.?!।])\s+'
HOP = 600   # Kokoro: one predicted duration unit = 600 samples at 24 kHz (25 ms)
def kwords(res, off):
    """spoken words with times (s) from one KPipeline result, offset by `off` seconds of audio before it"""
    out = []
    if res.tokens is not None:   # English: misaki tokens carry start_ts / end_ts
        for t in res.tokens:
            if t.start_ts is None or t.end_ts is None or not re.search(r'\w', t.text): continue
            out.append({'w': t.text, 't0': off + t.start_ts, 't1': off + t.end_ts})
        return out
    pd = res.pred_dur
    if pd is None: return out
    vocab = pipe.model.vocab; d = pd.numpy().astype(np.int64); cum = np.concatenate([[0], np.cumsum(d)]) * HOP / SR
    k = 1; cur = None   # index 0 is <bos>
    for ch in res.phonemes:
        if vocab.get(ch) is None: continue
        if k >= len(d) - 1: break
        if ch == ' ':
            if cur: out.append(cur); cur = None
        elif re.match(r'[^\w\s]', ch) and ch not in "ˈˌːʰʲ̃": pass   # punctuation: time passes, no word
        else:
            if cur is None: cur = {'w': '', 't0': off + cum[k], 't1': off + cum[k + 1]}
            cur['w'] += ch; cur['t1'] = off + cum[k + 1]
        k += 1
    if cur: out.append(cur)
    return out
LK = threading.Lock()   # G2P (misaki / espeak) and the voice cache are not thread-safe; inference is, and runs in parallel
def one(text, voice, speed, pre=0.03):
    global pipe
    from kokoro import KPipeline
    with LK:
        if pipe is None:   # one warm pipeline for every line of the run
            pipe = KPipeline(lang_code=LANG, repo_id='hexgrad/Kokoro-82M')
        pack = pipe.load_voice(voice).to(pipe.model.device)
        if LANG in 'ab':
            _, toks = pipe.g2p(text); segs = [(ps[:510], tks) for gs, ps, tks in pipe.en_tokenize(toks) if ps]
        elif len(text) <= 400:
            ps, _ = pipe.g2p(text); segs = [(ps[:510], None)] if ps else []
        else: segs = None
    A, W, off = [], [], 0.0
    if segs is None:   # long non-English text: Kokoro's own chunking, serially
        with LK: R_ = list(pipe(text, voice=voice, speed=speed))
    else:
        R_ = []
        for ps, tks in segs:
            o = KPipeline.infer(pipe.model, ps, pack, speed)
            if tks is not None and o.pred_dur is not None: KPipeline.join_timestamps(tks, o.pred_dur)
            R_.append(types.SimpleNamespace(audio=o.audio, pred_dur=o.pred_dur, tokens=tks, phonemes=ps))
    for x in R_:
        a = x.audio.numpy().astype(np.float32); W += kwords(x, off); A.append(a); off += len(a) / SR
    a, idx = trim(np.concatenate(A), True, pre)
    return a, remap(W, idx)
def gen(text, voice, speed, split=None, pre=0.03):
    """each sentence voiced on its own (one new idea per breath), joined with the sentence gap; returns (audio, speaking seconds).
    A line's own "split": false voices it in one pass (Kokoro garbles very short fragments such as a lone date)."""
    parts = [q for q in re.split(SPLIT_RE, text) if q.strip()] if (SPLIT if split is None else split) else [text]
    AW = [one(q, voice, speed, pre if k == 0 else 0.03) for k, q in enumerate(parts)]; A = [a for a, _ in AW]; sp = sum(span(a) for a in A)
    out = [A[0]]; W = list(AW[0][1]); t = len(A[0]) / SR
    for q, (a, w) in zip(parts, AW[1:]):
        g = np.zeros(int((QGAP if q.rstrip().endswith('?') else SGAP) * SR), np.float32); out += [g, a]; t += len(g) / SR
        W += [{**x, 't0': round(x['t0'] + t, 3), 't1': round(x['t1'] + t, 3)} for x in w]; t += len(a) / SR
    return np.concatenate(out), sp, W

def lkey(l):
    i, say = l['id'], plain(l.get(VC.get('say_field', 'say')) or l.get('say') or l['text']); vo = l.get('voice', VC['voice']); sp = float(l.get('speed', VC['speed']))
    auto = l.get('auto_speed', VC['auto_speed'])
    spl = l.get('split')
    key = [say, vo, sp, auto, VC['wps'], VC.get('max_pause'), SPLIT if spl is None else spl, SGAP] + ([LANG, QGAP, VC.get('speed_range')] if LANG != 'a' or QGAP != SGAP or VC.get('speed_range') else []) + ([l['pre']] if l.get('pre') else [])
    h = hashlib.sha1(json.dumps(key).encode()).hexdigest()[:12]
    p = f'{B}/lines/{i}.wav'
    return i, say, vo, sp, auto, spl, h, p, not force and MAN.get(i, {}).get('hash') == h and os.path.exists(p)
def line(l):
    i, say, vo, sp, auto, spl, h, p, hit = lkey(l)
    if hit:   # (an entry without 'kw' keeps its wav; words.py then times it with whisper)
        return MAN[i], f'{i:8s} cached  {MAN[i]["speed"]:.2f} {MAN[i]["wps"]:.2f} w/s'
    a, spk, kw = gen(say, vo, sp, spl, l.get('pre') or 0.03); n = words_of(l['text']); wps = n / max(0.1, spk); tried = [(sp, round(wps, 2))]
    lo, hi = VC['wps']; sp2 = None
    if auto and not (lo <= wps <= hi) and n >= 3:
        slo, shi = VC.get('speed_range') or [0.85, 1.5]
        sp2 = float(np.clip(sp * ((lo + hi) / 2) / wps, slo, shi))
        if abs(sp2 - sp) < 0.005: sp2 = None
    if sp2:
        b, spk2, kw2 = gen(say, vo, sp2, spl, l.get('pre') or 0.03); w2 = n / max(0.1, spk2)
        tried.append((round(sp2, 3), round(w2, 2)))
        if abs(w2 - (lo + hi) / 2) < abs(wps - (lo + hi) / 2): a, sp, wps, kw = b, sp2, w2, kw2
    sf.write(p, a, SR)
    e = {'id': i, 'hash': h, 'voice': vo, 'speed': round(sp, 3), 'dur': round(len(a) / SR, 3), 'wps': round(wps, 2), 'tried': tried, 'kw': kw}
    return e, f'{i:8s} {vo} {sp:.2f} {len(a) / SR:5.2f}s {wps:.2f} w/s | {say}'

# voice.threads (default 2): lines are voiced in parallel (inference only; G2P is serial). 2 measured 15 % faster than 1 on the M3.
LL = [l for l in L if not l.get('silent')]
todo = [l for l in LL if not lkey(l)[-1]]
if todo: one('Warm.', todo[0].get('voice', VC['voice']), 1.0)   # load the model once, before the threads (not at all when every line is cached)
with CF.ThreadPoolExecutor(int(VC.get('threads', 2))) as ex:
    res = list(ex.map(line, LL))
rep = []
for e, msg in res: MAN[e['id']] = e; rep.append(e); print(msg)
json.dump(MAN, open(MAN_P, 'w'), indent=1)
out = [r for r in rep if not (VC['wps'][0] - 0.05 <= r['wps'] <= VC['wps'][1] + 0.05)]
if out: print('w/s outside band (short lines are exempt from auto speed):', ', '.join(f"{r['id']} {r['wps']}" for r in out))

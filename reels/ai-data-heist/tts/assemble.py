# Assemble the AI narration: best take per chunk -> trim -> tempo (PSOLA, pitch kept) -> pauses by mood.
# Writes voice-ai-raw.wav (48 kHz) + assembly.json, and the picture time map ../video/src/warp.json (new -> old).
import json, re, difflib, subprocess, numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
P = json.load(open('plan.json')); Q = json.load(open('qc.json'))
TL = json.load(open('../video/src/timeline.json'))
SR = 24000
# target speaking rate (words/s) per mood; each chunk is slowed (never sped up) toward it, max 1.22x, pitch kept
TARGET = {'S': 3.2, 'E': 3.4, 'P': 3.0, 'C': 2.8, 'Q': 3.6, 'K': 3.8, 'F': 4.1}
GAPK = 0.85  # all pauses 15% shorter than the plan

def best(key):
    c = [(f, q) for f, q in Q.items() if q['key'] == key]
    ok = lambda q: q.get('acc2', q['acc']) >= 0.9 and 1.6 <= q['wps'] <= 6.0 and q['tail_db'] < -25
    c.sort(key=lambda fq: (ok(fq[1]), fq[1].get('acc2', fq[1]['acc']), -int(fq[0][-5])), reverse=True)
    return c[0]

def trim(x, q):
    """Energy trim with 20 ms frames; never keep more than 0.25 s after Whisper's last word (drops trailing babble)."""
    fr = int(0.02 * SR); e = np.array([np.sqrt(np.mean(x[i:i+fr]**2)) + 1e-9 for i in range(0, len(x) - fr, fr)])
    db = 20 * np.log10(e / e.max()); on = np.where(db > -38)[0]
    a = max(0, on[0] * fr - int(0.05 * SR)); b = min(len(x), (on[-1] + 1) * fr + int(0.12 * SR))
    b = min(b, int((q['speech'][1] + 0.25) * SR))
    return x[a:b], a / SR

def stretch(x, f):
    if abs(f - 1) < 0.01: return x
    s = parselmouth.Sound(x.astype(np.float64), SR)
    return call(s, 'Lengthen (overlap-add)', 75, 600, f).values[0].astype(np.float32)

out = []; t = 0.0; A = []
INTRO_AFTER = 'r01-09'; INTRO_GAPS = [0.45, 0.12, 0.7, 0]; INTRO = None
lines = TL['lines']
for li, p in enumerate(P):
    L = dict(id=p['id'], mood=p['mood'], new_s=None, chunks=[])
    for k, c in enumerate(p['chunks']):
        f, q = best(f"{p['id']}_{k}")
        x, _ = sf.read(f, dtype='float32')
        x, off = trim(x, q)
        tp = min(1.15, max(min(p['tempo'], 1.06), q['wps'] / TARGET[p['mood']]))
        x = stretch(x, tp)
        words = [dict(w=w['w'], s=t + (w['s'] - off) * tp, e=t + (w['e'] - off) * tp) for w in q['words']]
        if L['new_s'] is None: L['new_s'] = t
        L['chunks'].append(dict(file=f, acc=q['acc'], tempo=round(tp,3), s=t, e=t + len(x) / SR, words=words))
        out.append(x); t += len(x) / SR
        if k < len(p['chunks']) - 1:
            g = (max(1.0, p['gap'] * 1.6) if c['hard'] else p['gap']) * GAPK
            out.append(np.zeros(int(g * SR), np.float32)); t += g
    L['new_e'] = t
    if p['id'] == INTRO_AFTER:
        # brand intro: 0.5 s after the cold open ends, voice chunks timed inside the Intro component
        out.append(np.zeros(int(0.5 * SR), np.float32)); t += 0.5
        INTRO = dict(start=round(t, 3)); it = 0.6; beats = []
        for k, gap in enumerate(INTRO_GAPS):
            f, q = best(f'intro_{k}')
            x, _ = sf.read(f, dtype='float32'); x, off = trim(x, q)
            beats.append(it)
            out.append(np.zeros(int((it - (t - INTRO['start'])) * SR), np.float32)); t = INTRO['start'] + it
            out.append(x); t += len(x) / SR; it = (t - INTRO['start']) + gap
        INTRO.update(nameAt=beats[0], brandAt=round(beats[1], 3), photoAt=round(beats[3], 3), dur=round(t - INTRO['start'] + 1.0, 3))
        out.append(np.zeros(int(1.0 * SR), np.float32)); t += 1.0
        INTRO['end'] = round(t, 3)
        out.append(np.zeros(int(0.25 * SR), np.float32)); t += 0.25
        A.append(L); continue
    if li < len(P) - 1:
        old_gap = lines[li + 1]['s'] - lines[li]['e']
        new_sec = lines[li + 1]['sec'] != lines[li]['sec']
        g = max(p['after'] * GAPK, min(old_gap, 3.5)) if new_sec else max(p['after'] * GAPK, old_gap / 2.2)
    else:
        g = TL['duration'] - lines[-1]['e']
    out.append(np.zeros(int(g * SR), np.float32)); t += g
    A.append(L)
END = t; ENDCARD = dict(start=round(END, 3), dur=14.0)
out.append(np.zeros(int(14.0 * SR), np.float32)); t += 14.0
voice = np.concatenate(out)
sf.write('voice-ai-24k.wav', voice, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voice-ai-24k.wav', '-ar', '48000', '-c:a', 'pcm_s24le', 'voice-ai-raw.wav'], check=True)
json.dump(A, open('assembly.json', 'w'), indent=0)

# ---- picture time map: line bounds + matched words, thinned, speed-limited ----
nn = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
KEY = {'open','sign','yes','legal','impossible','hard','expensive','again','agree','else','heist','different','public','model','safe',
       'window','just','twice','settlement','accident','purpose','rights','live','face','india','found','law','back','whom','taken','nobody'}
pts = []; fixed = set()
for L, l in zip(A, lines):
    pts += [(L['new_s'], l['s']), (L['new_e'] - 0.0, l['e'])]
    fixed |= {round(L['new_s'], 3), round(L['new_e'], 3)}
    ow = [w for w in TL['words'] if l['s'] - 0.05 <= w['s'] <= l['e'] + 0.05]
    nw = [w for c in L['chunks'] for w in c['words']]
    sm = difflib.SequenceMatcher(None, [nn(w['w']) for w in ow], [nn(w['w']) for w in nw], autojunk=False)
    for b in sm.get_matching_blocks():
        for i in range(b.size):
            o, n = ow[b.a + i], nw[b.b + i]
            if L['new_s'] + 0.05 < n['s'] < L['new_e'] - 0.05:
                pts.append((n['s'], o['s']))
                if nn(o['w']) in KEY: fixed.add(round(n['s'], 3))
NEW_DUR = END
pts.append((NEW_DUR, TL['duration'])); fixed.add(round(NEW_DUR, 3))
# intro window: the old picture holds at the cold-open's last frame, then hands over where the story frame is fully in (41.2)
pts = [p for p in pts if not (INTRO['start'] - 0.3 < p[0] < INTRO['end'] + 0.2)]
pts += [(INTRO['start'] - 0.3, 40.0), (INTRO['start'], 40.3), (INTRO['end'], 41.2)]
fixed |= {round(INTRO['start'] - 0.3, 3), round(INTRO['start'], 3), round(INTRO['end'], 3)}
pts.sort()
clean = []
for n, o in pts:
    n, o = round(n, 3), round(o, 3)
    if clean and (n <= clean[-1][0] + 0.05 or o <= clean[-1][1] + 0.01): continue
    if n in fixed or not clean or n - clean[-1][0] >= 0.6: clean.append((n, o))
sp = lambda c: [(c[i+1][1] - c[i][1]) / (c[i+1][0] - c[i][0]) for i in range(len(c) - 1)]
changed = True
while changed:
    changed = False
    for i, x in enumerate(sp(clean)):
        if x < 0.45 or x > 2.4:
            for j in (i + 1, i):
                if 0 < j < len(clean) - 1 and clean[j][0] not in fixed:
                    clean.pop(j); changed = True; break
            if changed: break
if clean[0][0] > 0: clean.insert(0, (0.0, 0.0))
json.dump({'duration': round(END + ENDCARD['dur'], 3), 'points': clean, 'intro': INTRO, 'endcard': ENDCARD}, open('../video/src/warp.json', 'w'))
s = sp(clean)
print('intro', INTRO, 'endcard', ENDCARD)
print(f'voice {NEW_DUR:.1f}s (old {TL["duration"]:.1f}s); {len(clean)} warp points; picture speed min {min(s):.2f} max {max(s):.2f} median {np.median(s):.2f}')
print('extreme:', [(clean[i], round(x, 2)) for i, x in enumerate(s) if x < 0.5 or x > 2.0][:15])

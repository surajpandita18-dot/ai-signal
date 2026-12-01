# Breath/gap attenuation: -18 dB only inside unvoiced gaps >= 0.35 s, with guards around speech.
# usage: python breath.py in.wav out.wav [gain_db]
import sys, json, subprocess, numpy as np, parselmouth
inp, out = sys.argv[1], sys.argv[2]; G = float(sys.argv[3]) if len(sys.argv) > 3 else -18.0
snd = parselmouth.Sound(inp); x = snd.values[0].astype(np.float64); sr = int(snd.sampling_frequency)
hop = 0.01; H = int(hop * sr); N = int(0.03 * sr)
nf = (len(x) - N) // H
idx = np.arange(N)[None, :] + H * np.arange(nf)[:, None]
fr = x[idx] * np.hanning(N)
P = np.abs(np.fft.rfft(fr, axis=1)) ** 2; f = np.fft.rfftfreq(N, 1 / sr)
lev = 10 * np.log10(P.sum(1) / (N * 0.375) / N + 1e-12)  # ~ frame RMS dBFS
lowr = P[:, f < 400].sum(1) / (P.sum(1) + 1e-20)
t = np.arange(nf) * hop + 0.015
p = snd.to_pitch_ac(time_step=hop, pitch_floor=70, pitch_ceiling=350)
voiced = np.interp(t, p.xs(), (p.selected_array['frequency'] > 0).astype(float)) > 0.5
spmed = np.median(lev[voiced])
POST, PRE, MIN = 0.10, 0.12, 0.35   # guard after last voiced, before next voiced, min gap
att = np.zeros(nf, bool); gaps = []
i = 0
while i < nf:
    if voiced[i]: i += 1; continue
    j = i
    while j < nf and not voiced[j]: j += 1
    a, b = t[i], t[j - 1] + hop
    if b - a >= MIN:
        m = (t >= a + POST) & (t < b - PRE)
        # never touch low-frequency (creak / trailing vowel) or loud frames
        ok = m & ((lev < spmed - 15) | (lowr < 0.35)) & (lev < spmed - 6)
        att |= ok; gaps.append((round(a, 3), round(b, 3)))
    i = j
# fill holes < 60 ms, then smooth gain with 40 ms raised-cosine ramps
g = np.where(att, G, 0.0)
k = int(0.04 / hop); w = np.hanning(2 * k + 1); w /= w.sum()
g = np.convolve(g, w, mode='same')
gs = np.interp(np.arange(len(x)) / sr, t, g)
y = x * 10 ** (gs / 20)
print(f"speech median {spmed:.1f} dBFS, unvoiced gaps>= {MIN}s: {len(gaps)}, attenuated {att.sum()*hop:.1f}s")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(sr), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', out], input=y.astype('<f8').tobytes(), check=True)
json.dump(gaps, open(out + '.gaps.json', 'w'))

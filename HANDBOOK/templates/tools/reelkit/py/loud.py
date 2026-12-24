# reelkit loudness, in process (no ffmpeg round trips): ITU-R BS.1770-4 integrated loudness (the same gating ffmpeg's
# ebur128 uses), true peak (4x oversampled), and a look-ahead true-peak limiter. Used by mix (master to -14 LUFS once, so the
# mux never runs loudnorm) and by timeline.assemble (per-line -16 LUFS).
import numpy as np
from scipy.signal import lfilter, resample_poly
from scipy.ndimage import minimum_filter1d

def _kweight(fs):
    """The BS.1770 K-weighting pre-filter and RLB high-pass (biquad coefficients derived for any rate)."""
    # stage 1: high shelf (+4 dB at high frequencies)
    f0, G, Q = 1681.974450955533, 3.999843853973347, 0.7071752369554196
    K = np.tan(np.pi * f0 / fs); Vh = 10 ** (G / 20); Vb = Vh ** 0.4996667741545416
    a0 = 1 + K / Q + K * K
    b1 = [(Vh + Vb * K / Q + K * K) / a0, 2 * (K * K - Vh) / a0, (Vh - Vb * K / Q + K * K) / a0]
    a1 = [1, 2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0]
    # stage 2: RLB high-pass
    f0, Q = 38.13547087602444, 0.5003270373238773
    K = np.tan(np.pi * f0 / fs); a0 = 1 + K / Q + K * K
    b2 = [1, -2, 1]; a2 = [1, 2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0]
    return (b1, a1), (b2, a2)

def lufs(a, fs=48000):
    """Integrated loudness (LUFS) of mono or (n, ch) audio. Clips shorter than 3 s are tiled to 3 s, as the kit always did."""
    a = np.asarray(a, np.float64)
    if a.ndim == 1: a = a[:, None]
    if len(a) < 3 * fs: a = np.tile(a, (int(np.ceil(3 * fs / max(1, len(a)))), 1))[:max(3 * fs, len(a))]
    (b1, a1), (b2, a2) = _kweight(fs)
    y = lfilter(b2, a2, lfilter(b1, a1, a, axis=0), axis=0)
    blk, hop = int(0.4 * fs), int(0.1 * fs)
    n = 1 + (len(y) - blk) // hop
    if n < 1: return -70.0
    c = np.concatenate([np.zeros((1, y.shape[1])), np.cumsum(y * y, axis=0)])   # mean square per 400 ms block, 75 % overlap
    idx = np.arange(n) * hop
    ms = ((c[idx + blk] - c[idx]) / blk).sum(1)                                  # channel weights are 1 (L, R, mono)
    with np.errstate(divide='ignore'):
        L = -0.691 + 10 * np.log10(ms + 1e-20)
    g = ms[L > -70]
    if not len(g): return -70.0
    rel = -0.691 + 10 * np.log10(g.mean()) - 10
    g2 = ms[(L > -70) & (L > rel)]
    return float(-0.691 + 10 * np.log10(g2.mean())) if len(g2) else -70.0

def true_peak_db(a, fs=48000):
    a = np.asarray(a, np.float32)
    if a.ndim == 1: a = a[:, None]
    up = resample_poly(a, 4, 1, axis=0)
    return float(20 * np.log10(np.abs(up).max() + 1e-12))

def limit(a, ceil_db=-1.5, fs=48000, look=0.005, release=0.08):
    """Look-ahead true-peak limiter: the gain at every sample stays at or under what keeps the 4x-oversampled peak under ceil_db.
    The gain is a running minimum over +-look, smoothed by a window of the same half-width (so it never exceeds the need),
    then released with a one-pole of `release` seconds. Returns (audio, number of samples reduced)."""
    a = np.asarray(a, np.float32); mono = a.ndim == 1
    A = a[:, None] if mono else a
    up = np.abs(resample_poly(A, 4, 1, axis=0)).max(1)
    pk = up[:len(A) * 4].reshape(len(A), 4).max(1) if len(up) >= len(A) * 4 else np.pad(up, (0, len(A) * 4 - len(up))).reshape(len(A), 4).max(1)
    c = 10 ** (ceil_db / 20)
    need = np.minimum(1.0, c / np.maximum(pk, 1e-9))
    if need.min() >= 1.0: return a, 0
    L = max(1, int(look * fs))
    g = minimum_filter1d(need, 2 * L + 1)
    w = np.hanning(L + 2)[1:-1]; w /= w.sum()
    g = np.convolve(g, w, 'same')
    g = np.minimum(g, minimum_filter1d(need, L + 1))                   # guard the window edges
    # release: the reduction d = 1 - g decays by at most `release` (one-pole), d_rel[n] = max_k d[n-k] r^k, done with a
    # cumulative max in the log domain (no Python loop over samples)
    d = np.clip(1.0 - g, 0, 1); lr = -1.0 / (release * fs); m = np.arange(len(d))
    with np.errstate(divide='ignore'):
        e = np.maximum.accumulate(np.log(np.maximum(d, 1e-30)) - m * lr)
    g = 1.0 - np.minimum(1.0, np.exp(e + m * lr))
    out = (A * g[:, None]).astype(np.float32)
    return (out[:, 0] if mono else out), int((g < 0.999).sum())

def master(a, target=-14.0, ceil_db=-1.5, fs=48000, log=None):
    """Gain to `target` LUFS, then the true-peak limiter; one correction pass so limiting does not leave it short.
    Returns (audio, report)."""
    a = np.asarray(a, np.float32)
    I0 = lufs(a, fs); g = 10 ** ((target - I0) / 20); y = a * g
    y, n = limit(y, ceil_db, fs)
    I1 = lufs(y, fs)
    if abs(I1 - target) > 0.1:                                         # the limiter took some level: one small make-up
        y = a * g * 10 ** ((target - I1) / 20); y, n = limit(y, ceil_db, fs); I1 = lufs(y, fs)
    rep = {'in_lufs': round(I0, 2), 'gain_db': round(float(20 * np.log10(g)), 2), 'out_lufs': round(I1, 2), 'true_peak_db': round(true_peak_db(y, fs), 2), 'limited_samples': n}
    if log: log(f"   master: {rep['in_lufs']} -> {rep['out_lufs']} LUFS, true peak {rep['true_peak_db']} dBTP ({n} samples limited)")
    return y, rep

# Remove Chatterbox's stray onset sound: a short burst (< 0.3 s) at the very start of a take, followed by a gap
# (>= 0.25 s) before the real speech. Whisper hears it as "Wait," / "Why?" and it throws off word alignment.
# usage (tts venv python): python deblip.py <file-or-dir> [--dry]   (edits wavs in place unless --dry)
import sys, os, glob, numpy as np, soundfile as sf

def blip_cut(a, sr, w=0.02, on=-28, max_blip=0.3, min_gap=0.25, pad=0.05):
    n = int(w * sr)
    db = np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + n] ** 2)) + 1e-9) for i in range(0, len(a) - n, n)])
    loud = db > on
    if not loud.any(): return 0
    i = int(np.argmax(loud))                      # first sound
    j = i
    while j < len(loud) and loud[j]: j += 1       # end of first sound
    k = j
    while k < len(loud) and not loud[k]: k += 1   # start of next sound
    if (j - i) * w < max_blip and (k - j) * w >= min_gap and k < len(loud):
        return max(0, int((k * w - pad) * sr))
    return 0

if __name__ == '__main__':
    p = sys.argv[1]; dry = '--dry' in sys.argv
    files = sorted(glob.glob(f'{p}/*.wav')) if os.path.isdir(p) else [p]
    for f in files:
        a, sr = sf.read(f, dtype='float32')
        c = blip_cut(a, sr)
        if c:
            print(f'{os.path.basename(f)}: cut {c / sr:.2f} s stray onset' + (' (dry)' if dry else ''))
            if not dry: sf.write(f, a[c:], sr)

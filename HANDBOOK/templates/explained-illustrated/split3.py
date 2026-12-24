"""split3.py <triptych.png> <keyL> <keyM> <keyR> [fx_L fx_M fx_R]: cut a 3-panel landscape comic into three 9:16 shots.
Finds the two gutters (darkest/most uniform vertical bands near 1/3 and 2/3), trims each panel inside its border,
centre-crops to 9:16 at horizontal focus fx (0..1, default .5), Lanczos-upscales to 1620x2880 with a light unsharp,
writes assets/img/<key>.png + .jpg."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
src = sys.argv[1]; keys = sys.argv[2:5]; fxs = [float(x) for x in sys.argv[5:8]] or [.5, .5, .5]
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(float); H, W = a.shape[:2]
lum = a.mean(2); col = lum.mean(0); std = lum.std(0)
score = col + std * 0.5                                    # gutters: dark (or very uniform) columns
def find(c):
    lo, hi = int(W * (c - .08)), int(W * (c + .08)); x = lo + int(np.argmin(score[lo:hi])); return x
g1, g2 = find(1 / 3), find(2 / 3)
def edges(x):   # widen the gutter while the columns stay gutter-like
    t = score[x] + 18; l = x; r = x
    while l > 0 and score[l - 1] < t: l -= 1
    while r < W - 1 and score[r + 1] < t: r += 1
    return l, r
(l1, r1), (l2, r2) = edges(g1), edges(g2)
panels = [(0, l1), (r1 + 1, l2), (r2 + 1, W)]
def trim_rows(x0, x1):     # drop a dark border top/bottom if any
    rows = lum[:, x0:x1].mean(1); t = 0; b = H
    while t < H // 10 and rows[t] < 5: t += 1
    while b > H - H // 10 and rows[b - 1] < 5: b -= 1
    return t, b
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'img')
for k, (x0, x1), fx in zip(keys, panels, fxs):
    pad = max(4, (x1 - x0) // 120); x0 += pad; x1 -= pad
    t, b = trim_rows(x0, x1); t += pad; b -= pad
    pw, ph = x1 - x0, b - t
    if pw / ph > 9 / 16: cw, ch = int(ph * 9 / 16), ph
    else: cw, ch = pw, int(pw * 16 / 9)
    cx = x0 + fx * pw; xa = int(min(max(cx - cw / 2, x0), x1 - cw)); ya = t + (ph - ch) // 2
    p = im.crop((xa, ya, xa + cw, ya + ch)).resize((1620, 2880), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 50, 2))
    p.save(f'{out}/{k}.png'); p.save(f'{out}/{k}.jpg', quality=92)
    print(k, 'panel', (x0, x1), 'crop', (xa, ya, cw, ch), f'upscale x{1620 / cw:.2f}')
print('gutters', (l1, r1), (l2, r2), 'of', W)

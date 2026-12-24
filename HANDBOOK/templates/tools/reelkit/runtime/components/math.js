// KaTeX-style serif formula strip with swap, and a static formula.
import { seg, eo, col, mathText, text, font } from '../core.js';

// swaps: [{at, tex, src}] (scene-local times; tex null = empty). The new formula rises 8 px and cross-fades over `swap` s.
// hide: [[a, b], ...] windows where the strip is hidden (e.g. under a push-in).
export function strip(t, p, R) {
  const { ctx, S } = R, sw = p.swaps || []; if (!sw.length) return;
  if ((p.hide || []).some(([a, b]) => t >= a && t < b)) return;
  let cur = -1; for (let k = 0; k < sw.length; k++) if (t >= sw[k].at) cur = k;
  if (cur < 0) cur = 0;
  const swap = p.swap ?? 6 / 30, k = t < sw[cur].at ? 1 : seg(t, sw[cur].at, sw[cur].at + swap), prev = cur - 1;
  const x = p.x ?? 492, y = p.y ?? 380, sz = p.size ?? 88, c = col(S, p.color || 'white');
  const one = (e, a, dy) => {
    if (!e || !e.tex || a <= 0.003) return;
    const L = mathText(ctx, S, e.tex, x, y + dy, sz, { maxW: p.maxW ?? 792, alpha: a, glow: p.glow ?? 10, color: c });
    R.key(L.x0, y + dy - L.a, L.w, L.a + L.d, e.tex, L.sz);
    if (e.src) { const sy = Math.max(y + 52, y + L.d + 34) + dy; text(ctx, e.src, x, sy, { font: font(S, p.srcRole || 'math', p.srcSize ?? 28), color: col(S, 'grey'), alpha: a }); R.key(x - 200, sy - 24, 400, 30, e.src, p.srcSize ?? 28); }
  };
  if (prev >= 0 && k < 1) one(sw[prev], 1 - k, 0);
  one(sw[cur], prev >= 0 ? k : 1, (1 - eo(k)) * 8);
}
// one formula: {tex, x, y, size, align: c|l|r, color, glow, maxW}
export function formula(t, p, R) {
  const { ctx, S } = R;
  const L = mathText(ctx, S, p.tex, p.x ?? 492, p.y ?? 380, p.size ?? 80, { align: p.align, color: col(S, p.color || 'white'), glow: p.glow ?? 10, maxW: p.maxW });
  R.key(L.x0, (p.y ?? 380) - L.a, L.w, L.a + L.d, p.tex, L.sz);
}

// sim: code-run simulations in the @simulateitnow look (white panel, flat coloured dots, one continuous take).
// sim.collapse: model collapse. Dots = things people say (blue common, red rare). Each generation is fitted to the last
// and resampled towards the mean; rare (red) dots die first. Every position is a pure function of t (seeded RNG).
// params: box [x,y,w,h] panel; gens [t1..t10] start time of each generation; dur (0.7); pulses [t] red rings;
//         ghost [t] moments the gen-0 ghost flashes; n (200), red (28), c (0.78), noise (0.03), seed; hud true|false
import { TAU, clamp, lerp, eio, rgba, text, font, col } from '../core.js';

function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function gauss(r) { const u = Math.max(1e-9, r()), v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(TAU * v); }

const CACHE = {};
function build(p) {
  const key = JSON.stringify([p.n, p.red, p.c, p.noise, p.seed, p.kills]);
  if (CACHE[key]) return CACHE[key];
  const r = rng(p.seed ?? 7), n = p.n ?? 200, nr = p.red ?? 28, c = p.c ?? 0.78, sn = p.noise ?? 0.03;
  const kills = p.kills || [1, 2, 2, 3, 9, 8, 2, 1, 0, 0];
  const C = [[-0.38, -0.25], [0.34, -0.05], [-0.02, 0.38]];
  const G = [[]];
  for (let i = 0; i < n; i++) {
    if (i < nr) { const a = r() * TAU, rr = 0.72 + r() * 0.22; G[0].push({ x: Math.cos(a) * rr, y: Math.sin(a) * rr * 0.92, red: true }); }
    else { const k = C[i % 3]; G[0].push({ x: k[0] + gauss(r) * 0.2, y: k[1] + gauss(r) * 0.18, red: false }); }
  }
  for (let g = 0; g < 10; g++) {
    const P = G[g]; let mx = 0, my = 0; for (const d of P) { mx += d.x; my += d.y; } mx /= n; my /= n;
    // red dots farthest from the mean die first
    const reds = P.map((d, i) => [d, i]).filter(([d]) => d.red).sort((a, b) => Math.hypot(b[0].x - mx, b[0].y - my) - Math.hypot(a[0].x - mx, a[0].y - my));
    const die = new Set(reds.slice(0, kills[g] || 0).map(([, i]) => i));
    G.push(P.map((d, i) => die.has(i)
      ? { x: mx + gauss(r) * 0.06, y: my + gauss(r) * 0.06, red: false, born: true }
      : { x: mx + c * (d.x - mx) + gauss(r) * sn, y: my + c * (d.y - my) + gauss(r) * sn, red: d.red }));
  }
  const sd = G.map(P => { let mx = 0, my = 0; for (const d of P) { mx += d.x; my += d.y; } mx /= n; my /= n; let v = 0; for (const d of P) v += (d.x - mx) ** 2 + (d.y - my) ** 2; return { mx, my, sd: Math.sqrt(v / n) }; });
  return (CACHE[key] = { G, sd });
}

export function collapse(t, p, R) {
  const { ctx, S } = R, [bx, by, bw, bh] = p.box || [40, 410, 1000, 700], gens = p.gens || [], dur = p.dur ?? 0.7;
  const { G, sd } = build(p), n = G[0].length;
  // which generation are we in, and how far through its transition
  let g = 0, k = 1; for (let i = 0; i < gens.length; i++) { if (t >= gens[i]) { g = i + 1; k = clamp((t - gens[i]) / dur); } }
  const A = G[Math.max(0, g - 1)], B = G[g], e = eio(k), cx = bx + bw / 2, cy = by + bh / 2, sx = bw * 0.46, sy = bh * 0.46;
  const X = u => cx + u * sx, Y = v => cy + v * sy, wob = p.wobble ?? 0.012;
  const WX = i => Math.sin(t * 1.9 + i * 1.7) * wob + Math.sin(t * 0.7 + i * 0.37) * wob * 0.6, WY = i => Math.cos(t * 1.6 + i * 2.3) * wob + Math.cos(t * 0.9 + i * 0.53) * wob * 0.6;
  // panel
  ctx.save(); ctx.fillStyle = p.paper || '#F4F3EF'; ctx.beginPath(); ctx.roundRect(bx, by, bw, bh, 18); ctx.fill(); ctx.clip();
  const zoom = lerp(1, p.zoom ?? 1.06, clamp(t / (p.zoomDur ?? 36)));
  ctx.translate(cx, cy); ctx.scale(zoom, zoom); ctx.translate(-cx, -cy);
  // faint grid
  ctx.strokeStyle = 'rgba(0,0,0,0.05)'; ctx.lineWidth = 2;
  for (let x = bx; x <= bx + bw; x += 50) { ctx.beginPath(); ctx.moveTo(x, by); ctx.lineTo(x, by + bh); ctx.stroke(); }
  for (let y = by; y <= by + bh; y += 50) { ctx.beginPath(); ctx.moveTo(bx, y); ctx.lineTo(bx + bw, y); ctx.stroke(); }
  // ghost of generation 0 (what was there)
  let ga = g > 0 ? 0.13 : 0; for (const tg of p.ghost || []) ga = Math.max(ga, (p.ghostA ?? 0.6) * clamp(1.6 - Math.abs(t - tg - 1.4) / 1.0) * (g > 0 ? 1 : 0));
  if (ga > 0) for (const d of G[0]) { ctx.globalAlpha = ga; ctx.fillStyle = d.red ? '#E5484D' : '#9AA3B5'; ctx.beginPath(); ctx.arc(X(d.x), Y(d.y), 8, 0, TAU); ctx.fill(); if (ga > 0.2) { ctx.strokeStyle = d.red ? '#E5484D' : '#5B6270'; ctx.lineWidth = 2; ctx.stroke(); } }
  ctx.globalAlpha = 1;
  // fitted spread: dashed ellipse that shrinks with each generation
  const s0 = sd[Math.max(0, g - 1)], s1 = sd[g], ss = lerp(s0.sd, s1.sd, e), mx = lerp(s0.mx, s1.mx, e), my = lerp(s0.my, s1.my, e);
  if (t >= (gens[0] ?? 1e9) - 0.3) { ctx.save(); ctx.setLineDash([14, 12]); ctx.strokeStyle = 'rgba(47,107,255,0.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(X(mx), Y(my), ss * 1.9 * sx, ss * 1.9 * sy, 0, 0, TAU); ctx.stroke(); ctx.restore(); }
  // red attention rings
  let ring = 0, rk = 0; for (const tp of p.pulses || []) { const q = (t - tp) / 1.6; if (q >= 0 && q <= 1) { ring = 1; rk = q; } }
  for (let i = 0; i < n; i++) {
    const a = A[i], b = B[i], born = b.born && g > 0;
    if (born) {
      // the dying red dot shrinks where it stood, a new blue dot grows near the centre
      const kd = clamp(1 - e * 1.6); if (kd > 0) { ctx.fillStyle = '#E5484D'; ctx.globalAlpha = kd; ctx.beginPath(); ctx.arc(X(a.x), Y(a.y), 11 * (0.4 + 0.6 * kd) + (1 - kd) * 10, 0, TAU); ctx.fill(); ctx.globalAlpha = 1; }
      const kb = clamp((e - 0.4) / 0.6); if (kb > 0) { ctx.fillStyle = '#2F6BFF'; ctx.beginPath(); ctx.arc(X(b.x), Y(b.y), 10 * kb, 0, TAU); ctx.fill(); }
      continue;
    }
    const x = X(lerp(a.x, b.x, e) + WX(i)), y = Y(lerp(a.y, b.y, e) + WY(i));
    ctx.fillStyle = b.red ? '#E5484D' : '#2F6BFF'; ctx.beginPath(); ctx.arc(x, y, b.red ? 11 : 10, 0, TAU); ctx.fill();
    if (b.red && ring) { ctx.strokeStyle = rgba('#E5484D', 0.85 * (1 - rk)); ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(x, y, 14 + rk * 26, 0, TAU); ctx.stroke(); }
  }
  ctx.restore();
  // progress bar under the panel (decor only)
  const prog = g === 0 ? 0 : (g - 1 + e) / 10;
  ctx.save(); ctx.fillStyle = 'rgba(255,255,255,0.14)'; ctx.fillRect(bx, by + bh + 18, bw, 8); ctx.fillStyle = col(S, p.bar || '#3CCFB4'); ctx.fillRect(bx, by + bh + 18, bw * prog, 8); ctx.restore();
  if (p.hud === false) return;
  ctx.save(); ctx.fillStyle = rgba(p.paper || '#F4F3EF', 0.92); ctx.beginPath(); ctx.roundRect(bx + 14, by + 14, 330, 56, 10); ctx.fill(); ctx.beginPath(); ctx.roundRect(600, by + 14, 276, 104, 10); ctx.fill(); ctx.restore();
  // HUD inside the panel: generation (left), rare ideas + variety (right, x <= 860)
  const gi = g === 0 ? 0 : (k < 0.5 ? g - 1 : g), sz = p.hudSize ?? 34;
  const genTxt = gi === 0 ? 'GEN 0 · HUMAN' : `GEN ${gi} · AI`;
  let w = text(ctx, genTxt, bx + 28, by + 54, { font: font(S, 'title', sz), color: '#14161B', align: 'left' }); R.key(bx + 28, by + 54 - sz * 0.75, w, sz * 0.95, genTxt, sz);
  const reds = (gi === 0 ? G[0] : G[gi]).filter(d => d.red).length, vr = Math.round(100 * sd[gi].sd / sd[0].sd);
  const r1 = `RARE: ${reds}`, r2 = `VARIETY: ${vr}%`;
  w = text(ctx, r1, 860, by + 54, { font: font(S, 'title', sz), color: '#E5484D', align: 'right' }); R.key(860 - w, by + 54 - sz * 0.75, w, sz * 0.95, r1, sz);
  w = text(ctx, r2, 860, by + 54 + sz * 1.2, { font: font(S, "title", sz * 0.86), color: '#14161B', align: 'right' }); R.key(860 - w, by + 54 + sz * 1.2 - sz * 0.6, w, sz * 0.82, r2, sz * 0.86);
}

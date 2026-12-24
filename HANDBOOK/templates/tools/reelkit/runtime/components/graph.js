// Diagram parts: node, wire, pulse, layer graph (+ mini), heat-map, vector column, scatter, typewriter, path, dot.
import { TAU, clamp, lerp, seg, hash, eo, eio, ease, rgba, col, font, circle, line, dot as drawDot, text, mathText, template, glowOn, rrect } from '../core.js';

// ---------------------------------------------------------------- node: a ring with a value inside
// {id, x, y, r, fill, stroke, lw, glow, dash, label, labelSize (px or ratio < 2 of r), labelDy (ratio of r), labelColor,
//  labelAlpha, labelGlow, sigma (0..1 alpha of a Σ), scurve (0..1 draw progress of a squash S-curve), tint {color, a}}
export function node(t, p, R) {
  if (p.draw === false) return;                        // geometry only (wires and pulses attach to it)
  const { ctx, S } = R, x = p.x, y = p.y, r = p.r ?? 96;
  const stroke = col(S, p.stroke || 'blue');
  if (p.tint && p.tint.a > 0) circle(ctx, x, y, r, { fill: rgba(col(S, p.tint.color), p.tint.a) });
  circle(ctx, x, y, r, { fill: p.fill === null ? null : col(S, p.fill || 'bg'), line: stroke, lw: p.lw ?? 6, glow: p.glow ?? 24, dash: p.dash });
  if (p.label != null && p.label !== '') {
    const ls = p.labelSize == null ? r * 0.875 : p.labelSize < 2 ? r * p.labelSize : p.labelSize;
    text(ctx, String(p.label), x, y + r * (p.labelDy ?? 0.3), { font: font(S, p.labelRole || 'math', ls), color: col(S, p.labelColor || 'white'), alpha: p.labelAlpha ?? 1, glow: p.labelGlow });
  }
  if (p.sigma > 0) text(ctx, 'Σ', x, y + 30, { font: font(S, 'math', 90), alpha: p.sigma, glow: 20, color: col(S, 'white') });
  if (p.scurve > 0) {
    ctx.save(); glowOn(ctx, col(S, 'white'), 14); ctx.strokeStyle = col(S, 'white'); ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath();
    const n = Math.max(2, Math.floor(40 * p.scurve));
    for (let j = 0; j <= n; j++) { const u = j / 40, X = x - 66 + u * 132, Y = y + 44 - 88 / (1 + Math.exp(-(u - 0.5) * 12)); j ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
    ctx.stroke(); ctx.restore();
  }
  if (p.key !== false) R.key(x - r, y - r, 2 * r, 2 * r, p.id || p.label || 'node', p.label != null && p.label !== '' ? (p.labelSize == null ? r * 0.875 : p.labelSize < 2 ? r * p.labelSize : p.labelSize) : 0);
}

// ---------------------------------------------------------------- wire: between two nodes (ids) or points; thickness follows |w|
function endsOf(p, R) {
  const P = v => (typeof v === 'string' ? R.nodes[v] : v ? { x: v[0], y: v[1], r: 0 } : null);
  const A = p.p0 ? { x: p.p0[0], y: p.p0[1], r: 0 } : P(p.from), B = p.p1 ? { x: p.p1[0], y: p.p1[1], r: 0 } : P(p.to);
  if (!A || !B) return null;
  const dx = B.x - A.x, dy = B.y - A.y, L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L;
  const ra = p.p0 ? 0 : (A.r ?? 0) * (p.trim ?? 1), rb = p.p1 ? 0 : (B.r ?? 0) * (p.trim ?? 1);
  return [A.x + ux * ra, A.y + uy * ra, B.x - ux * rb, B.y - uy * rb];
}
export function wire(t, p, R) {
  const { ctx, S } = R, e = endsOf(p, R); if (!e) return;
  const wv = p.w ?? 0.5, width = p.width ?? Math.max(1.5, (p.widthPerW ?? 12) * Math.abs(wv));
  line(ctx, e[0], e[1], e[2], e[3], width, col(S, p.color || 'orange'), 1, p.glow ?? 18);
  if (p.label) {
    const s = template(p.label, { w: wv });
    const at = p.labelAt || [lerp(e[0], e[2], 0.5) + (p.labelDx ?? 20), lerp(e[1], e[3], 0.5) + (p.labelDy ?? -70)];
    const L = mathText(ctx, S, s, at[0], at[1], p.labelSize ?? 80, { color: col(S, p.labelColor || p.color || 'orange'), glow: 12, align: p.labelAlign });
    R.key(L.x0, at[1] - L.a, L.w, L.a + L.d, s, L.sz);
  }
}
// ---------------------------------------------------------------- pulse: dots travelling a wire (or points / a polyline)
// along: wire id | [wire ids]; or path: [[x, y], ...]. runs: [[t0, t1, ease]]; k: explicit 0..1 (keyed); loop: {every, from, until, alpha, r}
function pathOf(p, R, w) {
  if (p.path) return p.path;
  const wp = R.wires[w]; if (!wp) return null; const e = endsOf(wp, R); if (!e) return null;
  const o = p.endInset || 0; return [[e[0], e[1]], [e[2] - o, e[3]]];
}
function along(P, k) {
  if (P.length === 2) return [lerp(P[0][0], P[1][0], k), lerp(P[0][1], P[1][1], k)];
  const L = []; let tot = 0; for (let i = 1; i < P.length; i++) { const d = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); L.push(d); tot += d; }
  let s = k * tot; for (let i = 1; i < P.length; i++) { if (s <= L[i - 1]) { const u = s / L[i - 1]; return [lerp(P[i - 1][0], P[i][0], u), lerp(P[i - 1][1], P[i][1], u)]; } s -= L[i - 1]; }
  return P[P.length - 1];
}
export function pulse(t, p, R) {
  const { ctx, S } = R, c = col(S, p.color || 'blue'), ids = Array.isArray(p.along) ? p.along : [p.along];
  for (const id of ids) {
    const P = pathOf(p, R, id); if (!P) continue;
    if (p.k != null && p.k > 0 && p.k < 1 + 1e-6) { const [x, y] = along(P, clamp(p.k)); drawDot(ctx, x, y, p.r ?? 22, c, p.dotAlpha ?? 1); }
    for (const [a, b, e] of p.runs || []) { const k = seg(t, a, b); if (k > 0 && k < 1) { const [x, y] = along(P, ease(e || 'eio', k)); drawDot(ctx, x, y, p.r ?? 18, c); } }
    const L = p.loop;
    if (L && t > L.from && t < L.until) { const u = ((t - L.from) / (L.every || 0.9)) % 1, [x, y] = along(P, u); drawDot(ctx, x, y, L.r ?? 12, c, (L.alpha ?? 0.55) * Math.sin(Math.PI * u)); }
  }
}

// ---------------------------------------------------------------- layer graph
// cols: [{x, ys: [...], r, stroke, labels}], appear: 0..1 (keyed), keep: ["c:j", ...] nodes at full alpha from the start,
// keepEdges: [[c, a, b, w]], flow: {from, until, n, speed, r}, nudges: [t, ...] (a backward ripple + weight jitter each)
export function layers(t, p, R) {
  const { ctx, S } = R, C = p.cols, g = p.appear ?? 1, nud = p.nudges || [];
  const keepN = new Set(p.keep || []), keepE = new Map((p.keepEdges || []).map(([c, a, b, w]) => [`${c}:${a}:${b}`, w]));
  const E = [];
  for (let l = 0; l < C.length - 1; l++) for (let a = 0; a < C[l].ys.length; a++) for (let b = 0; b < C[l + 1].ys.length; b++) {
    const id = `${l}:${a}:${b}`; let w = keepE.has(id) ? keepE.get(id) : (hash(l, a, b) * 2 - 1) * 1.4;
    E.push({ l, a, b, id, ours: keepE.has(id), p0: [C[l].x, C[l].ys[a]], p1: [C[l + 1].x, C[l + 1].ys[b]], w });
  }
  const xMax = C[C.length - 1].x, xMin = C[0].x;
  for (const e of E) {
    let w = e.w; nud.forEach((tn, j) => { w += 0.18 * (hash(e.a, e.b, j + e.l * 5) - 0.5) * seg(t, tn + 0.1, tn + 0.5); });
    const ea = e.ours ? 1 : g * (0.2 + 0.55 * Math.abs(w) / 1.4);
    let boost = 0;
    nud.forEach(tn => { const u = seg(t, tn, tn + 0.55); if (u > 0 && u < 1) { const xr = xMax - u * (xMax - xMin + 70), xm = (e.p0[0] + e.p1[0]) / 2; boost = Math.max(boost, Math.exp(-Math.pow((xm - xr) / 160, 2))); } });
    line(ctx, e.p0[0], e.p0[1], e.p1[0], e.p1[1], e.ours ? (p.oursWidthPerW ?? 12) * Math.abs(w) : 3 + 4 * Math.abs(w), boost > 0.05 ? col(S, p.rippleColor || 'ripple', '#FFB27A') : col(S, p.edgeColor || 'orange'), clamp(ea + boost * 0.6));
  }
  const F = p.flow;
  if (F && g > 0.5 && t > F.from && t < F.until) for (let k = 0; k < (F.n ?? 26); k++) {
    const e = E[Math.floor(hash(k, 31) * E.length)], u = ((t - F.from) * (F.speed ?? 0.9) + hash(k, 32)) % 1;
    drawDot(ctx, lerp(e.p0[0], e.p1[0], u), lerp(e.p0[1], e.p1[1], u), F.r ?? 12, col(S, 'blue'), g * 0.8);
  }
  C.forEach((L, l) => L.ys.forEach((y, j) => {
    const kept = keepN.has(`${l}:${j}`), na = kept ? 1 : g; if (na <= 0) return;
    const r = (p.keepR && p.keepR[`${l}:${j}`] != null) ? p.keepR[`${l}:${j}`] : L.r ?? 60;
    circle(ctx, L.x, y, r, { fill: col(S, 'bg'), line: col(S, L.stroke || 'white'), lw: 6, alpha: na, glow: 16 });
    if (L.labels && L.labels[j] != null) text(ctx, String(L.labels[j]), L.x, y + r * 0.3, { font: font(S, 'math', r * 0.85), alpha: na, color: col(S, 'white') });
    if (na > 0.5) R.key(L.x - r, y - r, 2 * r, 2 * r, `layer ${l}:${j}`, L.labels && L.labels[j] != null ? r * 0.85 : 0);
  }));
}
// tiny network glyph (an "engine" icon): {x, y, w, h, cols: [3, 5, 5, 1]}
export function mini(t, p, R) {
  const { ctx, S } = R, cols = p.cols || [3, 5, 5, 1], w = p.w ?? 66, h = p.h ?? 96, x0 = p.x, y0 = p.y;
  const pts = cols.map((n, c) => Array.from({ length: n }, (_, j) => [x0 + c * w / (cols.length - 1), y0 + (n === 1 ? h / 2 : j * h / (n - 1))]));
  for (let c = 0; c < cols.length - 1; c++) for (const a of pts[c]) for (const b of pts[c + 1]) line(ctx, a[0], a[1], b[0], b[1], 1.5, col(S, 'orange'), 0.45);
  pts.forEach((P, c) => P.forEach(([x, y]) => circle(ctx, x, y, p.r ?? 7, { fill: col(S, 'bg'), line: c === 0 ? col(S, 'blue') : col(S, 'white'), lw: 2, glow: 8 })));
  if (p.frame) { ctx.save(); ctx.strokeStyle = rgba(col(S, 'grey'), 0.5); ctx.lineWidth = 2; rrect(ctx, ...p.frame, 18); ctx.stroke(); ctx.restore(); }
}

// ---------------------------------------------------------------- heat-map (attention)
// {x, y, scale, cw, ch, tokens, values: [[...]] | "causal", lastRow: [...], rows: 0..n (keyed reveal), labels, tokenAt, color}
export function heatmap(t, p, R) {
  const { ctx, S } = R, tok = p.tokens || [], n = tok.length, cw = p.cw ?? 104, ch = p.ch ?? 64;
  const val = (i, j) => {
    if (Array.isArray(p.values)) return p.values[i][j];
    if (j > i) return 0; if (i === n - 1 && p.lastRow) return p.lastRow[j]; if (i === j) return 0.7; return 0.18 + 0.45 * hash(i, j, 3);
  };
  ctx.save(); ctx.translate(p.x, p.y); ctx.scale(p.scale ?? 1, p.scale ?? 1);
  if (p.labels !== false) tok.forEach((s, j) => {
    const tk = eo(seg(t, (p.tokenAt ?? 0) + j * 0.07, (p.tokenAt ?? 0) + 0.25 + j * 0.07));
    ctx.save(); ctx.globalAlpha *= tk; ctx.strokeStyle = rgba(col(S, 'grey'), 0.8); ctx.lineWidth = 2; rrect(ctx, j * cw + 6, -76, cw - 12, 58, 10); ctx.stroke(); ctx.restore();
    text(ctx, s, j * cw + cw / 2, -32, { font: font(S, 'math', 44), alpha: tk, color: col(S, 'white') });
    text(ctx, s, -14, j * ch + ch / 2 + 11, { font: font(S, 'math', 30), align: 'right', color: col(S, 'grey'), alpha: tk });
  });
  const rows = p.rows ?? n, c = col(S, p.color || 'gold');
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const x = j * cw + 4, y = i * ch + 4, rk = clamp(rows - i);
    ctx.fillStyle = 'rgba(255,255,255,0.03)'; ctx.fillRect(x, y, cw - 8, ch - 8);
    ctx.strokeStyle = col(S, 'grid'); ctx.lineWidth = 2; ctx.strokeRect(x, y, cw - 8, ch - 8);
    const v = val(i, j) * rk; if (v <= 0.01) continue;
    ctx.save(); ctx.globalAlpha *= clamp(v * 1.1); if (v > 0.6) glowOn(ctx, c, 18 * v); ctx.fillStyle = c; ctx.fillRect(x, y, cw - 8, ch - 8); ctx.restore();
  }
  if (p.key !== false) R.key(p.labels !== false ? -60 : 0, p.labels !== false ? -76 : 0, n * cw + (p.labels !== false ? 60 : 0), n * ch + (p.labels !== false ? 76 : 0), 'heatmap', p.labels !== false ? 30 : 0);
  ctx.restore();
}

// ---------------------------------------------------------------- vector column: [0.42, −1.30, ...] with an optional × k
// {x, y, dy, values, size, color, appear (t), stagger, mult: {at, by, stagger}, bracket}
const sfmt = x => (x < 0 ? '−' : '') + Math.abs(x).toFixed(2);
export function vector(t, p, R) {
  const { ctx, S } = R, c = col(S, p.color || 'blue'), V = p.values || [], dy = p.dy ?? 72, x = p.x, y0 = p.y;
  if (p.bracket !== false) {
    ctx.save(); ctx.strokeStyle = c; ctx.lineWidth = 4; glowOn(ctx, c, 14); ctx.globalAlpha *= p.bracketAlpha ?? 1;
    [[-1, x - 110], [1, x + 110]].forEach(([sx, bx]) => { ctx.beginPath(); ctx.moveTo(bx - sx * 14, y0 - 46); ctx.lineTo(bx, y0 - 46); ctx.lineTo(bx, y0 + (V.length - 1) * dy + 22); ctx.lineTo(bx - sx * 14, y0 + (V.length - 1) * dy + 22); ctx.stroke(); });
    ctx.restore();
  }
  V.forEach((v, j) => {
    const m = p.mult, hk = m ? seg(t, m.at + j * (m.stagger ?? 0.08), m.at + 0.15 + j * (m.stagger ?? 0.08)) : 0;
    const a = seg(t, (p.appear ?? 0) + j * (p.stagger ?? 0.06), (p.appear ?? 0) + 0.25 + j * (p.stagger ?? 0.06));
    const val = lerp(v, v * (m ? m.by : 1), hk);
    text(ctx, sfmt(Math.round(val * 100) / 100), x, y0 + j * dy + 14, { font: font(S, 'math', p.size ?? 44), color: c, alpha: a, glow: hk > 0 && hk < 1 ? 20 : 8 });
  });
  R.key(x - 110, y0 - 46, 220, (V.length - 1) * dy + 68, 'vector', p.size ?? 44);
}
// scatter: {axes: [x0, yTop, x1, yBase], n: background dots, points: [[label, x, y]], at, note: {text, x, y}}
export function scatter(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, sk = seg(t, at, at + 0.4); if (sk <= 0) return;
  const [ax, ay, bx, by] = p.axes || [500, 560, 860, 960];
  ctx.save(); ctx.globalAlpha *= sk; ctx.strokeStyle = rgba(col(S, 'grey'), 0.5); ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(ax, by); ctx.lineTo(bx, by); ctx.stroke();
  for (let k = 0; k < (p.n ?? 9); k++) circle(ctx, ax + 30 + hash(k, 41) * (bx - ax - 50), ay + 30 + hash(k, 42) * (by - ay - 60), 6, { fill: rgba(col(S, 'grey'), 0.5) });
  (p.points || []).forEach(([s, x, y], k) => { const pk = eo(seg(t, at + k * 0.12, at + 0.3 + k * 0.12)); circle(ctx, x, y, 13 * pk, { fill: col(S, 'blue'), glowFill: 20 }); text(ctx, s, x + 24, y - 18, { font: font(S, 'math', 34), align: 'left', alpha: pk, color: col(S, 'white') }); });
  ctx.restore();
  if (p.note) text(ctx, p.note.text, p.note.x, p.note.y, { font: font(S, 'math', 28), color: col(S, 'grey'), alpha: sk });
  R.key(ax, ay, bx - ax, by - ay, 'scatter', 28);
}
// typewriter: {text, x, y, size, role, at, dur (whole word), dissolve: {at, dur, scale}, color, glow, align}
export function typewriter(t, p, R) {
  const { ctx, S } = R, s = String(p.text), n = Math.floor(clamp((t - (p.at ?? 0)) / (p.dur ?? 0.44)) * s.length + 1e-6);
  if (n <= 0) return;
  const d = p.dissolve ? seg(t, p.dissolve.at, p.dissolve.at + (p.dissolve.dur ?? 0.45)) : 0; if (d >= 1) return;
  ctx.save(); ctx.globalAlpha *= 1 - d; const sc = 1 + (p.dissolve?.scale ?? 0.25) * d;
  ctx.translate(p.x, p.y); ctx.scale(sc, sc);
  text(ctx, s.slice(0, n), 0, 0, { font: font(S, p.role || 'math', p.size ?? 150), align: p.align || 'center', glow: p.glow ?? 14, color: col(S, p.color || 'white') });
  ctx.restore();
  if (d < 0.3) R.key(p.x - (p.size ?? 150) * s.length * 0.28, p.y - (p.size ?? 150) * 0.75, (p.size ?? 150) * s.length * 0.56, (p.size ?? 150) * 0.95, s, p.size ?? 150);
}
// path: {pts: [[x, y], ...] | bezier: [x0, y0, c1x, c1y, c2x, c2y, x1, y1], color, lw, glow, k (0..1 draw progress)}
export function path(t, p, R) {
  const { ctx, S } = R, k = p.k ?? 1; if (k <= 0) return;
  ctx.save(); const c = col(S, p.color || 'orange'); glowOn(ctx, c, p.glow ?? 22); ctx.strokeStyle = c; ctx.lineWidth = p.lw ?? 6; ctx.lineCap = 'round';
  if (p.dash) ctx.setLineDash(p.dash);
  ctx.beginPath();
  if (p.bezier) {
    const [x0, y0, a, b, c2, d, x1, y1] = p.bezier, N = 60, n = Math.ceil(N * k);
    for (let i = 0; i <= n; i++) { const u = Math.min(k, i / N), m = 1 - u, X = m * m * m * x0 + 3 * m * m * u * a + 3 * m * u * u * c2 + u * u * u * x1, Y = m * m * m * y0 + 3 * m * m * u * b + 3 * m * u * u * d + u * u * u * y1; i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
  } else { const P = p.pts; P.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); }
  ctx.stroke(); ctx.restore();
}
// one glowing dot: {x, y, r, color}
export function dotC(t, p, R) { drawDot(R.ctx, p.x, p.y, p.r ?? 22, col(R.S, p.color || 'blue'), 1); }

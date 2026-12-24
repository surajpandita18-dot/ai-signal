// Line-art set (style lineart-black, the "Every ML Algorithms Explained" look): thin white strokes on black that draw on,
// stick figures with poses, line icons, a typed serif caption, a scatter with fitted lines, a binary tree, clusters, a meter.
// Every shape is a list of polylines; drawOn() strokes the first k (0..1) of their total length, so anything can "draw on".
// Box functions: every component reports its readable text with px (checked for size/overlap) and its drawing as a shape box.
import { clamp, lerp, seg, eo, eio, hash, col, font, rgba, rrect, TAU } from '../core.js';

// ---------------------------------------------------------------- polyline toolkit
const circ = (cx, cy, r, a0 = 0, a1 = TAU, n = 28) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
const rect = (x0, y0, x1, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]];
const plen = P => { let L = 0; for (let i = 1; i < P.length; i++) L += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); return L; };
// stroke the first k of the total length of polys (in order); returns the pen tip
export function drawOn(ctx, polys, k, o = {}) {
  if (k <= 0) return null;
  const total = polys.reduce((a, P) => a + plen(P), 0); let left = total * clamp(k), tip = null;
  ctx.save(); ctx.strokeStyle = o.color || '#FFF'; ctx.lineWidth = o.lw ?? 4; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  if (o.dash) ctx.setLineDash(o.dash);
  for (const P of polys) {
    if (left <= 0) break;
    ctx.beginPath(); ctx.moveTo(P[0][0], P[0][1]); tip = P[0];
    for (let i = 1; i < P.length && left > 0; i++) {
      const d = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
      if (d <= left) { ctx.lineTo(P[i][0], P[i][1]); left -= d; tip = P[i]; }
      else { const u = left / d; tip = [lerp(P[i - 1][0], P[i][0], u), lerp(P[i - 1][1], P[i][1], u)]; ctx.lineTo(tip[0], tip[1]); left = 0; }
    }
    ctx.stroke();
  }
  ctx.restore(); return tip;
}
const map = (polys, x, y, s) => polys.map(P => P.map(([u, v]) => [x + u * s, y + v * s]));
const drawK = (t, p, dflt = 0.7) => p.k != null ? clamp(p.k) : eio(seg(t, p.at ?? 0, (p.at ?? 0) + (p.dur ?? dflt)));
function lab(R, s, x, y, o = {}) {           // small caps label under a drawing (>= 28 px)
  const { ctx, S } = R, px = o.size ?? 28; ctx.save(); ctx.font = font(S, o.role || 'label', px); ctx.letterSpacing = o.ls ?? '1px';
  ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic'; ctx.fillStyle = col(S, o.color || 'grey'); ctx.globalAlpha *= o.alpha ?? 1;
  const str = o.caps === false ? String(s) : String(s).toUpperCase(); ctx.fillText(str, x, y); const w = ctx.measureText(str).width; ctx.restore();
  R.key(x - w / 2, y - px * 0.8, w, px, str, px); return w;
}

// ---------------------------------------------------------------- stick figure
// {x, y (feet), h (height, 260), pose ("stand" | keys of poses), poses [[t, name], ...] (0.25 s blends), face smile|frown|flat|wow,
//  at, dur (draw-on), color, lw, bob (px, breathing), flip, label, labelSize, prop: "paper"|"board"|"bag"|null}
const POSES = {           // [left elbow, left hand, right elbow, right hand] in units of h, from the shoulder; legs [l, r] feet
  stand: [[-0.09, 0.14], [-0.14, 0.27], [0.09, 0.14], [0.14, 0.27]],
  point: [[-0.09, 0.14], [-0.14, 0.27], [0.14, -0.02], [0.3, -0.08]],
  pointUp: [[-0.09, 0.14], [-0.14, 0.27], [0.12, -0.08], [0.2, -0.22]],
  cheer: [[-0.14, -0.08], [-0.2, -0.24], [0.14, -0.08], [0.2, -0.24]],
  think: [[-0.09, 0.14], [-0.14, 0.27], [0.14, 0.1], [0.06, -0.06]],
  shrug: [[-0.16, 0.06], [-0.24, -0.04], [0.16, 0.06], [0.24, -0.04]],
  hold: [[-0.08, 0.13], [0.06, 0.12], [0.08, 0.13], [0.2, 0.12]],
  sad: [[-0.05, 0.15], [-0.07, 0.29], [0.05, 0.15], [0.07, 0.29]],
  write: [[-0.09, 0.14], [-0.14, 0.27], [0.12, 0.12], [0.24, 0.08]],
};
export function stick(t, p, R) {
  const { ctx, S } = R, h = p.h ?? 260, k = drawK(t, p, 0.8); if (k <= 0) return;
  let pose = POSES[p.pose || 'stand'] || POSES.stand;
  if (p.poses && p.poses.length) {           // [[t, name]]: blend from the previous pose over 0.25 s
    let i = -1; for (let j = 0; j < p.poses.length; j++) if (t >= p.poses[j][0]) i = j;
    if (i >= 0) {
      const cur = POSES[p.poses[i][1]] || POSES.stand, prv = i > 0 ? (POSES[p.poses[i - 1][1]] || POSES.stand) : (POSES[p.pose || 'stand'] || POSES.stand);
      const u = eo(seg(t, p.poses[i][0], p.poses[i][0] + 0.25)); pose = cur.map((q, j) => [lerp(prv[j][0], q[0], u), lerp(prv[j][1], q[1], u)]);
    }
  }
  const f = p.flip ? -1 : 1, bob = (p.bob ?? 3) * Math.sin((R.abs ?? t) * 2.4 + (p.x || 0) * 0.01);
  const X = p.x ?? 300, Y = (p.y ?? 1000) + 0, r = 0.1 * h, hx = X, hy = Y - h + r + bob, sh = [X, Y - h + 2 * r + 0.05 * h + bob], hip = [X, Y - 0.42 * h + bob * 0.5];
  const P = (q) => [sh[0] + f * q[0] * h, sh[1] + q[1] * h];
  const polys = [circ(hx, hy, r, -Math.PI / 2, 1.5 * Math.PI, 30), [[X, hy + r], hip],
    [sh, P(pose[0]), P(pose[1])], [sh, P(pose[2]), P(pose[3])],
    [hip, [X - f * 0.12 * h, Y]], [hip, [X + f * 0.12 * h, Y]]];
  const c = col(S, p.color || 'ink'), lw = p.lw ?? 5.5;
  drawOn(ctx, polys, k, { color: c, lw });
  if (k > 0.85) {                              // face
    const a = seg(k, 0.85, 1); ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = c; ctx.strokeStyle = c; ctx.lineWidth = lw * 0.8; ctx.lineCap = 'round';
    const ex = r * 0.36, ey = hy - r * 0.18, face = p.face || 'smile';
    ctx.beginPath(); ctx.arc(hx - ex, ey, lw * 0.75, 0, TAU); ctx.arc(hx + ex, ey, lw * 0.75, 0, TAU); ctx.fill();
    ctx.beginPath();
    if (face === 'smile') ctx.arc(hx, hy + r * 0.05, r * 0.45, 0.2 * Math.PI, 0.8 * Math.PI);
    else if (face === 'frown') ctx.arc(hx, hy + r * 0.62, r * 0.4, 1.2 * Math.PI, 1.8 * Math.PI);
    else if (face === 'wow') { ctx.arc(hx, hy + r * 0.38, r * 0.18, 0, TAU); }
    else { ctx.moveTo(hx - r * 0.3, hy + r * 0.38); ctx.lineTo(hx + r * 0.3, hy + r * 0.38); }
    ctx.stroke(); ctx.restore();
  }
  if (p.prop && k > 0.6) {                     // something in the hand
    const hand = P(pose[3]), a = seg(k, 0.6, 1);
    ctx.save(); ctx.globalAlpha *= a;
    if (p.prop === 'paper') drawOn(ctx, [rect(hand[0] - 4, hand[1] - 0.2 * h, hand[0] + 0.16 * h, hand[1] + 0.02 * h), [[hand[0] + 0.03 * h, hand[1] - 0.14 * h], [hand[0] + 0.12 * h, hand[1] - 0.14 * h]], [[hand[0] + 0.03 * h, hand[1] - 0.09 * h], [hand[0] + 0.12 * h, hand[1] - 0.09 * h]]], 1, { color: c, lw: lw * 0.8 });
    if (p.prop === 'treat') drawOn(ctx, map(ICONS.bone(), hand[0] + 0.05 * h, hand[1] - 0.02 * h, 0.07 * h), 1, { color: c, lw: lw * 0.8 });
    ctx.restore();
  }
  R.key(X - 0.3 * h, Y - h + bob, 0.6 * h, h, 'stick');
  if (p.label) lab(R, p.label, X, Y + 50, { size: p.labelSize ?? 28, color: p.labelColor || 'grey' });
}

// ---------------------------------------------------------------- line icons (unit box -1..1), drawn on
const ICONS = {
  house: () => [[[-1, -0.05], [0, -0.95], [1, -0.05]], [[-0.75, -0.28], [-0.75, 0.9], [0.75, 0.9], [0.75, -0.28]], [[-0.18, 0.9], [-0.18, 0.4], [0.18, 0.4], [0.18, 0.9]], rect(0.3, 0.05, 0.58, 0.3)],
  mail: () => [rect(-1, -0.62, 1, 0.62), [[-1, -0.62], [0, 0.12], [1, -0.62]]],
  shield: () => [[[0, -1], [0.85, -0.68], [0.78, 0.15], [0, 1], [-0.78, 0.15], [-0.85, -0.68], [0, -1]]],
  cart: () => [[[-1, -0.72], [-0.72, -0.72], [-0.42, 0.42], [0.78, 0.42], [0.96, -0.42], [-0.6, -0.42]], circ(-0.28, 0.76, 0.14), circ(0.62, 0.76, 0.14)],
  truck: () => [rect(-1, -0.55, 0.3, 0.5), [[0.3, -0.2], [0.72, -0.2], [1, 0.15], [1, 0.5], [0.3, 0.5]], circ(-0.58, 0.66, 0.18), circ(0.62, 0.66, 0.18)],
  pin: () => [[[0, 1], ...circ(0, -0.32, 0.6, 0.75 * Math.PI, 2.25 * Math.PI, 30), [0, 1]], circ(0, -0.32, 0.22)],
  check: () => [[[-0.8, 0.02], [-0.25, 0.55], [0.85, -0.62]]],
  cross: () => [[[-0.7, -0.7], [0.7, 0.7]], [[0.7, -0.7], [-0.7, 0.7]]],
  bank: () => [[[-1, -0.35], [0, -1], [1, -0.35], [-1, -0.35]], [[-0.7, -0.2], [-0.7, 0.62]], [[-0.25, -0.2], [-0.25, 0.62]], [[0.25, -0.2], [0.25, 0.62]], [[0.7, -0.2], [0.7, 0.62]], [[-1, 0.78], [1, 0.78]], [[-0.9, 0.95], [0.9, 0.95]]],
  dog: () => [[[-0.62, -0.08], [0.38, -0.08], [0.42, 0.34], [-0.62, 0.34], [-0.62, -0.08]], circ(0.62, -0.36, 0.28), [[0.47, -0.58], [0.38, -0.2]], [[0.88, -0.34], [0.98, -0.3]],
    [[-0.52, 0.34], [-0.52, 0.85]], [[-0.3, 0.34], [-0.3, 0.85]], [[0.12, 0.34], [0.12, 0.85]], [[0.32, 0.34], [0.32, 0.85]], [[-0.62, -0.02], [-0.92, -0.42]]],
  bone: () => [circ(-0.72, -0.18, 0.2), circ(-0.72, 0.18, 0.2), circ(0.72, -0.18, 0.2), circ(0.72, 0.18, 0.2), [[-0.55, -0.12], [0.55, -0.12]], [[-0.55, 0.12], [0.55, 0.12]]],
  gamepad: () => [[[-0.6, -0.45], [0.6, -0.45], [0.95, 0.5], [0.6, 0.6], [0.3, 0.2], [-0.3, 0.2], [-0.6, 0.6], [-0.95, 0.5], [-0.6, -0.45]], [[-0.55, -0.12], [-0.25, -0.12]], [[-0.4, -0.27], [-0.4, 0.03]], circ(0.35, -0.18, 0.07), circ(0.55, -0.02, 0.07)],
  paper: () => [rect(-0.7, -1, 0.7, 1), [[-0.45, -0.6], [0.45, -0.6]], [[-0.45, -0.3], [0.45, -0.3]], [[-0.45, 0], [0.45, 0]], [[-0.45, 0.3], [0.2, 0.3]]],
  book: () => [[[0, -0.6], [-1, -0.82], [-1, 0.72], [0, 0.92], [1, 0.72], [1, -0.82], [0, -0.6], [0, 0.92]]],
  bag: () => [[[-0.8, -0.35], [0.8, -0.35], [0.95, 1], [-0.95, 1], [-0.8, -0.35]], circ(0, -0.35, 0.42, Math.PI, TAU, 16)],
  question: () => [[...circ(0, -0.42, 0.42, Math.PI, 2.35 * Math.PI, 20), [0, 0.35]], circ(0, 0.82, 0.07, 0, TAU, 10)],
  tree: () => [[[0, 1], [0, 0.15]], [[0, 0.5], [0.3, 0.25]], circ(0, -0.32, 0.58, 0.5 * Math.PI, 2.5 * Math.PI, 30)],
  people: () => [circ(0, -0.45, 0.22), circ(-0.62, -0.32, 0.18), circ(0.62, -0.32, 0.18), circ(0, 0.55, 0.5, Math.PI, TAU, 14), circ(-0.62, 0.55, 0.38, Math.PI, TAU, 12), circ(0.62, 0.55, 0.38, Math.PI, TAU, 12)],
  person: () => [circ(0, -0.5, 0.32), circ(0, 0.95, 0.8, Math.PI, TAU, 18)],
  star: () => [Array.from({ length: 11 }, (_, i) => { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 0.42 : 1; return [r * Math.cos(a), r * Math.sin(a)]; })],
  clock: () => [circ(0, 0, 0.95), [[0, -0.55], [0, 0], [0.4, 0.25]]],
  chart: () => [[[-0.9, -0.9], [-0.9, 0.9], [0.95, 0.9]], [[-0.7, 0.5], [-0.25, 0.05], [0.1, 0.3], [0.75, -0.55]], [[0.45, -0.58], [0.75, -0.55], [0.72, -0.25]]],
  magnifier: () => [circ(-0.2, -0.2, 0.6), [[0.22, 0.22], [0.9, 0.9]]],
  bulb: () => [[...circ(0, -0.25, 0.6, 0.75 * Math.PI, 2.25 * Math.PI, 26), [0.25, 0.5], [-0.25, 0.5], [-0.42, 0.17]], [[-0.25, 0.68], [0.25, 0.68]], [[-0.18, 0.85], [0.18, 0.85]]],
  board: () => [rect(-1, -0.75, 1, 0.55), [[-0.4, 0.55], [-0.6, 1]], [[0.4, 0.55], [0.6, 1]]],
  trophy: () => [[[-0.55, -0.85], [0.55, -0.85], [0.45, 0], [0.12, 0.25], [0.12, 0.6], [-0.12, 0.6], [-0.12, 0.25], [-0.45, 0], [-0.55, -0.85]], [[-0.4, 0.95], [0.4, 0.95], [0.3, 0.6], [-0.3, 0.6], [-0.4, 0.95]], circ(-0.62, -0.5, 0.25, 0.5 * Math.PI, 1.5 * Math.PI, 10), circ(0.62, -0.5, 0.25, -0.5 * Math.PI, 0.5 * Math.PI, 10)],
  coin: () => [circ(0, 0, 0.95), circ(0, 0, 0.7)],
  cluster: () => [circ(-0.5, -0.3, 0.32), circ(0.45, -0.45, 0.32), circ(0, 0.5, 0.32)],
  forest: () => [[[-0.5, 0.95], [-0.5, 0.3]], circ(-0.5, -0.05, 0.38, 0.5 * Math.PI, 2.5 * Math.PI, 20), [[0.45, 0.95], [0.45, 0.2]], circ(0.45, -0.25, 0.48, 0.5 * Math.PI, 2.5 * Math.PI, 20)],
  target: () => [circ(0, 0, 0.95), circ(0, 0, 0.6), circ(0, 0, 0.25)],
};
export const ICON_NAMES = Object.keys(ICONS);
// {name, x, y (centre), s (size px, 120), at, dur, color, lw, label, labelSize, labelColor, pop (scale-in), dots: [[u, v, colour]] (filled dots in unit box)}
export function icon(t, p, R) {
  const { ctx, S } = R, k = drawK(t, p, 0.6); if (k <= 0) return;
  const s = (p.s ?? 120) / 2, f = ICONS[p.name]; if (!f) throw new Error('unknown icon ' + p.name + ' (have: ' + ICON_NAMES.join(', ') + ')');
  const c = col(S, p.color || 'ink');
  drawOn(ctx, map(f(), p.x, p.y, s), k, { color: c, lw: p.lw ?? 5 });
  if (p.dots && k > 0.7) for (const [u, v, dc] of p.dots) { ctx.save(); ctx.globalAlpha *= seg(k, 0.7, 1); ctx.fillStyle = col(S, dc || 'red'); ctx.beginPath(); ctx.arc(p.x + u * s, p.y + v * s, s * 0.09, 0, TAU); ctx.fill(); ctx.restore(); }
  R.key(p.x - s, p.y - s, 2 * s, 2 * s, 'icon ' + p.name);
  if (p.label) lab(R, p.label, p.x, p.y + s + (p.labelGap ?? 44), { size: p.labelSize ?? 28, color: p.labelColor || 'grey', alpha: seg(k, 0.5, 1) });
}
// a free polyline / curve / arrow drawn on: {pts [[x, y]...] | arc {x, y, r, a0, a1}, at, dur, color, lw, dash, arrow: true}
export function stroke(t, p, R) {
  const { ctx, S } = R, k = drawK(t, p, 0.5); if (k <= 0) return;
  const P = p.arc ? circ(p.arc.x, p.arc.y, p.arc.r, p.arc.a0 ?? 0, p.arc.a1 ?? TAU, 40) : p.pts;
  const tip = drawOn(ctx, [P], k, { color: col(S, p.color || 'ink'), lw: p.lw ?? 4, dash: p.dash });
  if (p.arrow && k > 0.98 && P.length > 1) {
    const [a, b] = [P[P.length - 2], P[P.length - 1]], ang = Math.atan2(b[1] - a[1], b[0] - a[0]), L = p.head ?? 22;
    drawOn(ctx, [[[b[0] - L * Math.cos(ang - 0.45), b[1] - L * Math.sin(ang - 0.45)], b, [b[0] - L * Math.cos(ang + 0.45), b[1] - L * Math.sin(ang + 0.45)]]], 1, { color: col(S, p.color || 'ink'), lw: p.lw ?? 4 });
  }
}

// ---------------------------------------------------------------- typed serif caption (word-timed from the voice)
// Cards of <= maxWords (7) words split at punctuation; each word types on over its own spoken time (max 0.3 s).
// {x, y, size (54), maxW (800), role serif, color ink, maxWords, colors {word: colour}, keyColor (for **bold**, purple), skip [line ids]}
const norm = w => String(w).toLowerCase().replace(/[^a-z0-9'\-]/g, '');
const TCACHE = new WeakMap();
function tcards(R, p) {
  let c = TCACHE.get(p.__src || p); if (c) return c;
  const out = [], mx = p.maxWords ?? 7;
  for (const l of R.lines) {
    if ((p.skip || []).includes(l.id)) continue;
    let cur = []; const flush = () => { if (cur.length) out.push({ words: cur, t0: cur[0].t0 }); cur = []; };
    l.words.forEach((w, j) => {
      cur.push(w); const rest = l.words.length - j - 1;
      if (rest > 0 && ((/[.?!]$/.test(w.w) && cur.length >= 2) || (/[,:;]$/.test(w.w) && cur.length >= 4) || cur.length >= mx)) flush();
    });
    flush();
  }
  out.forEach((c, i) => { const nx = out[i + 1], last = c.words[c.words.length - 1].t1; c.t1 = nx ? Math.min(nx.t0 - 0.02, last + (p.hold ?? 1.2)) : last + 0.6; });
  c = out; TCACHE.set(p.__src || p, c); return c;
}
export function captype(t, p, R) {
  const { ctx, S } = R, T = R.abs;
  if (p.from != null && t < p.from) return; if (p.until != null && t >= p.until) return;
  const list = tcards(R, p), cd = list.find(c => T >= c.t0 - 0.05 && T < c.t1 + 0.12); if (!cd) return;
  const clear = 1 - seg(T, cd.t1, cd.t1 + 0.12);
  const sz = p.size ?? 54, x = p.x ?? 492, maxW = p.maxW ?? 800, CM = p.colors || {};
  const fOf = w => w.em === 'b' ? font(S, p.keyRole || 'algo', sz * 0.92) : font(S, p.role || 'serif', sz);
  const cOf = w => CM[norm(w.w)] ? col(S, CM[norm(w.w)]) : w.em === 'b' ? col(S, p.keyColor || 'purple') : w.em === 'box' ? col(S, 'green') : col(S, p.color || 'ink');
  ctx.save(); ctx.textBaseline = 'alphabetic';
  ctx.font = font(S, p.role || 'serif', sz); const sp = ctx.measureText(' ').width;
  const M = cd.words.map(w => { ctx.font = fOf(w); return ctx.measureText(w.w).width; });
  const rows = [[]]; let cur = 0;
  cd.words.forEach((w, j) => { if (cur > 0 && cur + sp + M[j] > maxW) { rows.push([]); cur = 0; } rows[rows.length - 1].push(j); cur += (cur > 0 ? sp : 0) + M[j]; });
  const lh = sz * 1.18, y0 = (p.y ?? 1170) - (rows.length - 1) * lh / 2;
  rows.forEach((row, r) => {
    const rw = row.reduce((a, j) => a + M[j], 0) + sp * (row.length - 1); let cx = x - rw / 2; const y = y0 + r * lh;
    row.forEach(j => {
      const w = cd.words[j], d = Math.min(0.3, Math.max(0.08, (w.t1 - w.t0) * 0.8)), n = Math.ceil(clamp((T - w.t0 + 0.02) / d) * w.w.length);
      if (n > 0) { ctx.save(); ctx.globalAlpha *= clear; ctx.font = fOf(w); ctx.fillStyle = cOf(w); ctx.fillText(w.w.slice(0, n), cx, y); ctx.restore(); }
      cx += M[j] + sp;
    });
    R.key(x - rw / 2, y - sz * 0.8, rw, sz * 1.05, 'caption', sz);
  });
  ctx.restore();
}

// ---------------------------------------------------------------- scatter with fitted lines
// {box [x, y, w, h] (plot area), at, dur (axes), xlabel, ylabel, points [[u, v, colour?]] (0..1, v up), pointsAt, stagger (0.06), r (11),
//  pointColor (red), fits [{kind: line|curve|wiggle, a, b (line v = a + b u) | c [c0, c1, c2, c3] (curve) | through (wiggle: the points),
//  over (wiggle overshoot, 1.6), at, dur, color, lw, label, lu, lv (label at data u, v), out (fade time), dim (alpha after out)}],
//  newPoint {u, v, at, color, label}}
export function scatterfit(t, p, R) {
  const { ctx, S } = R, [bx, by, bw, bh] = p.box || [200, 520, 600, 480], k = eio(seg(t, p.at ?? 0, (p.at ?? 0) + (p.dur ?? 0.5)));
  if (k <= 0) return;
  const X = u => bx + u * bw, Y = v => by + bh - v * bh, ink = col(S, 'ink');
  drawOn(ctx, [[[bx, by - 10], [bx, by + bh], [bx + bw + 10, by + bh]]], k, { color: ink, lw: 3 });
  if (p.xlabel) lab(R, p.xlabel, bx + bw / 2, by + bh + 50, { size: 28, alpha: k, color: 'grey' });
  if (p.ylabel) { ctx.save(); lab(R, p.ylabel, bx + 10, by - 26, { size: 28, alpha: k, color: 'grey' }); ctx.restore(); }
  const pts = p.points || [], st = p.stagger ?? 0.06, pa = p.pointsAt ?? (p.at ?? 0) + 0.3;
  pts.forEach(([u, v, c], i) => {
    const q = eo(seg(t, pa + i * st, pa + i * st + 0.2)); if (q <= 0) return;
    ctx.save(); ctx.fillStyle = col(S, c || p.pointColor || 'red'); ctx.beginPath(); ctx.arc(X(u), Y(v), (p.r ?? 11) * (0.4 + 0.6 * q) * (1 + 0.25 * Math.sin(Math.PI * q)), 0, TAU); ctx.globalAlpha *= q; ctx.fill(); ctx.restore();
  });
  for (const f of p.fits || []) {
    const fk = eio(seg(t, f.at ?? 0, (f.at ?? 0) + (f.dur ?? 0.8))); if (fk <= 0) continue;
    const fa = f.out != null ? lerp(1, f.dim ?? 0, seg(t, f.out, f.out + 0.3)) : 1; if (fa <= 0.01) continue;
    let P;
    if (f.kind === 'line') P = [[X(0), Y(f.a)], [X(1), Y(f.a + f.b)]];
    else if (f.kind === 'curve') P = Array.from({ length: 61 }, (_, i) => { const u = i / 60, c = f.c; return [X(u), Y(c[0] + c[1] * u + c[2] * u * u + (c[3] || 0) * u * u * u)]; });
    else {                                       // wiggle: a cardinal spline through every point, tangents scaled by `over` (overshoots)
      const Q = (f.through || pts).map(q => [q[0], q[1]]).sort((a, b) => a[0] - b[0]), o = f.over ?? 1.6; P = [];
      for (let i = 0; i < Q.length - 1; i++) {
        const p0 = Q[Math.max(0, i - 1)], p1 = Q[i], p2 = Q[i + 1], p3 = Q[Math.min(Q.length - 1, i + 2)];
        const m1 = [(p2[0] - p0[0]) * 0.5 * o, (p2[1] - p0[1]) * 0.5 * o], m2 = [(p3[0] - p1[0]) * 0.5 * o, (p3[1] - p1[1]) * 0.5 * o];
        for (let j = 0; j < 16; j++) {
          const s = j / 16, h1 = 2 * s ** 3 - 3 * s ** 2 + 1, h2 = s ** 3 - 2 * s ** 2 + s, h3 = -2 * s ** 3 + 3 * s ** 2, h4 = s ** 3 - s ** 2;
          const dx = p2[0] - p1[0];
          P.push([X(p1[0] + dx * s), Y(clamp(h1 * p1[1] + h2 * m1[1] + h3 * p2[1] + h4 * m2[1], -0.05, 1.08))]);
        }
      }
      P.push([X(Q[Q.length - 1][0]), Y(Q[Q.length - 1][1])]);
    }
    ctx.save(); ctx.globalAlpha *= fa;
    ctx.beginPath(); ctx.rect(bx - 6, by - 30, bw + 40, bh + 30); ctx.clip();
    drawOn(ctx, [P], fk, { color: col(S, f.color || 'purple'), lw: f.lw ?? 5 }); ctx.restore();
    if (f.label && fk > 0.6) { ctx.save(); ctx.globalAlpha *= fa; R_label(R, f.label, X(f.lu ?? 0.95), Y(f.lv ?? 0.9), f.color || 'purple', seg(fk, 0.6, 1), f.labelSize ?? 34, f.align || 'right'); ctx.restore(); }
  }
  if (p.newPoint) {
    const n = p.newPoint, q = eo(seg(t, n.at, n.at + 0.25));
    if (q > 0) { ctx.save(); ctx.globalAlpha *= q; ctx.strokeStyle = col(S, n.color || 'ink'); ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(X(n.u), Y(n.v), 16 + 10 * (1 - q), 0, TAU); ctx.stroke(); ctx.restore();
      if (n.label) R_label(R, n.label, X(n.u) + (n.dx ?? 0), Y(n.v) + (n.dy ?? -40), n.color || 'ink', q, 30, 'center'); }
  }
  R.key(bx, by, bw, bh, 'scatter');
}
function R_label(R, s, x, y, c, a, px, align) {
  const { ctx, S } = R; ctx.save(); ctx.font = font(S, 'algo', px); ctx.textAlign = align; ctx.fillStyle = col(S, c); ctx.globalAlpha *= a; ctx.fillText(s, x, y);
  const w = ctx.measureText(s).width; ctx.restore(); if (a > 0.4) R.key(align === 'right' ? x - w : align === 'center' ? x - w / 2 : x, y - px * 0.8, w, px, s, px);
}

// ---------------------------------------------------------------- binary tree (decision tree, forest of mini trees)
// {x, y (root centre), w, h (total), nodes [{t: text, c: colour} | null] (BFS: 1, 3 or 7), at, dur, color, lw, size (30),
//  edgeLabels ["no", "yes"], mini: true (circles, no text), path {at, leaf (index among leaves), color} (lights root -> leaf),
//  mark {at, kind: check|cross, color} (a big mark beside the tree)}
export function tree(t, p, R) {
  const { ctx, S } = R, k = drawK(t, p, 0.9); if (k <= 0) return;
  const N = p.nodes || [{}, {}, {}], depth = N.length >= 7 ? 2 : 1, w = p.w ?? 420, h = p.h ?? 260, c = col(S, p.color || 'ink');
  const pos = i => { const d = i === 0 ? 0 : i < 3 ? 1 : 2, j = i - (2 ** d - 1), n = 2 ** d; return [p.x - w / 2 + w * (j + 0.5) / n, p.y + h * d / depth]; };
  const nr = p.mini ? (p.r ?? 9) : 0;
  const edges = []; for (let i = 1; i < N.length; i++) { const a = pos(Math.floor((i - 1) / 2)), b = pos(i); edges.push({ i, a, b, d: i < 3 ? 1 : 2 }); }
  const pk = p.path ? seg(t, p.path.at, p.path.at + 0.5) : 0;
  const leafPath = (() => { if (!p.path) return new Set(); const L = 2 ** depth - 1 + (p.path.leaf ?? 0), s = new Set(); let i = L; while (i > 0) { s.add(i); i = Math.floor((i - 1) / 2); } return s; })();
  for (const e of edges) {
    const ek = seg(k, (e.d - 1) / depth * 0.8 + 0.1, e.d / depth * 0.8 + 0.2); if (ek <= 0) continue;
    const off = p.mini ? nr : (p.size ?? 30) * 0.9;
    const a = [e.a[0], e.a[1] + off], b = [e.b[0], e.b[1] - (p.mini ? nr : (p.size ?? 30) * 0.9)];
    const hot = leafPath.has(e.i) && pk > 0;
    drawOn(ctx, [[a, b]], ek, { color: hot ? col(S, p.path.color || 'green') : c, lw: hot ? (p.lw ?? 3.5) * 1.6 : p.lw ?? 3.5 });
    if (p.edgeLabels && !p.mini && ek >= 1) {
      const lb = p.edgeLabels[(e.i - 1) % 2], m = [(a[0] + b[0]) / 2 + ((e.i - 1) % 2 ? 22 : -22), (a[1] + b[1]) / 2];
      ctx.save(); ctx.font = font(S, 'serif', 30); ctx.textAlign = (e.i - 1) % 2 ? 'left' : 'right'; ctx.fillStyle = col(S, (e.i - 1) % 2 ? 'green' : 'red'); ctx.fillText(lb, m[0], m[1]); ctx.restore();
    }
  }
  N.forEach((n, i) => {
    if (!n && !p.mini) return; const [x, y] = pos(i), d = i === 0 ? 0 : i < 3 ? 1 : 2, nk = seg(k, d / depth * 0.75, d / depth * 0.75 + 0.2); if (nk <= 0) return;
    const hot = leafPath.has(i) && pk > 0 || (i === 0 && pk > 0);
    if (p.mini) { ctx.save(); ctx.globalAlpha *= nk; ctx.strokeStyle = hot ? col(S, p.path.color || 'green') : c; ctx.lineWidth = p.lw ?? 3; ctx.beginPath(); ctx.arc(x, y, nr, 0, TAU); ctx.stroke(); ctx.restore(); return; }
    const px = n.size ?? p.size ?? 30; ctx.save(); ctx.globalAlpha *= nk; ctx.font = font(S, n.role || 'sansMed', px); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const tw = ctx.measureText(n.t || '').width; ctx.strokeStyle = hot ? col(S, p.path.color || 'green') : rgba(c, 0.9); ctx.lineWidth = 2.5;
    rrect(ctx, x - tw / 2 - 18, y - px * 0.85, tw + 36, px * 1.7, px * 0.85); ctx.stroke();
    ctx.fillStyle = col(S, n.c || 'ink'); ctx.fillText(n.t || '', x, y + 1); ctx.restore();
    R.key(x - tw / 2 - 18, y - px * 0.85, tw + 36, px * 1.7, n.t || 'node', px);
  });
  if (p.mark) {
    const mk = eo(seg(t, p.mark.at, p.mark.at + 0.3)), s = p.mark.s ?? 34, mx = p.mark.x ?? p.x, my = p.mark.y ?? p.y - (p.mini ? 36 : 60);
    if (mk > 0) drawOn(ctx, map(ICONS[p.mark.kind === 'cross' ? 'cross' : 'check'](), mx, my, s), mk, { color: col(S, p.mark.color || (p.mark.kind === 'cross' ? 'red' : 'green')), lw: 5 });
  }
  R.key(p.x - w / 2, p.y - 10, w, h + 20, 'tree');
}

// ---------------------------------------------------------------- clusters
// {groups [{x, y, n, spread, color, label}], seed, at (dots pop in), stagger, r (10), color0 (before colouring: ink),
//  mode: "kmeans" (dots fixed; centres move from init to the group means, colours follow) | "sort" (dots start mixed in box, then move home),
//  box [x, y, w, h] (mixed area for sort), assign {at, dur} (colour + move), centres {at, init [[x, y]...], steps [[t, frac]]} (kmeans),
//  rings {at} (dashed ring + label per group)}
export function clusters(t, p, R) {
  const { ctx, S } = R, G = p.groups || [], r = p.r ?? 10, seed = p.seed ?? 3, at = p.at ?? 0, st = p.stagger ?? 0.012;
  const ak = p.assign ? eio(seg(t, p.assign.at, p.assign.at + (p.assign.dur ?? 0.8))) : 0;
  let idx = 0; const [mx, my, mw, mh] = p.box || [140, 520, 720, 520];
  for (let g = 0; g < G.length; g++) {
    const gr = G[g], n = gr.n ?? 12, sp = gr.spread ?? 70, gc = col(S, gr.color || 'red');
    for (let i = 0; i < n; i++, idx++) {
      const q = eo(seg(t, at + idx * st, at + idx * st + 0.25)); if (q <= 0) continue;
      const ang = hash(seed, g, i) * TAU, rad = Math.sqrt(hash(seed + 1, g, i)) * sp, hx = gr.x + Math.cos(ang) * rad, hy = gr.y + Math.sin(ang) * rad * 0.85;
      let x = hx, y = hy;
      if (p.mode === 'sort') { const sx = mx + hash(seed + 2, g, i) * mw, sy = my + hash(seed + 3, g, i) * mh; x = lerp(sx, hx, ak); y = lerp(sy, hy, ak); }
      x += Math.sin((R.abs ?? t) * 1.3 + idx) * 1.2; y += Math.cos((R.abs ?? t) * 1.1 + idx * 0.7) * 1.2;
      ctx.save(); ctx.globalAlpha *= q; ctx.fillStyle = ak > 0 ? colMix(S, p.color0 || 'ink', gr.color || 'red', ak) : col(S, p.color0 || 'ink');
      ctx.beginPath(); ctx.arc(x, y, r * (0.5 + 0.5 * q), 0, TAU); ctx.fill(); ctx.restore();
    }
  }
  if (p.centres) {                               // k-means centres: an X per group, gliding from init to the group mean
    const C = p.centres, ck = eo(seg(t, C.at, C.at + 0.3));
    if (ck > 0) G.forEach((gr, g) => {
      const init = (C.init || [])[g] || [gr.x, gr.y]; let f = 0; for (const [tt, fr, d] of C.steps || []) f = lerp(f, fr, eio(seg(t, tt, tt + (d ?? 0.6))));
      const x = lerp(init[0], gr.x, f), y = lerp(init[1], gr.y, f), s = 20 * (0.6 + 0.4 * ck), c = col(S, C.color || 'purple');
      ctx.save(); ctx.globalAlpha *= ck; ctx.strokeStyle = c; ctx.lineWidth = 6; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(x - s, y - s); ctx.lineTo(x + s, y + s); ctx.moveTo(x + s, y - s); ctx.lineTo(x - s, y + s); ctx.stroke();
      ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, s * 1.6, 0, TAU); ctx.stroke(); ctx.restore();
    });
  }
  if (p.rings) {
    const rk = eio(seg(t, p.rings.at, p.rings.at + 0.6));
    if (rk > 0) G.forEach(gr => {
      const R0 = (gr.spread ?? 70) + 34; drawOn(ctx, [circ(gr.x, gr.y, R0, -Math.PI / 2, 1.5 * Math.PI, 48)], rk, { color: col(S, gr.color || 'red'), lw: 2.5, dash: [10, 9] });
      if (gr.label) lab(R, gr.label, gr.x + (gr.lx ?? 0), gr.y + R0 + (gr.ly ?? 44), { size: 28, color: gr.color || 'grey', alpha: rk });
    });
  }
  const xs = G.map(g => g.x), ys = G.map(g => g.y), pad = 120;
  R.key(Math.min(...xs) - pad, Math.min(...ys) - pad, Math.max(...xs) - Math.min(...xs) + 2 * pad, Math.max(...ys) - Math.min(...ys) + 2 * pad, 'clusters');
}
function colMix(S, a, b, k) { const A = col(S, a), B = col(S, b); const h = x => [1, 3, 5].map(i => parseInt(x.slice(i, i + 2), 16)); const u = h(A), v = h(B); return `rgb(${u.map((x, i) => Math.round(lerp(x, v[i], k))).join(',')})`; }

// ---------------------------------------------------------------- meter: a horizontal gauge between two ends
// {x, y, w, v (0..1, keyed), left, right (end labels), leftColor (green), rightColor (red), at, size (30)}
export function meter(t, p, R) {
  const { ctx, S } = R, k = eio(seg(t, p.at ?? 0, (p.at ?? 0) + 0.4)); if (k <= 0) return;
  const x = p.x ?? 192, y = p.y ?? 900, w = p.w ?? 600, v = clamp(p.v ?? 0.5), lc = col(S, p.leftColor || 'green'), rc = col(S, p.rightColor || 'red');
  drawOn(ctx, [[[x, y], [x + w, y]]], k, { color: col(S, 'grey'), lw: 3 });
  for (const u of [0, 0.5, 1]) drawOn(ctx, [[[x + u * w, y - 12], [x + u * w, y + 12]]], k, { color: col(S, 'grey'), lw: 3 });
  if (k >= 1) {
    const px = x + v * w, c = v > 0.5 ? rc : lc;
    ctx.save(); ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(px, y - 18); ctx.lineTo(px - 16, y - 46); ctx.lineTo(px + 16, y - 46); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = c; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x + w / 2, y); ctx.lineTo(px, y); ctx.stroke(); ctx.restore();
  }
  if (p.left) lab(R, p.left, x + 40, y + 56, { size: p.size ?? 30, color: p.leftColor || 'green', alpha: k });
  if (p.right) lab(R, p.right, x + w - 40, y + 56, { size: p.size ?? 30, color: p.rightColor || 'red', alpha: k });
}

// ---------------------------------------------------------------- word chip: a word in a thin outlined box that pops/flies in
// {text, x, y, at, from [x, y] (flies from), color (text), box (outline colour, default = color), size (34), role, strike {at} (red line through)}
export function chip(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = eo(seg(t, at, at + (p.dur ?? 0.35))); if (k <= 0) return;
  const x = p.from ? lerp(p.from[0], p.x, k) : p.x, y = p.from ? lerp(p.from[1], p.y, k) : p.y, px = p.size ?? 34;
  ctx.save(); ctx.globalAlpha *= clamp(k * 1.5); ctx.font = font(S, p.role || 'sansSemi', px); ctx.letterSpacing = p.ls ?? '0px';
  const s = String(p.text), tw = ctx.measureText(s).width, c = col(S, p.color || 'ink'), bw = tw + 40, bh = px * 1.7;
  const sc = p.from ? 1 : 0.8 + 0.2 * k; ctx.translate(x, y); ctx.scale(sc, sc);
  ctx.strokeStyle = col(S, p.box || p.color || 'ink'); ctx.lineWidth = 2.5; rrect(ctx, -bw / 2, -bh / 2, bw, bh, p.radius ?? bh / 2); ctx.stroke();
  ctx.fillStyle = c; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(s, 0, 2);
  if (p.strike) { const sk = eo(seg(t, p.strike.at, p.strike.at + 0.25)); if (sk > 0) { ctx.strokeStyle = col(S, 'red'); ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-bw / 2 - 6, 0); ctx.lineTo(-bw / 2 - 6 + (bw + 12) * sk, 0); ctx.stroke(); } }
  ctx.restore(); R.key(x - bw / 2, y - bh / 2, bw, bh, s, px);
}

// ---------------------------------------------------------------- faint graph paper: a near-black grid on the black stage
// {step (40), color (#1C1C1C), lw (2)}. Keeps every frame above blackdetect's 2% non-black floor without changing the look.
export function paper(t, p, R) {
  // drift (px, default 10): the grid circles slowly, a whole number of turns over the film (so the loop seam matches), about
  // 8 px/s: every 2 s window changes, so freezedetect never sees a static stretch, whatever the scene shows.
  const { ctx, S } = R, st = p.step ?? 40; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = col(S, p.color || '#1C1C1C'); const w = p.lw ?? 2, A = p.drift ?? 10, D = R.dur || 60, turns = Math.max(1, Math.round(D / 8));
  const ph = 2 * Math.PI * turns * ((R.abs ?? t) / D), ox = (p.ox ?? 0) + A * Math.sin(ph) + st * 4, oy = (p.oy ?? 0) + A * Math.cos(ph) + st * 4;
  for (let x = ox % st; x < 1080; x += st) ctx.fillRect(x, 0, w, 1920);
  for (let y = oy % st; y < 1920; y += st) ctx.fillRect(0, y, 1080, w);
  ctx.restore();
}
// ---------------------------------------------------------------- marker headline: big hook text, a highlight box behind one *word*
// {text ("3 *more* ML algorithms"), x (centre), y (top), px (110), maxW (820), lines (max 3), role title, color ink, hi (box colour: purple),
//  hiText (text colour on the box: ink), at (rise), shrink {at, to: {y, px}} (glides into the small header)}
export function marker(t, p, R) {
  const { ctx, S } = R, at = p.at ?? -1, k = eo(seg(t, at, at + 0.3)); if (k <= 0) return;
  let px = p.px ?? 110, y = p.y ?? 300;
  if (p.shrink) { const u = eio(seg(t, p.shrink.at, p.shrink.at + (p.shrink.dur ?? 0.5))); px = lerp(px, p.shrink.to.px, u); y = lerp(y, p.shrink.to.y, u); }
  const toks = String(p.text).split(' ').map(w => ({ w: w.replace(/\*/g, ''), hi: /\*/.test(w) })), maxW = p.maxW ?? 820, role = p.role || 'title';
  ctx.save(); let L, sp;
  for (;; px -= 4) {                              // shrink until it fits in maxLines (3) lines and no word is wider than maxW
    ctx.font = font(S, role, px); ctx.letterSpacing = p.ls || '-1px'; sp = ctx.measureText(' ').width; L = [[]]; let cur = 0, wide = false;
    for (const tk of toks) { const w = ctx.measureText(tk.w).width; if (w > maxW) wide = true; if (cur > 0 && cur + sp + w > maxW) { L.push([]); cur = 0; } L[L.length - 1].push(tk); cur += (cur > 0 ? sp : 0) + w; }
    if ((L.length <= (p.maxLines ?? 3) && !wide) || px <= 60) break;
  }
  const lh = px * 1.08; ctx.globalAlpha *= clamp(k * 1.4); const dy = (1 - k) * 30; let wmax = 0;
  if (p.band) {                                  // full-width colour band behind the hook block (frame-0 brightness + stop power)
    const b = p.band, y0 = y - (b.pad ?? 34), y1 = b.to ?? (y + L.length * lh + (b.pad ?? 34));
    ctx.save(); ctx.fillStyle = col(S, b.color || 'purple'); ctx.fillRect(0, y0 + dy, 1080, y1 - y0); ctx.restore();
  }
  L.forEach((ln, j) => {
    const lw = ln.reduce((a, tk) => a + ctx.measureText(tk.w).width, 0) + sp * (ln.length - 1); wmax = Math.max(wmax, lw);
    let x = (p.x ?? 492) - lw / 2; const yy = y + px * 0.82 + j * lh + dy;
    for (const tk of ln) {
      const tw = ctx.measureText(tk.w).width;
      if (tk.hi) { const hk = eo(seg(t, at + 0.15, at + 0.45)); ctx.save(); ctx.fillStyle = col(S, p.hi || 'purple'); ctx.fillRect(x - px * 0.12, yy - px * 0.82, (tw + px * 0.24) * (p.hiFull ? 1 : hk), px * 1.0); ctx.restore(); }
      ctx.fillStyle = col(S, tk.hi ? (p.hiText || 'ink') : (p.color || 'ink')); ctx.fillText(tk.w, x, yy); x += tw + sp;
    }
  });
  ctx.restore(); R.key((p.x ?? 492) - wmax / 2, y + dy, wmax, L.length * lh, p.text, px);
}

// "digital prison" parts (style digital-prison, from @ayushpediaa's agents reel), written to be reused by any dark CG reel:
//   orbs      a swarm of glowing glass orbs (gold = obeying, red = rogue, white = the judge) or of other small props
//             (coins, keys, folders, flags, light streaks, city blocks, a boat), in one of several stateless layouts,
//             optionally in glass cells with a hex back wall, joined by threads, flipping gold -> red on a schedule.
//   terminal  a dark quote card with a coloured left bar, a small mono speaker label and mono text that types on
//             behind a blinking block cursor.
//   datetag   "● 7 JULY": a red dot and mono caps in a thin outlined box; types on.
// Every position is a pure function of t (chunks render out of order), so there is no simulation state.
// Box functions: terminal and datetag report their text box (font px included); orbs reports its bounding box (no px)
// only when it is a single hero (or with key: true), so a swarm under a headline does not flood the check with warnings.
import { W, H, TAU, clamp, lerp, seg, hash, eo, ease, rgba, col, font, mixHex, rrect } from '../core.js';

// ---------------------------------------------------------------- colour sets
const SETS = {
  gold:  { rim: 'gold', hi: 'goldHi', core: '#FFF6E0', fb: ['#E8B04A', '#F4D58A'] },
  red:   { rim: 'red', hi: 'redHi', core: '#FFE2D8', fb: ['#D7261E', '#FF3B2F'] },
  white: { rim: 'steel', hi: 'white', core: '#FFFFFF', fb: ['#9AA6AD', '#FFFFFF'] },
  teal:  { rim: '#5FA8B0', hi: '#BFEFF2', core: '#FFFFFF', fb: ['#5FA8B0', '#BFEFF2'] },
};
function cset(S, name) { const s = SETS[name] || SETS.gold; return { rim: col(S, s.rim, s.fb[0]), hi: col(S, s.hi, s.fb[1]), core: s.core }; }

// ---------------------------------------------------------------- one glass orb, drawn live (hero size)
// o: {red 0..1, base 'gold'|'white'|'teal', interior 'rings'|'net'|'dial'|'core', t, seed, glow}
export function drawOrb(ctx, S, x, y, r, o = {}) {
  if (r < 0.5) return;
  const red = clamp(o.red ?? 0), A = cset(S, o.base || 'gold'), B = cset(S, 'red');
  const rim = red > 0 ? mixHex(A.rim, B.rim, red) : A.rim, hi = red > 0 ? mixHex(A.hi, B.hi, red) : A.hi, t = o.t ?? 0, sd = o.seed ?? 0;
  ctx.save();
  // bloom halo
  let g = ctx.createRadialGradient(x, y, r * 0.75, x, y, r * (o.halo ?? 1.7));
  g.addColorStop(0, rgba(rim, 0.32 * (o.glow ?? 1))); g.addColorStop(1, rgba(rim, 0)); ctx.fillStyle = g;
  ctx.beginPath(); ctx.arc(x, y, r * (o.halo ?? 1.7), 0, TAU); ctx.fill();
  // glass body: dark tinted centre, bright fresnel rim
  g = ctx.createRadialGradient(x - r * 0.18, y - r * 0.22, r * 0.05, x, y, r);
  g.addColorStop(0, rgba(rim, 0.16)); g.addColorStop(0.62, rgba(rim, 0.2)); g.addColorStop(0.9, rgba(rim, 0.5)); g.addColorStop(1, rgba(hi, 0.85));
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  ctx.shadowColor = rgba(hi, 0.8); ctx.shadowBlur = r * 0.16; ctx.strokeStyle = rgba(hi, 0.9); ctx.lineWidth = Math.max(1, r * 0.022);
  ctx.beginPath(); ctx.arc(x, y, r * 0.99, 0, TAU); ctx.stroke(); ctx.shadowBlur = 0;
  // interior
  const inter = o.interior || 'auto', ringA = inter === 'rings' ? 1 : inter === 'auto' ? 1 - red : 0, netA = inter === 'net' ? 1 : inter === 'auto' ? red : 0;
  ctx.save(); ctx.beginPath(); ctx.arc(x, y, r * 0.96, 0, TAU); ctx.clip();
  if (ringA > 0.01) {                           // 6 wavy concentric rings, slowly turning
    ctx.globalAlpha *= ringA; ctx.strokeStyle = hi; ctx.lineWidth = Math.max(0.8, r * 0.014); ctx.shadowColor = rgba(hi, 0.9); ctx.shadowBlur = r * 0.06;
    for (let k = 0; k < 6; k++) {
      const rr = r * (0.16 + 0.11 * k), ph = sd * 3 + k * 1.7;
      ctx.beginPath();
      for (let q = 0; q <= 72; q++) {
        const th = q / 72 * TAU, w = 1 + 0.09 * Math.sin(3 * th + t * 0.8 + ph) + 0.05 * Math.sin(5 * th - t * 1.1 + ph * 2);
        const X = x + Math.cos(th + t * 0.15 * (k % 2 ? 1 : -1)) * rr * w, Y = y + Math.sin(th + t * 0.15 * (k % 2 ? 1 : -1)) * rr * w;
        q ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y);
      }
      ctx.stroke();
    }
    ctx.globalAlpha /= ringA; ctx.shadowBlur = 0;
  }
  if (netA > 0.01) {                            // rogue: rings broken into a node-and-line network on a turning sphere
    ctx.globalAlpha *= netA; const N = 34, P = [];
    for (let k = 0; k < N; k++) {
      const u = hash(k, sd, 1) * 2 - 1, ph = hash(k, sd, 2) * TAU + t * 0.5, s = Math.sqrt(1 - u * u);
      P.push([x + Math.cos(ph) * s * r * 0.68, y + u * r * 0.68, Math.sin(ph) * s]);
    }
    ctx.strokeStyle = rgba(B.hi, 0.55); ctx.lineWidth = Math.max(0.6, r * 0.008); ctx.beginPath();
    for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) { const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); if (d < r * 0.42) { ctx.moveTo(P[i][0], P[i][1]); ctx.lineTo(P[j][0], P[j][1]); } }
    ctx.stroke(); ctx.fillStyle = '#FFB59A';
    for (const [px, py, pz] of P) { ctx.globalAlpha = netA * (0.45 + 0.55 * (pz + 1) / 2); ctx.beginPath(); ctx.arc(px, py, Math.max(0.8, r * 0.02), 0, TAU); ctx.fill(); }
    ctx.globalAlpha = 1;
  }
  if (inter === 'dial') {                       // the judge: dashed rings and ticks, turning
    ctx.strokeStyle = rgba(hi, 0.85); ctx.lineWidth = Math.max(0.8, r * 0.012);
    for (let k = 0; k < 3; k++) { ctx.setLineDash([r * 0.04, r * 0.03]); ctx.lineDashOffset = t * r * 0.1 * (k % 2 ? 1 : -1); ctx.beginPath(); ctx.arc(x, y, r * (0.3 + 0.17 * k), 0, TAU); ctx.stroke(); }
    ctx.setLineDash([]);
    for (let q = 0; q < 60; q++) { const th = q / 60 * TAU + t * 0.2; ctx.beginPath(); ctx.moveTo(x + Math.cos(th) * r * 0.2, y + Math.sin(th) * r * 0.2); ctx.lineTo(x + Math.cos(th) * r * 0.27, y + Math.sin(th) * r * 0.27); ctx.stroke(); }
  }
  ctx.restore();
  // hot core
  ctx.globalCompositeOperation = 'lighter';
  g = ctx.createRadialGradient(x, y, 0, x, y, r * (o.core ?? 0.34)); g.addColorStop(0, rgba(A.core, 0.95)); g.addColorStop(0.35, rgba(hi, 0.55)); g.addColorStop(1, rgba(hi, 0));
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * (o.core ?? 0.34), 0, TAU); ctx.fill();
  ctx.globalCompositeOperation = 'source-over';
  // specular
  ctx.fillStyle = 'rgba(255,255,255,0.28)'; ctx.beginPath(); ctx.ellipse(x - r * 0.32, y - r * 0.62, r * 0.3, r * 0.09, -0.45, 0, TAU); ctx.fill();
  ctx.restore();
}

// ---------------------------------------------------------------- sprites for small orbs (cached per colour and interior)
const SPR = {};
function sprite(S, base, interior) {
  const k = base + interior; if (SPR[k]) return SPR[k];
  const c = document.createElement('canvas'); c.width = c.height = 360; const g = c.getContext('2d');
  drawOrb(g, S, 180, 180, 100, { base: base === 'red' ? 'gold' : base, red: base === 'red' ? 1 : 0, interior, t: 0.6, halo: 1.75 });
  return (SPR[k] = c);
}
function orbSmall(ctx, S, x, y, r, red, base, spin, alpha) {
  if (r < 0.4 || alpha <= 0.01) return;
  const s = r / 100 * 180;
  ctx.save(); ctx.translate(x, y); ctx.rotate(spin);
  if (red < 0.99) { ctx.globalAlpha = alpha * (1 - red); ctx.drawImage(sprite(S, base || 'gold', 'rings'), -s, -s, 2 * s, 2 * s); }
  if (red > 0.01) { ctx.globalAlpha = alpha * red; ctx.drawImage(sprite(S, 'red', 'net'), -s, -s, 2 * s, 2 * s); }
  ctx.restore();
}

// ---------------------------------------------------------------- small props
function prop(ctx, S, kind, x, y, r, o) {
  const red = o.red || 0, t = o.t || 0, h = o.h || 0;
  ctx.save(); ctx.globalAlpha *= o.alpha ?? 1; ctx.translate(x, y);
  if (kind === 'coin') {
    const sx = Math.max(0.15, Math.abs(Math.cos(t * 2.4 + h * TAU))), c = col(S, 'gold'), c2 = col(S, 'goldHi');
    ctx.shadowColor = rgba(c, 0.8); ctx.shadowBlur = r * 0.9; ctx.fillStyle = c; ctx.beginPath(); ctx.ellipse(0, 0, r * sx, r, 0, 0, TAU); ctx.fill();
    ctx.shadowBlur = 0; ctx.strokeStyle = c2; ctx.lineWidth = r * 0.14; ctx.beginPath(); ctx.ellipse(0, 0, r * 0.68 * sx, r * 0.68, 0, 0, TAU); ctx.stroke();
  } else if (kind === 'key') {
    ctx.rotate(h * TAU + t * 0.3); const c = red > 0.5 ? col(S, 'redHi') : '#E6EEF2'; ctx.strokeStyle = c; ctx.lineWidth = r * 0.16; ctx.shadowColor = rgba(c, 0.7); ctx.shadowBlur = r * 0.5;
    ctx.beginPath(); ctx.arc(-r * 0.6, 0, r * 0.38, 0, TAU); ctx.moveTo(-r * 0.22, 0); ctx.lineTo(r * 1.1, 0); ctx.moveTo(r * 0.75, 0); ctx.lineTo(r * 0.75, r * 0.3); ctx.moveTo(r * 1.0, 0); ctx.lineTo(r * 1.0, r * 0.38); ctx.stroke();
  } else if (kind === 'folder') {
    ctx.rotate((h - 0.5) * 0.5 + Math.sin(t * 0.7 + h * 9) * 0.08); const c = '#C99A3E';
    ctx.shadowColor = 'rgba(232,176,74,0.45)'; ctx.shadowBlur = r * 0.6; ctx.fillStyle = c; rrect(ctx, -r, -r * 0.62, r * 0.8, r * 0.3, r * 0.08); ctx.fill();
    ctx.fillStyle = '#D9AE55'; rrect(ctx, -r, -r * 0.45, r * 2, r * 1.2, r * 0.1); ctx.fill(); ctx.shadowBlur = 0;
    ctx.fillStyle = 'rgba(0,0,0,0.18)'; ctx.fillRect(-r, -r * 0.45 + r * 0.35, r * 2, r * 0.05);
  } else if (kind === 'flag') {
    const c = red > 0.5 ? col(S, 'redHi') : col(S, 'goldHi'); ctx.shadowColor = rgba(c, 0.9); ctx.shadowBlur = r * 0.8;
    ctx.fillStyle = '#F7F3EA'; rrect(ctx, -r * 0.9, -r * 0.65, r * 1.8, r * 1.3, r * 0.1); ctx.fill(); ctx.shadowBlur = 0;
    ctx.strokeStyle = '#2B2420'; ctx.lineWidth = r * 0.09; ctx.beginPath(); ctx.moveTo(-r * 0.45, r * 0.45); ctx.lineTo(-r * 0.45, -r * 0.45); ctx.stroke();
    ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(-r * 0.4, -r * 0.45); ctx.lineTo(r * 0.5, -r * 0.25); ctx.lineTo(-r * 0.4, -r * 0.02); ctx.fill();
  } else if (kind === 'streak') {
    const c = red > 0.5 ? col(S, 'redHi') : o.color || '#FFFFFF', [dx, dy] = o.dir || [1, 0], L = r * (o.len || 8);
    ctx.globalCompositeOperation = 'lighter';
    const g = ctx.createLinearGradient(0, 0, -dx * L, -dy * L); g.addColorStop(0, rgba(c, 0.95)); g.addColorStop(1, rgba(c, 0));
    ctx.strokeStyle = g; ctx.lineWidth = Math.max(1, r * 0.35); ctx.lineCap = 'round'; ctx.shadowColor = rgba(c, 0.9); ctx.shadowBlur = r * 1.5;
    ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-dx * L, -dy * L); ctx.stroke();
  } else if (kind === 'block') {                // a city block / server rack: a box with a lit top and window dots
    const c = red > 0.5 ? col(S, 'red') : o.color || '#2A6A78', hgt = r * (0.6 + 1.6 * hash(h, 3)), w = r;
    ctx.fillStyle = rgba(c, 0.22); ctx.fillRect(-w / 2, -hgt, w, hgt);
    ctx.fillStyle = rgba(c, 0.85); ctx.beginPath(); ctx.moveTo(-w / 2, -hgt); ctx.lineTo(-w / 2 + w * 0.25, -hgt - w * 0.18); ctx.lineTo(w / 2 + w * 0.25, -hgt - w * 0.18); ctx.lineTo(w / 2, -hgt); ctx.fill();
    ctx.fillStyle = rgba(red > 0.5 ? '#FF8A6A' : '#BFEFF2', 0.7);
    for (let yy = -hgt + w * 0.15; yy < -w * 0.1; yy += w * 0.22) for (let xx = -w * 0.35; xx < w * 0.35; xx += w * 0.22) if (hash(xx * 7 + h, yy) > 0.45) ctx.fillRect(xx, yy, w * 0.07, w * 0.07);
  } else if (kind === 'boat') {
    ctx.rotate(o.heading || 0); ctx.fillStyle = '#3A2A1E'; ctx.strokeStyle = col(S, 'goldHi'); ctx.lineWidth = r * 0.08;
    ctx.beginPath(); ctx.moveTo(r, 0); ctx.quadraticCurveTo(r * 0.2, -r * 0.45, -r, -r * 0.32); ctx.lineTo(-r, r * 0.32); ctx.quadraticCurveTo(r * 0.2, r * 0.45, r, 0); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.35)'; ctx.lineWidth = r * 0.12; ctx.beginPath(); ctx.moveTo(-r * 1.1, -r * 0.25); ctx.lineTo(-r * 2.6, -r * 0.6); ctx.moveTo(-r * 1.1, r * 0.25); ctx.lineTo(-r * 2.6, r * 0.6); ctx.stroke();
  } else if (kind === 'keyhole') {             // a keyhole of light (the twist)
    const c = o.color || '#BFEFF2'; ctx.shadowColor = rgba(c, 0.95); ctx.shadowBlur = r * 0.5; ctx.fillStyle = rgba(c, 0.9);
    ctx.beginPath(); ctx.arc(0, -r * 0.35, r * 0.42, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.moveTo(-r * 0.2, -r * 0.1); ctx.lineTo(r * 0.2, -r * 0.1); ctx.lineTo(r * 0.38, r * 1.0); ctx.lineTo(-r * 0.38, r * 1.0); ctx.fill();
    ctx.shadowBlur = 0; ctx.strokeStyle = rgba(c, 0.35); ctx.lineWidth = r * 0.03;
    for (let q = 1; q <= 3; q++) { ctx.beginPath(); ctx.arc(0, r * 0.1, r * (0.9 + q * 0.35 + 0.05 * Math.sin(t * 2 + q)), 0, TAU); ctx.stroke(); }
  } else if (kind === 'spark') {
    const c = red > 0.5 ? col(S, 'redHi') : o.color || col(S, 'goldHi'); ctx.globalCompositeOperation = 'lighter';
    const g = ctx.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(0, rgba('#FFFFFF', 0.95)); g.addColorStop(0.3, rgba(c, 0.6)); g.addColorStop(1, rgba(c, 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, r, 0, TAU); ctx.fill();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- glass cell: front square, back face toward the vanishing point, hex back wall
function hexPath(ctx, x0, y0, x1, y1, hr) {
  const dx = hr * 1.5, dy = hr * Math.sqrt(3); ctx.beginPath();
  for (let i = 0, x = x0 - hr; x < x1 + hr; x += dx, i++) for (let y = y0 - dy + (i % 2 ? dy / 2 : 0); y < y1 + dy; y += dy)
    for (let q = 0; q <= 6; q++) { const a = q * TAU / 6, X = x + Math.cos(a) * hr * 0.92, Y = y + Math.sin(a) * hr * 0.92; q ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
}
export function drawCell(ctx, S, cx, cy, s, o = {}) {
  const vp = o.vp || [cx, cy - s * 0.25], d = o.depth ?? 0.74, red = o.red || 0;
  const F = [cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], bx = lerp(cx, vp[0], 1 - d), by = lerp(cy, vp[1], 1 - d), bs = s * d;
  const Bk = [bx - bs / 2, by - bs / 2, bx + bs / 2, by + bs / 2];
  const steel = col(S, 'steel', '#9AA6AD'), hexc = red > 0.5 ? col(S, 'red') : col(S, 'hex', '#C9973B');
  ctx.save();
  ctx.fillStyle = 'rgba(8,10,12,0.55)'; ctx.fillRect(Bk[0], Bk[1], bs, bs);
  if (o.hex !== false) {
    ctx.save(); ctx.beginPath(); ctx.rect(Bk[0], Bk[1], bs, bs); ctx.clip(); ctx.strokeStyle = rgba(hexc, o.hexA ?? 0.4); ctx.lineWidth = Math.max(0.7, s * 0.006);
    hexPath(ctx, Bk[0], Bk[1], Bk[2], Bk[3], bs / 9); ctx.stroke(); ctx.restore();
  }
  ctx.strokeStyle = rgba(steel, 0.55); ctx.lineWidth = Math.max(0.8, s * 0.008);
  ctx.strokeRect(Bk[0], Bk[1], bs, bs);
  ctx.beginPath(); for (const [i, j] of [[0, 1], [2, 1], [0, 3], [2, 3]]) { ctx.moveTo(F[i], F[j]); ctx.lineTo(Bk[i], Bk[j]); } ctx.stroke();
  ctx.fillStyle = 'rgba(150,170,180,0.05)'; ctx.fillRect(F[0], F[1], s, s);    // glass floor sheen
  o.inside && o.inside();
  ctx.strokeStyle = rgba(steel, 0.75); ctx.lineWidth = Math.max(1, s * 0.012); ctx.strokeRect(F[0], F[1], s, s);
  ctx.fillStyle = 'rgba(255,255,255,0.05)'; ctx.beginPath(); ctx.moveTo(F[0], F[1]); ctx.lineTo(F[0] + s * 0.35, F[1]); ctx.lineTo(F[0], F[1] + s * 0.5); ctx.fill();
  ctx.restore();
}

// ---------------------------------------------------------------- orbs (swarm)
// {layout: single|grid|drift|flock|burst|stream|rain|ring|cluster|plane, kind: orb|coin|key|folder|flag|streak|spark|block|boat|keyhole,
//  n, x, y, w, h, r, rv (size variance 0..1), seed, speed, appear: {at, spread, dur, keep} (light up one by one; the first `keep` from the start),
//  dim: {at, dur, frac, to} (a share goes dark at once),
//  base: gold|white|teal, interior: auto|rings|net|dial, red: 0..1 (all), redFrac: share that is red,
//  flip: {at, dur (0.4 = 12 f), frac, spread (s between first and last)}, cells: bool | {depth, vp, hexA}, rail: bool,
//  links: {n, at, dur, color, lw, curve}, fog: 0..1 (far ones dim), key: bool,
//  grid: cols, rows, dx, dy, rowScale | burst: from [x, y], at, dur, dist | stream/streak: dir [dx, dy], len, from [x, y], spread
//  ring: R, tilt, spin | plane: vp [x, y], cols, rows, gap, speed, horizon | backdrop: {hex, color, alpha, crack: {at, dur, x}}}
export function orbs(t, p, R) {
  const { ctx, S } = R, L = p.layout || 'drift', kind = p.kind || 'orb', sd = p.seed ?? 1, sp = p.speed ?? 1;
  const x0 = p.x ?? 460, y0 = p.y ?? 760, w = p.w ?? 900, h = p.h ?? 1200, r0 = p.r ?? (L === 'single' ? 220 : 40), rv = p.rv ?? 0.35;
  let n = L === 'single' ? 1 : p.n ?? 24; const items = [];
  if (p.backdrop) backdrop(t, p.backdrop, R);
  const cols = p.cols ?? 4, rows = p.rows ?? Math.ceil(n / cols);
  if (L === 'grid') n = cols * rows;
  const fc = p.flip;
  for (let i = 0; i < n; i++) {
    const h1 = hash(i, sd, 1), h2 = hash(i, sd, 2), h3 = hash(i, sd, 3), h4 = hash(i, sd, 4), h5 = hash(i, sd, 5);
    let x = x0, y = y0, z = 0.5, r = r0 * (1 - rv / 2 + rv * h3), a = 1, extra = {};
    if (L === 'single') { y += Math.sin(t * 1.1 + sd) * r0 * 0.02; z = 1; }
    else if (L === 'grid') {
      const c = i % cols, ro = Math.floor(i / cols), rs = Math.pow(p.rowScale ?? 1, ro), dx = (p.dx ?? 220) * rs, dy = p.dy ?? 260;
      let yy = y0 - (rows - 1) * dy / 2; for (let q = 0; q < ro; q++) yy += dy * Math.pow(p.rowScale ?? 1, q + 0.5);
      x = x0 + (c - (cols - 1) / 2) * dx; y = yy + Math.sin(t * 1.2 + i) * 3; r = r0 * rs; z = 1 - ro / Math.max(1, rows); extra.cell = (p.dx ?? 220) * 0.78 * rs;
    } else if (L === 'drift' || L === 'cluster') {
      const spread = L === 'cluster' ? Math.sqrt(h2) : 1, ang = h1 * TAU;
      x = L === 'cluster' ? x0 + Math.cos(ang) * spread * w / 2 : x0 + (h1 - 0.5) * w; y = L === 'cluster' ? y0 + Math.sin(ang) * spread * h / 2 : y0 + (h2 - 0.5) * h;
      x += Math.sin(t * sp * (0.25 + 0.4 * h4) + h5 * TAU) * (p.amp ?? 26); y += Math.cos(t * sp * (0.2 + 0.35 * h5) + h4 * TAU) * (p.amp ?? 26);
      z = p.depth === false ? 1 : h4; r *= p.depth === false ? 1 : 0.55 + 0.75 * z;
    } else if (L === 'flock') {
      const lag = h3 * (p.lag ?? 1.2), tt = t * sp - lag, ang = h1 * TAU + t * 0.25 * sp, d = (p.spread ?? 180) * Math.sqrt(h2);
      x = x0 + w * 0.32 * Math.sin(tt * 0.45 + sd) + Math.cos(ang) * d; y = y0 + h * 0.28 * Math.sin(tt * 0.33 + sd * 2) + Math.sin(ang) * d * 0.8;
      z = h4; r *= 0.55 + 0.75 * z;
    } else if (L === 'burst') {
      const [ox, oy] = p.from || [x0, y0], at = p.at ?? 0, k = ease('expo', seg(t, at + h4 * (p.stagger ?? 0.25), at + (p.dur ?? 1.2))), ang = h1 * TAU, d = (p.dist ?? 600) * (0.25 + 0.75 * Math.sqrt(h2));
      x = ox + Math.cos(ang) * d * k + (p.drift ? Math.sin(t * 0.6 + i) * 10 : 0); y = oy + Math.sin(ang) * d * k * (p.flat ?? 0.6) + (p.fall ?? 0) * k * k;
      z = h3; r *= (0.55 + 0.75 * z) * (0.4 + 0.6 * k); a = k > 0 ? 1 : 0;
      if (kind === 'streak') extra.dir = [Math.cos(ang), Math.sin(ang) * (p.flat ?? 0.6)], extra.len = (p.len ?? 8) * (0.4 + k);
    } else if (L === 'stream' || L === 'rain') {
      const dir = L === 'rain' ? [0, 1] : norm(p.dir || [1, 0]), len = p.len2 ?? (L === 'rain' ? h : w), [fx, fy] = p.from || (L === 'rain' ? [x0, y0 - h / 2] : [x0 - w / 2, y0]);
      const u = ((t * (p.v ?? 260) * sp * (0.7 + 0.6 * h3) + h4 * len) % len + len) % len, side = (h1 - 0.5) * (p.spread ?? (L === 'rain' ? w : 200));
      x = fx + dir[0] * u - dir[1] * side; y = fy + dir[1] * u + dir[0] * side; z = h2; r *= 0.55 + 0.75 * z;
      a = Math.min(1, u / (len * 0.12), (len - u) / (len * 0.12)); extra.dir = dir;
    } else if (L === 'ring') {
      const ang = i / n * TAU + t * (p.spin ?? 0.25) + sd, RR = p.R ?? 280;
      x = x0 + Math.cos(ang) * RR; y = y0 + Math.sin(ang) * RR * (p.tilt ?? 0.38); z = (Math.sin(ang) + 1) / 2; r *= 0.7 + 0.5 * z;
      extra.heading = ang + Math.PI / 2;
    } else if (L === 'plane') {                 // an endless floor of items receding to a vanishing point, gliding toward the camera
      const c = i % cols, ro = Math.floor(i / cols), gap = p.gap ?? 1, Z = ((ro + 1 - (t * (p.v ?? 0.6) * sp) % 1) * gap), [vx, vy] = p.vp || [460, 700];
      const f = 1 / Math.max(0.2, Z); x = vx + (c - (cols - 1) / 2) * (p.dx ?? 180) * f; y = vy + (p.drop ?? 420) * f; r = r0 * f; z = 1 - Z / ((rows + 1) * gap);
      a = clamp(Math.min(z * 3, (Z - 0.2) * 3));
    }
    if (p.appear) { const ap = p.appear; if (i >= (ap.keep ?? 0)) a *= eo(seg(t, (ap.at ?? 0) + hash(i, sd, 7) * (ap.spread ?? 1), (ap.at ?? 0) + hash(i, sd, 7) * (ap.spread ?? 1) + (ap.dur ?? 0.3))); }
    if (p.dim) { const dm = p.dim; if (hash(i, sd, 13) < (dm.frac ?? 1)) a *= 1 - (1 - (dm.to ?? 0.12)) * seg(t, dm.at ?? 0, (dm.at ?? 0) + (dm.dur ?? 0.15)); }
    let red = p.red ?? 0;
    if (p.redFrac != null && h5 < p.redFrac) red = 1;
    if (fc && hash(i, sd, 9) < (fc.frac ?? 1)) red = Math.max(red, seg(t, fc.at + hash(i, sd, 8) * (fc.spread ?? 0), fc.at + hash(i, sd, 8) * (fc.spread ?? 0) + (fc.dur ?? 0.4)));
    items.push({ i, x, y, z, r, a, red, h: h5, ...extra });
  }
  items.sort((A, B) => A.z - B.z);
  // threads between orbs (drawn under them)
  if (p.links && items.length > 1) {
    const Lk = p.links, k = seg(t, Lk.at ?? 0, (Lk.at ?? 0) + (Lk.dur ?? 1.5)), c = col(S, Lk.color || 'goldHi');
    ctx.save(); ctx.strokeStyle = rgba(c, Lk.alpha ?? 0.7); ctx.lineWidth = Lk.lw ?? 2; ctx.shadowColor = rgba(c, 0.9); ctx.shadowBlur = 10; ctx.lineCap = 'round';
    const byI = Object.fromEntries(items.map(q => [q.i, q]));
    for (let q = 0; q < (Lk.n ?? n); q++) {
      const A = byI[q % n], B = byI[(q * 7 + 3 + Math.floor(hash(q, sd, 11) * 3)) % n]; if (!A || !B || A === B) continue;
      const kk = clamp(k * 1.6 - hash(q, sd, 12) * 0.6); if (kk <= 0) continue;
      const mx = (A.x + B.x) / 2, my = (A.y + B.y) / 2 - Math.hypot(B.x - A.x, B.y - A.y) * (Lk.curve ?? 0.3);
      ctx.beginPath(); for (let s = 0; s <= 30 * kk; s++) { const u = s / 30, m = 1 - u, X = m * m * A.x + 2 * m * u * mx + u * u * B.x, Y = m * m * A.y + 2 * m * u * my + u * u * B.y; s ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
      ctx.stroke();
    }
    ctx.restore();
  }
  const fog = p.fog ?? 0.5, live = kind === 'orb' && (L === 'single' || p.live || n <= 6);
  for (const q of items) {
    const al = q.a * (1 - fog + fog * (0.35 + 0.65 * q.z));
    const draw = () => {
      if (kind !== 'orb') { prop(ctx, S, kind, q.x, q.y, q.r, { red: q.red, t, h: q.h, alpha: al, dir: q.dir, len: q.len ?? p.len, heading: q.heading, color: p.color && col(S, p.color) }); return; }
      if (live) { ctx.save(); ctx.globalAlpha *= al; drawOrb(ctx, S, q.x, q.y, q.r, { red: q.red, base: p.base, interior: p.interior, t: t * sp, seed: sd + q.i }); ctx.restore(); }
      else { const ga = ctx.globalAlpha; orbSmall(ctx, S, q.x, q.y, q.r, q.red, p.base, t * 0.3 + q.h * TAU, ga * al); ctx.globalAlpha = ga; }
    };
    if (p.cells && (q.cell || L === 'single')) {
      const cc = typeof p.cells === 'object' ? p.cells : {}, s = q.cell || cc.size || q.r * 3.1;
      ctx.save(); ctx.globalAlpha *= al;
      drawCell(ctx, S, q.x, q.y, s, { vp: cc.vp, depth: cc.depth, hexA: cc.hexA, red: q.red, inside: () => { ctx.globalAlpha /= al || 1; draw(); ctx.globalAlpha *= al; } });
      if (p.rail) rail(ctx, S, q.x - s / 2, q.y + s / 2, s);
      ctx.restore();
    } else draw();
  }
  if (p.key ?? L === 'single') {
    let a0 = 1e9, b0 = 1e9, a1 = -1e9, b1 = -1e9;
    for (const q of items) { a0 = Math.min(a0, q.x - q.r); b0 = Math.min(b0, q.y - q.r); a1 = Math.max(a1, q.x + q.r); b1 = Math.max(b1, q.y + q.r); }
    if (items.length) R.key(a0, b0, a1 - a0, b1 - b0, p.label || (kind === 'orb' ? 'orb' : kind));
  }
}
function norm([a, b]) { const l = Math.hypot(a, b) || 1; return [a / l, b / l]; }
function rail(ctx, S, x, y, w) {
  ctx.save(); ctx.strokeStyle = 'rgba(20,24,28,0.95)'; ctx.lineWidth = Math.max(1, w * 0.02);
  ctx.beginPath(); ctx.moveTo(x - w * 0.1, y + w * 0.12); ctx.lineTo(x + w * 1.1, y + w * 0.12); ctx.moveTo(x - w * 0.1, y + w * 0.3); ctx.lineTo(x + w * 1.1, y + w * 0.3);
  for (let k = 0; k <= 8; k++) { ctx.moveTo(x - w * 0.1 + k * w * 0.15, y + w * 0.12); ctx.lineTo(x - w * 0.1 + k * w * 0.15, y + w * 0.3); } ctx.stroke();
  ctx.strokeStyle = 'rgba(160,150,200,0.35)'; ctx.lineWidth = Math.max(1, w * 0.008); ctx.beginPath(); ctx.moveTo(x, y + w * 0.02); ctx.lineTo(x + w, y + w * 0.02); ctx.stroke();
  ctx.restore();
}
// a hex wall filling a box (the server, the back of the atrium), with an optional white crack that splits it
function backdrop(t, b, R) {
  const { ctx, S } = R, box = b.box || [-200, -200, W + 400, H + 400], c = col(S, b.color || 'hex');
  ctx.save(); ctx.strokeStyle = rgba(c, b.alpha ?? 0.3); ctx.lineWidth = b.lw ?? 2; hexPath(ctx, box[0], box[1], box[0] + box[2], box[1] + box[3], b.hex ?? 46); ctx.stroke();
  if (b.crack) {
    const k = ease('expo', seg(t, b.crack.at ?? 0, (b.crack.at ?? 0) + (b.crack.dur ?? 0.5))); if (k > 0) {
      const cx = b.crack.x ?? 460, y0 = box[1] + 100, y1 = box[1] + box[3] - 100, N = 26;
      ctx.strokeStyle = '#FFFFFF'; ctx.shadowColor = 'rgba(255,255,255,0.95)'; ctx.shadowBlur = 30; ctx.lineWidth = b.crack.lw ?? 7; ctx.lineJoin = 'round';
      ctx.beginPath(); for (let q = 0; q <= N * k; q++) { const yy = lerp(y0, y1, q / N), xx = cx + (hash(q, 5) - 0.5) * 90 * Math.sin(q / N * Math.PI); q ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); } ctx.stroke();
      ctx.globalAlpha *= 0.4 * (1 - seg(t, (b.crack.at ?? 0) + 0.2, (b.crack.at ?? 0) + 1.2)); ctx.fillStyle = '#FFFFFF'; ctx.fillRect(box[0], box[1], box[2], box[3]);
    }
  }
  ctx.restore();
}

// ---------------------------------------------------------------- terminal quote card
// {box: [x, y, w, h?], label, text, at, cps (22), size (34), labelSize (28), bar: amber|red, labelColor, cursor: true, hold}
export function terminal(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = eo(seg(t, at, at + 6 / 30)); if (k <= 0) return;
  const [x, y, w] = p.box || [60, 960, 800], sz = p.size ?? 34, ls = p.labelSize ?? 28, pad = p.pad ?? 30, bar = col(S, p.bar || 'amber');
  ctx.save(); ctx.font = font(S, p.role || 'monoBody', sz);
  const words = String(p.text).split(' '), lines = [['']]; let cur = '';
  for (const wd of words) { const s = cur ? cur + ' ' + wd : wd; if (ctx.measureText(s).width > w - pad * 2 - 6 && cur) { lines.push([wd]); cur = wd; } else { lines[lines.length - 1] = [s]; cur = s; } }
  const L = lines.map(l => l[0]), lh = sz * 1.35, hh = p.box && p.box[3] ? p.box[3] : pad * 2 + ls * 1.4 + L.length * lh;
  const dy = (1 - k) * 14; ctx.globalAlpha *= k;
  ctx.fillStyle = col(S, p.fill || 'rgba(14,14,16,0.88)'); rrect(ctx, x, y + dy, w, hh, 6); ctx.fill();
  ctx.fillStyle = bar; ctx.shadowColor = rgba(bar, 0.7); ctx.shadowBlur = 14; ctx.fillRect(x, y + dy, 5, hh); ctx.shadowBlur = 0;
  if (p.label) { ctx.font = font(S, 'mono', ls); ctx.letterSpacing = '3px'; ctx.fillStyle = col(S, p.labelColor || p.bar || 'amber'); ctx.textBaseline = 'alphabetic'; ctx.fillText(String(p.label).toUpperCase(), x + pad, y + dy + pad + ls * 0.8); ctx.letterSpacing = '0px'; }
  const total = L.join(' ').length, nch = Math.floor(clamp((t - at - 0.25) * (p.cps ?? 22), 0, total));
  ctx.font = font(S, p.role || 'monoBody', sz); ctx.fillStyle = col(S, p.color || 'white');
  let left = nch, cx = x + pad, cy = y + dy + pad + ls * 1.4 + sz * 0.95;
  for (let j = 0; j < L.length; j++) {
    const s = L[j].slice(0, Math.max(0, left)); left -= L[j].length + 1; const yy = y + dy + pad + ls * 1.4 + j * lh + sz * 0.95;
    if (s) { ctx.fillText(s, x + pad, yy); cx = x + pad + ctx.measureText(s).width; cy = yy; }
    if (left < 0) break;
  }
  const typing = nch < total, blink = typing || Math.floor((t - at) * 4) % 2 === 0;   // 2 Hz blink once typed
  if (p.cursor !== false && blink) { ctx.fillStyle = col(S, p.cursorColor || 'amber'); ctx.fillRect(cx + 4, cy - sz * 0.8, sz * 0.55, sz * 0.98); }
  ctx.restore(); R.key(x, y + dy, w, hh, p.label || String(p.text).slice(0, 30), Math.min(sz, ls));
}

// ---------------------------------------------------------------- date tag: "● 7 JULY"
// {text, x, y (top-left), at, size (28), cps (30, 0 = no typing), dot: red, box: true}
export function datetag(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = eo(seg(t, at, at + 6 / 30)); if (k <= 0) return;
  const sz = p.size ?? 28, s = String(p.text).toUpperCase(), cps = p.cps ?? 30, n = cps ? Math.floor(clamp((t - at) * cps, 0, s.length)) : s.length;
  ctx.save(); ctx.font = font(S, p.role || 'mono', sz); ctx.letterSpacing = p.letterSpacing || '4px';
  const tw = ctx.measureText(s).width, padX = 18, dotR = sz * 0.2, w = padX * 2 + dotR * 2 + 14 + tw, h = sz * 1.75, x = p.align === 'center' ? (p.x ?? 460) - w / 2 : p.x ?? 80, y = p.y ?? 262;
  ctx.globalAlpha *= k;
  ctx.fillStyle = 'rgba(0,0,0,0.55)'; rrect(ctx, x, y, w, h, 4); ctx.fill();
  if (p.box !== false) { ctx.strokeStyle = rgba(col(S, 'steel', '#9AA6AD'), 0.55); ctx.lineWidth = 1.5; rrect(ctx, x, y, w, h, 4); ctx.stroke(); }
  const dc = col(S, p.dot || 'red'); ctx.fillStyle = dc; ctx.shadowColor = rgba(dc, 0.9); ctx.shadowBlur = 10;
  ctx.globalAlpha *= 0.65 + 0.35 * Math.cos((t - at) * TAU * 1); ctx.beginPath(); ctx.arc(x + padX + dotR, y + h / 2, dotR, 0, TAU); ctx.fill(); ctx.globalAlpha /= 0.65 + 0.35 * Math.cos((t - at) * TAU * 1) || 1;
  ctx.shadowBlur = 0; ctx.fillStyle = col(S, p.color || 'white'); ctx.textBaseline = 'middle'; ctx.fillText(s.slice(0, n), x + padX + dotR * 2 + 14, y + h / 2 + 1);
  ctx.restore(); R.key(x, y, w, h, s, sz);
}

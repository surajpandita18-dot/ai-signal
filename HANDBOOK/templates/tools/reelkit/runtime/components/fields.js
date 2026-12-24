// Background fields and full-frame effects. Every component: fn(t, params, R) with t = scene-local seconds.
import { W, H, TAU, clamp, lerp, seg, hash, rgba, col, ease } from '../core.js';

// navy grid (graduate_ml): flat field + 1 px grid in world space; follows a named camera so the grid moves with the diagram
export function grid(t, p, R) {
  const { ctx, S } = R;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = col(S, p.color || 'bg'); ctx.fillRect(0, 0, W, H);
  const cam = p.camera ? R.camAt(p.camera, R.abs) : { s: 1, fx: 0, fy: 0, tx: 0, ty: 0 };
  const step = (p.step || 90) * cam.s, ox = cam.tx - cam.fx * cam.s, oy = cam.ty - cam.fy * cam.s;
  if (step > 18) {
    ctx.save(); ctx.strokeStyle = col(S, p.grid || 'grid'); ctx.lineWidth = 1; ctx.globalAlpha *= p.gridAlpha ?? 1; ctx.beginPath();
    for (let x = ((ox % step) + step) % step; x < W; x += step) { ctx.moveTo(Math.round(x) + 0.5, 0); ctx.lineTo(Math.round(x) + 0.5, H); }
    for (let y = ((oy % step) + step) % step; y < H; y += step) { ctx.moveTo(0, Math.round(y) + 0.5); ctx.lineTo(W, Math.round(y) + 0.5); }
    ctx.stroke(); ctx.restore();
  }
  if (p.lift) lift(t, { ...p.lift }, R);
}
// soft radial light behind the active element
export function lift(t, p, R) {
  const { ctx, S } = R; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const x = p.x ?? 492, y = p.y ?? 860, r = p.r ?? 900, c = col(S, p.color || 'lift');
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, c); g.addColorStop(1, rgba(c, 0));
  ctx.globalAlpha *= p.a ?? 1; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
}
export function vignette(t, p, R) {
  const { ctx } = R; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalCompositeOperation = 'multiply'; ctx.globalAlpha *= p.strength ?? p.amount ?? 0.15;   // 'amount' accepted too (r11 gen.py passed it)
  const cx = p.x ?? 492, cy = p.y ?? 860, g = ctx.createRadialGradient(cx, cy, p.r0 ?? 420, cx, cy, p.r1 ?? 1250);
  g.addColorStop(0, '#FFFFFF'); g.addColorStop(1, '#000000'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
}
// monochrome grain, re-seeded at `fps` (12 by default) so it reads as film, not noise
let GRAIN = null;
export function grain(t, p, R) {
  const { ctx } = R;
  if (!GRAIN) {
    GRAIN = [];
    for (let k = 0; k < 4; k++) { const c = document.createElement('canvas'); c.width = 256; c.height = 256; const g = c.getContext('2d'), d = g.createImageData(256, 256);
      for (let i = 0; i < d.data.length; i += 4) { const v = Math.floor(hash(i, k, 3) * 255); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
      g.putImageData(d, 0, 0); GRAIN.push(c); }
  }
  const fr = ((Math.floor(R.abs * (p.fps || 12)) % 4) + 4) % 4;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= p.amount ?? 0.015; ctx.globalCompositeOperation = 'overlay';
  ctx.fillStyle = ctx.createPattern(GRAIN[fr], 'repeat'); ctx.fillRect(0, 0, W, H); ctx.restore();
}
// pale studio (@princegupta.ai look): radial #E8E9DD -> #DBDCD0, grain, no grid
export function studio(t, p, R) {
  const { ctx, S } = R; ctx.setTransform(1, 0, 0, 1, 0, 0);
  const x = p.x ?? 492, y = p.y ?? 820, g = ctx.createRadialGradient(x, y, 0, x, y, p.r ?? 1100);
  g.addColorStop(0, col(S, p.center || 'bg')); g.addColorStop(1, col(S, p.edge || 'bgEdge'));
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (p.grain !== false) grain(t, { amount: p.grainAmount ?? 0.03 }, R);
}
// black space: #050505, faint 120 px grid, twinkling stars
export function space(t, p, R) {
  const { ctx, S } = R; ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = col(S, p.color || 'space', '#050505'); ctx.fillRect(0, 0, W, H);
  const step = p.step || 120;
  ctx.save(); ctx.strokeStyle = col(S, p.grid || 'spaceGrid', '#0E0E0E'); ctx.globalAlpha *= p.gridAlpha ?? 0.4; ctx.lineWidth = 1; ctx.beginPath();
  for (let x = 0; x < W; x += step) { ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, H); }
  for (let y = 0; y < H; y += step) { ctx.moveTo(0, y + 0.5); ctx.lineTo(W, y + 0.5); }
  ctx.stroke(); ctx.restore();
  const n = p.stars ?? 90; ctx.save(); ctx.fillStyle = '#FFFFFF';
  for (let k = 0; k < n; k++) {
    const x = hash(k, 1) * W, y = hash(k, 2) * H, r = 0.6 + hash(k, 3) * 0.8;
    ctx.globalAlpha = (0.3 + 0.5 * hash(k, 4)) * (0.75 + 0.25 * Math.sin(R.abs * (1 + 2 * hash(k, 5)) + k));
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
// night gradient (robot-noir): vertical gradient + heavier vignette
export function night(t, p, R) {
  const { ctx, S } = R; ctx.setTransform(1, 0, 0, 1, 0, 0);
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, col(S, p.top || 'n0')); g.addColorStop(1, col(S, p.bottom || 'n2'));
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (p.vignette !== false) vignette(t, { strength: p.vignette ?? 0.35 }, R);
}
// photo or video plate, cover-fit, with Ken Burns. src: image path (in the reel dir) or media: id of an extracted clip.
// kb: {from: {s, x, y}, to: {s, x, y}, ease} with x/y the focus point in 0..1 of the image.
export function plate(t, p, R) {
  const { ctx } = R;
  const dur = Math.max(0.01, (R.scene.t1 - R.scene.t0));
  const im = p.media ? R.frame(p.media, (p.trim || 0) + t * (p.rate || 1)) : R.img(p.src);
  if (!im) return;
  const box = p.box || [0, 0, W, H];
  const kb = p.kb || { from: { s: 1.0 }, to: { s: 1.06 } };
  const k = ease(kb.ease || 'lin', t / dur), f = kb.from || {}, e = kb.to || {};
  const s = lerp(f.s ?? 1, e.s ?? 1.06, k), fx = lerp(f.x ?? 0.5, e.x ?? 0.5, k), fy = lerp(f.y ?? 0.5, e.y ?? 0.5, k);
  const base = Math.max(box[2] / im.width, box[3] / im.height) * s, dw = im.width * base, dh = im.height * base;
  const x = box[0] + box[2] / 2 - fx * dw + (0.5 - 0.5) * 0, y = box[1] + box[3] / 2 - fy * dh;
  ctx.save();
  if (p.radius) { ctx.beginPath(); ctx.roundRect(box[0], box[1], box[2], box[3], p.radius); ctx.clip(); }
  else { ctx.beginPath(); ctx.rect(box[0], box[1], box[2], box[3]); ctx.clip(); }
  ctx.drawImage(im, clamp(x, box[0] + box[2] - dw, box[0]), clamp(y, box[1] + box[3] - dh, box[1]), dw, dh);
  if (p.dim) { ctx.fillStyle = `rgba(0,0,0,${p.dim})`; ctx.fillRect(box[0], box[1], box[2], box[3]); }
  if (p.fadeBottom) { const g = ctx.createLinearGradient(0, p.fadeBottom[0], 0, p.fadeBottom[1]); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${p.fadeBottom[2] ?? 0.85})`); ctx.fillStyle = g; ctx.fillRect(box[0], box[1], box[2], box[3]); }
  ctx.restore();
}
// red alarm light washing in from one side (robot-noir); pulses: list of scene-local times (0.5 s each)
export function strobe(t, p, R) {
  const { ctx, S } = R;
  let e = p.level ?? 0;
  for (const q of p.pulses || []) { const u = (t - q) / (p.len || 0.5); if (u >= 0 && u < 1) e = Math.max(e, Math.pow(Math.sin(Math.PI * u), 0.6)); }
  if (e <= 0.002) return;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha *= e * (p.amount ?? 0.55);
  const side = p.side ?? 1, x0 = side > 0 ? W : 0, g = ctx.createLinearGradient(x0, 0, x0 - side * W * (p.reach ?? 0.85), 0);
  g.addColorStop(0, col(S, p.color || 'alarm', '#E5483B')); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
}
// soft drifting foreground smoke (steady state: same look at any loop point)
export function smoke(t, p, R) {
  const { ctx, S } = R, n = p.n ?? 9, y0 = p.y0 ?? 1300, y1 = p.y1 ?? 1920;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = `blur(${p.blur ?? 26}px)`; ctx.fillStyle = col(S, p.color || 'smoke', '#8C93A0');
  for (let k = 0; k < n; k++) {
    const sp = 14 + 22 * hash(k, 7), x = ((hash(k, 1) * (W + 600) + R.abs * sp) % (W + 600)) - 300, y = lerp(y0, y1, hash(k, 2));
    ctx.globalAlpha = (p.alpha ?? 0.35) * (0.5 + 0.5 * hash(k, 3)); ctx.beginPath(); ctx.ellipse(x, y, 160 + 140 * hash(k, 4), 70 + 50 * hash(k, 5), 0, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
// drifting glowing embers / spice sparks (r29 Dune look): n particles rise and sway, additive glow, deterministic per abs time.
// params: n (60), color '#FFB347', speed (40 px/s up), size (2-7 px), alpha (0.85), y0/y1 (spawn band), drift (px/s sideways)
export function embers(t, p, R) {
  const { ctx } = R, n = p.n ?? 60, T = R.abs, sp = p.speed ?? 40, a0 = p.alpha ?? 0.85;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'lighter';
  for (let k = 0; k < n; k++) {
    const v = sp * (0.5 + hash(k, 11)), span = H + 200, y = ((hash(k, 12) * span - T * v) % span + span) % span - 100;
    const x = hash(k, 13) * W + Math.sin(T * (0.4 + hash(k, 14)) + k) * 30 + T * (p.drift ?? 6) * (hash(k, 15) - 0.5);
    const r = (p.size ?? 2) + 5 * hash(k, 16) * hash(k, 17), fl = 0.55 + 0.45 * Math.sin(T * (2 + 3 * hash(k, 18)) + k * 1.7);
    const g = ctx.createRadialGradient(x, y, 0, x, y, r * 3.2);
    g.addColorStop(0, `rgba(255,236,190,${a0 * fl})`); g.addColorStop(0.3, `rgba(255,150,50,${0.7 * a0 * fl})`); g.addColorStop(1, 'rgba(255,90,20,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * 3.2, 0, TAU); ctx.fill();
  }
  ctx.restore();
}
// flat colour fill (for hard-cut cards and the seam)
export function fill(t, p, R) { const { ctx, S } = R; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = col(S, p.color || 'bg'); ctx.fillRect(0, 0, W, H); ctx.restore(); }

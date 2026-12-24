// docfx: effects for the @attentioncompound doc look (ref De9yb6rMm2s, r13, 17 Dec 2026). Additive to doc.js; nothing here
// changes an existing component's default output.
//   doc.strobe      0.1-0.2 s source flipper (photo / clip / dimmed-dark inserts; never pure black against bright at 10 Hz)
//   doc.beamcard    white paper with a soft diagonal light beam, a photo/clip card on it (optional selection handles)
//   doc.handlecard  card on black with white corner handles (a selection in an editor)
//   doc.torn        torn / aged paper photo collage, one continuous linear pan
//   doc.sticker     PNG or vector sticker (devil horns) with a spring bounce
//   doc.vhs         VHS / noise line overlay (scanlines, rolling band, slice jitter, static)
//   doc.money       bill stop-motion (a new bill every 0.1 s with jitter) on dark fabric
//   doc.logo        glowing spaced wordmark + amber four-point star, blooms in, scales down and fades
//   doc.records     "same person" UI: name rows slide in and merge into one record card
//   doc.ruler       HUD tick ruler with numbers (horizontal + vertical, centre cross)
//   doc.hudframe    SCAN / NO MATCH HUD frames
//   doc.fishwall    curved fisheye wall of tiles (also doc.wall {mode:'fisheye'})
//   doc.band        centred 16:9 band on a dark fill made of the same clip (also doc.grid layout 'band')
// Shared helpers exported for doc.js: lookFilter (invert / threshold / sepia...), edgeGlow (Sobel), vhsOver, whip, snapshot.
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back, col, rgba } from '../core.js';
import { SANS, SERIF, MONO } from './fontkit.js';

// ---------------------------------------------------------------- helpers
export function coverDraw(ctx, im, box, s = 1, fx = 0.5, fy = 0.5) {
  const base = Math.max(box[2] / im.width, box[3] / im.height) * s, dw = im.width * base, dh = im.height * base;
  ctx.drawImage(im, clamp(box[0] + box[2] / 2 - fx * dw, box[0] + box[2] - dw, box[0]), clamp(box[1] + box[3] / 2 - fy * dh, box[1] + box[3] - dh, box[1]), dw, dh);
}
export function src(R, p, t) { return p.media ? R.frame(p.media, (p.trim || 0) + Math.max(0, t - (p.at || 0)) * (p.rate || 1)) : (p.src ? R.img(p.src) : null); }
const dpr = ctx => { const m = ctx.getTransform(); return Math.hypot(m.a, m.b) || 1; };   // device px per canvas unit (draft = 0.5)
function mkCanvas(w, h) { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; }
const mulberry = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
function vnoise(x, seed) { const i = Math.floor(x), f = x - i, a = hash(i, seed, 11), b = hash(i + 1, seed, 11), u = f * f * (3 - 2 * f); return lerp(a, b, u) * 2 - 1; }
function fbm(x, seed, oct = 4) { let v = 0, a = 0.5, f = 1; for (let o = 0; o < oct; o++) { v += a * vnoise(x * f, seed + o * 17); a *= 0.5; f *= 2.1; } return v; }

// look -> CSS filter string: invert | threshold | sepia | bw | negative-bw | duotone-green (use tint for others) | cyan | red
export function lookFilter(look, p = {}) {
  switch (look) {
    case 'invert': return 'invert(1) contrast(1.1)';
    case 'negative-bw': return 'grayscale(1) invert(1) contrast(1.3)';
    case 'threshold': return `grayscale(1) brightness(${(0.5 / clamp(p.thr ?? 0.5, 0.1, 0.9)).toFixed(3)}) contrast(${p.hard ?? 24})`;   // hard B&W at luminance thr
    case 'sepia': case 'sepiaGlow': return 'sepia(1) contrast(1.3) brightness(0.78) saturate(0.85)';
    case 'bw': return 'grayscale(1) contrast(1.25)';
    case 'crush': return 'grayscale(1) contrast(2.2) brightness(0.9)';
    case 'cyan': return 'grayscale(1) sepia(1) hue-rotate(150deg) saturate(2.2) contrast(1.2)';
    case 'red': return 'grayscale(1) sepia(1) hue-rotate(-40deg) saturate(3) contrast(1.3) brightness(0.9)';
    case 'green': return 'grayscale(1) sepia(1) hue-rotate(60deg) saturate(1.8) contrast(1.25)';
    default: return null;
  }
}
// edge glow: Sobel edges of the picture (computed once per image at <= 720 px, tinted), screen-blended over it, blurred a hair
// (the "sepia map + edge glow" look). p.edge (strength 0.6), p.edgeColor ('#FFC070'), p.edgeBlur (1.2)
const EDGE = new WeakMap();
function edgeCanvas(im, color) {
  let m = EDGE.get(im); if (!m) { m = {}; EDGE.set(im, m); } if (m[color]) return m[color];
  const w = Math.min(720, im.width), h = Math.max(3, Math.round(im.height * w / im.width)), c = mkCanvas(w, h), g = c.getContext('2d');
  g.drawImage(im, 0, 0, w, h); const d = g.getImageData(0, 0, w, h).data, L = new Float32Array(w * h);
  for (let i = 0, j = 0; i < d.length; i += 4, j++) L[j] = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2];
  const o = g.createImageData(w, h), [cr, cg, cb] = [1, 3, 5].map(k => parseInt(color.slice(k, k + 2), 16) / 255);
  for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) {
    const i = y * w + x, gx = L[i - w + 1] + 2 * L[i + 1] + L[i + w + 1] - L[i - w - 1] - 2 * L[i - 1] - L[i + w - 1],
      gy = L[i + w - 1] + 2 * L[i + w] + L[i + w + 1] - L[i - w - 1] - 2 * L[i - w] - L[i - w + 1], v = Math.min(255, Math.hypot(gx, gy) * 0.9), q = i * 4;
    o.data[q] = v * cr; o.data[q + 1] = v * cg; o.data[q + 2] = v * cb; o.data[q + 3] = 255;
  }
  g.putImageData(o, 0, 0); m[color] = c; return c;
}
export function edgeGlow(ctx, im, box, kb, p = {}) {
  const e = edgeCanvas(im, p.edgeColor || '#FFC070');
  ctx.save(); ctx.beginPath(); ctx.rect(...box); ctx.clip(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha *= p.edge ?? 0.6;
  ctx.filter = `blur(${(p.edgeBlur ?? 1.2) * dpr(ctx)}px)`; coverDraw(ctx, e, box, ...kb); ctx.filter = 'none';
  ctx.restore();
}
// snapshot of the canvas as drawn so far (for whip / slice effects)
let SNAP = null;
export function snapshot(ctx) {
  const c = ctx.canvas; if (!SNAP || SNAP.width !== c.width || SNAP.height !== c.height) SNAP = mkCanvas(c.width, c.height);
  const g = SNAP.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.drawImage(c, 0, 0); return SNAP;
}
// directional whip blur over the whole frame: strength k 0..1, amp px, dir 'x' | 'y', shift (base offset px), color tint
export function whip(ctx, k, o = {}) {
  if (k <= 0.002) return;
  const sn = snapshot(ctx), n = o.n ?? 12, amp = (o.amp ?? 160) * k, dx = o.dir === 'y' ? 0 : 1, dy = o.dir === 'y' ? 1 : 0, sh = o.shift ?? 0;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'source-over';
  for (let i = 0; i < n; i++) {   // running mean: copy i at alpha 1/(i+1) = an even average of the n offsets
    const d = (i / (n - 1) - 0.5) * 2 * amp + sh;
    ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(sn, d * dx, d * dy, W, H);
  }
  if (o.color) { ctx.globalAlpha = (o.tint ?? 0.45) * k; ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = o.color; ctx.fillRect(0, 0, W, H); }
  ctx.restore();
}

// noise / static textures (generated once)
let STATIC = null, PAPERN = null;
function staticTex() {
  if (STATIC) return STATIC; STATIC = [];
  for (let k = 0; k < 6; k++) { const c = mkCanvas(360, 640), g = c.getContext('2d'), d = g.createImageData(360, 640), r = mulberry(k * 977 + 3);
    for (let i = 0; i < d.data.length; i += 4) { const v = r() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); STATIC.push(c); }
  return STATIC;
}
function paperNoise() {
  if (PAPERN) return PAPERN; const c = mkCanvas(512, 512), g = c.getContext('2d'), d = g.createImageData(512, 512), r = mulberry(71);
  for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() - 0.5) * 70 + (r() < 0.004 ? -60 : 0); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  g.putImageData(d, 0, 0); PAPERN = c; return c;
}
// VHS / noise overlay inside box: scanlines, rolling bright band, slice jitter, static. amount 0..1
export function vhsOver(ctx, t, box = [0, 0, W, H], p = {}) {
  const a = p.amount ?? p.vhs ?? 0.6; if (a <= 0) return;
  const [x, y, w, h] = box, fr = Math.floor(t * 30);
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  if (p.jitter !== false) {   // 2-3 horizontal slices shifted sideways (tracking error)
    const sn = snapshot(ctx), m = ctx.getTransform(), sc = dpr(ctx);
    for (let i = 0; i < 3; i++) { if (hash(fr, i, 5) > 0.55 * a + 0.15) continue;
      const sy = y + hash(fr, i, 6) * h, sh = 8 + 50 * hash(fr, i, 7), dx = (hash(fr, i, 8) - 0.5) * 40 * a;
      ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);   // screen space (W units scaled by the page)
      ctx.drawImage(sn, 0, (sy * m.d + m.f) / sc * sc, sn.width, sh * sc, dx, sy, W, sh); ctx.restore(); }
  }
  const S = staticTex(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.35 * a * (p.static ?? 1);
  ctx.drawImage(S[fr % S.length], x, y, w, h);
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 0.16 * a;   // scanlines every 4 units
  ctx.fillStyle = '#000'; for (let yy = y; yy < y + h; yy += 4) ctx.fillRect(x, yy, w, 2);
  const by = y + ((t * (p.roll ?? 0.35)) % 1.2 - 0.1) * h, g = ctx.createLinearGradient(0, by - 60, 0, by + 60);   // rolling band
  g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, `rgba(255,255,255,${0.22 * a})`); g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = g; ctx.fillRect(x, by - 60, w, 120);
  ctx.restore();
}
export function vhs(t, p, R) { vhsOver(R.ctx, t, p.box || [0, 0, W, H], p); }

// one picture in a box with look / filter / bw / dim / tint / kb push (the strobe's and the cards' drawing)
function picture(ctx, R, it, im, box, t, dur) {
  const kb = it.kb || {}, f = kb.from || {}, e = kb.to || {}, k = eio(clamp(t / Math.max(0.01, dur)));
  const s = lerp(f.s ?? it.s ?? 1.0, e.s ?? (it.s ?? 1.0) * (it.push ?? 1.04), k), fx = lerp(f.x ?? it.fx ?? 0.5, e.x ?? it.fx ?? 0.5, k), fy = lerp(f.y ?? it.fy ?? 0.45, e.y ?? it.fy ?? 0.45, k);
  const fl = []; const lf = lookFilter(it.look, it); if (lf) fl.push(lf); if (it.bw) fl.push('grayscale(1) contrast(1.15)'); if (it.filter) fl.push(it.filter);
  if (it.bright != null) fl.push(`brightness(${it.bright})`);
  ctx.save(); ctx.beginPath(); ctx.rect(...box); ctx.clip(); ctx.filter = fl.length ? fl.join(' ') : 'none';
  coverDraw(ctx, im, box, s, fx, fy); ctx.filter = 'none';
  if (it.look === 'sepiaGlow') edgeGlow(ctx, im, box, [s, fx, fy], it);
  if (it.tint) { ctx.globalCompositeOperation = 'color'; ctx.fillStyle = it.tint; ctx.fillRect(...box); ctx.globalCompositeOperation = 'source-over'; }
  if (it.dim) { ctx.fillStyle = `rgba(0,0,0,${it.dim})`; ctx.fillRect(...box); }
  ctx.restore();
  if (it.vhs) vhsOver(ctx, R.abs ?? t, box, { amount: it.vhs });
}

// ---------------------------------------------------------------- doc.strobe
// {items [{src | media+trim+rate, dur, kind 'photo'|'clip'|'dark', look, filter, bw, fx, fy, s, push, kb, dim, tint, vhs, bright}],
//  at, dur (default per item 0.1), loop, dark (brightness of dark frames, 0.15), box, bg}
// kind 'dark' (and 'black', which is mapped to it) = dimmed footage at ~15 % brightness: its own src, else the previous item's.
export function strobe(t, p, R) {
  const { ctx } = R, items = p.items || []; if (!items.length) return;
  const box = p.box || [0, 0, W, H], at = p.at ?? 0; if (t < at) return;
  const durs = items.map(it => it.dur ?? p.dur ?? 0.1), total = durs.reduce((a, b) => a + b, 0);
  let u = t - at; if (p.loop) u %= total; else if (u >= total) { if (p.hold === false) return; u = total - 1e-4; }
  let i = 0, t0 = 0; while (i < items.length - 1 && u >= t0 + durs[i]) { t0 += durs[i]; i++; }
  let it = items[i], lt = u - t0;
  const dark = it.kind === 'dark' || it.kind === 'black';
  if (dark && !it.src && !it.media) { let j = i - 1; while (j >= 0 && (items[j].kind === 'dark' || items[j].kind === 'black')) j--; const pv = items[j >= 0 ? j : (i + 1) % items.length]; it = { ...pv, ...it, src: pv.src, media: pv.media, trim: pv.trim }; }
  ctx.save(); ctx.fillStyle = p.bg || '#060606'; ctx.fillRect(...box);
  const im = it.media ? R.frame(it.media, (it.trim || 0) + (it.kind === 'clip' || it.media ? lt * (it.rate || 1) : 0)) : (it.src ? R.img(it.src) : null);
  if (im) picture(ctx, R, dark ? { ...it, bright: it.bright ?? p.dark ?? 0.15, vhs: 0 } : it, im, box, lt, durs[i]);
  ctx.restore();
}

// ---------------------------------------------------------------- paper + light beam (shared by doc.beamcard)
// beam {angle (deg, 0 = vertical band; default 34), x, y (a point on the beam's centre line), w (band width, 760), soft (edge blur, 70),
//       drift (deg/s), shade (paper colour outside the beam, '#8D8D8A'), light ('#F6F6F3'), grain (0.10)}
export function beamPaper(ctx, t, b = {}, box = [0, 0, W, H]) {
  const shade = b.shade || '#8F8F8C', light = b.light || '#F5F5F2', ang = ((b.angle ?? 34) + (b.drift ?? 0.6) * t) * Math.PI / 180;
  const cx = b.x ?? 470, cy = b.y ?? 900, bw = b.w ?? 820, soft = b.soft ?? 70, L = 4000;
  ctx.save(); ctx.beginPath(); ctx.rect(...box); ctx.clip();
  ctx.fillStyle = shade; ctx.fillRect(...box);
  const ux = Math.sin(ang), uy = -Math.cos(ang), nx = Math.cos(ang), ny = Math.sin(ang);   // u = along the beam, n = across
  ctx.filter = `blur(${soft * dpr(ctx)}px)`; ctx.fillStyle = light; ctx.beginPath();
  ctx.moveTo(cx - nx * bw / 2 - ux * L, cy - ny * bw / 2 - uy * L); ctx.lineTo(cx - nx * bw / 2 + ux * L, cy - ny * bw / 2 + uy * L);
  ctx.lineTo(cx + nx * bw / 2 + ux * L, cy + ny * bw / 2 + uy * L); ctx.lineTo(cx + nx * bw / 2 - ux * L, cy + ny * bw / 2 - uy * L); ctx.closePath(); ctx.fill();
  if (b.second !== false) {   // a thin secondary sliver of light (window mullion look)
    const o = b.second?.offset ?? bw * 0.78, w2 = b.second?.w ?? 90; ctx.globalAlpha = b.second?.a ?? 0.55; ctx.beginPath();
    ctx.moveTo(cx + nx * o - ux * L, cy + ny * o - uy * L); ctx.lineTo(cx + nx * o + ux * L, cy + ny * o + uy * L);
    ctx.lineTo(cx + nx * (o + w2) + ux * L, cy + ny * (o + w2) + uy * L); ctx.lineTo(cx + nx * (o + w2) - ux * L, cy + ny * (o + w2) - uy * L); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1;
  }
  ctx.filter = 'none';
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = b.grain ?? 0.22; ctx.fillStyle = ctx.createPattern(paperNoise(), 'repeat'); ctx.fillRect(...box);
  ctx.restore();
}
function handles(ctx, x, y, w, h, o = {}) {
  const s = o.size ?? 16, c = o.color || '#FFFFFF', lw = o.lw ?? 1.5;
  ctx.save(); ctx.shadowColor = 'transparent';
  if (o.outline) { ctx.strokeStyle = rgba(c[0] === '#' ? c : '#FFFFFF', 0.7); ctx.lineWidth = o.outline; ctx.strokeRect(x, y, w, h); }
  for (const [hx, hy] of [[x, y], [x + w, y], [x, y + h], [x + w, y + h]]) {
    ctx.fillStyle = c; ctx.fillRect(hx - s / 2, hy - s / 2, s, s);
    if (o.edge !== false) { ctx.strokeStyle = o.edge || (c.toUpperCase() === '#FFFFFF' ? 'rgba(0,0,0,.55)' : 'rgba(255,255,255,.6)'); ctx.lineWidth = lw; ctx.strokeRect(hx - s / 2, hy - s / 2, s, s); }
  }
  ctx.restore();
}
// the card itself: shadow, border, picture, handles; pop (scale + alpha, spring), out
function card(ctx, R, p, t, def) {
  const at = p.at ?? 0, pd = p.pop ?? 0.28; if (t < at) return;
  const k = back(seg(t, at, at + pd)), ko = p.out != null ? 1 - eio(seg(t, p.out, p.out + (p.fo ?? 0.2))) : 1; if (ko <= 0) return;
  const [x, y, w, h] = p.box || def, cx = x + w / 2, cy = y + h / 2, im = src(R, p, t);
  const z = lerp(p.from ?? 0.82, 1, k) * (1 + (p.grow ?? 0.03) * clamp((t - at) / 2));
  ctx.save(); ctx.globalAlpha *= clamp(k * 1.4) * ko; ctx.translate(cx, cy); ctx.rotate((p.rot ?? 0) * Math.PI / 180); ctx.scale(z, z); ctx.translate(-cx, -cy);
  const bd = p.border ?? 0;
  if (p.shadow !== false) { ctx.shadowColor = p.shadowColor || 'rgba(0,0,0,.42)'; ctx.shadowBlur = (p.shadowBlur ?? 46) * dpr(ctx); ctx.shadowOffsetX = (p.shadowX ?? 14) * dpr(ctx); ctx.shadowOffsetY = (p.shadowY ?? 22) * dpr(ctx); }
  ctx.fillStyle = p.frame || (bd ? '#FFFFFF' : '#111'); ctx.fillRect(x - bd, y - bd, w + 2 * bd, h + 2 * bd); ctx.shadowColor = 'transparent';
  if (im) picture(ctx, R, p, im, [x, y, w, h], t - at, Math.max(0.5, (R.scene.t1 - R.scene.t0) - at));
  if (p.sheen !== false) {   // the paper's light also falls on the card (a faint diagonal sheen)
    const g = ctx.createLinearGradient(x, y, x + w, y + h); g.addColorStop(0, 'rgba(255,255,255,0.10)'); g.addColorStop(0.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,0.12)');
    ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  }
  if (p.handles) { const hp = p.handles === true ? {} : p.handles, pad = hp.pad ?? 0; handles(ctx, x - bd - pad, y - bd - pad, w + 2 * bd + 2 * pad, h + 2 * bd + 2 * pad, { color: def.hc, ...hp }); }
  ctx.restore();
}
// {src | media, box [x,y,w,h], at, pop, out, border, rot, kb, look, handles (true | {size, pad, color}), beam {...}, zoom [from, to]}
export function beamcard(t, p, R) {
  const { ctx } = R, dur = Math.max(0.01, R.scene.t1 - R.scene.t0), z = p.zoom ? lerp(p.zoom[0], p.zoom[1], eio(clamp(t / dur))) : 1;
  ctx.save(); ctx.translate(540, 960); ctx.scale(z, z); ctx.translate(-540, -960);
  beamPaper(ctx, t, p.beam || {}, [-200, -200, W + 400, H + 400]);
  const def = Object.assign([190, 640, 700, 470], { hc: '#111111' });
  card(ctx, R, { border: 0, ...p, handles: p.handles && (p.handles === true ? { color: '#111111', pad: 28 } : { color: '#111111', ...p.handles }) }, t, def);
  ctx.restore();
}
// {src | media, box, at, pop, out, bg ('#040404'; null = over the scene), handles {size 18, pad 34, color '#FFFFFF'}, border, kb, look, glow}
export function handlecard(t, p, R) {
  const { ctx } = R;
  if (p.bg !== null) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = p.bg || '#040404'; ctx.fillRect(0, 0, W, H);
    if (p.glow !== false) { const g = ctx.createRadialGradient(540, 960, 0, 540, 960, 900); g.addColorStop(0, 'rgba(255,255,255,0.07)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
    ctx.restore(); }
  const def = Object.assign([240, 700, 600, 520], { hc: '#FFFFFF' });
  card(ctx, R, { shadow: false, sheen: false, border: 0, ...p, handles: p.handles === false ? false : { size: 18, pad: 34, color: '#FFFFFF', edge: false, ...(typeof p.handles === 'object' ? p.handles : {}) } }, t, def);
}

// ---------------------------------------------------------------- doc.torn: torn / aged paper collage, one continuous pan
// {items [{src, w, h, y (centre), rot, gap (to the next, negative = overlap), fx, fy, look, bw}], dir 'left'|'up', x0 (first card's centre
//  at t=0), speed (px/s, 420), gap (-60), bg ('#0B0A09'; null = over the scene), edge {amp 16, rough 1, rim 9 (white fibre rim)},
//  age (0..1, 0.55), paper ('#EFE7D6'), shadow, edgeSrc (PNG whose alpha is a torn-card mask; stretched to each card), seed}
const TORN = new Map();
function tornPath(g, w, h, m, amp, seed, inset = 0) {   // jagged closed path around [m, m, w, h], inset px inward
  const pts = [], step = 7, A = amp;
  const edge = (x0, y0, x1, y1, nx, ny, s) => { const L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(2, Math.ceil(L / step));
    for (let i = 0; i < n; i++) { const u = i / n, d = (fbm(u * L / 90, seed + s, 4) * 0.8 + (hash(i, seed, s) - 0.5) * 0.35) * A - A * 0.45 + inset;
      pts.push([lerp(x0, x1, u) + nx * d, lerp(y0, y1, u) + ny * d]); } };
  edge(m, m, m + w, m, 0, 1, 1); edge(m + w, m, m + w, m + h, -1, 0, 2); edge(m + w, m + h, m, m + h, 0, -1, 3); edge(m, m + h, m, m, 1, 0, 4);
  g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath();
}
function tornCard(R, it, i, p, sc) {
  const im = R.img(it.src); if (!im) return null; const edgeIm = (it.edgeSrc || p.edgeSrc) ? R.img(it.edgeSrc || p.edgeSrc) : null;
  if ((it.edgeSrc || p.edgeSrc) && !edgeIm) return null;
  const w = it.w ?? 620, h = it.h ?? 800, E = { amp: 16, rim: 9, ...(p.edge || {}), ...(it.edge || {}) }, m = E.amp * 2 + 10, age = it.age ?? p.age ?? 0.55;
  const key = [it.src, w, h, E.amp, E.rim, age, sc.toFixed(2), it.look, it.bw, p.seed, i, it.edgeSrc || p.edgeSrc].join('|'); let c = TORN.get(key); if (c) return c;
  c = mkCanvas((w + 2 * m) * sc, (h + 2 * m) * sc); const g = c.getContext('2d'); g.scale(sc, sc); const seed = (p.seed ?? 3) * 31 + i * 7;
  // 1. paper backing with the white fibre rim (the photo's paper core where it ripped)
  tornPath(g, w, h, m, E.amp, seed); g.fillStyle = it.paper || p.paper || '#F1ECE1'; g.fill();
  // 2. the photo inside a second, rougher path, inset by the rim
  g.save(); tornPath(g, w, h, m, E.amp * 0.9, seed + 5, E.rim); g.clip();
  const fl = []; const lf = lookFilter(it.look, it); if (lf) fl.push(lf); if (it.bw) fl.push('grayscale(1) contrast(1.15)');
  fl.push(`sepia(${0.35 * age}) saturate(${1 - 0.25 * age}) contrast(${1 + 0.08 * age})`); g.filter = fl.join(' ');
  coverDraw(g, im, [m, m, w, h], 1.0, it.fx ?? 0.5, it.fy ?? 0.4); g.filter = 'none';
  // 3. ageing: warm multiply, worn lighter edges, dust, a crease or two
  g.globalCompositeOperation = 'multiply'; g.fillStyle = `rgba(232,214,178,${0.55 * age})`; g.fillRect(m, m, w, h);
  g.globalCompositeOperation = 'screen'; const rg = g.createRadialGradient(m + w / 2, m + h / 2, Math.min(w, h) * 0.35, m + w / 2, m + h / 2, Math.max(w, h) * 0.75);
  rg.addColorStop(0, 'rgba(255,250,235,0)'); rg.addColorStop(1, `rgba(255,248,228,${0.45 * age})`); g.fillStyle = rg; g.fillRect(m, m, w, h);
  g.globalCompositeOperation = 'source-over'; const r = mulberry(seed);
  for (let k = 0; k < 160 * age; k++) { g.fillStyle = r() < 0.5 ? `rgba(255,252,240,${0.5 * r()})` : `rgba(40,30,20,${0.35 * r()})`; g.fillRect(m + r() * w, m + r() * h, 1 + r() * 2.5, 1 + r() * 2.5); }
  for (let k = 0; k < Math.round(2 * age); k++) { const yy = m + h * (0.2 + 0.6 * r()); g.strokeStyle = `rgba(255,250,235,${0.35 * age})`; g.lineWidth = 1.6; g.beginPath(); g.moveTo(m, yy); g.bezierCurveTo(m + w * 0.3, yy + 18 * (r() - 0.5), m + w * 0.7, yy + 18 * (r() - 0.5), m + w, yy + 24 * (r() - 0.5)); g.stroke(); }
  g.restore();
  g.globalCompositeOperation = 'overlay'; g.globalAlpha = 0.25; g.fillStyle = g.createPattern(paperNoise(), 'repeat'); tornPath(g, w, h, m, E.amp, seed); g.fill(); g.globalAlpha = 1;
  if (edgeIm) { g.globalCompositeOperation = 'destination-in'; g.drawImage(edgeIm, 0, 0, w + 2 * m, h + 2 * m); }
  g.globalCompositeOperation = 'source-over';
  c.m = m; TORN.set(key, c); if (TORN.size > 80) TORN.delete(TORN.keys().next().value); return c;
}
export function torn(t, p, R) {
  const { ctx } = R, items = p.items || [], dir = p.dir || 'left', sp = p.speed ?? 420, gap = p.gap ?? -60, sc = dpr(ctx);
  if (p.bg !== null) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = p.bg || '#0B0A09'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  let pos = p.x0 ?? (dir === 'left' ? 420 : 640); const off = sp * t;
  const L = items.map((it, i) => { const w = it.w ?? 620, h = it.h ?? 800, len = dir === 'left' ? w : h, c = pos + len / 2;
    const o = { it, i, w, h, c }; pos += len + (it.gap ?? gap); return o; });
  for (const o of L) {
    const { it, i, w, h } = o, cx = dir === 'left' ? o.c - off + (it.dx ?? 0) : (it.x ?? 540), cy = dir === 'left' ? (it.y ?? p.y ?? 960) : o.c - off + (it.dy ?? 0);
    if (cx + w < -200 || cx - w > W + 200 || cy + h < -200 || cy - h > H + 200) continue;
    const c = tornCard(R, it, i, p, sc); if (!c) continue;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(((it.rot ?? (hash(i, 9) - 0.5) * 5)) * Math.PI / 180);
    if (p.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,.55)'; ctx.shadowBlur = 30 * sc; ctx.shadowOffsetX = 8 * sc; ctx.shadowOffsetY = 14 * sc; }
    ctx.drawImage(c, -w / 2 - c.m, -h / 2 - c.m, w + 2 * c.m, h + 2 * c.m); ctx.restore();
  }
}

// ---------------------------------------------------------------- doc.sticker: PNG or vector sticker with a spring bounce
// {src | shape 'horns', x, y (centre), w (width, 360), h, rot, at, out, spring {f 22, d 11}, wobble (deg, 10), color ('#E3161B'), shadow,
//  from (start scale 0), flip}
export function sticker(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const tau = t - at;
  const ko = p.out != null ? 1 - eio(seg(t, p.out, p.out + 0.15)) : 1; if (ko <= 0) return;
  const sf = p.spring?.f ?? 22, sd = p.spring?.d ?? 11, s0 = p.from ?? 0;
  const s = 1 - (1 - s0) * Math.exp(-sd * tau) * Math.cos(sf * tau);          // spring: overshoots ~25 %, settles in ~0.35 s
  const rot = (p.rot ?? 0) + (p.wobble ?? 10) * Math.exp(-9 * tau) * Math.sin(sf * 0.9 * tau);
  const w = p.w ?? 360, x = p.x ?? 540, y = p.y ?? 700;
  ctx.save(); ctx.globalAlpha *= clamp(tau / 0.04) * ko; ctx.translate(x, y); ctx.rotate(rot * Math.PI / 180); ctx.scale(s * (p.flip ? -1 : 1), s);
  if (p.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 18 * dpr(ctx); ctx.shadowOffsetY = 8 * dpr(ctx); }
  if (p.src) { const im = R.img(p.src); if (im) { const h = p.h ?? w * im.height / im.width; ctx.drawImage(im, -w / 2, -h / 2, w, h); } }
  else if ((p.shape || 'horns') === 'horns') horns(ctx, w, col(R.S, p.color || '#E3161B'));
  ctx.restore();
}
function horns(ctx, w, c) {   // two devil horns curving outward then up; w = distance across both; bases on y = 0, centred on x = 0
  const one = sgn => {
    const bw = w * 0.21;
    ctx.save(); ctx.translate(sgn * w * 0.29, 0); ctx.scale(sgn, 1);           // drawn for the right horn (outward = +x), mirrored for the left
    const P = new Path2D();
    P.moveTo(-bw / 2, 0);                                                        // inner base -> up, bending outward -> tip
    P.bezierCurveTo(-bw * 0.55, -w * 0.17, -bw * 0.05, -w * 0.33, w * 0.17, -w * 0.45);
    P.bezierCurveTo(w * 0.07, -w * 0.33, bw * 1.0, -w * 0.15, bw / 2, 0);       // tip -> back down the outer edge (bulging out)
    P.quadraticCurveTo(0, w * 0.035, -bw / 2, 0); P.closePath();                // rounded base
    const g = ctx.createLinearGradient(-bw / 2, 0, bw, -w * 0.4); g.addColorStop(0, '#7A0008'); g.addColorStop(0.5, c); g.addColorStop(1, '#FF6A5C');
    ctx.fillStyle = g; ctx.fill(P); ctx.shadowColor = 'transparent';
    ctx.lineWidth = w * 0.011; ctx.strokeStyle = 'rgba(70,0,6,.9)'; ctx.lineJoin = 'round'; ctx.stroke(P);
    ctx.save(); ctx.clip(P); ctx.strokeStyle = 'rgba(255,255,255,.6)'; ctx.lineWidth = w * 0.02; ctx.lineCap = 'round'; ctx.beginPath();   // highlight
    ctx.moveTo(-bw * 0.2, -w * 0.02); ctx.bezierCurveTo(-bw * 0.25, -w * 0.14, 0, -w * 0.27, w * 0.11, -w * 0.38); ctx.stroke(); ctx.restore();
    ctx.restore();
  };
  one(-1); one(1);
}

// ---------------------------------------------------------------- doc.money: bill stop-motion
// {bills [src...], every (0.1), at, box, s (bill scale vs cover, 1.08), rot0 (deg, 0; 90 = bills stand up), jitter {x 22, y 22, rot 6, s 0.05},
//  bg (src of a fabric photo | colour; default procedural dark fabric), seed}
let FABRIC = null;
function fabric() {
  if (FABRIC) return FABRIC; const c = mkCanvas(540, 960), g = c.getContext('2d'), r = mulberry(5);
  g.fillStyle = '#17181C'; g.fillRect(0, 0, 540, 960);
  for (let y = 0; y < 960; y += 3) { g.fillStyle = `rgba(255,255,255,${0.025 + 0.02 * r()})`; g.fillRect(0, y, 540, 1); }
  for (let x = 0; x < 540; x += 3) { g.fillStyle = `rgba(0,0,0,${0.05 + 0.05 * r()})`; g.fillRect(x, 0, 1, 960); }
  const d = g.getImageData(0, 0, 540, 960); for (let i = 0; i < d.data.length; i += 4) { const v = (r() - 0.5) * 18; d.data[i] += v; d.data[i + 1] += v; d.data[i + 2] += v + 2; }
  g.putImageData(d, 0, 0); FABRIC = c; return c;
}
export function money(t, p, R) {
  const { ctx } = R, bills = p.bills || [], at = p.at ?? 0, box = p.box || [0, 0, W, H], ev = p.every ?? 0.1; if (!bills.length) return;
  ctx.save(); ctx.beginPath(); ctx.rect(...box); ctx.clip();
  const bgIm = p.bg && !String(p.bg).startsWith('#') ? R.img(p.bg) : null;
  if (bgIm) coverDraw(ctx, bgIm, box, 1.05); else if (p.bg) { ctx.fillStyle = p.bg; ctx.fillRect(...box); } else ctx.drawImage(fabric(), ...box);
  if (t >= at) {
    const n = Math.floor((t - at) / ev), seed = p.seed ?? 1; let idx = Math.floor(hash(n, seed, 1) * bills.length);
    if (n > 0 && idx === Math.floor(hash(n - 1, seed, 1) * bills.length)) idx = (idx + 1) % bills.length;   // never the same bill twice in a row
    const im = R.img(bills[idx]);
    if (im) {
      const J = { x: 22, y: 22, rot: 6, s: 0.05, ...(p.jitter || {}) }, j = k => hash(n, seed, k) - 0.5;
      const cx = box[0] + box[2] / 2 + j(2) * 2 * J.x, cy = box[1] + box[3] / 2 + j(3) * 2 * J.y, r0 = (p.rot0 ?? 0) * Math.PI / 180, rot = r0 + j(4) * 2 * J.rot * Math.PI / 180;
      const vert = Math.abs(Math.sin(r0)) > 0.7, bw = vert ? box[3] : box[2], bh = vert ? box[2] : box[3];
      const s = Math.max(bw / im.width, bh / im.height) * (p.s ?? 1.08) * (1 + j(5) * 2 * J.s);
      ctx.translate(cx, cy); ctx.rotate(rot); ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 30 * dpr(ctx); ctx.shadowOffsetY = 10 * dpr(ctx);
      ctx.drawImage(im, -im.width * s / 2 + j(6) * im.width * s * (p.slide ?? 0.12), -im.height * s / 2, im.width * s, im.height * s);
    }
  }
  ctx.restore();
}

// ---------------------------------------------------------------- doc.logo: glowing wordmark + amber four-point star
// {text 'THINKSAFARI', star true ('before' | 'above' | false), x, y, size 70, spacing (em, 0.42), color '#FFFFFF', starColor '#F5A623',
//  at, bloom (s, 0.55), out (start of the fade), fo (fade length, 0.9), shrink (end scale, 0.82), tagline, tagSize 34, bg (true = dark radial)}
export function star4(ctx, x, y, r, c, glow = 0) {
  ctx.save(); ctx.translate(x, y); const k = 0.2;
  if (glow) { ctx.shadowColor = c; ctx.shadowBlur = glow; }
  ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(0, -r);
  ctx.quadraticCurveTo(r * k, -r * k, r, 0); ctx.quadraticCurveTo(r * k, r * k, 0, r); ctx.quadraticCurveTo(-r * k, r * k, -r, 0); ctx.quadraticCurveTo(-r * k, -r * k, 0, -r);
  ctx.fill(); ctx.restore();
}
export function logo(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return;
  const u = t - at, kb = eo(seg(u, 0, p.bloom ?? 0.55)), dur = R.scene.t1 - R.scene.t0, out = p.out ?? Math.max(at + 0.6, dur - (p.fo ?? 0.9));
  const ko = 1 - eio(seg(t, out, out + (p.fo ?? 0.9))), z = lerp(1.06, 1, kb) * lerp(1, p.shrink ?? 0.82, eio(seg(t, at + (p.bloom ?? 0.55), dur)));
  if (p.bg) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#07070A'; ctx.fillRect(0, 0, W, H);
    const g = ctx.createRadialGradient(540, p.y ?? 900, 0, 540, p.y ?? 900, 900); g.addColorStop(0, `rgba(120,110,150,${0.22 * kb * ko})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  const x = p.x ?? 540, y = p.y ?? 900, size = p.size ?? 70, text = p.text ?? 'THINKSAFARI', sp = (p.spacing ?? 0.42) * size;
  ctx.save(); ctx.globalAlpha *= clamp(kb * 1.5) * ko; ctx.translate(x, y); ctx.scale(z, z);
  ctx.font = SANS(size, p.weight ?? 800); ctx.letterSpacing = sp + 'px'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  const tw = ctx.measureText(text).width - sp, sr = size * 0.62, mode = p.star === false ? null : (p.star === 'above' ? 'above' : 'before');
  const gw = tw + (mode === 'before' ? sr * 2 + size * 0.55 : 0), x0 = -gw / 2, tx = x0 + (mode === 'before' ? sr * 2 + size * 0.55 : 0);
  const d = dpr(ctx), blur = lerp(90, 26, kb) * d, c = col(R.S, p.color || '#FFFFFF'), sc = col(R.S, p.starColor || '#F5A623');
  const drawAll = (gl, a) => {
    ctx.globalAlpha *= a; ctx.shadowColor = rgba(c, 0.9); ctx.shadowBlur = gl; ctx.fillStyle = c; ctx.fillText(text, tx, 0);
    if (mode === 'before') star4(ctx, x0 + sr, 0, sr, sc, gl * 0.8); if (mode === 'above') star4(ctx, 0, -size * 1.35, sr, sc, gl * 0.8);
  };
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; drawAll(blur * 2.2, 0.55 * (1.4 - 0.4 * kb)); ctx.restore();   // wide bloom
  ctx.save(); drawAll(blur, 1); ctx.restore();
  ctx.save(); ctx.shadowColor = 'transparent'; drawAll(0, 1); ctx.restore();
  if (p.tagline) { ctx.font = SERIF(p.tagSize ?? 34); ctx.letterSpacing = '0px'; ctx.textAlign = 'center'; ctx.fillStyle = 'rgba(255,255,255,.82)';
    ctx.globalAlpha *= clamp((u - 0.35) / 0.4); ctx.fillText(p.tagline, 0, size * 1.25); }
  ctx.restore();
  R.key(x - gw * z / 2, y - size * 0.6 * z, gw * z, size * 1.2 * z, text, size * z);
}

// ---------------------------------------------------------------- doc.records: "same person" name rows -> one record card
// {names ['Yusuf','Youssef','Yousef','Joseph'], at, stagger (0.09), merge (local s, at + 0.95), x (left, 150), y (first row centre, 700),
//  w (780), rowH (112), color ('#E9E9E6'), accent ('#3FF2D0'), title ('SAME PERSON'), id ('ID 0x4F2A-17'), fields [[k, v], ...],
//  sub (per-row source labels), bg (null | colour)}
export function records(t, p, R) {
  const { ctx } = R, names = p.names || ['Yusuf', 'Youssef', 'Yousef', 'Joseph'], at = p.at ?? 0, st = p.stagger ?? 0.09, mg = p.merge ?? at + 0.95;
  const x = p.x ?? 150, y0 = p.y ?? 700, w = p.w ?? 780, rh = p.rowH ?? 112, c = col(R.S, p.color || '#E9E9E6'), ac = col(R.S, p.accent || '#3FF2D0');
  if (p.bg) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = p.bg; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  const km = eio(seg(t, mg, mg + 0.45)), kc = eo(seg(t, mg + 0.25, mg + 0.7)), n = names.length, cy = y0 + (n - 1) * rh / 2;
  const subs = p.sub || ['DB-A  passport', 'DB-B  visa', 'DB-C  flight', 'DB-D  bank'];
  ctx.save();
  names.forEach((nm, i) => {
    const ki = eo(seg(t, at + i * st, at + i * st + 0.28)); if (ki <= 0) return;
    const ry = lerp(y0 + i * rh, cy, km), rx = x + (1 - ki) * 420, a = ki * (1 - km * 0.85);
    ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = rgba(c, 0.35); ctx.lineWidth = 1.5; ctx.fillStyle = 'rgba(14,15,18,.82)';
    ctx.beginPath(); ctx.rect(rx, ry - rh * 0.4, w, rh * 0.8); ctx.fill(); ctx.stroke();
    ctx.fillStyle = ac; ctx.fillRect(rx, ry - rh * 0.4, 5, rh * 0.8);
    ctx.font = MONO(46, 700); ctx.fillStyle = c; ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillText(nm.toUpperCase(), rx + 34, ry - 6);
    ctx.font = MONO(24, 400); ctx.fillStyle = rgba(c, 0.55); ctx.fillText(subs[i % subs.length], rx + 34, ry + 30);
    const conf = p.conf ? p.conf[i] : [0.97, 0.94, 0.96, 0.81][i % 4]; ctx.textAlign = 'right'; ctx.font = MONO(30, 700); ctx.fillStyle = ac;
    ctx.fillText(conf.toFixed(2), rx + w - 30, ry - 6);
    ctx.fillStyle = rgba(c, 0.18); ctx.fillRect(rx + w - 230, ry + 26, 200, 6); ctx.fillStyle = ac; ctx.fillRect(rx + w - 230, ry + 26, 200 * conf * ki, 6);
    ctx.restore();
    if (a > 0.35) R.key(rx + 34, ry - 34, w - 64, 70, nm, 46);
  });
  if (kc > 0) {   // the merged record card
    const ch = 330 * kc, top = cy - ch / 2;
    ctx.save(); ctx.globalAlpha *= clamp(kc * 1.3); ctx.fillStyle = 'rgba(12,13,16,.94)'; ctx.strokeStyle = ac; ctx.lineWidth = 2.5;
    ctx.beginPath(); ctx.rect(x - 10, top, w + 20, ch); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.rect(x - 10, top, w + 20, ch); ctx.clip();
    ctx.fillStyle = ac; ctx.fillRect(x - 10, top, w + 20, 54); ctx.font = MONO(28, 700); ctx.fillStyle = '#05070A'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
    ctx.fillText(p.title || 'SAME PERSON', x + 18, top + 28); ctx.textAlign = 'right'; ctx.fillText(p.id || 'ID 0x4F2A-17', x + w - 8, top + 28);
    ctx.textAlign = 'left'; ctx.font = MONO(58, 700); ctx.fillStyle = c; ctx.fillText((p.merged || names[0]).toUpperCase(), x + 18, top + 112);
    const F = p.fields || [['ALIASES', names.join(' / ')], ['RECORDS', `${n} → 1`], ['MATCH', '0.96']];
    ctx.font = MONO(26, 400); F.forEach(([k, v], j) => { const yy = top + 178 + j * 44; ctx.fillStyle = rgba(c, 0.5); ctx.fillText(k, x + 18, yy); ctx.fillStyle = c; ctx.fillText(String(v), x + 210, yy); });
    ctx.restore();
    if (kc > 0.6) R.key(x + 18, top + 80, w - 40, 64, p.merged || names[0], 58);
  }
  ctx.restore();
}

// ---------------------------------------------------------------- doc.ruler: HUD tick ruler with numbers
// {y (960), x (540), at, numbers ([288, 153, 863, 196, 250, 418]), speed (px/s of the scroll, 60), color ('#FFFFFF'), vertical (true),
//  cross (true), spacing (100), size (26), bg (null | colour), alpha}
export function ruler(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const k = eo(seg(t, at, at + 0.2));
  const y = p.y ?? 960, x = p.x ?? 540, c = col(R.S, p.color || '#FFFFFF'), sp = p.spacing ?? 100, off = ((t - at) * (p.speed ?? 60)) % sp, nums = p.numbers || [288, 153, 863, 196, 250, 418, 731, 92];
  if (p.bg) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = p.bg; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  ctx.save(); ctx.globalAlpha *= k * (p.alpha ?? 0.9); ctx.strokeStyle = c; ctx.fillStyle = c; ctx.lineWidth = 2; ctx.font = MONO(p.size ?? 26, 400); ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
  ctx.shadowColor = rgba(c, 0.5); ctx.shadowBlur = 6 * dpr(ctx);
  ctx.beginPath(); ctx.moveTo(40, y); ctx.lineTo(W - 40, y); ctx.stroke();
  for (let i = -2, j = 0; i * sp / 5 - off < W; i++) { const xx = i * sp / 5 - off; if (xx < 40 || xx > W - 40) continue; const major = ((i % 5) + 5) % 5 === 0;
    ctx.beginPath(); ctx.moveTo(xx, y - (major ? 22 : 10)); ctx.lineTo(xx, y + (major ? 22 : 10)); ctx.stroke();
    if (major) { const nb = nums[(Math.floor((i * sp / 5) / sp) % nums.length + nums.length) % nums.length]; if (Math.abs(xx - x) > 60) ctx.fillText(String(nb), xx, y - 30); j++; } }
  if (p.vertical !== false) {
    ctx.beginPath(); ctx.moveTo(x, y - 420); ctx.lineTo(x, y + 420); ctx.stroke(); ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    for (let i = -20; i <= 20; i++) { const yy = y + i * sp / 5 + (off % (sp / 5)); if (Math.abs(yy - y) > 420) continue; const major = i % 5 === 0;
      ctx.beginPath(); ctx.moveTo(x - (major ? 18 : 8), yy); ctx.lineTo(x + (major ? 18 : 8), yy); ctx.stroke();
      if (major && i !== 0) ctx.fillText(String(nums[(Math.abs(i) + 3) % nums.length]), x + 28, yy); }
  }
  if (p.cross !== false) { ctx.strokeRect(x - 26, y - 26, 52, 52); ctx.beginPath(); ctx.arc(x, y, 5, 0, TAU); ctx.fill(); }
  ctx.restore();
}

// ---------------------------------------------------------------- doc.hudframe: SCAN / NO MATCH frames
// {kind 'scan' | 'nomatch', label ('SCAN' / 'NO MATCH'), sub, box ([150, 560, 780, 800]), at, color, bg (null | colour), count (records)}
export function hudframe(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const u = t - at, k = eo(seg(u, 0, 0.22));
  const nm = p.kind === 'nomatch', c = col(R.S, p.color || (nm ? '#FF3B30' : '#E9E9E6')), [x, y, w, h] = p.box || [150, 560, 780, 800];
  if (p.bg) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = p.bg; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  ctx.save(); ctx.globalAlpha *= k; ctx.strokeStyle = c; ctx.fillStyle = c; ctx.lineWidth = 3; ctx.shadowColor = rgba(c, 0.6); ctx.shadowBlur = 10 * dpr(ctx);
  const arm = 60, s = lerp(1.08, 1, k), cx = x + w / 2, cy = y + h / 2; ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy);
  for (const [px, py, dx, dy] of [[x, y, 1, 1], [x + w, y, -1, 1], [x, y + h, 1, -1], [x + w, y + h, -1, -1]]) { ctx.beginPath(); ctx.moveTo(px + dx * arm, py); ctx.lineTo(px, py); ctx.lineTo(px, py + dy * arm); ctx.stroke(); }
  ctx.font = MONO(30, 700); ctx.textBaseline = 'middle';
  if (!nm) {   // scan line + label tag + running counter
    const sy = y + ((u * (p.rate ?? 0.9)) % 1) * h, g = ctx.createLinearGradient(0, sy - 70, 0, sy); g.addColorStop(0, rgba(c, 0)); g.addColorStop(1, rgba(c, 0.28));
    ctx.save(); ctx.shadowBlur = 0; ctx.fillStyle = g; ctx.fillRect(x + 6, sy - 70, w - 12, 70); ctx.restore(); ctx.beginPath(); ctx.moveTo(x + 6, sy); ctx.lineTo(x + w - 6, sy); ctx.stroke();
    const lab = p.label || 'SCAN'; ctx.textAlign = 'left'; const lw = ctx.measureText(lab).width + 36;
    ctx.fillRect(x, y - 62, lw, 48); ctx.fillStyle = '#050505'; ctx.shadowBlur = 0; ctx.fillText(lab, x + 18, y - 37); ctx.fillStyle = c;
    if ((Math.floor(u * 4) % 2) === 0) { ctx.beginPath(); ctx.arc(x + lw + 24, y - 38, 8, 0, TAU); ctx.fill(); }
    ctx.font = MONO(26, 400); ctx.textAlign = 'right'; const n = Math.floor((p.count ?? 2431) * clamp(u / 1.2));
    ctx.fillText(p.sub || `${n.toLocaleString('en-US')} RECORDS`, x + w, y + h + 36);
    R.key(x, y - 62, lw, 48, lab, 30);
  } else {     // NO MATCH: red frame, centred label box, blink, struck-through dashes
    const on = Math.floor(u * 5) % 2 === 0 || u > 0.8, lab = p.label || 'NO MATCH';
    ctx.font = MONO(64, 700); ctx.textAlign = 'center'; const lw = ctx.measureText(lab).width + 70;
    if (on) { ctx.lineWidth = 4; ctx.strokeRect(cx - lw / 2, cy - 56, lw, 112); ctx.fillText(lab, cx, cy + 2); }
    ctx.font = MONO(26, 400); ctx.globalAlpha *= 0.85; ctx.fillText(p.sub || '0 / 2,431 RECORDS', cx, cy + 110);
    ctx.lineWidth = 2; ctx.setLineDash([10, 10]); ctx.beginPath(); ctx.moveTo(x + 30, y + 30); ctx.lineTo(x + w - 30, y + h - 30); ctx.stroke(); ctx.setLineDash([]);
    if (on) R.key(cx - lw / 2, cy - 56, lw, 112, lab, 64);
  }
  ctx.restore();
}

// ---------------------------------------------------------------- doc.fishwall: curved fisheye wall of tiles
// {tiles [{src | media, trim}], cols (19), rows (23), tw (176), th (104), gap (30), k (barrel strength, 0.35), scale (centre magnification, 1.35), zoom [from, to] (0.92 -> 1.1),
//  bg ('#F4F4F2'), shadow (true), dim (0.0), spin (deg over the scene, 0), radius (8)}
export function fishwall(t, p, R) {
  const { ctx } = R, tiles = p.tiles || [], cols = p.cols ?? 19, rows = p.rows ?? 23, tw = p.tw ?? 176, th = p.th ?? 104, gap = p.gap ?? 30;
  const dur = Math.max(0.01, R.scene.t1 - R.scene.t0), kz = eio(clamp(t / dur)), z = lerp((p.zoom || [0.92, 1.1])[0], (p.zoom || [0.92, 1.1])[1], kz);
  const sc0 = p.scale ?? 1.35, K = p.k ?? 0.35, Rn = Math.hypot(W, H) / 2, rot = (p.spin ?? 0) * kz * Math.PI / 180;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = p.bg || '#F4F4F2'; ctx.fillRect(0, 0, W, H); ctx.restore();
  const gw = cols * (tw + gap) - gap, gh = rows * (th + gap) - gap;
  const map = (x, y) => {   // flat wall coords (centred) -> screen, barrel: r' = r / (1 + K r^2) * (1 + K), then zoom
    let X = x * z, Y = y * z; const cr = Math.cos(rot), sr = Math.sin(rot); [X, Y] = [X * cr - Y * sr, X * sr + Y * cr];
    const r = Math.hypot(X, Y) / Rn, f = sc0 / (1 + K * r * r); return [W / 2 + X * f, H / 2 + Y * f];
  };
  const order = []; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) order.push([r, c]);
  ctx.save();
  for (const [r, c] of order) {
    const i = r * cols + c, tl = tiles.length ? tiles[Math.floor(hash(r, c, 3) * tiles.length)] : null; const im = tl ? src(R, tl, t) : null; if (!im) continue;
    const x0 = c * (tw + gap) - gw / 2, y0 = r * (th + gap) - gh / 2;
    const A = map(x0, y0), B = map(x0 + tw, y0), C = map(x0, y0 + th), D = map(x0 + tw, y0 + th);
    if (Math.max(A[0], B[0], C[0], D[0]) < -20 || Math.min(A[0], B[0], C[0], D[0]) > W + 20 || Math.max(A[1], B[1], C[1], D[1]) < -20 || Math.min(A[1], B[1], C[1], D[1]) > H + 20) continue;
    ctx.save(); ctx.beginPath(); ctx.moveTo(...A); ctx.lineTo(...B); ctx.lineTo(...D); ctx.lineTo(...C); ctx.closePath();
    if (p.shadow !== false) { ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.28)'; ctx.shadowBlur = 10 * dpr(ctx); ctx.shadowOffsetY = 4 * dpr(ctx); ctx.fillStyle = '#222'; ctx.fill(); ctx.restore(); }
    ctx.clip();
    const M = (B[0] - A[0]) / tw, N = (B[1] - A[1]) / tw, O = (C[0] - A[0]) / th, P = (C[1] - A[1]) / th;   // affine from 3 corners
    ctx.transform(M, N, O, P, A[0], A[1]); coverDraw(ctx, im, [0, 0, tw, th], 1, tl.fx ?? 0.5, tl.fy ?? 0.4);
    if (p.dim) { ctx.fillStyle = `rgba(0,0,0,${p.dim})`; ctx.fillRect(0, 0, tw, th); }
    ctx.restore();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- doc.band: a centred 16:9 band on a dark fill made of the same clip
// {src | media, trim, y (centre, 960), h (608), fx, fy, kb, look, fill ('blur' | 'dark' | colour), dim (0.65), blur (30), vignette (0.7), line (hairline, false)}
export function band(t, p, R) {
  const { ctx } = R, im = src(R, p, t); if (!im) return;
  const h = p.h ?? 608, y = (p.y ?? 960) - h / 2, box = [0, y, W, h], dur = Math.max(0.01, R.scene.t1 - R.scene.t0);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const fill = p.fill ?? 'blur';
  if (fill === 'blur') { ctx.save(); ctx.filter = `blur(${(p.blur ?? 30) * dpr(ctx)}px) saturate(0.85)`; coverDraw(ctx, im, [-60, -60, W + 120, H + 120], 1.1); ctx.filter = 'none';
    ctx.fillStyle = `rgba(0,0,0,${p.dim ?? 0.65})`; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  else { ctx.fillStyle = fill === 'dark' ? '#050505' : fill; ctx.fillRect(0, 0, W, H); }
  if ((p.vignette ?? 0.7) > 0) { const g = ctx.createRadialGradient(540, 960, 300, 540, 960, 1150); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${p.vignette ?? 0.7})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  picture(ctx, R, { fy: 0.5, push: 1.03, ...p, dim: 0 }, im, box, t, dur);
  if (p.line) { ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(0, y - 1, W, 1); ctx.fillRect(0, y + h, W, 1); }
  ctx.restore();
}

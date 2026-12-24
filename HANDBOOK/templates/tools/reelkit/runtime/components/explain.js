// explain: "hidden mechanic" paper explainer look (ref @jai4z "Why Zuckerberg can't be fired", DfzEFnbMYYM, 19 Dec 2026).
// Cream paper with a faint grid and registration crosses, halftone cut-out portraits, tall condensed black type with one red
// keyword, word-by-word white caption chips (current word underlined), one full-bleed red card, stamps, A/B cards, receipts
// with highlighter, small source tags, people grids, a deal list. All times scene-local except ex.caps (absolute, from voice).
// Font: 'EX Cond' = DIN Condensed Bold, loaded from the reel folder (reel:fonts/DINCondensed-Bold.ttf) when present.
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back, rgba } from '../core.js';
import { chunks } from './captions.js';
import { MONO } from './fontkit.js';

if (typeof FontFace !== 'undefined' && typeof document !== 'undefined') {
  try { const ff = new FontFace('EX Cond', 'url(/reel/fonts/DINCondensed-Bold.ttf)', { weight: '700' }); await ff.load(); document.fonts.add(ff); }
  catch (e) { console.warn('explain: EX Cond not loaded, falling back to DIN Condensed / Impact'); }
}
export const C = { paper: '#E9E1D3', paper2: '#DED5C5', ink: '#151311', red: '#D63F2B', blue: '#2E52C4', cream: '#F2EBDD', white: '#FBF8F2', grey: '#8C8478', hl: 'rgba(255,212,40,0.55)' };
const CF = (px) => `700 ${px}px 'EX Cond', 'DIN Condensed', Impact, 'Arial Narrow', sans-serif`;
const pal = c => C[c] || c;
const kIn = (t, at, d = 0.22) => back(seg(t, at, at + d));
const kOut = (t, out, d = 0.16) => out != null ? 1 - eio(seg(t, out, out + d)) : 1;

// ---------------------------------------------------------------- paper field: cream, faint grid, crosses, fibre noise
let NOISE = null;
function noise() {
  if (NOISE) return NOISE; NOISE = document.createElement('canvas'); NOISE.width = NOISE.height = 256; const g = NOISE.getContext('2d'), d = g.createImageData(256, 256);
  for (let i = 0; i < 256 * 256; i++) { const v = (hash(i % 256, Math.floor(i / 256), 3) - 0.5) * 255; d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v > 0 ? 255 : 0; d.data[i * 4 + 3] = Math.abs(v) * 0.11; }
  g.putImageData(d, 0, 0); return NOISE;
}
export function paper(t, p, R) {
  const { ctx } = R, step = p.step ?? 90;
  ctx.save(); ctx.fillStyle = pal(p.color || 'paper'); ctx.fillRect(-200, -200, W + 400, H + 400);
  const g = ctx.createRadialGradient(540, 900, 300, 540, 960, 1400); g.addColorStop(0, 'rgba(255,255,255,0.10)'); g.addColorStop(1, 'rgba(90,70,40,0.12)');
  ctx.fillStyle = g; ctx.fillRect(-200, -200, W + 400, H + 400);
  ctx.strokeStyle = 'rgba(40,30,20,0.07)'; ctx.lineWidth = 1.5; ctx.beginPath();
  for (let x = -180 + (step / 2); x < W + 200; x += step) { ctx.moveTo(x, -200); ctx.lineTo(x, H + 200); }
  for (let y = -180 + (step / 2); y < H + 200; y += step) { ctx.moveTo(-200, y); ctx.lineTo(W + 200, y); }
  ctx.stroke();
  ctx.strokeStyle = 'rgba(30,25,20,0.30)'; ctx.lineWidth = 2; ctx.beginPath();
  for (let x = -180 + step / 2; x < W + 200; x += step * 2) for (let y = -180 + step / 2; y < H + 200; y += step * 2) { ctx.moveTo(x - 7, y); ctx.lineTo(x + 7, y); ctx.moveTo(x, y - 7); ctx.lineTo(x, y + 7); }
  ctx.stroke();
  ctx.fillStyle = ctx.createPattern(noise(), 'repeat'); ctx.fillRect(-200, -200, W + 400, H + 400);
  ctx.restore();
}

// ---------------------------------------------------------------- headline: {lines:[text | {text, red:[words], size}], x, y, size, lh, at, stagger, out, color, sub:{text, y, size, at}}
function drawRich(ctx, text, redWords, x, y, size, color, align = 'center') {
  const words = String(text).split(' '), RED = new Set((redWords || []).map(w => w.toUpperCase()));
  ctx.font = CF(size); const sp = size * 0.22, ws = words.map(w => ctx.measureText(w).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1);
  let cx = align === 'center' ? x - tot / 2 : align === 'right' ? x - tot : x;
  ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  words.forEach((w, i) => { ctx.fillStyle = RED.has(w.toUpperCase().replace(/[^A-Z0-9$.%'’-]/g, '')) || RED.has(w.toUpperCase()) ? C.red : color; ctx.fillText(w, cx, y); cx += ws[i] + sp; });
  return tot;
}
export function head(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, ko = kOut(t, p.out); if (t < at || ko <= 0) return;
  const size = p.size ?? 150, lh = p.lh ?? size * 0.9, x = p.x ?? 460, y0 = p.y ?? 420, color = pal(p.color || 'ink');
  (p.lines || []).forEach((ln, i) => {
    const L = typeof ln === 'string' ? { text: ln } : ln, sz = L.size ?? size, k = kIn(t, at + i * (p.stagger ?? 0.12), 0.2); if (k <= 0) return;
    const y = y0 + i * lh + (L.dy ?? 0);
    ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x, y); ctx.scale(lerp(1.12, 1, k), lerp(1.12, 1, k)); ctx.translate(-x, -y);
    const w = drawRich(ctx, String(L.text).toUpperCase(), L.red, x, y, sz, color, p.align || 'center'); ctx.restore();
    R.key((p.align || 'center') === 'center' ? x - w / 2 : x, y - sz * 0.78, w, sz * 0.8, L.text, sz * 0.8);
  });
  if (p.sub) {
    const s = p.sub, k = kIn(t, s.at ?? at + 0.3, 0.2); if (k > 0) {
      const sz = s.size ?? 34; ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.font = CF(sz); const tw = ctx.measureText(s.text.toUpperCase()).width;
      const sy = s.y ?? y0 + (p.lines.length - 1) * lh + 60; ctx.fillStyle = C.ink; ctx.fillRect(x - tw / 2 - 14, sy - sz * 0.9, tw + 28, sz * 1.25);
      ctx.fillStyle = C.white; ctx.textAlign = 'center'; ctx.fillText(s.text.toUpperCase(), x, sy); ctx.restore(); R.key(x - tw / 2, sy - sz * 0.8, tw, sz, s.text, sz);
    }
  }
}

// ---------------------------------------------------------------- caption chips from the voice: white box, condensed caps, spoken word underlined
// {y, size, maxWords (3), hide [[t0,t1]], from, until, red [words]} (times absolute)
export function caps(t, p, R) {
  const { ctx } = R, T = R.abs; if (p.from != null && T < p.from) return; if (p.until != null && T >= p.until) return;
  if ((p.hide || []).some(([a, b]) => T >= a && T < b)) return;
  const size = p.size ?? 58, q = { ...p, size, maxWords: p.maxWords ?? 3, role: 'caption', maxPx: 700, hold: 0.3, __src: p };
  const { list } = chunks(ctx, R, q), c = list.find(c => T >= c.t0 && T < c.t1); if (!c) return;
  const RED = new Set((p.red || []).map(w => w.toUpperCase()));
  const clean = w => String(w).replace(/[*\[\]]/g, '').toUpperCase();
  ctx.save(); ctx.font = CF(size); const sp = size * 0.24, ws = c.words.map(w => ctx.measureText(clean(w.w)).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (ws.length - 1);
  const x = p.x ?? 460, y = p.y ?? 1180, k = back(seg(T, c.t0, c.t0 + 0.12)), padX = size * 0.32, padY = size * 0.2;
  ctx.translate(x, y); ctx.scale(lerp(0.85, 1, k), lerp(0.85, 1, k)); ctx.globalAlpha *= clamp(k * 1.5);
  ctx.shadowColor = 'rgba(30,20,10,0.25)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 4; ctx.fillStyle = C.white;
  ctx.fillRect(-tot / 2 - padX, -size * 0.82 - padY, tot + 2 * padX, size * 0.9 + 2 * padY); ctx.shadowColor = 'transparent';
  let cx = -tot / 2; ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left';
  c.words.forEach((w, i) => {
    const s = clean(w.w), on = T >= w.t0; ctx.fillStyle = RED.has(s.replace(/[^A-Z0-9$.%]/g, '')) ? C.red : C.ink; ctx.globalAlpha = on ? 1 : 0.35;
    ctx.fillText(s, cx, 0); if (on && T < w.t1 + 0.05) { ctx.fillRect(cx, size * 0.1, ws[i], Math.max(4, size * 0.07)); } cx += ws[i] + sp;
  });
  ctx.restore(); R.key(x - tot / 2 - padX, y - size * 0.82 - padY, tot + 2 * padX, size * 0.9 + 2 * padY, 'caption', size * 0.75);
}

// ---------------------------------------------------------------- halftone cut-out (bottom-anchored): {src, x, y (feet), h, at, pop, out, rise, sway, flip, slide [dx,dy]}
export function cut(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0; if (t < at) return;
  const k = kIn(t, at, p.pop ?? 0.32), ko = kOut(t, p.out, 0.2); if (k <= 0 || ko <= 0) return;
  const h = p.h ?? 1000, w = h * im.width / im.height, sl = p.slide || [0, 0], x = (p.x ?? 460) + sl[0] * (1 - eo(seg(t, at, at + 0.4))), y = (p.y ?? 1300) + (1 - k) * (p.rise ?? 60) + sl[1] * (1 - eo(seg(t, at, at + 0.4)));
  const drift = (p.drift ?? 0.012) * (t - at), s = (1 + drift) * lerp(0.94, 1, k);
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x, y); ctx.scale(s * (p.flip ? -1 : 1), s); ctx.rotate((p.sway ?? 0) * Math.sin(t * 1.6) * Math.PI / 180);
  ctx.drawImage(im, -w / 2, -h, w, h); ctx.restore();
  const fx_ = (p.x ?? 460), fy_ = (p.y ?? 1300), top = fy_ - h; R.key(Math.max(0, fx_ - w / 2), top, Math.min(w, W - Math.max(0, fx_ - w / 2)), Math.max(10, Math.min(h, 1190 - top)), 'cut', 0);   // portraits bleed off the bottom by design: report the part above the safe line
}

// ---------------------------------------------------------------- full-bleed red card: {at, out, lines [text], size, color, sub}
export function red(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, ko = kOut(t, p.out, 0.08); if (t < at || ko <= 0) return;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= ko; ctx.fillStyle = pal(p.bg || 'red'); ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = ctx.createPattern(noise(), 'repeat'); ctx.fillRect(0, 0, W, H);
  const size = p.size ?? 230, lines = p.lines || ['HERE\'S', 'WHY.'], lh = size * 0.88, y0 = (p.y ?? 860) - (lines.length - 1) * lh / 2, k = back(seg(t, at, at + 0.18));
  ctx.translate(460, y0); ctx.scale(lerp(1.25, 1, k), lerp(1.25, 1, k)); ctx.font = CF(size); ctx.fillStyle = pal(p.color || 'cream'); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  lines.forEach((l, i) => ctx.fillText(l.toUpperCase(), 0, i * lh)); ctx.restore();
  R.key(100, y0 - size * 0.45, 720, lh * lines.length, lines.join(' '), size * 0.8);
}

// ---------------------------------------------------------------- stamp: {text, x, y, size, rot, at, out, color, lines}
export function stamp(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, ko = kOut(t, p.out); if (t < at || ko <= 0) return;
  const u = seg(t, at, at + 0.14), s = u < 1 ? lerp(2.0, 1, eo(u)) : 1 + 0.04 * Math.exp(-(t - at - 0.14) * 18) * Math.sin((t - at) * 60);
  const size = p.size ?? 120, lines = p.lines || [p.text], color = pal(p.color || 'red');
  ctx.save(); ctx.globalAlpha *= clamp(u * 2) * ko; ctx.translate(p.x ?? 460, p.y ?? 900); ctx.rotate((p.rot ?? -8) * Math.PI / 180); ctx.scale(s, s);
  ctx.font = CF(size); const tw = Math.max(...lines.map(l => ctx.measureText(l.toUpperCase()).width)), lh = size * 0.95, h = lh * lines.length + size * 0.3, w = tw + size * 0.6;
  if (p.fill !== false) { ctx.fillStyle = p.fill || 'rgba(242,235,221,0.9)'; ctx.fillRect(-w / 2, -h / 2, w, h); }
  ctx.strokeStyle = color; ctx.lineWidth = size * 0.07; ctx.strokeRect(-w / 2, -h / 2, w, h); ctx.lineWidth = size * 0.025; ctx.strokeRect(-w / 2 + size * 0.1, -h / 2 + size * 0.1, w - size * 0.2, h - size * 0.2);
  ctx.fillStyle = color; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; lines.forEach((l, i) => ctx.fillText(l.toUpperCase(), 0, -((lines.length - 1) * lh) / 2 + i * lh + size * 0.06));
  ctx.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 160; i++) { const a = hash(i, 7), b = hash(i, 13); ctx.fillStyle = `rgba(0,0,0,${0.25 + 0.6 * hash(i, 3)})`; ctx.fillRect(-w / 2 + a * w, -h / 2 + b * h, 3 + 6 * hash(i, 5), 2 + 4 * hash(i, 9)); }
  ctx.restore(); R.key((p.x ?? 460) - w / 2, (p.y ?? 900) - h / 2, w, h, lines.join(' '), size * 0.8);
}

// ---------------------------------------------------------------- A/B card: {box [x,y,w,h], title, sub, color, at, out, from [dx,dy], rot, size, icon:{src}}
export function box(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = kIn(t, at, 0.3), ko = kOut(t, p.out); if (k <= 0 || ko <= 0) return;
  const [x, y, w, h] = p.box, fr = p.from || [0, 60], color = pal(p.color || 'blue'), sz = p.size ?? 96;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x + w / 2 + fr[0] * (1 - k), y + h / 2 + fr[1] * (1 - k)); ctx.rotate((p.rot ?? 0) * Math.PI / 180);
  ctx.shadowColor = 'rgba(40,25,10,0.28)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12; ctx.fillStyle = C.white; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  ctx.strokeStyle = color; ctx.lineWidth = 6; ctx.strokeRect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28);
  const kk = p.kicker ? 1 : 0, ss = p.sub ? (p.subSize ?? 38) : 0, blockH = (kk ? 40 : 0) + sz * 0.8 + (ss ? ss * 1.3 : 0), top = -blockH / 2 + 6;
  ctx.fillStyle = color; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
  if (kk) { ctx.font = CF(30); ctx.fillText(String(p.kicker).toUpperCase(), 0, top + 26); }
  ctx.font = CF(sz); ctx.fillText(String(p.title).toUpperCase(), 0, top + (kk ? 40 : 0) + sz * 0.8);
  if (ss) { ctx.fillStyle = C.ink; ctx.font = CF(ss); ctx.fillText(String(p.sub).toUpperCase(), 0, top + (kk ? 40 : 0) + sz * 0.8 + ss * 1.25); }
  ctx.restore(); R.key(x, y, w, h, p.title, Math.min(sz, p.subSize ?? 38));
}

// ---------------------------------------------------------------- big condensed text / counter: {text | count {from,to,dur,fmt}, x, y, size, color, at, out, align, under}
export function big(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = kIn(t, at, 0.18), ko = kOut(t, p.out); if (k <= 0 || ko <= 0) return;
  let s = p.text; if (p.count) { const c = p.count, v = lerp(c.from, c.to, eo(seg(t, at, at + (c.dur ?? 0.8)))); s = (c.fmt || '{}').replace('{}', c.dec ? v.toFixed(c.dec) : Math.round(v).toLocaleString('en-US')); }
  const size = p.size ?? 200, x = p.x ?? 460, y = p.y ?? 900;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x, y); ctx.scale(lerp(1.3, 1, k), lerp(1.3, 1, k)); ctx.font = CF(size); ctx.textAlign = p.align || 'center'; ctx.textBaseline = 'alphabetic';
  ctx.fillStyle = pal(p.color || 'ink'); ctx.fillText(String(s).toUpperCase(), 0, 0); const tw = ctx.measureText(String(s).toUpperCase()).width;
  if (p.under) { ctx.font = CF(p.under.size ?? 34); ctx.fillStyle = pal(p.under.color || 'ink'); ctx.fillText(String(p.under.text).toUpperCase(), (p.align === 'left' ? 0 : 0), (p.under.size ?? 34) * 1.4); }
  ctx.restore(); const al = p.align || 'center'; R.key(al === 'center' ? x - tw / 2 : al === 'right' ? x - tw : x, y - size * 0.78, tw, size * 0.8, String(s), size * 0.8);
}

// ---------------------------------------------------------------- people grid: {x, y, cols, rows, dx, dy, s, at, hi {n, at, color, dx, dy}, dim {at, to}}
function person(ctx, x, y, s) { ctx.beginPath(); ctx.arc(x, y - s * 0.55, s * 0.28, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.ellipse(x, y + s * 0.18, s * 0.42, s * 0.36, 0, Math.PI, 0); ctx.fill(); }
export function people(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const cols = p.cols ?? 16, rows = p.rows ?? 16, dx = p.dx ?? 46, dy = p.dy ?? 52, s = p.s ?? 36;
  const x0 = (p.x ?? 460) - (cols - 1) * dx / 2, y0 = (p.y ?? 800) - (rows - 1) * dy / 2, n = p.n ?? cols * rows, hi = p.hi, hiSet = new Set();
  if (hi) { const idx = [...Array(n).keys()].sort((a, b) => hash(a, 11) - hash(b, 11)); idx.slice(0, hi.n).forEach(i => hiSet.add(i)); }
  const kd = p.dim ? eio(seg(t, p.dim.at, p.dim.at + 0.5)) : 0, kh = hi ? eio(seg(t, hi.at, hi.at + 0.6)) : 0;
  for (let i = 0; i < n; i++) {
    const c = i % cols, r = Math.floor(i / cols), ap = seg(t, at + (c + r) * 0.012, at + (c + r) * 0.012 + 0.15); if (ap <= 0) continue;
    const H_ = hiSet.has(i); let x = x0 + c * dx, y = y0 + r * dy;
    if (H_ && hi.dx != null) { x += (hi.dx) * kh; y += (hi.dy ?? 0) * kh; }
    ctx.globalAlpha = ap * (H_ ? 1 : lerp(1, p.dim?.to ?? 0.25, kd)); ctx.fillStyle = H_ && kh > 0 ? C.red : pal(p.color || 'ink'); person(ctx, x, y, s * (H_ ? lerp(1, 1.12, kh) : 1));
  }
  ctx.globalAlpha = 1; R.key(x0 - s / 2, y0 - s, (cols - 1) * dx + s, (rows - 1) * dy + s * 1.4, 'people', 0);
}

// ---------------------------------------------------------------- receipt on paper: {src, box, at, out, rot, from [dx,dy], hl [[fx,fy,fw,fh,at]], tag, zoom [a,b], fx, fy}
export function doc(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0, k = kIn(t, at, 0.3), ko = kOut(t, p.out); if (k <= 0 || ko <= 0) return;
  const [x, y, w, h] = p.box, fr = p.from || [0, 120], z = p.zoom ? lerp(p.zoom[0], p.zoom[1], eio(seg(t, at, at + (p.zdur ?? 3)))) : 1;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x + w / 2 + fr[0] * (1 - eo(seg(t, at, at + 0.35))), y + h / 2 + fr[1] * (1 - eo(seg(t, at, at + 0.35)))); ctx.rotate((p.rot ?? -1.5) * Math.PI / 180); ctx.scale(z, z);
  const bd = p.border ?? 16;
  ctx.shadowColor = 'rgba(40,25,10,0.30)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = C.white; ctx.fillRect(-w / 2 - bd, -h / 2 - bd, w + 2 * bd, h + 2 * bd); ctx.shadowColor = 'transparent';
  ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
  const sc = Math.max(w / im.width, h / im.height), dw = im.width * sc, dh = im.height * sc, ox = -w / 2 - (dw - w) * (p.fx ?? 0.5), oy = -h / 2 - (dh - h) * (p.fy ?? 0.5);
  if (p.bw) ctx.filter = 'grayscale(1) contrast(1.1)'; ctx.drawImage(im, ox, oy, dw, dh); ctx.filter = 'none';
  for (const [fx, fy, fw, fh, ha] of p.hl || []) { const kk = eio(seg(t, ha, ha + 0.45)); if (kk <= 0) continue; ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = C.hl; ctx.fillRect(ox + fx * dw, oy + fy * dh, fw * dw * kk, fh * dh); ctx.globalCompositeOperation = 'source-over'; }
  for (const [fx, fy, fw, fh, ha] of p.ring || []) { const kk = eio(seg(t, ha, ha + 0.4)); if (kk <= 0) continue; ctx.strokeStyle = C.red; ctx.lineWidth = 7; ctx.beginPath(); ctx.ellipse(ox + (fx + fw / 2) * dw, oy + (fy + fh / 2) * dh, fw * dw * 0.62, fh * dh * 0.9, -0.03, -Math.PI / 2, -Math.PI / 2 + TAU * kk); ctx.stroke(); }
  for (const [fx, fy, fw, fh, ha] of p.focus || []) {   // dim everything but the line (receipt focus)
    const kk = eio(seg(t, ha, ha + 0.5)); if (kk <= 0) continue; const rx = ox + fx * dw, ry = oy + fy * dh, rw = fw * dw, rh = fh * dh;
    ctx.fillStyle = `rgba(12,11,10,${0.62 * kk})`; ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.rect(rx + rw, ry, -rw, rh); ctx.fill('evenodd'); }
  ctx.restore(); ctx.restore();
  R.key(x - bd, y - bd, w + 2 * bd, h + 2 * bd, 'doc', 0);
  if (p.tag) tag(t, { text: p.tag, x: x + w / 2, y: y + h + bd + 46, at: at + 0.25, out: p.out }, R);
}

// ---------------------------------------------------------------- source tag: {text, x, y, at, out, size, align}
export function tag(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = seg(t, at, at + 0.15), ko = kOut(t, p.out); if (k <= 0 || ko <= 0) return;
  const size = Math.max(30, p.size ?? 30), s = String(p.text).toUpperCase(); ctx.save(); ctx.globalAlpha *= k * ko; ctx.font = MONO(size, 700); const tw = ctx.measureText(s).width;
  const al = p.align || 'center', x = al === 'center' ? p.x - tw / 2 : al === 'right' ? p.x - tw : p.x, y = p.y;
  ctx.fillStyle = pal(p.bg || 'ink'); ctx.fillRect(x - 12, y - size * 0.95, tw + 24, size * 1.35); ctx.fillStyle = pal(p.color || 'white'); ctx.textBaseline = 'alphabetic'; ctx.fillText(s, x, y);
  ctx.restore(); R.key(x - 12, y - size * 0.95, tw + 24, size * 1.35, s, size);
}

// ---------------------------------------------------------------- footage card: {media, trim, rate, box, at, out, rot, bw, tag, from [dx,dy], kb [s0,s1], fx, fy}
export function clip(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, im = R.frame(p.media, (p.trim || 0) + Math.max(0, t - at) * (p.rate ?? 1)); if (!im) return;
  const k = p.hard ? (t >= at ? 1 : 0) : kIn(t, at, 0.3), ko = kOut(t, p.out); if (k <= 0 || ko <= 0) return;
  const [x, y, w, h] = p.box, fr = p.hard ? [0, 0] : (p.from || [0, 100]), kb = p.kb || [1.0, 1.08], z = lerp(kb[0], kb[1], seg(t, at, at + (p.kdur ?? 5))), bd = p.border ?? 14;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x + w / 2 + fr[0] * (1 - eo(seg(t, at, at + 0.35))), y + h / 2 + fr[1] * (1 - eo(seg(t, at, at + 0.35)))); ctx.rotate((p.rot ?? 1.2) * Math.PI / 180);
  if (bd) { ctx.shadowColor = 'rgba(40,25,10,0.32)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = C.white; ctx.fillRect(-w / 2 - bd, -h / 2 - bd, w + 2 * bd, h + 2 * bd); ctx.shadowColor = 'transparent'; }
  ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
  const sc = Math.max(w / im.width, h / im.height) * z, dw = im.width * sc, dh = im.height * sc;
  ctx.filter = p.bw === false ? 'contrast(1.05) saturate(0.85)' : 'grayscale(1) contrast(1.15) brightness(1.04)';
  ctx.drawImage(im, -w / 2 - (dw - w) * (p.fx ?? 0.5), -h / 2 - (dh - h) * (p.fy ?? 0.5), dw, dh); ctx.filter = 'none';
  if (p.dots !== false) { ctx.globalAlpha *= 0.18; ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = ctx.createPattern(noise(), 'repeat'); ctx.fillRect(-w / 2, -h / 2, w, h); }
  ctx.restore(); R.key(x - bd, y - bd, w + 2 * bd, h + 2 * bd, 'clip', 0);
  if (p.tag) tag(t, { text: p.tag, x: p.tagX ?? x + w / 2, y: p.tagY ?? y + h + bd + 44, at: at + 0.25, out: p.out, size: 30 }, R);
}

// ---------------------------------------------------------------- deal list: {items [[left, right, year]], x, y, w, step, at, gap, size, out, highlight idx}
export function list(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, ko = kOut(t, p.out); if (t < at || ko <= 0) return;
  const x = p.x ?? 120, y0 = p.y ?? 420, w = p.w ?? 680, step = p.step ?? 92, size = p.size ?? 52;
  (p.items || []).forEach((it, i) => {
    const ia = at + i * (p.gap ?? 0.22), k = kIn(t, ia, 0.22); if (k <= 0) return; const y = y0 + i * step, hiI = p.highlight === i;
    ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(lerp(-80, 0, eo(seg(t, ia, ia + 0.25))), 0);
    ctx.fillStyle = hiI ? C.red : C.white; ctx.shadowColor = 'rgba(40,25,10,0.18)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 4; ctx.fillRect(x, y - size * 0.95, w, size * 1.35); ctx.shadowColor = 'transparent';
    ctx.font = CF(size); ctx.textBaseline = 'alphabetic'; ctx.textAlign = 'left'; ctx.fillStyle = hiI ? C.cream : C.ink; ctx.fillText(`${it[0]} → ${it[1]}`.toUpperCase(), x + 22, y);
    ctx.textAlign = 'right'; ctx.fillStyle = hiI ? C.cream : C.red; ctx.fillText(String(it[2] || ''), x + w - 20, y); ctx.restore();
    R.key(x, y - size * 0.95, w, size * 1.35, it.join(' '), size * 0.75);
  });
}

// ---------------------------------------------------------------- quote card: {text, who, box [x,y,w,h], at, out, size, rot}
export function quote(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = kIn(t, at, 0.28), ko = kOut(t, p.out); if (k <= 0 || ko <= 0) return;
  const [x, y, w, h] = p.box, size = p.size ?? 74;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x + w / 2, y + h / 2 + (1 - k) * 60); ctx.rotate((p.rot ?? 1.5) * Math.PI / 180);
  ctx.shadowColor = 'rgba(40,25,10,0.28)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 12; ctx.fillStyle = C.white; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  ctx.fillStyle = C.red; ctx.font = CF(190); ctx.textAlign = 'left'; ctx.fillText('“', -w / 2 + 30, -h / 2 + 150);
  ctx.fillStyle = C.ink; ctx.font = CF(size); ctx.textAlign = 'center'; const lines = String(p.text).toUpperCase().split('\n'), lh = size * 1.0;
  lines.forEach((l, i) => ctx.fillText(l, 0, -((lines.length - 1) * lh) / 2 + i * lh + size * 0.2));
  if (p.who) { ctx.font = MONO(30, 700); ctx.fillStyle = C.grey; ctx.fillText(String(p.who).toUpperCase(), 0, h / 2 - 34); }
  ctx.restore(); R.key(x, y, w, h, p.text, Math.min(size, 30));
}

// ---------------------------------------------------------------- flying cards around the hook (share certificates): {n, text, at, stagger, cx, cy, rx, ry, strike {at}, color}
export function flyers(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, n = p.n ?? 8; if (t < at) return; const cx = p.cx ?? 460, cy = p.cy ?? 900, rx = p.rx ?? 330, ry = p.ry ?? 260, st = p.strike;
  for (let i = 0; i < n; i++) {
    const side = i % 2 ? 1 : -1, row = Math.floor(i / 2), rowsN = Math.ceil(n / 2), ia = at + i * (p.stagger ?? 0.07), k = kIn(t, ia, 0.25); if (k <= 0) continue;
    const tx = cx + side * (rx + 30 * hash(i, 2)), ty = cy - ry + row * (2 * ry / Math.max(1, rowsN - 1)), x = lerp(cx + side * 900, tx, eo(seg(t, ia, ia + 0.3))), y = ty + 6 * Math.sin(t * 2 + i);
    const fall = st ? eio(seg(t, st.at + i * 0.03, st.at + i * 0.03 + 0.5)) : 0;
    if (fall >= 0.999) continue; ctx.save(); ctx.globalAlpha *= clamp(k) * (1 - fall) * (1 - fall); ctx.translate(x, y + fall * 300); ctx.rotate(((hash(i, 4) - 0.5) * 16 + fall * 60 * side) * Math.PI / 180);
    ctx.shadowColor = 'rgba(40,25,10,0.25)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 5; ctx.fillStyle = C.white; ctx.fillRect(-52, -66, 104, 132); ctx.shadowColor = 'transparent';
    ctx.strokeStyle = C.ink; ctx.lineWidth = 2; ctx.strokeRect(-44, -58, 88, 116); ctx.fillStyle = pal(p.color || 'red'); ctx.fillRect(-20, -40, 40, 40);
    ctx.fillStyle = C.ink; ctx.font = CF(22); ctx.textAlign = 'center'; ctx.fillText((p.text || 'SHARE').toUpperCase(), 0, 30); ctx.fillRect(-30, 40, 60, 3);
    ctx.restore();
  }
}

// ---------------------------------------------------------------- date timeline: {x0, x1, y, at, items [[label, sub, at, red?]]} line draws, dots pop per item
export function tl(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, ko = kOut(t, p.out); if (t < at || ko <= 0) return;
  const x0 = p.x0 ?? 120, x1 = p.x1 ?? 800, y = p.y ?? 560, n = (p.items || []).length, kl = eo(seg(t, at, at + 0.5));
  ctx.save(); ctx.globalAlpha *= ko; ctx.strokeStyle = C.ink; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(lerp(x0, x1, kl), y); ctx.stroke();
  (p.items || []).forEach(([lab, sub, ia, red], i) => {
    const x = n > 1 ? lerp(x0, x1, i / (n - 1)) : x0, k = kIn(t, ia ?? at, 0.22); if (k <= 0) return; const c = red ? C.red : C.ink;
    ctx.save(); ctx.globalAlpha *= clamp(k); ctx.fillStyle = c; ctx.beginPath(); ctx.arc(x, y, 18 * k, 0, TAU); ctx.fill();
    ctx.font = CF(p.size ?? 64); ctx.textAlign = 'center'; ctx.fillText(String(lab).toUpperCase(), x, y - 44);
    ctx.font = CF(p.subSize ?? 40); ctx.fillStyle = C.ink; String(sub).toUpperCase().split('\n').forEach((l, j) => ctx.fillText(l, x, y + 78 + j * 44));
    ctx.restore(); R.key(x - 130, y - 44 - (p.size ?? 64) * 0.8, 260, (p.size ?? 64) * 0.8, lab, p.subSize ?? 40);
  });
  ctx.restore();
}

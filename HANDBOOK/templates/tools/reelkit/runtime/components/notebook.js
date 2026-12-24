// notebook: "personnel file / lined notebook / cork board" founder-story look (ref @drharis.rana DgX5vaOyopI, r23, 20 Dec 2026).
// Warm top-lit wall, lined paper sheets, typewriter text typing on, polaroids with handwritten captions, black / yellow / red
// condensed tape labels, newspaper clippings with yellow highlights, red hand-drawn arrows and line charts, price tag, search UI.
// All times are scene-local (seconds from the scene start). Fonts are macOS system fonts (DIN Condensed, American Typewriter,
// Bradley Hand, Georgia, Helvetica Neue), with web-safe fallbacks.
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back } from '../core.js';

const COND = px => `700 ${px}px 'DIN Condensed', 'Impact', 'Arial Narrow', sans-serif`;
const TYPE = (px, w = 400) => `${w} ${px}px 'American Typewriter', 'Courier New', monospace`;
const HAND = px => `700 ${px}px 'Bradley Hand', 'Noteworthy', 'Marker Felt', cursive`;
const SERIF = (px, w = 400) => `${w} ${px}px Georgia, 'Times New Roman', serif`;
const SANS = (px, w = 500) => `${w} ${px}px 'Helvetica Neue', Helvetica, Arial, sans-serif`;
const FONTS = { cond: COND, type: TYPE, hand: HAND, serif: SERIF, sans: SANS };
const fnt = (f, px, w) => (FONTS[f] || COND)(px, w);
const pin = (t, at, d = 0.25) => back(seg(t, at, at + d));
const fade = (t, out, d = 0.18) => out != null ? 1 - eio(seg(t, out, out + d)) : 1;

let NZ = null;
function grain() {
  if (NZ) return NZ; NZ = document.createElement('canvas'); NZ.width = NZ.height = 256; const g = NZ.getContext('2d'), d = g.createImageData(256, 256);
  for (let i = 0; i < 65536; i++) { const v = hash(i % 256, Math.floor(i / 256), 7); d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v > 0.5 ? 255 : 0; d.data[i * 4 + 3] = Math.abs(v - 0.5) * 30; }
  g.putImageData(d, 0, 0); return NZ;
}

// ---------------------------------------------------------------- background wall: {tone 'warm'|'cork'|'black'|'navy'|'white'|'blue'}
export function wall(t, p, R) {
  const { ctx } = R, tone = p.tone || 'warm';
  ctx.save();
  if (tone === 'black') { ctx.fillStyle = '#050505'; ctx.fillRect(-300, -300, W + 600, H + 600); }
  else if (tone === 'white') { ctx.fillStyle = '#F7F6F3'; ctx.fillRect(-300, -300, W + 600, H + 600); }
  else if (tone === 'navy' || tone === 'blue') {
    const g = ctx.createRadialGradient(540, p.gy ?? 620, 40, 540, 900, 1500);
    if (tone === 'navy') { g.addColorStop(0, '#E8C78A'); g.addColorStop(0.12, '#3B4C6B'); g.addColorStop(0.45, '#1A2740'); g.addColorStop(1, '#0B1222'); }
    else { g.addColorStop(0, '#5E86B0'); g.addColorStop(0.6, '#2E557F'); g.addColorStop(1, '#152B47'); }
    ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  } else if (tone === 'cork') {
    const g = ctx.createRadialGradient(540, 700, 100, 540, 960, 1400); g.addColorStop(0, '#A9764F'); g.addColorStop(1, '#5E3D24');
    ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
    for (let i = 0; i < 2600; i++) { const x = hash(i, 1) * (W + 400) - 200, y = hash(i, 2) * (H + 400) - 200, r = 1 + hash(i, 3) * 3.5; ctx.fillStyle = hash(i, 4) > 0.5 ? 'rgba(60,35,15,0.35)' : 'rgba(210,160,110,0.25)'; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); }
  } else {
    const g = ctx.createLinearGradient(0, -200, 0, H + 200); g.addColorStop(0, '#B9B3A8'); g.addColorStop(0.25, '#DEDAD2'); g.addColorStop(0.7, '#E9E6E0'); g.addColorStop(1, '#C9C4BA');
    ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
    const r = ctx.createRadialGradient(540, -100, 50, 540, 300, 1200); r.addColorStop(0, 'rgba(255,250,240,0.55)'); r.addColorStop(1, 'rgba(255,250,240,0)'); ctx.fillStyle = r; ctx.fillRect(-300, -300, W + 600, H + 600);
  }
  if (tone !== 'black') { ctx.fillStyle = ctx.createPattern(grain(), 'repeat'); ctx.fillRect(-300, -300, W + 600, H + 600); }
  if (p.vig !== false && tone !== 'white') { const v = ctx.createRadialGradient(540, 960, 600, 540, 960, 1300); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${p.vig ?? 0.28})`); ctx.fillStyle = v; ctx.fillRect(-300, -300, W + 600, H + 600); }
  ctx.restore();
}

// ---------------------------------------------------------------- paper sheet: {box, rot, at, from [dx,dy], lined, margin, color, lineGap, top}
export function sheet(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const k = p.at === undefined && !p.from ? 1 : eo(seg(t, at, at + (p.dur ?? 0.35))), ko = fade(t, p.out);
  const [x, y, w, h] = p.box, fr = p.from || [0, 0];
  ctx.save(); ctx.globalAlpha *= ko * (p.from ? 1 : clamp(k * 3)); ctx.translate(x + w / 2 + fr[0] * (1 - k), y + h / 2 + fr[1] * (1 - k)); ctx.rotate((p.rot ?? 0) * Math.PI / 180);
  ctx.shadowColor = 'rgba(40,30,20,0.28)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = p.color || '#FBFAF6'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, 'rgba(255,255,255,0.0)'); g.addColorStop(1, 'rgba(120,100,70,0.06)'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
  if (p.lined !== false) {
    const lg = p.lineGap ?? 46; ctx.strokeStyle = 'rgba(70,110,170,0.22)'; ctx.lineWidth = 2; ctx.beginPath();
    for (let yy = -h / 2 + (p.top ?? 150); yy < h / 2 - 10; yy += lg) { ctx.moveTo(-w / 2, yy); ctx.lineTo(w / 2, yy); } ctx.stroke();
    if (p.margin) { ctx.strokeStyle = 'rgba(210,70,70,0.35)'; ctx.beginPath(); ctx.moveTo(-w / 2 + 110, -h / 2); ctx.lineTo(-w / 2 + 110, h / 2); ctx.stroke(); }
  }
  ctx.fillStyle = ctx.createPattern(grain(), 'repeat'); ctx.fillRect(-w / 2, -h / 2, w, h);
  if (p.dashes) { ctx.fillStyle = 'rgba(40,40,40,0.25)'; ctx.font = TYPE(26); for (let i = 0; i < p.dashes.n; i++) ctx.fillText('#'.repeat(p.dashes.len ?? 34), -w / 2 + 40, p.dashes.y + i * 44 - h / 2); }
  ctx.restore();
}

// ---------------------------------------------------------------- typewriter: {text, x, y, size, at, cps, font, color, cursor, hl {bg, color, pad}, align, out, fullAt}
export function type(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const s = String(p.text), n = p.instant ? s.length : Math.min(s.length, Math.floor((t - at) * (p.cps ?? 22))), sub = s.slice(0, n);
  const size = p.size ?? 40; ctx.save(); ctx.globalAlpha *= ko; ctx.font = fnt(p.font || 'type', size, p.weight); ctx.textBaseline = 'alphabetic';
  const full = ctx.measureText(s).width, wnow = ctx.measureText(sub).width, al = p.align || 'left', x = al === 'center' ? p.x - full / 2 : al === 'right' ? p.x - full : p.x;
  if (p.hl) { const pad = p.hl.pad ?? 10; ctx.fillStyle = p.hl.bg || '#111'; ctx.fillRect(x - pad, p.y - size * 0.85, wnow + 2 * pad, size * 1.15); }
  ctx.fillStyle = p.hl ? (p.hl.color || '#FFF') : (p.color || '#1C1C1C'); ctx.textAlign = 'left'; ctx.fillText(sub, x, p.y);
  if (p.cursor && (n < s.length || Math.floor(t * 2.4) % 2 === 0)) { ctx.fillStyle = p.color || '#111'; ctx.fillRect(x + wnow + 4, p.y - size * 0.8, size * 0.5, size * 0.95); }
  ctx.restore();
}

// ---------------------------------------------------------------- big text pop: {text, x, y, size, font, color, at, out, align, pop, stroke, shadow, rot, wipe}
export function big(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const k = p.pop === 0 ? 1 : pin(t, at, p.pop ?? 0.22), size = p.size ?? 140, lines = String(p.text).split('\n');
  ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko; ctx.translate(p.x, p.y); ctx.rotate((p.rot ?? 0) * Math.PI / 180); const sc = lerp(p.from ?? 1.25, 1, k); ctx.scale(sc, sc);
  ctx.font = fnt(p.font || 'cond', size, p.weight); ctx.textAlign = p.align || 'center'; ctx.textBaseline = 'alphabetic';
  if (p.shadow) { ctx.shadowColor = p.shadow; ctx.shadowBlur = 30; ctx.shadowOffsetY = 6; }
  lines.forEach((ln, i) => {
    const yy = i * size * (p.lh ?? 0.95);
    if (p.wipe) { const kw = eio(seg(t, at + i * 0.1, at + i * 0.1 + p.wipe)); const tw = ctx.measureText(ln).width; ctx.save(); ctx.beginPath(); const x0 = (p.align || 'center') === 'center' ? -tw / 2 : (p.align === 'right' ? -tw : 0); ctx.rect(x0 - 10, yy - size, (tw + 20) * kw, size * 1.3); ctx.clip(); ctx.fillStyle = p.color || '#111'; ctx.fillText(ln, 0, yy); ctx.restore(); }
    else { if (p.stroke) { ctx.lineWidth = p.stroke[0]; ctx.strokeStyle = p.stroke[1]; ctx.strokeText(ln, 0, yy); } ctx.fillStyle = p.color || '#111'; ctx.fillText(ln, 0, yy); }
  });
  ctx.restore();
}

// ---------------------------------------------------------------- tape label: {text, x, y, size, bg, color, at, out, rot, align, padX}
export function tape(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const size = p.size ?? 72, s = p.upper === false ? String(p.text) : String(p.text).toUpperCase(), k = eo(seg(t, at, at + (p.dur ?? 0.22)));
  ctx.save(); ctx.globalAlpha *= ko; ctx.font = fnt(p.font || 'cond', size, p.weight); const tw = ctx.measureText(s).width, px = p.padX ?? size * 0.22, bh = size * 1.02;
  const al = p.align || 'center', x = al === 'center' ? p.x - tw / 2 - px : al === 'right' ? p.x - tw - 2 * px : p.x;
  ctx.translate(x, p.y); ctx.rotate((p.rot ?? 0) * Math.PI / 180);
  ctx.beginPath(); ctx.rect(-4, -bh * 0.82 - 4, (tw + 2 * px + 8) * k, bh + 8); ctx.clip();
  ctx.shadowColor = 'rgba(0,0,0,0.25)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 4;
  ctx.fillStyle = p.bg || '#111'; ctx.fillRect(0, -bh * 0.78, tw + 2 * px, bh); ctx.shadowColor = 'transparent';
  ctx.fillStyle = p.color || (p.bg === '#FFE14D' || p.bg === '#FFFFFF' ? '#111' : '#FFF'); ctx.textBaseline = 'alphabetic'; ctx.fillText(s, px, size * 0.03 + bh * 0.04);
  ctx.restore();
}

// ---------------------------------------------------------------- polaroid: {src, box [x,y,w,h] (photo area), rot, at, out, caption, pin, fx, fy, bw, from}
export function polaroid(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const k = pin(t, at, 0.3), [x, y, w, h] = p.box, bd = p.border ?? Math.round(w * 0.06), bb = p.bottom ?? Math.round(w * 0.24), fr = p.from || [0, 0];
  ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko; ctx.translate(x + w / 2 + fr[0] * (1 - eo(seg(t, at, at + 0.35))), y + h / 2 + fr[1] * (1 - eo(seg(t, at, at + 0.35)))); ctx.rotate((p.rot ?? -2) * Math.PI / 180); const sc = lerp(1.15, 1, k); ctx.scale(sc, sc);
  ctx.shadowColor = 'rgba(0,0,0,0.32)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 16; ctx.fillStyle = '#FBFBF8'; ctx.fillRect(-w / 2 - bd, -h / 2 - bd, w + 2 * bd, h + bd + bb); ctx.shadowColor = 'transparent';
  ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip(); if (p.bw) ctx.filter = 'grayscale(1) contrast(1.1)';
  const sc2 = Math.max(w / im.width, h / im.height) * (p.zoom ?? 1), dw = im.width * sc2, dh = im.height * sc2; ctx.drawImage(im, -w / 2 - (dw - w) * (p.fx ?? 0.5), -h / 2 - (dh - h) * (p.fy ?? 0.4), dw, dh); ctx.filter = 'none'; ctx.restore();
  if (p.caption) { ctx.fillStyle = '#1E1E1E'; ctx.font = HAND(p.capSize ?? Math.round(w * 0.12)); ctx.textAlign = 'center'; ctx.fillText(p.caption, 0, h / 2 + bb * 0.62); }
  if (p.pin !== false) { const pc = p.pin || '#2F56D6'; ctx.fillStyle = pc; ctx.shadowColor = 'rgba(0,0,0,.4)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 5; ctx.beginPath(); ctx.arc(0, -h / 2 - bd * 0.4, 14, 0, TAU); ctx.fill(); ctx.shadowColor = 'transparent'; ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.beginPath(); ctx.arc(-4, -h / 2 - bd * 0.4 - 5, 4.5, 0, TAU); ctx.fill(); }
  if (p.clipTop) { ctx.fillStyle = 'rgba(235,225,180,0.85)'; ctx.fillRect(-60, -h / 2 - bd - 18, 120, 40); }
  ctx.restore();
}

// ---------------------------------------------------------------- word-wrap helper
function wrap(ctx, text, maxW) {
  const words = String(text).split(' '), lines = []; let cur = '';
  for (const w of words) { const tst = cur ? cur + ' ' + w : w; if (ctx.measureText(tst).width > maxW && cur) { lines.push(cur); cur = w; } else cur = tst; }
  if (cur) lines.push(cur); return lines;
}

// ---------------------------------------------------------------- clipping: {box [x,y,w,h], rot, at, out, from, bar {text, color, bg, logo}, kicker, head, headSize, headFont, headColor,
//   hl [[word index from, to, at]] (yellow highlight on head words), date, meta, body (n grey lines), bodyText, foot}
export function clip(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const k = eo(seg(t, at, at + 0.35)), [x, y, w, h] = p.box, fr = p.from || [0, 90];
  ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko; ctx.translate(x + w / 2 + fr[0] * (1 - k), y + h / 2 + fr[1] * (1 - k)); ctx.rotate((p.rot ?? -1) * Math.PI / 180);
  const L = -w / 2, T = -h / 2, pad = p.pad ?? 34;
  ctx.shadowColor = 'rgba(30,20,10,0.30)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 16; ctx.fillStyle = p.paper || '#FDFCF9'; ctx.fillRect(L, T, w, h); ctx.shadowColor = 'transparent';
  ctx.fillStyle = ctx.createPattern(grain(), 'repeat'); ctx.fillRect(L, T, w, h);
  let cy = T + pad;
  if (p.bar) {
    const bh = p.bar.h ?? 84; ctx.fillStyle = p.bar.bg || '#1C3F94'; ctx.fillRect(L, T, w, bh); ctx.fillStyle = p.bar.color || '#FFF'; ctx.font = p.bar.font ? fnt(p.bar.font, p.bar.size ?? 34, 700) : SANS(p.bar.size ?? 30, 700);
    ctx.textAlign = p.bar.align || 'left'; ctx.textBaseline = 'middle'; ctx.fillText(p.bar.text, p.bar.align === 'center' ? 0 : L + pad, T + bh / 2); ctx.textBaseline = 'alphabetic'; cy = T + bh + pad;
  }
  if (p.date) { ctx.font = SANS(24, 500); ctx.fillStyle = '#666'; ctx.textAlign = 'right'; ctx.fillText(p.date, -L - pad, cy + 6); ctx.textAlign = 'left'; cy += 26; }
  if (p.kicker) { ctx.font = SANS(24, 700); ctx.fillStyle = p.kickerColor || '#2853C5'; ctx.textAlign = 'left'; ctx.fillText(p.kicker.toUpperCase(), L + pad, cy + 18); cy += 46; }
  const hs = p.headSize ?? 56; ctx.font = fnt(p.headFont || 'serif', hs, p.headWeight ?? 700); ctx.textAlign = 'left';
  const lines = wrap(ctx, p.head, w - 2 * pad), lh = hs * (p.lh ?? 1.18), sp = ctx.measureText(' ').width;
  let wi = 0;
  lines.forEach((ln, li) => {
    const by = cy + hs * 0.9 + li * lh; let cx = L + pad;
    for (const wd of ln.split(' ')) {
      const ww = ctx.measureText(wd).width;
      for (const [a, b, ha] of p.hl || []) if (wi >= a && wi <= b) { const kk = eio(seg(t, ha, ha + 0.3)); if (kk > 0) { ctx.fillStyle = 'rgba(255,222,40,0.85)'; ctx.fillRect(cx - 4, by - hs * 0.82, (ww + (wi < b ? sp : 0) + 8) * kk, hs * 1.02); } }
      ctx.fillStyle = p.headColor || '#141414'; ctx.fillText(wd, cx, by); cx += ww + sp; wi++;
    }
  });
  cy += hs * 0.9 + (lines.length - 1) * lh + 30;
  if (p.meta) { ctx.font = SANS(22, 500); ctx.fillStyle = '#777'; ctx.fillText(p.meta, L + pad, cy + 10); cy += 40; }
  if (p.bodyText) { ctx.font = SANS(p.bodySize ?? 26, 400); ctx.fillStyle = '#555'; for (const ln of wrap(ctx, p.bodyText, w - 2 * pad)) { ctx.fillText(ln, L + pad, cy + 26); cy += (p.bodySize ?? 26) * 1.35; } cy += 14; }
  for (let i = 0; i < (p.body ?? 0) && cy < -T - pad - 10; i++) { ctx.fillStyle = 'rgba(80,80,80,0.18)'; ctx.fillRect(L + pad, cy, (w - 2 * pad) * (i % 4 === 3 ? 0.6 : 0.94 - 0.05 * hash(i, 9)), 13); cy += 30; }
  if (p.foot) { ctx.font = SANS(22, 500); ctx.fillStyle = '#888'; ctx.fillText(p.foot, L + pad, -T - pad * 0.7); }
  if (p.chips) { let cx = L + pad; for (const c of p.chips) { ctx.font = SANS(22, 700); const cw = ctx.measureText(c).width + 30; ctx.fillStyle = '#2E5BD8'; ctx.fillRect(cx, -T - pad - 40, cw, 40); ctx.fillStyle = '#FFF'; ctx.fillText(c, cx + 15, -T - pad - 12); cx += cw + 12; } }
  if (p.tapeTop) { ctx.fillStyle = 'rgba(240,232,200,0.82)'; ctx.save(); ctx.rotate(-3 * Math.PI / 180); ctx.fillRect(-70, T - 22, 140, 44); ctx.restore(); }
  ctx.restore();
}

// ---------------------------------------------------------------- red hand-drawn arrow: {pts [[x,y]...] (smooth through), at, dur, color, w, head}
export function arrow(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const k = eio(seg(t, at, at + (p.dur ?? 0.45))), P = p.pts, N = 60, pts = [];
  for (let i = 0; i <= N; i++) { const u = i / N * (P.length - 1), j = Math.min(P.length - 2, Math.floor(u)), f = u - j; const a = P[Math.max(0, j - 1)], b = P[j], c = P[j + 1], d = P[Math.min(P.length - 1, j + 2)];
    const cr = (q0, q1, q2, q3) => 0.5 * ((2 * q1) + (-q0 + q2) * f + (2 * q0 - 5 * q1 + 4 * q2 - q3) * f * f + (-q0 + 3 * q1 - 3 * q2 + q3) * f * f * f); pts.push([cr(a[0], b[0], c[0], d[0]), cr(a[1], b[1], c[1], d[1])]); }
  const m = Math.max(2, Math.round(k * N));
  ctx.save(); ctx.globalAlpha *= ko; ctx.strokeStyle = p.color || '#D8262B'; ctx.lineWidth = p.w ?? 9; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); pts.slice(0, m).forEach(([xx, yy], i) => i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy)); ctx.stroke();
  if (k > 0.97 && p.head !== false) { const [x1, y1] = pts[N], [x0, y0] = pts[N - 4], an = Math.atan2(y1 - y0, x1 - x0), hl = p.headLen ?? 46; ctx.beginPath(); ctx.moveTo(x1 - hl * Math.cos(an - 0.45), y1 - hl * Math.sin(an - 0.45)); ctx.lineTo(x1, y1); ctx.lineTo(x1 - hl * Math.cos(an + 0.45), y1 - hl * Math.sin(an + 0.45)); ctx.stroke(); }
  ctx.restore();
}

// ---------------------------------------------------------------- line chart on paper: {box, at, dur, pts [[u,v]...] (0..1), bars [v...], labels [{text,x,y,at,size,color,font,align}], dots [{i, at, label, dx, dy}], axes, color, w}
export function chart(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const [x, y, w, h] = p.box, X = u => x + u * w, Y = v => y + h - v * h;
  ctx.save(); ctx.globalAlpha *= ko;
  if (p.bars) { const n = p.bars.length, bw = w / n * 0.55; p.bars.forEach((v, i) => { const kk = eo(seg(t, at + i * 0.04, at + i * 0.04 + 0.35)); ctx.fillStyle = 'rgba(120,120,120,0.22)'; ctx.fillRect(X((i + 0.5) / n) - bw / 2, Y(v * kk), bw, v * kk * h); }); }
  if (p.axes !== false) { const ka = eo(seg(t, at, at + 0.3)); ctx.strokeStyle = '#1A1A1A'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y + h - h * ka); ctx.lineTo(x, y + h); ctx.lineTo(x + w * ka, y + h); ctx.stroke(); }
  const k = eio(seg(t, at + (p.delay ?? 0.15), at + (p.delay ?? 0.15) + (p.dur ?? 1.2))), P = p.pts || [];
  if (P.length > 1) {
    let pts = P; if (p.smooth !== false && P.length > 2) { pts = []; const N = 80; for (let i = 0; i <= N; i++) { const u = i / N * (P.length - 1), j = Math.min(P.length - 2, Math.floor(u)), f = u - j, a = P[Math.max(0, j - 1)], b = P[j], c = P[j + 1], d = P[Math.min(P.length - 1, j + 2)]; const cr = (q0, q1, q2, q3) => 0.5 * ((2 * q1) + (-q0 + q2) * f + (2 * q0 - 5 * q1 + 4 * q2 - q3) * f * f + (-q0 + 3 * q1 - 3 * q2 + q3) * f * f * f); pts.push([cr(a[0], b[0], c[0], d[0]), cr(a[1], b[1], c[1], d[1])]); } }
    const m = Math.max(2, Math.round(k * (pts.length - 1)) + 1); ctx.strokeStyle = p.color || '#D8262B'; ctx.lineWidth = p.w ?? 8; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    ctx.beginPath(); pts.slice(0, m).forEach(([u, v], i) => i ? ctx.lineTo(X(u), Y(v)) : ctx.moveTo(X(u), Y(v))); ctx.stroke();
  }
  for (const d of p.dots || []) { const kk = back(seg(t, d.at ?? 0, (d.at ?? 0) + 0.25)); if (kk <= 0) continue; const [u, v] = P[d.i]; ctx.fillStyle = p.color || '#D8262B'; ctx.beginPath(); ctx.arc(X(u), Y(v), 15 * kk, 0, TAU); ctx.fill();
    if (d.label) { ctx.font = HAND(d.size ?? 46); ctx.fillStyle = '#1A1A1A'; ctx.textAlign = d.align || 'left'; ctx.fillText(d.label, X(u) + (d.dx ?? 20), Y(v) + (d.dy ?? -24)); } }
  for (const l of p.labels || []) { if (t < (l.at ?? 0)) continue; ctx.globalAlpha = ko * clamp((t - (l.at ?? 0)) / 0.2); ctx.font = fnt(l.font || 'hand', l.size ?? 36, l.weight); ctx.fillStyle = l.color || '#1A1A1A'; ctx.textAlign = l.align || 'left'; ctx.fillText(l.text, l.x, l.y); }
  ctx.restore();
}

// ---------------------------------------------------------------- price tag: {x, y, at, text, sub, rot, scale}
export function price(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const k = pin(t, at, 0.35), ko = fade(t, p.out); if (ko <= 0) return;
  const w = 420, h = 640, sw = (p.swing ?? 3) * Math.sin(t * 1.7) * Math.exp(-t * 0.25);
  ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko; ctx.translate(p.x, p.y); ctx.rotate(((p.rot ?? -6) + sw) * Math.PI / 180); const sc = lerp(1.2, 1, k) * (p.scale ?? 1); ctx.scale(sc, sc);
  ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20; ctx.fillStyle = '#C9A57A';
  ctx.beginPath(); ctx.moveTo(-w / 2 + 110, -h / 2); ctx.lineTo(w / 2 - 110, -h / 2); ctx.lineTo(w / 2, -h / 2 + 130); ctx.lineTo(w / 2, h / 2 - 20); ctx.quadraticCurveTo(w / 2, h / 2, w / 2 - 20, h / 2); ctx.lineTo(-w / 2 + 20, h / 2); ctx.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - 20); ctx.lineTo(-w / 2, -h / 2 + 130); ctx.closePath(); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.fillStyle = ctx.createPattern(grain(), 'repeat'); ctx.fill();
  ctx.fillStyle = '#F2EFE8'; ctx.beginPath(); ctx.arc(0, -h / 2 + 70, 22, 0, TAU); ctx.fill(); ctx.strokeStyle = 'rgba(90,60,30,.6)'; ctx.lineWidth = 4; ctx.stroke();
  ctx.fillStyle = '#3B2A18'; ctx.font = TYPE(26); ctx.textAlign = 'center'; ctx.fillText(p.sub || 'PRICE FOR DOCTORS', 0, -h / 2 + 170);
  ctx.fillStyle = '#121212'; ctx.font = COND(300); ctx.fillText(p.text || '$0', 0, 140);
  ctx.restore();
}

// ---------------------------------------------------------------- search UI card: {box, at, logo, query, qAt, cps, chips [...], send, think {at}, answer {at, lines}, cites}
export function search(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const [x, y, w, h] = p.box, k = eo(seg(t, at, at + 0.35)); ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko; ctx.translate(0, (1 - k) * 80);
  ctx.shadowColor = 'rgba(0,0,0,.18)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = '#FFFFFF'; ctx.beginPath(); ctx.roundRect(x, y, w, h, 26); ctx.fill(); ctx.shadowColor = 'transparent';
  const im = p.logo ? R.img(p.logo) : null; if (im) { const lw = w * 0.56, lh = lw * im.height / im.width; ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.drawImage(im, x + (w - lw) / 2, y + 40, lw, lh); ctx.restore(); }
  const iy = y + (p.inputY ?? 300); ctx.strokeStyle = '#E3E3E3'; ctx.lineWidth = 3; ctx.beginPath(); ctx.roundRect(x + 30, iy, w - 60, 230, 22); ctx.stroke();
  const q = String(p.query || ''), n = Math.max(0, Math.min(q.length, Math.floor((t - (p.qAt ?? 0.3)) * (p.cps ?? 24)))); ctx.font = SANS(40, 400); ctx.fillStyle = '#222'; ctx.textAlign = 'left';
  const ql = wrap(ctx, q.slice(0, n), w - 140); ql.forEach((ln, i) => ctx.fillText(ln, x + 60, iy + 70 + i * 52)); if (n < q.length || Math.floor(t * 2.4) % 2 === 0) { const lw2 = ctx.measureText(ql[ql.length - 1] || '').width; ctx.fillStyle = '#333'; ctx.fillRect(x + 64 + lw2, iy + 36 + (Math.max(1, ql.length) - 1) * 52, 3, 46); }
  const sk = p.sendAt != null ? 1 + 0.25 * Math.sin(clamp((t - p.sendAt) / 0.3) * Math.PI) : 1; ctx.fillStyle = '#E8603C'; ctx.beginPath(); ctx.arc(x + w - 80, iy + 180, 30 * sk, 0, TAU); ctx.fill(); ctx.strokeStyle = '#FFF'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x + w - 80, iy + 194); ctx.lineTo(x + w - 80, iy + 166); ctx.moveTo(x + w - 92, iy + 178); ctx.lineTo(x + w - 80, iy + 166); ctx.lineTo(x + w - 68, iy + 178); ctx.stroke();
  let cx = x + 40; ctx.font = SANS(28, 500); (p.chips || []).forEach(c => { const cw = ctx.measureText(c).width + 40; ctx.strokeStyle = '#DDD'; ctx.lineWidth = 2; ctx.beginPath(); ctx.roundRect(cx, iy + 260, cw, 56, 28); ctx.stroke(); ctx.fillStyle = '#555'; ctx.fillText(c, cx + 20, iy + 298); cx += cw + 14; });
  if (p.think && t >= p.think.at) { const kk = t - p.think.at; ctx.font = SANS(30, 500); ctx.fillStyle = '#E8603C'; ctx.fillText('Searching the medical literature' + '.'.repeat(1 + Math.floor(kk * 4) % 3), x + 40, iy + 400); for (let i = 0; i < 5; i++) { const ww = (w - 80) * (0.6 + 0.35 * hash(i, 3)) * clamp((kk - i * 0.12) / 0.4); ctx.fillStyle = 'rgba(0,0,0,0.08)'; ctx.fillRect(x + 40, iy + 440 + i * 40, ww, 18); } }
  ctx.restore();
}

// ---------------------------------------------------------------- answer card: {box, at, title, lines n, cites [[line, at]], refs [...], refAt}
export function answer(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const [x, y, w, h] = p.box, k = eo(seg(t, at, at + 0.3)); ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko; ctx.translate(0, (1 - k) * 60);
  ctx.shadowColor = 'rgba(0,0,0,.18)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = '#FFF'; ctx.beginPath(); ctx.roundRect(x, y, w, h, 26); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.font = SANS(40, 700); ctx.fillStyle = '#1A1A1A'; ctx.textAlign = 'left'; ctx.fillText(p.title || 'Answer', x + 44, y + 80);
  const n = p.lines ?? 9; for (let i = 0; i < n; i++) { const kk = clamp((t - at - 0.2 - i * 0.09) / 0.25); if (kk <= 0) continue; const ww = (w - 88) * (i % 3 === 2 ? 0.7 : 0.95 - 0.08 * hash(i, 5)) * kk; ctx.fillStyle = 'rgba(0,0,0,0.13)'; ctx.fillRect(x + 44, y + 130 + i * 48, ww, 20);
    if ((p.cites || []).includes(i) && kk >= 1) { ctx.fillStyle = '#E8603C'; ctx.font = SANS(24, 700); const c = '[' + ((p.cites.indexOf(i)) + 1) + ']'; ctx.fillText(c, x + 52 + ww, y + 148 + i * 48); } }
  const ry = y + 150 + n * 48; (p.refs || []).forEach((r, i) => { const kk = clamp((t - (p.refAt ?? at + 1) - i * 0.12) / 0.2); if (kk <= 0) return; ctx.globalAlpha = ko * kk; ctx.font = SANS(26, 600); ctx.fillStyle = '#E8603C'; ctx.fillText(`[${i + 1}]`, x + 44, ry + i * 44); ctx.fillStyle = '#444'; ctx.font = SANS(26, 400); ctx.fillText(r, x + 96, ry + i * 44); });
  ctx.restore();
}

// ---------------------------------------------------------------- link list (reference site): {box, at, items [{text, at}], tags}
export function links(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const [x, y, w, h] = p.box, k = eo(seg(t, at, at + 0.3)); ctx.save(); ctx.globalAlpha *= clamp(k * 2) * ko;
  ctx.shadowColor = 'rgba(0,0,0,.22)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 16; ctx.fillStyle = '#FFF'; ctx.fillRect(x, y, w, h); ctx.shadowColor = 'transparent';
  (p.items || []).forEach((it, i) => {
    const yy = y + 80 + i * 130; ctx.fillStyle = '#3E6FB6'; ctx.beginPath(); ctx.arc(x + 70, yy, 24, 0, TAU); ctx.fill(); ctx.fillStyle = '#FFF'; ctx.font = SANS(26, 700); ctx.textAlign = 'center'; ctx.fillText(it.icon || '+', x + 70, yy + 9);
    const hk = eio(seg(t, it.at ?? 99, (it.at ?? 99) + 0.25)); ctx.font = SANS(34, 500); ctx.textAlign = 'left'; const tw = ctx.measureText(it.text).width;
    if (hk > 0) { ctx.fillStyle = 'rgba(255,222,40,0.85)'; ctx.fillRect(x + 120, yy - 32, (tw + 40) * hk, 50); }
    ctx.fillStyle = '#2A5FA8'; ctx.fillText(it.text, x + 135, yy + 6);
    if (hk >= 1 && p.tags !== false) { ctx.fillStyle = '#1A1A1A'; ctx.fillRect(x + w - 150, yy - 26, 110, 44); ctx.fillStyle = '#FFF'; ctx.font = SANS(24, 700); ctx.fillText('link ' + (i + 1), x + w - 132, yy + 4); }
  });
  if (p.cursor) { const c = p.cursor, u = clamp((t - c.at) / c.dur), j = Math.min(c.path.length - 2, Math.floor(u * (c.path.length - 1))), f = u * (c.path.length - 1) - j, px = lerp(c.path[j][0], c.path[j + 1][0], eio(f)), py = lerp(c.path[j][1], c.path[j + 1][1], eio(f));
    ctx.fillStyle = '#111'; ctx.strokeStyle = '#FFF'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, py + 48); ctx.lineTo(px + 13, py + 36); ctx.lineTo(px + 34, py + 34); ctx.closePath(); ctx.fill(); ctx.stroke(); }
  ctx.restore();
}

// ---------------------------------------------------------------- filled disc / glow: {x, y, r, color, at, glow}
export function disc(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const k = p.pop ? back(seg(t, at, at + p.pop)) : 1;
  ctx.save(); if (p.glow) { ctx.shadowColor = p.glow; ctx.shadowBlur = 80; } ctx.fillStyle = p.color || '#F08A5D'; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * k, 0, TAU); ctx.fill(); ctx.restore();
}

// ---------------------------------------------------------------- image drawn as is: {src, x, y, w, h (or auto), at, out, blend, alpha, pop, rot, bottom (anchor bottom)}
export function pic(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const k = p.pop ? back(seg(t, at, at + p.pop)) : 1, w = p.w ?? (p.h * im.width / im.height), h = p.h ?? (p.w * im.height / im.width);
  ctx.save(); ctx.globalAlpha *= (p.alpha ?? 1) * ko * clamp(k * 2); if (p.blend) ctx.globalCompositeOperation = p.blend; if (p.filter) ctx.filter = p.filter;
  ctx.translate(p.x, p.y); ctx.rotate((p.rot ?? 0) * Math.PI / 180); const s = lerp(p.from ?? 0.85, 1, k) * (1 + (p.drift ?? 0) * (t - at)); ctx.scale(s, s);
  if (p.circle) { ctx.beginPath(); ctx.arc(0, 0, w / 2, 0, TAU); ctx.clip(); }
  ctx.drawImage(im, -w / 2, p.bottom ? -h : -h / 2, w, h); ctx.restore();
}

// ---------------------------------------------------------------- network of doctors (word of mouth): {x, y, at, n, spread, color}
export function net(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const ko = fade(t, p.out); if (ko <= 0) return;
  const n = p.n ?? 22, nodes = [[p.x, p.y]]; for (let i = 1; i < n; i++) { const a = hash(i, 11) * TAU, r = (p.spread ?? 380) * Math.sqrt(i / n) + 60; nodes.push([p.x + Math.cos(a) * r, p.y + Math.sin(a) * r * 0.9]); }
  ctx.save(); ctx.globalAlpha *= ko;
  for (let i = 1; i < n; i++) { const par = Math.floor(hash(i, 12) * Math.min(i, 5)); const ta = at + i * 0.07; const kk = eo(seg(t, ta, ta + 0.3)); if (kk <= 0) continue; const [ax, ay] = nodes[par], [bx, by] = nodes[i];
    ctx.strokeStyle = 'rgba(216,38,43,0.75)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(lerp(ax, bx, kk), lerp(ay, by, kk)); ctx.stroke(); }
  for (let i = 0; i < n; i++) { const ta = at + i * 0.07 + 0.15, kk = back(seg(t, ta, ta + 0.25)); if (kk <= 0) continue; const [nx, ny] = nodes[i], r = (i === 0 ? 44 : 26) * kk;
    ctx.fillStyle = '#FFF'; ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 10; ctx.beginPath(); ctx.arc(nx, ny, r + 5, 0, TAU); ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.fillStyle = i === 0 ? '#D8262B' : '#2F56D6'; ctx.beginPath(); ctx.arc(nx, ny, r, 0, TAU); ctx.fill(); ctx.fillStyle = '#FFF'; ctx.beginPath(); ctx.arc(nx, ny - r * 0.22, r * 0.32, 0, TAU); ctx.fill(); ctx.beginPath(); ctx.arc(nx, ny + r * 0.62, r * 0.55, Math.PI, TAU); ctx.fill(); }
  ctx.restore();
}

// ---------------------------------------------------------------- hand-drawn ring around something: {x, y, rx, ry, at, dur, color, w, rot}
export function ring(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const k = eio(seg(t, at, at + (p.dur ?? 0.45))), ko = fade(t, p.out); if (ko <= 0) return;
  ctx.save(); ctx.globalAlpha *= ko; ctx.strokeStyle = p.color || '#D8262B'; ctx.lineWidth = p.w ?? 9; ctx.lineCap = 'round'; ctx.beginPath();
  const a0 = -Math.PI * 0.6, span = TAU * 1.08 * k;
  for (let i = 0; i <= 64; i++) { const a = a0 + span * i / 64, wob = 1 + 0.03 * Math.sin(a * 3 + 1); const x = p.x + Math.cos(a) * p.rx * wob, y = p.y + Math.sin(a) * p.ry * wob; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
  ctx.stroke(); ctx.restore();
}

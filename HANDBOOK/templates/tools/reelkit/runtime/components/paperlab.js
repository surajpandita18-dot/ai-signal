// paperlab: bevelled "3D-ish" explainer props for the studio-dark style (the dark @princegupta.ai look), but generic:
// book.stack, crowd, hourglass, chapter.pill, bg.band, paper.page, keycaps, tubes, trend, rack, cubes, gauge, experts,
// dotgrid, stat.pair, app.chat, rank.list, size.compare, slabs, slab.bars, recipe.grid, link.list.
// Every component: fn(t, params, R), t = scene-local seconds; R.key(box) reports what a viewer must read (the box check).
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back, col, font, rgba, rrect, text, mixHex } from '../core.js';
import { captions } from './captions.js';

const K = (t, at, d = 0.3) => at == null ? 1 : clamp((t - at) / d);
const hexOf = (S, c, fb) => { const v = col(S, c, fb); return /^#[0-9a-f]{6}/i.test(v) ? v.slice(0, 7) : fb; };
// pop-in: scale 0.86 -> 1 (back ease) + fade; call inside save/restore
function popIn(ctx, cx, cy, k, from = 0.86) {
  const s = lerp(from, 1, back(clamp(k))); ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); ctx.globalAlpha *= clamp(k * 1.8);
}
// bevelled slab: darker side `depth` px below, gradient top face, hairline highlight
export function slab(ctx, x, y, w, h, o = {}) {
  const r = o.r ?? 14, d = o.depth ?? 10, base = o.color || '#3B3C41';
  ctx.save();
  if (o.shadow !== false) { ctx.shadowColor = `rgba(0,0,0,${o.sa ?? 0.55})`; ctx.shadowBlur = o.sb ?? 28; ctx.shadowOffsetY = o.sy ?? 16; }
  ctx.fillStyle = mixHex(base, '#000000', o.sideDark ?? 0.5); rrect(ctx, x, y + d, w, h, r); ctx.fill();
  ctx.shadowColor = 'transparent';
  const g = ctx.createLinearGradient(x, y, x, y + h);
  g.addColorStop(0, mixHex(base, '#FFFFFF', o.hi ?? 0.16)); g.addColorStop(1, mixHex(base, '#000000', o.lo ?? 0.04));
  ctx.fillStyle = g; rrect(ctx, x, y, w, h, r); ctx.fill();
  ctx.strokeStyle = `rgba(255,255,255,${o.edge ?? 0.14})`; ctx.lineWidth = 1.5; rrect(ctx, x + 0.75, y + 0.75, w - 1.5, h - 1.5, Math.max(0, r - 0.75)); ctx.stroke();
  if (o.glow) { ctx.shadowColor = rgba(o.glow, 0.7); ctx.shadowBlur = o.glowB ?? 40; ctx.strokeStyle = rgba(o.glow, 0.9); ctx.lineWidth = 3; rrect(ctx, x, y, w, h, r); ctx.stroke(); }
  ctx.restore();
}
function wrapText(ctx, s, maxW) {
  const out = []; for (const para of String(s).split('\n')) {
    let cur = ''; for (const w of para.split(' ')) { const tt = cur ? cur + ' ' + w : w; if (ctx.measureText(tt).width > maxW && cur) { out.push(cur); cur = w; } else cur = tt; }
    out.push(cur);
  } return out;
}
function sphere(ctx, x, y, r, c, o = {}) {
  if (r <= 0.5) return; ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = r * 0.4; ctx.shadowOffsetY = r * 0.15;
  const g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.4, r * 0.05, x, y, r);
  g.addColorStop(0, mixHex(c, '#FFFFFF', 0.75)); g.addColorStop(0.35, mixHex(c, '#FFFFFF', 0.15)); g.addColorStop(1, mixHex(c, '#000000', 0.55));
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); ctx.restore();
  if (o.glint !== false) { ctx.save(); ctx.globalAlpha *= 0.55; ctx.fillStyle = '#FFFFFF'; ctx.beginPath(); ctx.ellipse(x - r * 0.38, y - r * 0.45, r * 0.16, r * 0.09, -0.6, 0, TAU); ctx.fill(); ctx.restore(); }
}

// ---------------------------------------------------------------- background band (pale scan behind a paper page)
export function band(t, p, R) {
  const { ctx, S } = R; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const y0 = p.y0 ?? 560, f = p.fade ?? 200, c = hexOf(S, p.color || 'pale', '#E6E6E3'), e = hexOf(S, p.edge || 'paleEdge', '#B9B9B4');
  const g = ctx.createLinearGradient(0, y0 - f, 0, H);
  g.addColorStop(0, rgba(e, 0)); g.addColorStop(f / (H - y0 + f), c); g.addColorStop(0.85, c); g.addColorStop(1, e);
  ctx.globalAlpha *= p.k ?? 1; ctx.fillStyle = g; ctx.fillRect(0, y0 - f, W, H - y0 + f); ctx.restore();
}

// ---------------------------------------------------------------- book.stack: book spines drop into a pile (hook)
// books [{title, sub, year, color}] top first; x (centre), y (bottom), w, h, gap, at, stagger, fall
export function books(t, p, R) {
  const { ctx, S } = R, B = p.books || [], n = B.length, w = p.w ?? 600, h = p.h ?? 92, gap = p.gap ?? 10, x = p.x ?? 492, y = p.y ?? 1180;
  const tsz = p.size ?? 32;
  let top = y;
  for (let i = n - 1; i >= 0; i--) {
    const b = B[i], j = n - 1 - i, at = (p.at ?? 0) + j * (p.stagger ?? 0.1), k = K(t, at, p.fall ?? 0.42); if (k <= 0) { top -= h + gap; continue; }
    const dx = (hash(i, 3) - 0.5) * (p.jitter ?? 46), rot = (hash(i, 7) - 0.5) * 0.05, by = y - (j + 1) * (h + gap) + gap;
    const e = eo(k), oy = (1 - e) * -(700 + 140 * j), orot = (1 - e) * (hash(i, 9) - 0.5) * 1.2, ox = (1 - e) * (hash(i, 11) - 0.5) * 500;
    const sc = p.scatter ? lerp(1, 0, 0) : 1;
    ctx.save(); ctx.translate(x + dx + ox, by + h / 2 + oy); ctx.rotate(rot + orot); ctx.globalAlpha *= clamp(k * 3) * sc;
    const c = hexOf(S, b.color || 'blue', '#3E5BD8');
    // top face (pages) + cover
    ctx.fillStyle = mixHex(c, '#FFFFFF', 0.25); ctx.beginPath(); ctx.moveTo(-w / 2 + 6, -h / 2); ctx.lineTo(-w / 2 + 26, -h / 2 - 16); ctx.lineTo(w / 2 + 14, -h / 2 - 16); ctx.lineTo(w / 2 - 6, -h / 2); ctx.closePath(); ctx.fill();
    slab(ctx, -w / 2, -h / 2, w, h, { color: c, r: 6, depth: 6, hi: 0.2, sb: 30, sy: 14 });
    ctx.fillStyle = rgba('#FFFFFF', 0.85); ctx.fillRect(-w / 2 + 16, -h / 2 + 12, 3, h - 24);
    const yrW = 96; ctx.fillStyle = rgba('#F2D68A', 0.9); ctx.fillRect(w / 2 - yrW, -h / 2 + 10, 2, h - 20); ctx.fillRect(w / 2 - 14, -h / 2 + 10, 2, h - 20);
    text(ctx, String(b.year || ''), w / 2 - yrW / 2 - 6, 10, { font: font(S, 'sansBold', 26), color: '#FFFFFF' });
    const tx = -w / 2 + 34, maxT = w - yrW - 50;
    ctx.save(); ctx.font = font(S, 'sansBold', tsz); let ts = tsz; while (ctx.measureText(b.title).width > maxT && ts > 22) { ts -= 1; ctx.font = font(S, 'sansBold', ts); } ctx.restore();
    text(ctx, b.title, tx, b.sub ? -4 : 11, { font: font(S, 'sansBold', ts), color: '#FFFFFF', align: 'left' });
    if (b.sub) text(ctx, b.sub, tx, 26, { font: font(S, 'sansMed', 22), color: rgba('#FFFFFF', 0.85), align: 'left' });
    ctx.restore();
    top = by;
  }
  R.key(x - w / 2 - 30, y - n * (h + gap), w + 60, n * (h + gap), 'books', tsz);
}
// crowd of small pawn people (optionally with laptops): x, y (feet line), n, w, at, stagger
export function crowd(t, p, R) {
  const { ctx } = R, n = p.n ?? 14, w = p.w ?? 460, x = p.x ?? 492, y = p.y ?? 1220, sz = p.size ?? 34;
  const C = p.colors || ['#E8E8EA', '#5DA9E9', '#F2A65A', '#8BD17C', '#E86A8A', '#B58AF2', '#F4E27A', '#6FD3C6'];
  const rows = p.rows ?? 2, per = Math.ceil(n / rows);
  ctx.save(); ctx.globalAlpha *= 0.55; const g = ctx.createRadialGradient(x, y + 10, 10, x, y + 10, w * 0.62); g.addColorStop(0, 'rgba(60,70,110,.55)'); g.addColorStop(1, 'rgba(60,70,110,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(x, y + 10, w * 0.62, 70, 0, 0, TAU); ctx.fill(); ctx.restore();
  for (let i = 0; i < n; i++) {
    const r = Math.floor(i / per), c = i % per, k = K(t, (p.at ?? 0) + (p.stagger ?? 0.03) * i, 0.3); if (k <= 0) continue;
    const px = x - w / 2 + (c + 0.5 + (r % 2) * 0.5) * (w / per), py = y - (rows - 1 - r) * sz * 1.1, s = sz * (r === rows - 1 ? 1.08 : 0.92), cc = C[(i * 3 + r) % C.length];
    ctx.save(); popIn(ctx, px, py, k, 0.5);
    ctx.fillStyle = mixHex(cc, '#000000', 0.15); rrect(ctx, px - s * 0.42, py - s * 1.45, s * 0.84, s * 1.45, s * 0.38); ctx.fill();
    sphere(ctx, px, py - s * 1.75, s * 0.36, cc, { glint: false });
    if (p.laptops !== false && hash(i, 5) > 0.35) { ctx.fillStyle = '#26272B'; ctx.fillRect(px - s * 0.38, py - s * 0.95, s * 0.76, s * 0.5); }
    ctx.restore();
  }
}
// hourglass: x, y (centre), size, k (sand fallen 0..1, keyed), at
export function hourglass(t, p, R) {
  const { ctx, S } = R, k = K(t, p.at, 0.3); if (k <= 0) return; const x = p.x ?? 492, y = p.y ?? 820, s = p.size ?? 170, f = clamp(p.k ?? 0);
  ctx.save(); popIn(ctx, x, y, k);
  slab(ctx, x - s * 0.75, y - s * 1.1, s * 1.5, s * 0.14, { color: '#8A6A3A', r: 8, depth: 6 });
  slab(ctx, x - s * 0.75, y + s * 0.96, s * 1.5, s * 0.14, { color: '#8A6A3A', r: 8, depth: 6 });
  const bulb = (dir) => { ctx.beginPath(); ctx.moveTo(x - s * 0.55, y - dir * s * 0.95); ctx.bezierCurveTo(x - s * 0.6, y - dir * s * 0.35, x - s * 0.1, y - dir * s * 0.12, x - s * 0.06, y); ctx.lineTo(x + s * 0.06, y); ctx.bezierCurveTo(x + s * 0.1, y - dir * s * 0.12, x + s * 0.6, y - dir * s * 0.35, x + s * 0.55, y - dir * s * 0.95); ctx.closePath(); };
  ctx.fillStyle = 'rgba(200,220,255,.10)'; ctx.strokeStyle = 'rgba(220,235,255,.55)'; ctx.lineWidth = 2.5; bulb(1); ctx.fill(); ctx.stroke(); bulb(-1); ctx.fill(); ctx.stroke();
  const sand = hexOf(S, p.color || 'gold', '#E9C77A');
  ctx.save(); bulb(1); ctx.clip(); ctx.fillStyle = sand; ctx.fillRect(x - s, y - s * 0.95 * (1 - f) * 0.7 - 2, s * 2, s); ctx.restore();
  ctx.save(); bulb(-1); ctx.clip(); ctx.fillStyle = sand; ctx.beginPath(); ctx.moveTo(x - s * 0.6, y + s * 0.95); ctx.lineTo(x, y + s * 0.95 - s * 0.75 * Math.sqrt(f + 0.02)); ctx.lineTo(x + s * 0.6, y + s * 0.95); ctx.fill(); ctx.restore();
  if (f < 1) { ctx.fillStyle = sand; ctx.fillRect(x - 2, y - 4, 4, s * 0.9); }
  ctx.restore();
}

// ---------------------------------------------------------------- chapter.pill "PAPER 03 ━━━ ── 05"
export function chapter(t, p, R) {
  const { ctx, S } = R, n = p.n ?? 1, N = p.total ?? 5, x = p.x ?? 492, y = p.y ?? 452, kk = clamp(p.k ?? 1);
  const segW = 40, segG = 9, wSeg = N * segW + (N - 1) * segG, w = 150 + wSeg + 70, h = 50, x0 = x - w / 2;
  ctx.save();
  ctx.fillStyle = col(S, 'pill', '#18191C'); rrect(ctx, x0, y - h / 2, w, h, h / 2); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,.08)'; ctx.lineWidth = 1.5; ctx.stroke();
  text(ctx, p.label || 'PAPER', x0 + 26, y + 9, { font: font(S, 'sansSemi', 22), color: col(S, 'grey'), align: 'left', letterSpacing: '2px' });
  text(ctx, String(n).padStart(2, '0'), x0 + 118, y + 10, { font: font(S, 'sansBold', 28), color: '#FFFFFF', align: 'left' });
  const sx = x0 + 160;
  for (let i = 0; i < N; i++) {
    const a = sx + i * (segW + segG); ctx.fillStyle = 'rgba(255,255,255,.18)'; rrect(ctx, a, y - 3, segW, 6, 3); ctx.fill();
    const f = i < n - 1 ? 1 : i === n - 1 ? kk : 0; if (f > 0) { ctx.fillStyle = '#FFFFFF'; rrect(ctx, a, y - 3, segW * f, 6, 3); ctx.fill(); }
  }
  text(ctx, String(N).padStart(2, '0'), sx + wSeg + 16, y + 9, { font: font(S, 'sansSemi', 22), color: col(S, 'grey'), align: 'left' });
  ctx.restore(); R.key(x0, y - h / 2, w, h, 'PAPER ' + n, 28);
}

// ---------------------------------------------------------------- paper.page: a paper's first page drawn in code, title highlight, meta card
// x, y (title centre), s (scale, keyed), title, authors [[name, org], ...], hl (highlight time), meta {at, badge, org, chips[], y}
export function page(t, p, R) {
  const { ctx, S } = R, s = p.s ?? 1, x = p.x ?? 492, y = p.y ?? 700, pw = 900, title = p.title || '';
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // page sheet
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.28)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = '#FBFBFA'; ctx.fillRect(-pw / 2, -110, pw, 1300); ctx.restore();
  ctx.font = font(S, 'paper', 46); const tl = wrapText(ctx, title, pw - 120);
  const hk = p.hl != null ? eo(seg(t, p.hl, p.hl + 0.25)) : 0;
  tl.forEach((ln, i) => {
    const ty = i * 56, tw = ctx.measureText(ln).width;
    if (hk > 0) { ctx.fillStyle = rgba('#F4E27A', 0.95); ctx.fillRect(-tw / 2 - 12, ty - 42, (tw + 24) * hk, 56); }
    text(ctx, ln, 0, ty, { font: font(S, 'paper', 46), color: '#111111' });
  });
  if (hk >= 1) {                                                   // blue Figma selection with handles
    const tw = Math.max(...tl.map(l => ctx.measureText(l).width)), bx = -tw / 2 - 24, by = -56, bw = tw + 48, bh = tl.length * 56 + 26;
    ctx.strokeStyle = '#3B6FF0'; ctx.lineWidth = 3; ctx.strokeRect(bx, by, bw, bh);
    for (const [hx, hy] of [[bx, by], [bx + bw, by + bh]]) { ctx.fillStyle = '#3B6FF0'; ctx.beginPath(); ctx.arc(hx, hy, 8, 0, TAU); ctx.fill(); ctx.fillStyle = '#FFF'; ctx.beginPath(); ctx.arc(hx, hy, 4, 0, TAU); ctx.fill(); }
  }
  const A = p.authors || [], ay = tl.length * 56 + 70;
  A.forEach(([nm, org], i) => {
    const cx = -pw / 2 + 150 + (i % 3) * 300, cy = ay + Math.floor(i / 3) * 118;
    text(ctx, nm, cx, cy, { font: font(S, 'paper', 26), color: '#111' });
    text(ctx, org, cx, cy + 30, { font: font(S, 'paperBody', 24), color: '#222' });
    ctx.fillStyle = '#BDBDBD'; ctx.fillRect(cx - 80, cy + 48, 160, 7);
  });
  const by0 = ay + Math.ceil(A.length / 3) * 118 + 50;
  text(ctx, 'Abstract', 0, by0, { font: font(S, 'paper', 30), color: '#111' });
  for (let i = 0; i < 9; i++) { ctx.fillStyle = '#C9C9C9'; ctx.fillRect(-pw / 2 + 110, by0 + 34 + i * 30, (pw - 220) * (i === 8 ? 0.55 : 0.94 + 0.06 * hash(i, 2)), 10); }
  ctx.restore();
  const tsz = 46 * s; R.key(x - pw * 0.42 * s, y - 50 * s, pw * 0.84 * s, tl.length * 56 * s, 'paper title', tsz);
  if (p.meta) {
    const m = p.meta, k = K(t, m.at, 0.25); if (k > 0) {
      const mw = p.metaW ?? 640, mh = 132, mx = (p.metaX ?? x) - mw / 2, my = m.y ?? 1080;
      ctx.save(); popIn(ctx, mx + mw / 2, my + mh / 2, k);
      ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12; ctx.fillStyle = 'rgba(16,16,18,.96)'; rrect(ctx, mx, my, mw, mh, 22); ctx.fill(); ctx.shadowColor = 'transparent';
      ctx.font = font(S, 'sansBold', 24); const bw = ctx.measureText(m.badge || '').width + 30;
      ctx.fillStyle = '#FFFFFF'; rrect(ctx, mx + 22, my + 20, bw, 40, 9); ctx.fill();
      text(ctx, m.badge || '', mx + 37, my + 48, { font: font(S, 'sansBold', 24), color: '#111', align: 'left' });
      ctx.fillStyle = hexOf(S, m.dot || 'blue', '#4C7DF0'); ctx.beginPath(); ctx.arc(mx + 22 + bw + 26, my + 40, 11, 0, TAU); ctx.fill();
      text(ctx, m.org || '', mx + 22 + bw + 50, my + 50, { font: font(S, 'sansMed', 28), color: '#E8E8EA', align: 'left' });
      let cx = mx + 22;
      for (const c of m.chips || []) { ctx.font = font(S, 'sansSemi', 28); const cw = ctx.measureText(c).width + 28; ctx.fillStyle = '#2A2B30'; rrect(ctx, cx, my + 74, cw, 42, 9); ctx.fill(); text(ctx, c, cx + 14, my + 105, { font: font(S, 'sansSemi', 28), color: '#FFFFFF', align: 'left' }); cx += cw + 12; }
      ctx.restore(); R.key(mx, my, mw, mh, 'paper meta', 28);
    }
  }
}

// ---------------------------------------------------------------- keycaps: a sentence as bevelled keys; reading scan, focus, attention links
// rows [[w...]...], x, y (top), kh, gap, size, at, stagger, header {text, at}, scan {at, dur, fade}, hi [{at, i, color}], links [{at, from, to, dur}], dim {at, keep: [i...], to}
export function keycaps(t, p, R) {
  const { ctx, S } = R, rows = p.rows || [], kh = p.kh ?? 104, gap = p.gap ?? 24, sz = p.size ?? 44, x = p.x ?? 492, y0 = p.y ?? 640;
  ctx.save(); ctx.font = font(S, 'sansBold', sz);
  const keys = []; let idx = 0;
  rows.forEach((row, r) => {
    const ws = row.map(w => Math.max(kh * 1.15, ctx.measureText(w).width + 56)), tot = ws.reduce((a, b) => a + b, 0) + gap * (row.length - 1);
    let cx = x - tot / 2; const yy = y0 + r * (kh + gap + 10);
    row.forEach((w, j) => { keys.push({ w, x: cx, y: yy, ww: ws[j], i: idx++ }); cx += ws[j] + gap; });
  });
  ctx.restore();
  const N = keys.length, ctr = k => [k.x + k.ww / 2, k.y + kh / 2];
  if (p.header) {
    const hk = K(t, p.header.at, 0.3); if (hk > 0) {
      ctx.save(); ctx.font = font(S, 'sansBold', 56); const hw = ctx.measureText(p.header.text).width + 120, hx = x - hw / 2, hy = y0 - 190;
      popIn(ctx, x, hy + 60, hk); slab(ctx, hx, hy, hw, 120, { color: '#3A3B40', r: 12, depth: 12, hi: 0.12 });
      text(ctx, p.header.text, x, hy + 80, { font: font(S, 'sansBold', 56), color: '#FFFFFF', letterSpacing: '2px', shadow: { blur: 6, y: 2 } }); ctx.restore();
      R.key(hx, hy, hw, 120, p.header.text, 56);
    }
  }
  const sc = p.scan, cur = sc && t >= sc.at ? Math.min(N - 1, Math.floor((t - sc.at) / (sc.dur / N))) : -1, scanOn = sc && t >= sc.at && t < sc.at + sc.dur + (sc.hold ?? 0.6);
  const dim = p.dim && t >= p.dim.at ? eo(seg(t, p.dim.at, p.dim.at + 0.3)) : 0;
  // links under the keys
  for (const L of p.links || []) {
    const lk = eo(seg(t, L.at, L.at + (L.dur ?? 0.4))); if (lk <= 0) continue;
    const [ax, ay] = ctr(keys[L.from]), [bx, by] = ctr(keys[L.to]), mx = (ax + bx) / 2 + (L.bend ?? 0), my = Math.min(ay, by) - (L.lift ?? 90);
    ctx.save(); const c = hexOf(S, L.color || 'blueHi', '#8FB2FF'); ctx.strokeStyle = c; ctx.shadowColor = rgba(c, 0.9); ctx.shadowBlur = 22; ctx.lineWidth = L.w ?? 7; ctx.lineCap = 'round';
    ctx.globalAlpha *= L.alpha ?? 1; ctx.beginPath(); const steps = 30;
    for (let s2 = 0; s2 <= steps * lk; s2++) { const u = s2 / steps, qx = (1 - u) * (1 - u) * ax + 2 * u * (1 - u) * mx + u * u * bx, qy = (1 - u) * (1 - u) * ay + 2 * u * (1 - u) * my + u * u * by; s2 ? ctx.lineTo(qx, qy) : ctx.moveTo(qx, qy); }
    ctx.stroke(); ctx.restore();
  }
  for (const k of keys) {
    const ak = K(t, (p.at ?? 0) + (p.stagger ?? 0.04) * k.i, 0.28); if (ak <= 0) continue;
    let a = 1, lit = null;
    if (scanOn) { if (k.i === cur) lit = 'white'; else if (k.i < cur) a = Math.max(sc.floor ?? 0.25, Math.exp(-(cur - k.i) * (sc.fade ?? 0.45))); else a = 0.55; }
    for (const hh of p.hi || []) if (hh.i === k.i && t >= hh.at && (hh.until == null || t < hh.until)) lit = hh.color || 'blue';
    if (dim > 0 && !(p.dim.keep || []).includes(k.i)) a *= lerp(1, p.dim.to ?? 0.3, dim);
    ctx.save(); popIn(ctx, k.x + k.ww / 2, k.y + kh / 2, ak); ctx.globalAlpha *= a;
    const c = lit ? (lit === 'white' ? '#D9DCE3' : hexOf(S, lit, '#4C7DF0')) : '#3B3C41';
    slab(ctx, k.x, k.y, k.ww, kh, { color: c, r: 12, depth: 12, glow: lit ? (lit === 'white' ? '#FFFFFF' : hexOf(S, 'blueHi', '#8FB2FF')) : null });
    text(ctx, k.w, k.x + k.ww / 2, k.y + kh / 2 + sz * 0.36, { font: font(S, 'sansBold', sz), color: lit === 'white' ? '#1A1A1A' : lit ? '#FFFFFF' : '#D8D8DC', shadow: { blur: 4, y: 2, color: 'rgba(0,0,0,.35)' } });
    ctx.restore();
  }
  if (N) { const xs = keys.map(k => k.x), xe = keys.map(k => k.x + k.ww), ye = keys.map(k => k.y + kh); R.key(Math.min(...xs), y0, Math.max(...xe) - Math.min(...xs), Math.max(...ye) - y0, 'keycaps', sz); }
}

// ---------------------------------------------------------------- tubes: glass tubes filling (parameters / data / compute)
// items [{label, color, level}] (level keyed 0..1), x, y (base top), tw, th, gap, at
export function tubes(t, p, R) {
  const { ctx, S } = R, I = p.items || [], tw = p.tw ?? 120, th = p.th ?? 470, gap = p.gap ?? 90, x = p.x ?? 492, y = p.y ?? 1110, k0 = K(t, p.at, 0.35); if (k0 <= 0) return;
  const tot = I.length * tw + (I.length - 1) * gap, x0 = x - tot / 2;
  ctx.save(); popIn(ctx, x, y - th / 2, k0, 0.9);
  slab(ctx, x0 - 60, y - 10, tot + 120, 90, { color: '#2E2F34', r: 16, depth: 18, hi: 0.18 });
  I.forEach((it, i) => {
    const tx = x0 + i * (tw + gap), c = hexOf(S, it.color || 'blue', '#7FB7FF'), lv = clamp(it.level ?? 0), top = y - th;
    ctx.save(); ctx.fillStyle = 'rgba(255,255,255,.05)'; rrect(ctx, tx, top, tw, th, 18); ctx.fill(); ctx.restore();
    if (lv > 0) {
      const fh = (th - 40) * lv, fy = y - 20 - fh, g = ctx.createLinearGradient(tx, 0, tx + tw, 0);
      g.addColorStop(0, mixHex(c, '#000000', 0.15)); g.addColorStop(0.45, mixHex(c, '#FFFFFF', 0.35)); g.addColorStop(1, mixHex(c, '#000000', 0.2));
      ctx.save(); ctx.shadowColor = rgba(c, 0.8); ctx.shadowBlur = 40; ctx.fillStyle = g; rrect(ctx, tx + 12, fy, tw - 24, fh, 10); ctx.fill(); ctx.restore();
    }
    ctx.save(); ctx.strokeStyle = 'rgba(230,240,255,.35)'; ctx.lineWidth = 3; rrect(ctx, tx, top, tw, th, 18); ctx.stroke();
    ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(tx + 16, top + 30, 8, th - 70); ctx.restore();
    slab(ctx, tx - 10, top - 16, tw + 20, 26, { color: '#6A6B70', r: 8, depth: 6, shadow: false });
    slab(ctx, tx - 10, y - 26, tw + 20, 26, { color: '#6A6B70', r: 8, depth: 6, shadow: false });
    text(ctx, it.label, tx + tw / 2, y + 50, { font: font(S, 'sansBold', 30), color: '#FFFFFF' });
  });
  ctx.restore(); R.key(x0 - 40, y - th - 16, tot + 80, th + 90, 'tubes', 30);
}

// ---------------------------------------------------------------- trend: rising line on a panel (smooth, predictable gains)
// box [x, y, w, h], k (draw 0..1, keyed), n, xlabel, ylabel, at
export function trend(t, p, R) {
  const { ctx, S } = R, [bx, by, bw, bh] = p.box || [172, 620, 640, 520], k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  const kk = clamp(p.k ?? 1), n = p.n ?? 6, c = hexOf(S, p.color || 'blueHi', '#8FB2FF');
  ctx.save(); popIn(ctx, bx + bw / 2, by + bh / 2, k0, 0.92);
  slab(ctx, bx - 30, by - 30, bw + 60, bh + 100, { color: '#1C1D21', r: 22, depth: 16, hi: 0.06 });
  ctx.strokeStyle = 'rgba(255,255,255,.07)'; ctx.lineWidth = 1; for (let i = 1; i < 6; i++) { ctx.beginPath(); ctx.moveTo(bx, by + bh * i / 6); ctx.lineTo(bx + bw, by + bh * i / 6); ctx.stroke(); }
  ctx.strokeStyle = 'rgba(255,255,255,.75)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(bx + 20, by); ctx.lineTo(bx + 20, by + bh); ctx.lineTo(bx + bw, by + bh); ctx.stroke();
  const P = Array.from({ length: n }, (_, i) => [bx + 70 + (bw - 120) * i / (n - 1), by + bh - 60 - (bh - 120) * (i / (n - 1))]);
  ctx.save(); ctx.strokeStyle = c; ctx.shadowColor = rgba(c, 0.8); ctx.shadowBlur = 20; ctx.lineWidth = 6; ctx.beginPath();
  const m = kk * (n - 1); for (let i = 0; i <= Math.floor(m); i++) i ? ctx.lineTo(...P[i]) : ctx.moveTo(...P[i]);
  if (m < n - 1) { const a = P[Math.floor(m)], b = P[Math.floor(m) + 1], f = m - Math.floor(m); ctx.lineTo(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); }
  ctx.stroke(); ctx.restore();
  P.forEach((q, i) => { if (i <= m + 0.001) sphere(ctx, q[0], q[1], 15, '#FFFFFF', { glint: false }); });
  if (p.ylabel) { ctx.save(); ctx.translate(bx - 6, by + bh / 2); ctx.rotate(-Math.PI / 2); text(ctx, p.ylabel, 0, 0, { font: font(S, 'sansSemi', 28), color: col(S, 'grey') }); ctx.restore(); }
  if (p.xlabel) text(ctx, p.xlabel, bx + bw / 2, by + bh + 48, { font: font(S, 'sansSemi', 28), color: col(S, 'grey') });
  ctx.restore(); R.key(bx - 30, by - 30, bw + 60, bh + 100, 'trend', 28);
}

// ---------------------------------------------------------------- rack: GPU server rack, LEDs, coins raining in
// x, y (top), w, units, uh, at, coins {at, n, dur}
export function rack(t, p, R) {
  const { ctx, S } = R, x = p.x ?? 492, y = p.y ?? 640, w = p.w ?? 540, U = p.units ?? 4, uh = p.uh ?? 118, k0 = K(t, p.at, 0.35); if (k0 <= 0) return;
  ctx.save(); popIn(ctx, x, y + U * uh / 2, k0, 0.9);
  ctx.fillStyle = '#4A4B50'; ctx.fillRect(x - w / 2 - 26, y - 30, 12, U * uh + 60); ctx.fillRect(x + w / 2 + 14, y - 30, 12, U * uh + 60);
  for (let i = 0; i < U; i++) {
    const uy = y + i * uh; slab(ctx, x - w / 2, uy, w, uh - 18, { color: '#2B2C31', r: 10, depth: 12, hi: 0.14 });
    ctx.fillStyle = 'rgba(0,0,0,.45)'; for (let v = 0; v < 22; v++) ctx.fillRect(x - w / 2 + 30 + v * 15, uy + 22, 7, uh - 62);
    const on = 0.5 + 0.5 * Math.sin(t * 6 + i * 1.7); ctx.save(); ctx.fillStyle = '#3BE37A'; ctx.shadowColor = '#3BE37A'; ctx.shadowBlur = 16; ctx.globalAlpha *= 0.5 + 0.5 * on;
    ctx.fillRect(x + w / 2 - 110, uy + uh - 52, 70, 6); ctx.restore();
    text(ctx, p.label || 'GPU', x + w / 2 - 75, uy + 46, { font: font(S, 'sansBold', 28), color: '#D8D8DC' });
  }
  ctx.restore();
  const C = p.coins; if (C && t >= C.at) {
    const n = C.n ?? 26, dur = C.dur ?? 1.6;
    for (let i = 0; i < n; i++) {
      const t0 = C.at + hash(i, 1) * dur * 0.7, f = clamp((t - t0) / 0.7); if (f <= 0) continue;
      const side = i % 2 ? 1 : -1, land = hash(i, 2) < 0.55, tx = land ? x + side * (w / 2 + 40 + hash(i, 3) * 60) : x + (hash(i, 4) - 0.5) * w * 1.1;
      const ty = land ? y + U * uh - 10 - (Math.floor(i / 2) % 7) * 14 : y - 20 - hash(i, 5) * 120, cy = lerp(y - 150 - hash(i, 6) * 90, ty, f * f), r = 34;
      ctx.save(); ctx.translate(tx, cy); ctx.rotate((1 - f) * 6 * (hash(i, 7) - 0.5) + (land ? 0 : t * 0.6 * side)); ctx.globalAlpha *= clamp(f * 4) * (land ? 1 : clamp(1.4 - f * 0.6));
      ctx.fillStyle = '#9A7424'; ctx.beginPath(); ctx.ellipse(0, 6, r, land ? r * 0.38 : r * 0.9, 0, 0, TAU); ctx.fill();
      const g = ctx.createLinearGradient(-r, -r, r, r); g.addColorStop(0, '#FFE39A'); g.addColorStop(1, '#C8952E'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, 0, r, land ? r * 0.38 : r * 0.9, 0, 0, TAU); ctx.fill(); ctx.restore();
    }
  }
  R.key(x - w / 2, y, w, U * uh, 'rack', 28);
}

// ---------------------------------------------------------------- cubes: one big isometric block of blocks (a dense model); lit {at, frac, color}
export function cubes(t, p, R) {
  const { ctx, S } = R, n = p.n ?? 4, s = p.s ?? 62, x = p.x ?? 492, y = p.y ?? 760, k0 = K(t, p.at, 0.4); if (k0 <= 0) return;
  const spread = p.spread ?? 1.12, base = hexOf(S, p.color || 'key', '#3B3C41'), lc = hexOf(S, (p.lit && p.lit.color) || 'blueHi', '#8FB2FF');
  const litK = p.lit ? eo(seg(t, p.lit.at, p.lit.at + 0.4)) : 0, frac = p.lit ? (p.lit.frac ?? 1) : 0;
  ctx.save(); popIn(ctx, x, y, k0, 0.8);
  const B = []; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) for (let k = 0; k < n; k++) B.push([i, j, k]);
  B.sort((a, b) => (a[0] + a[1] - a[2] * 0.01) - (b[0] + b[1] - b[2] * 0.01) || a[2] - b[2]);
  const cx = s * 0.866 * spread, cy = s * 0.5 * spread, cz = s * spread, oy = y + (n - 1) * cz / 2 - (n - 1) * cy;
  for (const [i, j, k] of B) {
    const px = x + (i - j) * cx, py = oy + (i + j) * cy - k * cz;
    const on = litK > 0 && hash(i, j, k) < frac, c = on ? mixHex(base, lc, litK) : base;
    const top = mixHex(c, '#FFFFFF', 0.22), left = mixHex(c, '#000000', 0.15), right = mixHex(c, '#000000', 0.45), hs = s * 0.5;
    ctx.save(); if (on) { ctx.shadowColor = rgba(lc, 0.6 * litK); ctx.shadowBlur = 24; }
    ctx.fillStyle = top; ctx.beginPath(); ctx.moveTo(px, py - hs); ctx.lineTo(px + s * 0.866, py - hs + s * 0.5); ctx.lineTo(px, py - hs + s); ctx.lineTo(px - s * 0.866, py - hs + s * 0.5); ctx.closePath(); ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.fillStyle = left; ctx.beginPath(); ctx.moveTo(px - s * 0.866, py - hs + s * 0.5); ctx.lineTo(px, py - hs + s); ctx.lineTo(px, py + hs + s); ctx.lineTo(px - s * 0.866, py + hs + s * 0.5); ctx.closePath(); ctx.fill();
    ctx.fillStyle = right; ctx.beginPath(); ctx.moveTo(px + s * 0.866, py - hs + s * 0.5); ctx.lineTo(px, py - hs + s); ctx.lineTo(px, py + hs + s); ctx.lineTo(px + s * 0.866, py + hs + s * 0.5); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,.10)'; ctx.lineWidth = 1; ctx.stroke(); ctx.restore();
  }
  ctx.restore();
  const half = n * cx + s; R.key(x - half, y - n * cz * 0.95, half * 2, n * cz * 1.9, 'cubes');
}
// gauge: semicircle green -> red, needle v (0..1, keyed), label
export function gauge(t, p, R) {
  const { ctx, S } = R, x = p.x ?? 492, y = p.y ?? 1180, r = p.r ?? 110, k0 = K(t, p.at, 0.3); if (k0 <= 0) return; const v = clamp(p.v ?? 0.9);
  ctx.save(); popIn(ctx, x, y, k0);
  ctx.fillStyle = 'rgba(20,20,22,.92)'; rrect(ctx, x - r - 210, y - r - 50, 2 * r + 260, r + 90, 20); ctx.fill();
  const g = ctx.createLinearGradient(x - r, 0, x + r, 0); g.addColorStop(0, '#34C38F'); g.addColorStop(0.5, '#F2B33D'); g.addColorStop(1, '#D9443A');
  ctx.strokeStyle = g; ctx.lineWidth = 22; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(x + 60, y, r, Math.PI, 0); ctx.stroke();
  const a = Math.PI + v * Math.PI; ctx.strokeStyle = '#E8E8EA'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x + 60, y); ctx.lineTo(x + 60 + Math.cos(a) * r * 0.85, y + Math.sin(a) * r * 0.85); ctx.stroke();
  text(ctx, p.label || 'Cost to run', x - r - 190, y - 8, { font: font(S, 'sansBold', 30), color: '#FFFFFF', align: 'left' });
  if (p.sub) text(ctx, p.sub, x - r - 190, y + 30, { font: font(S, 'sans', 28), color: col(S, 'grey'), align: 'left' });
  ctx.restore(); R.key(x - r - 210, y - r - 50, 2 * r + 260, r + 90, 'gauge', 28);
}

// ---------------------------------------------------------------- experts: groups of blocks + a router; a token is routed to a few
// x, y (centre of the expert grid), cols, rows, cell, at, router {x, y, r}, token {text, at}, pick [i...], pickAt
export function experts(t, p, R) {
  const { ctx, S } = R, cols = p.cols ?? 4, rows = p.rows ?? 2, cell = p.cell ?? 150, x = p.x ?? 492, y = p.y ?? 720, k0 = K(t, p.at, 0.35); if (k0 <= 0) return;
  const ro = p.router || { x, y: y + 330, r: 56 }, pk = p.pickAt != null ? eo(seg(t, p.pickAt, p.pickAt + 0.45)) : 0, blue = hexOf(S, 'blue', '#4C7DF0'), hi = hexOf(S, 'blueHi', '#8FB2FF');
  const G = []; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) G.push([x + (c - (cols - 1) / 2) * (cell + 40), y + (r - (rows - 1) / 2) * (cell + 50)]);
  ctx.save(); ctx.globalAlpha *= clamp(k0 * 1.5);
  if (pk > 0) for (const i of p.pick || []) {
    const [gx, gy] = G[i]; ctx.save(); ctx.strokeStyle = hi; ctx.shadowColor = hi; ctx.shadowBlur = 20; ctx.lineWidth = 7; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(ro.x, ro.y); ctx.lineTo(lerp(ro.x, gx, pk), lerp(ro.y, gy + cell * 0.35, pk)); ctx.stroke(); ctx.restore();
  }
  G.forEach(([gx, gy], i) => {
    const on = pk > 0 && (p.pick || []).includes(i), c = on ? mixHex('#2A2E3A', blue, pk) : '#2A2E3A', h = cell / 2 - 8;
    ctx.save(); popIn(ctx, gx, gy, K(t, (p.at ?? 0) + i * 0.04, 0.3), 0.7);
    for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) slab(ctx, gx - cell / 2 + a * (h + 10), gy - cell / 2 + b * (h + 10), h, h, { color: c, r: 8, depth: 8, glow: on && pk > 0.6 ? hi : null, sb: 14, sy: 8 });
    ctx.restore();
  });
  // router
  const rk = K(t, p.router && p.router.at != null ? p.router.at : p.at, 0.3);
  ctx.save(); popIn(ctx, ro.x, ro.y, rk); ctx.strokeStyle = blue; ctx.shadowColor = blue; ctx.shadowBlur = 24; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(ro.x, ro.y, ro.r, 0, TAU); ctx.stroke(); ctx.restore();
  sphere(ctx, ro.x, ro.y, ro.r * 0.6 * rk, '#F2F2F2');
  if (p.routerLabel) text(ctx, p.routerLabel, ro.x, ro.y + ro.r + 52, { font: font(S, 'sansSemi', 30), color: col(S, 'grey') });
  if (p.token) {
    const tk = p.token, f = eo(seg(t, tk.at, tk.at + 0.5)); if (t >= tk.at) {
      const fx = tk.from ? tk.from[0] : 160, fy = tk.from ? tk.from[1] : y - 260, tx = lerp(fx, ro.x, f), ty = lerp(fy, ro.y - ro.r - 50, f);
      ctx.save(); ctx.globalAlpha *= f < 1 || pk <= 0 ? 1 : 1 - clamp(pk * 1.5) * 0.0; ctx.font = font(S, 'sansBold', 32); const tw = ctx.measureText(tk.text).width + 40;
      ctx.fillStyle = blue; ctx.shadowColor = rgba(blue, 0.8); ctx.shadowBlur = 24; rrect(ctx, tx - tw / 2, ty - 28, tw, 56, 28); ctx.fill(); ctx.shadowColor = 'transparent';
      text(ctx, tk.text, tx, ty + 11, { font: font(S, 'sansBold', 32), color: '#FFFFFF' }); ctx.restore(); R.key(tx - tw / 2, ty - 28, tw, 56, tk.text, 32);
    }
  }
  ctx.restore();
  R.key(x - cols * (cell + 40) / 2, y - rows * (cell + 50) / 2, cols * (cell + 40), rows * (cell + 50), 'experts');
}

// ---------------------------------------------------------------- dotgrid: a tilted field of parameters, all lit or a sparse few
// x, y (centre), cols, rows, cell, lit (0..1 fraction, keyed), at, seed, tilt, chip {text, at}
export function dotgrid(t, p, R) {
  const { ctx, S } = R, cols = p.cols ?? 30, rows = p.rows ?? 30, c = p.cell ?? 19, x = p.x ?? 492, y = p.y ?? 820, k0 = K(t, p.at, 0.4); if (k0 <= 0) return;
  const lit = clamp(p.lit ?? 0), seed = p.seed ?? 1, hi = hexOf(S, p.color || 'blueHi', '#BFD3FF'), wg = cols * c, hg = rows * c;
  ctx.save(); ctx.translate(x, y); ctx.transform(1, -0.12, 0.18, 0.86, 0, 0); ctx.globalAlpha *= clamp(k0 * 1.5);
  for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) {
    const on = hash(i + seed, j, 3) < lit, px = -wg / 2 + i * c, py = -hg / 2 + j * c;
    ctx.fillStyle = on ? hi : '#2C2D33'; if (on) { ctx.shadowColor = rgba(hi, 0.9); ctx.shadowBlur = lit < 0.3 ? 14 : 4; } else ctx.shadowColor = 'transparent';
    ctx.fillRect(px + 2, py + 2, c - 5, c - 5);
  }
  ctx.restore();
  if (p.chip) {
    const ck = K(t, p.chip.at, 0.25); if (ck > 0) { ctx.save(); popIn(ctx, x, y - hg * 0.5 - 70, ck); ctx.font = font(S, 'sansSemi', 30); const tw = ctx.measureText(p.chip.text).width + 44;
      ctx.fillStyle = col(S, 'blue'); rrect(ctx, x - tw / 2, y - hg * 0.5 - 100, tw, 58, 29); ctx.fill(); text(ctx, p.chip.text, x, y - hg * 0.5 - 60, { font: font(S, 'sansSemi', 30), color: '#FFFFFF' }); ctx.restore();
      R.key(x - tw / 2, y - hg * 0.5 - 100, tw, 58, p.chip.text, 30); }
  }
  R.key(x - wg * 0.6, y - hg * 0.55, wg * 1.2, hg * 1.1, 'dotgrid');
}
// stat.pair: one dark card, two big numbers; a {value, label, color}, b {value, label, color, at}; box [x, y, w, h]
export function statpair(t, p, R) {
  const { ctx, S } = R, [bx, by, bw, bh] = p.box || [132, 1060, 720, 170], k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  ctx.save(); popIn(ctx, bx + bw / 2, by + bh / 2, k0, 0.92);
  ctx.fillStyle = 'rgba(18,18,20,.96)'; ctx.strokeStyle = 'rgba(255,255,255,.08)'; ctx.lineWidth = 1.5; rrect(ctx, bx, by, bw, bh, 22); ctx.fill(); ctx.stroke();
  const half = (v, i) => { if (!v) return; const kk = K(t, v.at, 0.25); if (kk <= 0) return; const cx = bx + 36 + i * bw / 2;
    ctx.save(); ctx.globalAlpha *= kk; text(ctx, v.value, cx, by + 96, { font: font(S, 'sansBold', 84), color: col(S, v.color || 'white'), align: 'left' });
    text(ctx, v.label, cx, by + 140, { font: font(S, 'sans', 28), color: col(S, 'grey'), align: 'left' }); ctx.restore(); };
  half(p.a, 0); if (p.b) { ctx.fillStyle = 'rgba(255,255,255,.1)'; ctx.fillRect(bx + bw / 2 - 10, by + 26, 2, bh - 52); half(p.b, 1); }
  ctx.restore(); R.key(bx, by, bw, bh, 'stat', 28);
}

// ---------------------------------------------------------------- app.chat: a chat app card (light or dark)
// box [x, y, w], theme, title, tag, user, at, reply, replyAt, cps, chip {text, at}, thought {text, at}, steps [{text, at}], answer {text, em, at}
export function appchat(t, p, R) {
  const { ctx, S } = R, [bx, by, bw] = p.box || [132, 600, 720], k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  const dark = p.theme === 'dark', ink = dark ? '#F2F2F4' : '#121212', sub = dark ? '#9A9AA0' : '#6B6B70', pad = 30, sz = p.size ?? 30;
  // measure layout
  ctx.save(); ctx.font = font(S, 'sans', sz);
  const ul = p.user ? wrapText(ctx, p.user, bw * 0.62) : [], rl = p.reply ? wrapText(ctx, p.reply, bw - 2 * pad) : [];
  const lh = sz * 1.36, hdr = 86, uH = ul.length ? ul.length * lh + 34 : 0, steps = p.steps || [];
  const bh = p.h ?? (hdr + uH + 34 + (p.thought ? 64 : 0) + steps.length * (lh + 8) + rl.length * lh + (p.answer ? 72 : 0) + (p.chip ? 80 : 0) + 110);
  ctx.restore();
  ctx.save(); popIn(ctx, bx + bw / 2, by + bh / 2, k0, 0.92);
  ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = dark ? '#141416' : '#FFFFFF'; rrect(ctx, bx, by, bw, bh, 26); ctx.fill(); ctx.shadowColor = 'transparent';
  if (dark) { ctx.strokeStyle = 'rgba(255,255,255,.09)'; ctx.lineWidth = 1.5; rrect(ctx, bx, by, bw, bh, 26); ctx.stroke(); }
  let yy = by + 26;
  if (p.title) {
    ctx.fillStyle = dark ? '#2A2B30' : '#EFEFEF'; rrect(ctx, bx + pad, yy, 44, 44, 10); ctx.fill();
    text(ctx, p.badge || 'AI', bx + pad + 22, yy + 30, { font: font(S, 'sansBold', 20), color: sub });
    const tw = text(ctx, p.title, bx + pad + 62, yy + 33, { font: font(S, 'sansBold', 30), color: ink, align: 'left' });
    if (p.tag) text(ctx, p.tag, bx + pad + 76 + tw, yy + 33, { font: font(S, 'sans', 28), color: sub, align: 'left' });
    ctx.fillStyle = dark ? 'rgba(255,255,255,.07)' : '#EEEEEE'; ctx.fillRect(bx, yy + 62, bw, 1.5);
  }
  yy = by + hdr + 18;
  if (ul.length) {
    ctx.font = font(S, 'sans', sz); const uw = Math.max(...ul.map(l => ctx.measureText(l).width)) + 40;
    ctx.fillStyle = dark ? '#2A2B30' : '#F0F0F0'; rrect(ctx, bx + bw - pad - uw, yy, uw, ul.length * lh + 22, 20); ctx.fill();
    ul.forEach((l, i) => text(ctx, l, bx + bw - pad - uw + 20, yy + 11 + (i + 0.78) * lh, { font: font(S, 'sans', sz), color: ink, align: 'left' }));
    yy += uH + 14;
  }
  if (p.thought) {
    const tk = K(t, p.thought.at, 0.2); if (tk > 0) { ctx.save(); ctx.globalAlpha *= tk; ctx.fillStyle = col(S, 'blue'); ctx.beginPath(); ctx.arc(bx + pad + 14, yy + 22, 14, 0, TAU); ctx.fill();
      text(ctx, '✓', bx + pad + 14, yy + 31, { font: font(S, 'sansBold', 20), color: '#FFF' }); text(ctx, p.thought.text, bx + pad + 44, yy + 33, { font: font(S, 'sansSemi', 30), color: ink, align: 'left' }); ctx.restore(); }
    yy += 64;
  }
  steps.forEach((st, i) => {
    const sk = K(t, st.at, 0.2); if (sk > 0) { ctx.save(); ctx.globalAlpha *= sk; ctx.fillStyle = dark ? '#2A2B30' : '#EEE'; ctx.beginPath(); ctx.arc(bx + pad + 34, yy + lh * 0.45, 15, 0, TAU); ctx.fill();
      text(ctx, String(i + 1), bx + pad + 34, yy + lh * 0.45 + 7, { font: font(S, 'sansBold', 20), color: ink }); text(ctx, st.text, bx + pad + 66, yy + lh * 0.62, { font: font(S, 'sans', sz - 2), color: dark ? '#C8C8CC' : '#333', align: 'left' }); ctx.restore(); }
    if (i === 0) { ctx.fillStyle = 'rgba(120,120,130,.35)'; ctx.fillRect(bx + pad + 10, yy, 2, steps.length * (lh + 8)); }
    yy += lh + 8;
  });
  if (rl.length) {
    const ra = p.replyAt ?? p.at ?? 0, cps = p.cps ?? 45; let left = Math.max(0, (t - ra) * cps);
    rl.forEach((l, i) => { const show = l.slice(0, Math.floor(left)); left -= l.length + 1; if (show) text(ctx, show, bx + pad, yy + (i + 0.8) * lh, { font: font(S, 'sans', sz), color: dark ? '#C8C8CC' : '#55555A', align: 'left' }); });
    yy += rl.length * lh + 14;
  }
  if (p.answer) {
    const ak = K(t, p.answer.at, 0.25); if (ak > 0) { ctx.save(); ctx.globalAlpha *= ak; const w1 = text(ctx, p.answer.text, bx + pad, yy + 48, { font: font(S, 'sansBold', 32), color: ink, align: 'left' });
      if (p.answer.em) text(ctx, p.answer.em, bx + pad + w1 + 12, yy + 48, { font: font(S, 'serif', 44), color: col(S, 'blueHi'), align: 'left' }); ctx.restore(); }
    yy += 72;
  }
  if (p.chip) {
    const ck = K(t, p.chip.at, 0.25); if (ck > 0) { ctx.save(); ctx.globalAlpha *= ck; ctx.font = font(S, 'sansSemi', 28); const cw = ctx.measureText(p.chip.text).width + 44, c = hexOf(S, p.chip.color || 'blue', '#4C7DF0');
      ctx.fillStyle = rgba(c, dark ? 0.18 : 0.12); ctx.strokeStyle = c; ctx.lineWidth = 2; rrect(ctx, bx + pad, yy + 10, cw, 52, 26); ctx.fill(); ctx.stroke();
      text(ctx, p.chip.text, bx + pad + 22, yy + 46, { font: font(S, 'sansSemi', 28), color: dark ? '#BFD3FF' : c, align: 'left' }); ctx.restore(); R.key(bx + pad, yy + 10, cw, 52, p.chip.text, 28); }
  }
  // input bar
  ctx.fillStyle = dark ? '#1E1F23' : '#F5F5F5'; rrect(ctx, bx + pad, by + bh - 86, bw - 2 * pad, 60, 30); ctx.fill();
  ctx.fillStyle = dark ? '#E8E8EA' : '#111'; ctx.beginPath(); ctx.arc(bx + bw - pad - 32, by + bh - 56, 20, 0, TAU); ctx.fill();
  ctx.restore(); R.key(bx, by, bw, bh, p.title || 'chat', sz);
}

// ---------------------------------------------------------------- rank.list: answer cards that humans rank, then re-sort
// x, y (top), items [{letter, label, color}], order0 [i...], order1 [i...], sortAt, badgeAt, raters {n, at}, at, w, h
export function ranklist(t, p, R) {
  const { ctx, S } = R, I = p.items || [], w = p.w ?? 480, h = p.h ?? 100, gap = p.gap ?? 22, x = p.x ?? 492, y = p.y ?? 640, k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  const o0 = p.order0 || I.map((_, i) => i), o1 = p.order1 || o0, sk = p.sortAt != null ? eio(seg(t, p.sortAt, p.sortAt + 0.7)) : 0;
  if (p.raters) { const n = p.raters.n ?? 3; for (let i = 0; i < n; i++) { const rk = K(t, (p.raters.at ?? 0) + i * 0.08, 0.3); if (rk <= 0) continue;
    const rx = x + (i - (n - 1) / 2) * 120, ry = y - 100; ctx.save(); popIn(ctx, rx, ry, rk, 0.5); ctx.fillStyle = col(S, 'blue'); ctx.beginPath(); ctx.arc(rx, ry, 46, 0, TAU); ctx.fill();
      sphere(ctx, rx, ry - 12, 16, '#FFFFFF', { glint: false }); ctx.fillStyle = '#FFF'; ctx.beginPath(); ctx.ellipse(rx, ry + 24, 26, 15, 0, Math.PI, 0); ctx.fill(); ctx.restore(); } }
  I.forEach((it, i) => {
    const r0 = o0.indexOf(i), r1 = o1.indexOf(i), r = lerp(r0, r1, sk), cy = y + 40 + r * (h + gap), ik = K(t, (p.at ?? 0) + r0 * 0.07, 0.3); if (ik <= 0) return;
    const c = hexOf(S, it.color || 'blue', '#8E5CF0'), cx = x - w / 2 + (p.badgeAt != null ? 40 : 0);
    ctx.save(); popIn(ctx, cx + w / 2, cy + h / 2, ik); slab(ctx, cx, cy, w, h, { color: '#DCDCDE', r: 12, depth: 10, hi: 0.5, edge: 0.4 });
    ctx.fillStyle = c; ctx.beginPath(); ctx.arc(cx + 50, cy + h / 2, 26, 0, TAU); ctx.fill(); text(ctx, it.letter, cx + 50, cy + h / 2 + 11, { font: font(S, 'sansBold', 30), color: '#FFF' });
    text(ctx, it.label, cx + 96, cy + h / 2 - 2, { font: font(S, 'sansBold', 30), color: '#1A1A1A', align: 'left' });
    ctx.fillStyle = '#B9B9BC'; ctx.fillRect(cx + 96, cy + h / 2 + 18, w * 0.5, 7);
    ctx.restore();
    if (p.badgeAt != null) { const bk = K(t, p.badgeAt + r1 * 0.18, 0.25); if (bk > 0) { const bx = x - w / 2 - 30, byy = y + 40 + r1 * (h + gap) + h / 2;
      ctx.save(); popIn(ctx, bx, byy, bk, 0.4); const bc = ['#F2B33D', '#C9CCD3', '#D9894A', '#8E8E93', '#8E8E93'][r1] || '#8E8E93'; sphere(ctx, bx, byy, 30, bc, { glint: false });
      text(ctx, String(r1 + 1), bx, byy + 11, { font: font(S, 'sansBold', 30), color: '#1A1A1A' }); ctx.restore(); } }
  });
  R.key(x - w / 2 - 60, y + 40, w + 100, I.length * (h + gap), 'rank', 30);
}

// ---------------------------------------------------------------- size.compare: a small sphere beats a giant one
// y (ground), a {x, r, color, label, value, badge, at}, b {x, r, color, label, value, at, grow}, tag {text, at, x, y}
export function sizecmp(t, p, R) {
  const { ctx, S } = R, y = p.y ?? 1100;
  const one = (v, keyIt) => {
    if (!v) return; const k = K(t, v.at, v.grow ?? 0.5); if (k <= 0) return; const r = v.r * eo(k), c = hexOf(S, v.color || 'teal', '#3CCFB4');
    slab(ctx, v.x - Math.max(90, v.r * 0.8), y, Math.max(180, v.r * 1.6), 34, { color: '#3A3B40', r: 10, depth: 12 });
    sphere(ctx, v.x, y - r + 4, r, c);
    ctx.save(); ctx.globalAlpha *= clamp(k * 2);
    text(ctx, v.label, v.x, y + 92, { font: font(S, 'sansBold', 30), color: '#FFFFFF' });
    ctx.font = font(S, 'sansBold', 30); const vw = ctx.measureText(v.value).width + 28; ctx.fillStyle = rgba(c, 0.25); rrect(ctx, v.x - vw / 2, y + 108, vw, 46, 10); ctx.fill();
    text(ctx, v.value, v.x, y + 142, { font: font(S, 'sansBold', 30), color: mixHex(c, '#FFFFFF', 0.4) });
    ctx.restore(); R.key(v.x - 110, y + 60, 220, 100, v.label, 30);
    if (v.badge) { const bk = K(t, v.badgeAt ?? v.at, 0.25); if (bk > 0) { ctx.save(); popIn(ctx, v.x, y - 2 * v.r - 50, bk); ctx.font = font(S, 'sansBold', 28); const bw = ctx.measureText(v.badge).width + 70;
      ctx.fillStyle = '#FFF'; rrect(ctx, v.x - bw / 2, y - 2 * v.r - 78, bw, 54, 27); ctx.fill(); ctx.fillStyle = col(S, 'blue'); ctx.beginPath(); ctx.arc(v.x - bw / 2 + 28, y - 2 * v.r - 51, 12, 0, TAU); ctx.fill();
      text(ctx, v.badge, v.x - bw / 2 + 50, y - 2 * v.r - 41, { font: font(S, 'sansBold', 28), color: '#111', align: 'left' }); ctx.restore(); R.key(v.x - bw / 2, y - 2 * v.r - 78, bw, 54, v.badge, 28); } }
  };
  one(p.b); one(p.a);
  if (p.tag) { const tk = K(t, p.tag.at, 0.25); if (tk > 0) { const tx = p.tag.x ?? 640, ty = p.tag.y ?? 620; ctx.save(); popIn(ctx, tx, ty, tk, 0.5); ctx.rotate(0);
    ctx.font = font(S, 'sansBold', 40); const tw = ctx.measureText(p.tag.text).width + 56; ctx.shadowColor = 'rgba(0,0,0,.4)'; ctx.shadowBlur = 20; ctx.fillStyle = '#FFF'; rrect(ctx, tx - tw / 2, ty - 38, tw, 76, 38); ctx.fill();
    ctx.shadowColor = 'transparent'; text(ctx, p.tag.text, tx, ty + 14, { font: font(S, 'sansBold', 40), color: '#111' }); ctx.restore(); R.key(tx - tw / 2, ty - 38, tw, 76, p.tag.text, 40); } }
}

// ---------------------------------------------------------------- slabs: labelled blocks that drop in one by one (worked steps, prompt cards)
// items [{text, x, y, w, h, color, ink, at, size}] (x = centre)
export function slabs(t, p, R) {
  const { ctx, S } = R;
  for (const it of p.items || []) {
    const k = K(t, it.at, 0.32); if (k <= 0) continue; const w = it.w ?? 420, h = it.h ?? 84, x = it.x ?? 492, y = it.y ?? 800, sz = it.size ?? 30, c = hexOf(S, it.color || 'blue', '#5B86F2');
    ctx.save(); const e = eo(k); ctx.translate(0, (1 - e) * -70); ctx.globalAlpha *= clamp(k * 2);
    slab(ctx, x - w / 2, y, w, h, { color: c, r: 12, depth: 12, hi: 0.2, rot: 0 });
    ctx.font = font(S, 'sansBold', sz); const L = wrapText(ctx, it.text, w - 30);
    L.forEach((l, i) => text(ctx, l, x, y + h / 2 + sz * 0.36 + (i - (L.length - 1) / 2) * sz * 1.15, { font: font(S, 'sansBold', sz), color: col(S, it.ink || 'white') }));
    ctx.restore(); R.key(x - w / 2, y, w, h, it.text, sz);
  }
}
// slab.bars: blocks rising from a dark plinth; items [{label, value, color, at, grow}], x (centre), y (plinth top), max, hmax, bw, grid [20, 40, 60]
export function slabbars(t, p, R) {
  const { ctx, S } = R, I = p.items || [], x = p.x ?? 492, y = p.y ?? 1100, mx = p.max ?? 100, hm = p.hmax ?? 480, bw = p.bw ?? 180, gap = p.gap ?? 90, k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  const tot = I.length * bw + (I.length - 1) * gap, x0 = x - tot / 2;
  ctx.save(); ctx.globalAlpha *= clamp(k0 * 1.5);
  for (const g of p.grid || []) { const gy = y - hm * g / mx; ctx.strokeStyle = 'rgba(255,255,255,.12)'; ctx.setLineDash([6, 8]); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x0 - 70, gy); ctx.lineTo(x0 + tot + 40, gy); ctx.stroke(); ctx.setLineDash([]);
    text(ctx, g + '%', x0 - 80, gy + 10, { font: font(S, 'sansSemi', 28), color: col(S, 'grey'), align: 'right' }); }
  slab(ctx, x0 - 60, y, tot + 120, 60, { color: '#2E2F34', r: 14, depth: 16 });
  I.forEach((it, i) => {
    const k = eo(K(t, it.at, it.grow ?? 0.8)), bx = x0 + i * (bw + gap), c = hexOf(S, it.color || 'yellow', '#F4E27A'), h = Math.max(14, hm * (it.value / mx) * k);
    if (t >= (it.at ?? 0)) {
      slab(ctx, bx, y - h + 6, bw, h, { color: c, r: 10, depth: 8, hi: 0.3, glow: it.glow ? c : null });
      text(ctx, Math.round(it.value * k) + '%', bx + bw / 2, y - h - 24, { font: font(S, 'sansBold', 64), color: '#FFFFFF' });
      R.key(bx, y - h - 80, bw, 70, it.value + '%', 64);
    }
    text(ctx, it.label, bx + bw / 2, y + 108, { font: font(S, 'sansSemi', 28), color: col(S, 'grey') });
  });
  ctx.restore(); R.key(x0, y + 80, tot, 40, 'bar labels', 28);
}

// ---------------------------------------------------------------- recipe.grid: pale board, five ingredient tiles drop into slots
// x, y (top of the board title), title, sub, cell, slots [[dx, dy]...], tiles [{icon, label, at}], ring {i, at, until}
function drawIcon(ctx, S, kind, x, y, s) {
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  if (kind === 'transformer') { ctx.strokeStyle = '#3C64E0'; ctx.lineWidth = s * 0.07; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(x - s * 0.3 + i * s * 0.3, y + s * 0.12, s * 0.17, Math.PI, 0); ctx.stroke(); }
    ctx.fillStyle = '#3C64E0'; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.arc(x - s * 0.47 + i * s * 0.31, y + s * 0.12, s * 0.06, 0, TAU); ctx.fill(); } }
  else if (kind === 'scale') { ctx.fillStyle = '#2E9E4F'; for (let i = 0; i < 3; i++) ctx.fillRect(x - s * 0.4 + i * s * 0.3, y + s * 0.3 - (i + 1) * s * 0.18, s * 0.2, (i + 1) * s * 0.18);
    ctx.strokeStyle = '#2E9E4F'; ctx.lineWidth = s * 0.06; ctx.beginPath(); ctx.moveTo(x - s * 0.45, y - s * 0.05); ctx.lineTo(x + s * 0.4, y - s * 0.38); ctx.lineTo(x + s * 0.22, y - s * 0.38); ctx.moveTo(x + s * 0.4, y - s * 0.38); ctx.lineTo(x + s * 0.36, y - s * 0.2); ctx.stroke(); }
  else if (kind === 'experts') { for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { ctx.fillStyle = (i + j * 2) % 4 === 1 ? '#F08A1E' : '#F5D9A8'; ctx.fillRect(x - s * 0.36 + i * s * 0.25, y - s * 0.36 + j * s * 0.25, s * 0.2, s * 0.2); } }
  else if (kind === 'feedback') { const C = ['#E8547A', '#F0A0B4', '#F0A0B4']; [[0, 0.5], [-1, 0.3], [1, 0.22]].forEach(([d, hgt], i) => { ctx.fillStyle = C[i]; ctx.fillRect(x - s * 0.12 + d * s * 0.26, y + s * 0.3 - hgt * s, s * 0.24, hgt * s); });
    text(ctx, '1', x, y - s * 0.26, { font: font(S, 'sansBold', s * 0.2), color: '#E8547A' }); }
  else if (kind === 'chain') { ctx.strokeStyle = '#8E5CF0'; ctx.lineWidth = s * 0.07; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.ellipse(x - s * 0.28 + i * s * 0.28, y - s * 0.08 * (i - 1), s * 0.17, s * 0.1, -0.5, 0, TAU); ctx.stroke(); } }
  ctx.restore();
}
export function recipe(t, p, R) {
  const { ctx, S } = R, x = p.x ?? 492, y = p.y ?? 520, cell = p.cell ?? 220, k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  const SL = p.slots || [[-125, 120], [125, 120], [-125, 370], [125, 370], [0, 620]];
  ctx.save(); ctx.globalAlpha *= clamp(k0 * 1.5);
  if (p.title) { text(ctx, p.title, x, y, { font: font(S, 'serif', 92), color: col(S, 'paleInk', '#111') }); if (p.sub) text(ctx, p.sub, x, y + 44, { font: font(S, 'sansMed', 28), color: col(S, 'paleFiller', '#8A8A80') }); }
  SL.forEach(([dx, dy], i) => { ctx.save(); ctx.setLineDash([14, 12]); ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 3; rrect(ctx, x + dx - cell / 2, y + dy, cell, cell * 0.9, 26); ctx.stroke(); ctx.restore(); });
  (p.tiles || []).forEach((tl, i) => {
    const k = K(t, tl.at, 0.35); if (k <= 0) return; const [dx, dy] = SL[i], cx = x + dx, cy = y + dy + cell * 0.45, rot = (hash(i, 4) - 0.5) * 0.08;
    ctx.save(); const e = eo(k); ctx.translate(cx, cy - (1 - e) * 120); ctx.rotate(rot * e); ctx.globalAlpha *= clamp(k * 2);
    ctx.shadowColor = 'rgba(0,0,0,.18)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12; ctx.fillStyle = '#FFFFFF'; rrect(ctx, -cell / 2 + 6, -cell * 0.45 + 6, cell - 12, cell * 0.9 - 12, 24); ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.fillStyle = '#E9E9E4'; ctx.fillRect(-cell / 2 + 20, cell * 0.45 - 18, cell - 40, 4);
    drawIcon(ctx, S, tl.icon, 0, -cell * 0.1, cell * 0.42);
    text(ctx, tl.label, 0, cell * 0.3, { font: font(S, 'sansBold', 30), color: '#111' });
    ctx.restore(); R.key(cx - cell / 2, cy - cell * 0.45, cell, cell * 0.9, tl.label, 30);
  });
  if (p.ring) { const rk = p.ring.until != null && t > p.ring.until ? 0 : K(t, p.ring.at, 0.3); if (rk > 0) { const [dx, dy] = SL[p.ring.i]; ctx.save(); ctx.globalAlpha *= rk; ctx.strokeStyle = '#F08A1E'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.arc(x + dx, y + dy + cell * 0.45, cell * 0.62 * lerp(1.15, 1, eo(rk)), 0, TAU); ctx.stroke(); ctx.restore(); } }
  ctx.restore();
}

// ---------------------------------------------------------------- link.list: a numbered list card (title + link per row)
// box [x, y, w], name, sub, items [{title, link}], at, stagger, avatar
export function linklist(t, p, R) {
  const { ctx, S } = R, [bx, by, bw] = p.box || [112, 560, 760], I = p.items || [], k0 = K(t, p.at, 0.3); if (k0 <= 0) return;
  const rowH = 92, bh = 130 + I.length * rowH + 20;
  ctx.save(); popIn(ctx, bx + bw / 2, by + bh / 2, k0, 0.92);
  ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = '#161618'; rrect(ctx, bx, by, bw, bh, 26); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.strokeStyle = 'rgba(255,255,255,.08)'; ctx.lineWidth = 1.5; ctx.stroke();
  sphere(ctx, bx + 62, by + 66, 32, hexOf(S, p.avatar || 'amber', '#F2B33D'), { glint: false });
  if (p.mark) text(ctx, p.mark, bx + 62, by + 78, { font: font(S, 'sansBold', 30), color: '#111' });
  text(ctx, p.name || '', bx + 112, by + 60, { font: font(S, 'sansBold', 32), color: '#FFF', align: 'left' });
  if (p.sub) text(ctx, p.sub, bx + 112, by + 98, { font: font(S, 'sans', 28), color: col(S, 'grey'), align: 'left' });
  I.forEach((it, i) => {
    const k = K(t, (p.itemsAt ?? p.at ?? 0) + i * (p.stagger ?? 0.12), 0.25); if (k <= 0) return; const ry = by + 140 + i * rowH;
    ctx.save(); ctx.globalAlpha *= k; ctx.fillStyle = '#FFFFFF'; rrect(ctx, bx + 34, ry + 4, 40, 40, 8); ctx.fill();
    text(ctx, String(i + 1), bx + 54, ry + 34, { font: font(S, 'sansBold', 26), color: '#111' });
    text(ctx, it.title, bx + 94, ry + 34, { font: font(S, 'sansSemi', 30), color: '#F2F2F4', align: 'left' });
    if (it.link) text(ctx, it.link, bx + 94, ry + 72, { font: font(S, 'sans', 28), color: col(S, 'blueHi'), align: 'left' });
    ctx.restore();
  });
  ctx.restore(); R.key(bx, by, bw, bh, 'list', 28);
}

// ---------------------------------------------------------------- captions.cards: the build captions, but every line is first cut into
// cards of at most maxWords words (balanced, preferring a cut after punctuation), so a card never needs a third row
const CARDS = new WeakMap();
export function capcards(t, p, R) {
  const src = p.__src || p; let L = CARDS.get(src);
  if (!L) {
    const N = p.maxWords ?? 8; L = [];
    for (const l of R.lines) {
      const ws = l.words || [], n = ws.length, c = Math.max(1, Math.ceil(n / N));
      if (c === 1) { L.push(l); continue; }
      let a = 0;
      for (let k = 1; k <= c; k++) {
        let b = k === c ? n : Math.round(n * k / c);
        if (k < c) { for (const d of [0, 1, -1, 2, -2]) { const j = b + d - 1; if (j > a && j < n - 1 && /[.,?!:;]$/.test(ws[j].w)) { b = j + 1; break; } } }
        L.push({ ...l, id: l.id + '#' + k, words: ws.slice(a, b) }); a = b;
      }
    }
    CARDS.set(src, L);
  }
  return captions(t, { ...p, mode: 'build', maxWords: 99 }, Object.assign(Object.create(Object.getPrototypeOf(R)), R, { lines: L }));
}

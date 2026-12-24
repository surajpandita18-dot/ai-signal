// doc: fast "documentary edit" look (ref: @metromedia.house reel DclpjyxhKF6, 16 Dec 2026).
// Full-bleed real footage and cut-outs on swapped backgrounds, halftone dots, one-word captions, big white keywords
// with a red accent, white-block / glitch / flash transitions, split screens, a tilted 3D tile wall, drone HUDs,
// paper scenes with pinned photo cards, and a painting zoom-out reveal.
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back, col, font, rrect } from '../core.js';
import { lookFilter, edgeGlow, vhsOver, whip, fishwall, band as bandFx } from './docfx.js';
import { SANS, SERIF } from './fontkit.js';

function cover(ctx, im, box, s = 1, fx = 0.5, fy = 0.5) {
  const base = Math.max(box[2] / im.width, box[3] / im.height) * s, dw = im.width * base, dh = im.height * base;
  ctx.drawImage(im, clamp(box[0] + box[2] / 2 - fx * dw + (0.5 - fx) * 0, box[0] + box[2] - dw, box[0]),
    clamp(box[1] + box[3] / 2 - fy * dh, box[1] + box[3] - dh, box[1]), dw, dh);
}
function source(R, p, t) { return p.media ? R.frame(p.media, (p.trim || 0) + Math.max(0, t - (p.at || 0)) * (p.rate || 1)) : R.img(p.src); }

// ---------------------------------------------------------------- full-bleed photo or clip
// {src | media+trim+rate, box, kb {from:{s,x,y}, to:{...}}, bw, dim, blur (keys ok), tint, halftone (0..1)}
// + look 'invert'|'negative-bw'|'threshold' (thr 0..1)|'sepia'|'sepiaGlow' (edge, edgeColor)|'bw'|'crush'|'cyan'|'red'|'green', vhs (0..1)
export function media(t, p, R) {
  const { ctx } = R, im = source(R, p, t); if (!im) return;
  const dur = Math.max(0.01, R.scene.t1 - R.scene.t0), box = p.box || [0, 0, W, H];
  const kb = p.kb || { from: { s: 1 }, to: { s: 1.05 } }, k = eio(clamp(t / dur)), f = kb.from || {}, e = kb.to || {};
  ctx.save(); ctx.beginPath(); p.radius ? ctx.roundRect(...box, p.radius) : ctx.rect(...box); ctx.clip();
  const fl = []; if (p.bw) fl.push('grayscale(1) contrast(1.15)'); if (p.blur) fl.push(`blur(${p.blur}px)`); if (p.filter) fl.push(p.filter);
  const lf = p.look ? lookFilter(p.look, p) : null; if (lf) fl.unshift(lf);
  ctx.filter = fl.length ? fl.join(' ') : 'none';
  const KB = [lerp(f.s ?? 1, e.s ?? 1.05, k), lerp(f.x ?? 0.5, e.x ?? 0.5, k), lerp(f.y ?? 0.5, e.y ?? 0.5, k)];
  cover(ctx, im, box, ...KB);
  ctx.filter = 'none';
  if (p.look === 'sepiaGlow') edgeGlow(ctx, im, box, KB, p);
  if (p.tint) { ctx.globalCompositeOperation = 'color'; ctx.fillStyle = p.tint; ctx.fillRect(...box); ctx.globalCompositeOperation = 'source-over'; }
  if (p.dim) { ctx.fillStyle = `rgba(0,0,0,${p.dim})`; ctx.fillRect(...box); }
  ctx.restore();
  if (p.halftone) halftone(t, { amount: p.halftone, box }, R);
  if (p.vhs) vhsOver(ctx, R.abs ?? t, box, { amount: p.vhs });
}

// ---------------------------------------------------------------- halftone dot screen over everything under it
let DOTS = null;
export function halftone(t, p, R) {
  const { ctx } = R;
  if (!DOTS) { DOTS = document.createElement('canvas'); DOTS.width = DOTS.height = 12; const g = DOTS.getContext('2d');
    g.fillStyle = 'rgba(0,0,0,0)'; g.fillRect(0, 0, 12, 12); g.fillStyle = '#000'; g.beginPath(); g.arc(6, 6, 2.6, 0, TAU); g.fill(); }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= p.amount ?? 0.35; ctx.globalCompositeOperation = 'multiply';
  ctx.fillStyle = ctx.createPattern(DOTS, 'repeat'); const b = p.box || [0, 0, W, H]; ctx.fillRect(...b); ctx.restore();
}

// ---------------------------------------------------------------- big keyword: {text, x, y, size, color, at, out, align, role, rot, stroke}
export function word(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0; if (t < at) return;
  const k = back(seg(t, at, at + (p.pop ?? 0.16))), ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.08) : 1; if (k <= 0 || ko <= 0) return;
  const size = p.size ?? 150, x = p.x ?? 540, y = p.y ?? 960;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko; ctx.translate(x, y); ctx.scale(lerp(0.7, 1, k), lerp(0.7, 1, k)); if (p.rot) ctx.rotate(p.rot * Math.PI / 180);
  if (p.sx) ctx.scale(p.sx, 1);   // horizontal squeeze (condensed look, e.g. 0.8)
  ctx.font = p.serif ? SERIF(size) : p.weight ? SANS(size, p.weight) : font(S, p.role || 'title', size); ctx.letterSpacing = p.ls || '-3px'; ctx.textAlign = p.align || 'center'; ctx.textBaseline = 'middle';
  if (p.plate) {   // optional dark plate behind the text (readable on white frames): plate = css colour, e.g. 'rgba(0,0,0,.6)'
    const tw = ctx.measureText(p.text).width, al0 = p.align || 'center', px = size * 0.45, x0 = al0 === 'center' ? -tw / 2 : al0 === 'right' ? -tw : 0;
    ctx.fillStyle = p.plate; ctx.beginPath(); ctx.roundRect(x0 - px, -size * 0.75, tw + 2 * px, size * 1.5, size * 0.35); ctx.fill(); }
  ctx.shadowColor = p.shadow ?? 'rgba(0,0,0,.45)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 4;
  ctx.fillStyle = col(S, p.color || '#FFFFFF'); ctx.fillText(p.text, 0, 0); const mw = ctx.measureText(String(p.text)).width; ctx.restore();
  const w = (mw || size * 0.55 * String(p.text).length) * (p.sx || 1), al = p.align || 'center';   // measured width (the old 0.55/char guess flagged thin serifs)
  R.key(al === 'center' ? x - w / 2 : al === 'right' ? x - w : x, y - size * 0.55, w, size * 1.1, String(p.text), size);
}

// ---------------------------------------------------------------- transitions drawn over the scene at local time `at`
// kind: blocks (white cards flash), flash (white), glitch (slice shift + RGB split), bars (black bars squeeze shut), wipe (diagonal line),
// whip (directional motion blur: amp px, dir 'x'|'y', travel px the frame slides, color tint e.g. cyan '#33E6FF', n copies)
export function trans(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, d = p.dur ?? 0.2, u = (t - at) / d; if (u < 0 || u > 1) return;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const kind = p.kind || 'flash';
  if (kind === 'flash') { ctx.fillStyle = p.color || '#fff'; ctx.globalAlpha = Math.sin(Math.PI * u); ctx.fillRect(0, 0, W, H); }
  if (kind === 'blocks') {
    ctx.fillStyle = p.color || '#F4F2EC'; const n = 6, seed = Math.floor(u * 4);
    for (let i = 0; i < n; i++) { const w = 260 + 420 * hash(i, seed, 1), h = 200 + 520 * hash(i, seed, 2); ctx.fillRect(hash(i, seed, 3) * (W - w * 0.5), hash(i, seed, 4) * (H - h * 0.5), w, h); }
  }
  if (kind === 'glitch') {
    const c = ctx.canvas, n = 9;
    for (let i = 0; i < n; i++) { const y = (H / n) * i, h = H / n, dx = (hash(i, Math.floor(u * 6), 7) - 0.5) * 160;
      ctx.drawImage(c, 0, y, W, h, dx, y, W, h); }
    ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = 0.35; ctx.fillStyle = p.color || '#00E5FF'; ctx.fillRect(0, H * hash(3, Math.floor(u * 6)), W, 90);
  }
  if (kind === 'bars') { const k = eio(u), h = k * H / 2; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, h); ctx.fillRect(0, H - h, W, h); }
  if (kind === 'whip') { ctx.restore(); const k = Math.sin(Math.PI * clamp(u)); whip(ctx, k, { amp: p.amp ?? 170, dir: p.dir, n: p.n, color: p.color, tint: p.tint, shift: (u - 0.5) * (p.travel ?? 0) }); return; }
  if (kind === 'wipe') { const k = eio(u); ctx.fillStyle = p.color || '#F4F2EC'; ctx.beginPath(); ctx.moveTo(-400 + k * 2200, 0); ctx.lineTo(-400 + k * 2200 - 900, H); ctx.lineTo(-1400, H); ctx.lineTo(-1400, 0); ctx.closePath(); ctx.fill(); }
  ctx.restore();
}

// ---------------------------------------------------------------- split screens: layout '2x2' | 'diag3' | 'v2'; tiles [{src|media, trim}]
// + '2x3' (2 cols x 3 rows, 540x640), '4row' (4 rows of 1080x480), 'stack2' (two 16:9 crops stacked, 6 px seam), 'band' (centred 16:9 band
//   on a dark fill: doc.band params under band {}); enter 'pop' (default) | 'slide' | 'none'; tile fx, fy, look, filter, bw
export function grid(t, p, R) {
  if (p.layout === 'band') return bandFx(t, { ...(p.tiles || [])[0], ...(p.band || {}) }, R);
  const { ctx } = R, L = p.layout || '2x2', g = p.gap ?? (p.layout === 'stack2' ? 6 : 8), tiles = p.tiles || [];
  ctx.save(); ctx.fillStyle = p.bg || '#000'; ctx.fillRect(0, 0, W, H);
  const boxes = L === '2x2' ? [[0, 0, W / 2, H / 2], [W / 2, 0, W / 2, H / 2], [0, H / 2, W / 2, H / 2], [W / 2, H / 2, W / 2, H / 2]]
    : L === 'v2' || L === 'stack2' ? [[0, 0, W, H / 2], [0, H / 2, W, H / 2]]
    : L === '2x3' ? [0, 1, 2].flatMap(r => [[0, r * H / 3, W / 2, H / 3], [W / 2, r * H / 3, W / 2, H / 3]])
    : L === '4row' ? [0, 1, 2, 3].map(r => [0, r * H / 4, W, H / 4]) : null;
  if (boxes) tiles.forEach((tl, i) => { const b = boxes[i]; if (!b) return; const im = source(R, tl, t); if (!im) return;
    const en = p.enter || 'pop', k0 = seg(t, (p.stagger ?? 0.06) * i, (p.stagger ?? 0.06) * i + (en === 'slide' ? 0.3 : 0.25)), k = en === 'none' ? 1 : en === 'slide' ? eo(k0) : back(k0); if (k <= 0) return;
    ctx.save(); ctx.globalAlpha *= en === 'slide' ? 1 : clamp(k); ctx.beginPath(); ctx.rect(b[0] + g / 2, b[1] + g / 2, b[2] - g, b[3] - g); ctx.clip();
    if (en === 'slide') ctx.translate((1 - k) * (i % 2 ? 1 : -1) * W, 0);
    const fl = [lookFilter(tl.look, tl), tl.bw ? 'grayscale(1) contrast(1.15)' : null, tl.filter].filter(Boolean); if (fl.length) ctx.filter = fl.join(' ');
    cover(ctx, im, [b[0] + g / 2, b[1] + g / 2, b[2] - g, b[3] - g], 1.02 + 0.04 * t, tl.fx ?? 0.5, tl.fy ?? 0.4); ctx.filter = 'none'; ctx.restore(); });
  if (L === 'diag3') {
    const cuts = [[0, 0, W, 0, W, H * 0.30, 0, H * 0.42], [0, H * 0.42, W, H * 0.30, W, H * 0.66, 0, H * 0.78], [0, H * 0.78, W, H * 0.66, W, H, 0, H]];
    tiles.forEach((tl, i) => { const q = cuts[i]; if (!q) return; const im = source(R, tl, t); if (!im) return;
      const k = eo(seg(t, 0.08 * i, 0.08 * i + 0.3)); if (k <= 0) return;
      ctx.save(); ctx.beginPath(); ctx.moveTo(q[0], q[1]); ctx.lineTo(q[2], q[3]); ctx.lineTo(q[4], q[5]); ctx.lineTo(q[6], q[7]); ctx.closePath(); ctx.clip();
      ctx.translate((1 - k) * (i % 2 ? 300 : -300), 0);
      const ys = [q[1], q[3], q[5], q[7]], y0 = Math.min(...ys), y1 = Math.max(...ys);
      cover(ctx, im, [0, y0, W, y1 - y0], 1.04, tl.fx ?? 0.5, tl.fy ?? 0.4); ctx.restore();
      ctx.save(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(q[6], q[7]); ctx.lineTo(q[4], q[5]); ctx.stroke(); ctx.restore(); });
  }
  ctx.restore();
  if (p.pill) pill(t, p.pill, R);
}

// ---------------------------------------------------------------- dark logo pill {src | text, x, y, h, at}
export function pill(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.25)); if (k <= 0) return;
  const x = p.x ?? 540, y = p.y ?? 300, h = p.h ?? 110, im = p.src ? R.img(p.src) : null;
  ctx.save(); ctx.font = font(S, 'title', h * 0.42); const tw = im ? h * 0.62 * im.width / im.height : ctx.measureText(p.text || '').width; const w = tw + h * 0.9;
  ctx.globalAlpha *= clamp(k); ctx.translate(x, y); ctx.scale(lerp(0.8, 1, k), lerp(0.8, 1, k));
  ctx.fillStyle = 'rgba(12,12,14,.86)'; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, h / 2); ctx.fill();
  ctx.strokeStyle = 'rgba(255,255,255,.25)'; ctx.lineWidth = 2; ctx.stroke();
  if (im) ctx.drawImage(im, -tw / 2, -h * 0.31, tw, h * 0.62); else { ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(p.text, 0, 2); }
  ctx.restore(); R.key(x - w / 2, y - h / 2, w, h, 'pill', h * 0.42);
}

// ---------------------------------------------------------------- tilted 3D wall of tiles; the camera flies across and lands full-frame on `land`
// {tiles [{src|media,trim}], cols, land (index), t0 (start landing), t1 (landed)}
export function wall(t, p, R) {
  if (p.mode === 'fisheye') return fishwall(t, p, R);   // curved fisheye variant (docfx.js)
  const { ctx } = R, tiles = p.tiles || [], cols = p.cols ?? 4, tw = 520, th = 300, gap = 26;
  const dur = R.scene.t1 - R.scene.t0, t0 = p.t0 ?? dur * 0.55, t1 = p.t1 ?? dur - 0.1, land = p.land ?? 0;
  const lc = land % cols, lr = Math.floor(land / cols), lx = lc * (tw + gap) + tw / 2, ly = lr * (th + gap) + th / 2;
  const fly = eio(clamp(t / t0)), k = eio(seg(t, t0, t1));
  const panX = lerp(-600, lx - 900, fly), panY = lerp(-300, ly - 500, fly);
  const camX = lerp(panX + 900, lx, k), camY = lerp(panY + 500, ly, k);
  const scale = lerp(0.95, Math.max(W / tw, H / th) * 1.0, k), shear = lerp(-0.28, 0, k), rot = lerp(-0.18, 0, k);
  ctx.save(); ctx.fillStyle = '#0B0B0D'; ctx.fillRect(0, 0, W, H);
  ctx.translate(W / 2, H / 2); ctx.rotate(rot); ctx.transform(1, shear * 0.35, shear, 1, 0, 0); ctx.scale(scale, scale); ctx.translate(-camX, -camY);
  tiles.forEach((tl, i) => { const c = i % cols, r = Math.floor(i / cols), x = c * (tw + gap), y = r * (th + gap); const im = source(R, tl, t); if (!im) return;
    ctx.save(); ctx.beginPath(); ctx.roundRect(x, y, tw, th, 10); ctx.clip(); cover(ctx, im, [x, y, tw, th], 1, tl.fx ?? 0.5, tl.fy ?? 0.4);
    if (i !== land) { ctx.fillStyle = `rgba(0,0,0,${0.25 + 0.2 * k})`; ctx.fillRect(x, y, tw, th); } ctx.restore(); });
  ctx.restore();
}

// ---------------------------------------------------------------- drone / satellite HUD over footage {kind 'drone'|'map'|'target', color, label, at}
export function hud(t, p, R) {
  const { ctx, S } = R, c = p.color || '#3FF2D0', cx = p.x ?? 540, cy = p.y ?? 900;
  ctx.save(); ctx.strokeStyle = c; ctx.fillStyle = c; ctx.lineWidth = 3; ctx.shadowColor = c; ctx.shadowBlur = 10;
  if (p.kind !== 'map') {
    const r = 170 + 14 * Math.sin(t * 6), a0 = t * 1.4;
    for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.arc(cx, cy, r, a0 + i * TAU / 4, a0 + i * TAU / 4 + 0.9); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(cx - 60, cy); ctx.lineTo(cx - 18, cy); ctx.moveTo(cx + 18, cy); ctx.lineTo(cx + 60, cy); ctx.moveTo(cx, cy - 60); ctx.lineTo(cx, cy - 18); ctx.moveTo(cx, cy + 18); ctx.lineTo(cx, cy + 60); ctx.stroke();
    if (p.kind === 'target') { ctx.strokeStyle = '#FF3B30'; ctx.shadowColor = '#FF3B30'; ctx.strokeRect(cx - 120, cy - 90, 240, 180); }
    for (let i = 0; i < 24; i++) { const y = 360 + i * 46; ctx.beginPath(); ctx.moveTo(70, y); ctx.lineTo(i % 4 ? 96 : 120, y); ctx.stroke(); ctx.beginPath(); ctx.moveTo(W - 70, y); ctx.lineTo(W - (i % 4 ? 96 : 120), y); ctx.stroke(); }
  } else {
    ctx.globalAlpha *= 0.85; ctx.lineWidth = 1.5;
    for (let i = 0; i < 12; i++) { ctx.beginPath(); ctx.moveTo(0, 200 + i * 140); ctx.lineTo(W, 200 + i * 140 + 40); ctx.stroke(); ctx.beginPath(); ctx.moveTo(i * 100, 0); ctx.lineTo(i * 100 + 60, H); ctx.stroke(); }
    [[300, 700], [720, 1040], [460, 1380]].forEach(([x, y], i) => { const k = seg(t, 0.1 + i * 0.2, 0.3 + i * 0.2); if (k <= 0) return; ctx.globalAlpha = k; ctx.strokeRect(x - 40, y - 40, 80, 80); });
  }
  ctx.shadowBlur = 0; ctx.font = font(S, 'pill', 30); ctx.textAlign = 'left'; ctx.globalAlpha = 0.9;
  ctx.fillText(p.label || `TRK ${String(Math.floor(1200 + t * 37)).padStart(4, '0')}  ALT ${Math.floor(820 - t * 12)}M`, 150, 1540);
  ctx.fillText(`${(37.77 + t * 0.001).toFixed(4)}N  ${(122.41 + t * 0.001).toFixed(4)}W`, 150, 1585);
  ctx.restore();
}

// ---------------------------------------------------------------- payment screen: spinner, tick, amount highlighted {amount, to, at, tick, hl}
export function pay(t, p, R) {
  const { ctx, S } = R, tick = p.tick ?? 0.45, hl = p.hl ?? 0.8;
  ctx.save(); ctx.fillStyle = '#F7F8FA'; ctx.fillRect(0, 0, W, H);
  ctx.font = font(S, 'sansBold', 46); ctx.fillStyle = '#1A3A8F'; ctx.textAlign = 'left'; ctx.fillText(p.brand || 'Payment sent', 90, 300);
  const cx = 540, cy = 760, r = 120, k = seg(t, tick, tick + 0.25);
  ctx.lineWidth = 10; ctx.strokeStyle = '#2E6BE6'; ctx.lineCap = 'round';
  if (t < tick) { const a = t * 9; ctx.beginPath(); ctx.arc(cx, cy, r, a, a + 4.2); ctx.stroke(); }
  else { ctx.beginPath(); ctx.arc(cx, cy, r, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.moveTo(cx - 55, cy + 2); ctx.lineTo(cx - 55 + 40 * Math.min(1, k * 2), cy + 2 + 40 * Math.min(1, k * 2));
    if (k > 0.5) ctx.lineTo(cx - 15 + 80 * (k - 0.5) * 2, cy + 42 - 90 * (k - 0.5) * 2); ctx.stroke(); }
  ctx.font = font(S, 'sans', 56); ctx.textAlign = 'center'; ctx.fillStyle = '#2C2E33';
  const pre = 'You sent ', amt = p.amount || '$10,000', post = '.00 USD'; const wPre = ctx.measureText(pre).width, wAmt = ctx.measureText(amt).width, wPost = ctx.measureText(post).width;
  let x = 500 - (wPre + wAmt + wPost) / 2; const y = 1010; ctx.textAlign = 'left';
  if (t > hl) { const kh = eo(seg(t, hl, hl + 0.15)); ctx.fillStyle = '#FFE14D'; ctx.fillRect(x + wPre - 8, y - 58, (wAmt + 16) * kh, 76); }
  ctx.fillStyle = '#2C2E33'; ctx.fillText(pre, x, y); ctx.fillText(amt, x + wPre, y); ctx.fillText(post, x + wPre + wAmt, y);
  ctx.font = font(S, 'sans', 36); ctx.fillStyle = '#7A7F8A'; ctx.textAlign = 'center'; ctx.fillText(p.to || 'to a pro-Trump meme group, 2016', 500, 1090);
  ctx.restore(); R.key(x - 8, y - 58, wPre + wAmt + wPost + 16, 76, 'amount', 56);
}

// ---------------------------------------------------------------- photo card on paper {src, box, at, rot, pin, sway, border, out}
export function photo(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0, k = back(seg(t, at, at + 0.3)); if (k <= 0) return;
  const ko = p.out != null ? 1 - eio(seg(t, p.out, p.out + 0.25)) : 1; if (ko <= 0) return;
  const [x, y, w, h] = p.box, cx = x + w / 2, cy = y + h / 2, bd = p.border ?? 18;
  const fly = p.flyOut ? (1 - ko) * 1400 * (p.flyOut) : 0;
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(cx + fly, cy - (p.pin ? 0 : 0)); ctx.rotate(((p.rot ?? 0) + (p.sway ?? 0) * Math.sin(t * 2.2)) * Math.PI / 180);
  ctx.scale(lerp(0.6, 1, k) * (p.flyOut ? 1 : ko), lerp(0.6, 1, k) * (p.flyOut ? 1 : ko));
  ctx.shadowColor = 'rgba(0,0,0,.30)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = p.frame || '#FFFFFF'; ctx.fillRect(-w / 2 - bd, -h / 2 - bd, w + 2 * bd, h + 2 * bd);
  ctx.shadowColor = 'transparent'; ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip(); if (p.bw) ctx.filter = 'grayscale(1)';
  cover(ctx, im, [-w / 2, -h / 2, w, h], 1, p.fx ?? 0.5, p.fy ?? 0.4); ctx.restore();
  if (p.pin) { ctx.fillStyle = '#D7262E'; ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 8; ctx.shadowOffsetY = 4; ctx.beginPath(); ctx.arc(0, -h / 2 - bd + 6, 22, 0, TAU); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,.5)'; ctx.beginPath(); ctx.arc(-6, -h / 2 - bd, 7, 0, TAU); ctx.fill(); }
  ctx.restore();
}

// ---------------------------------------------------------------- off-white paper with fibres
export function paper(t, p, R) {
  const { ctx } = R; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createRadialGradient(540, 860, 200, 540, 960, 1300);
  g.addColorStop(0, p.center || '#F6F4EF'); g.addColorStop(1, p.edge || '#DCD8CF'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
}

// ---------------------------------------------------------------- social feed card around a photo {src, box, name, at}
export function feed(t, p, R) {
  const { ctx, S } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0, k = back(seg(t, at, at + 0.3)); if (k <= 0) return;
  const [x, y, w, h] = p.box || [140, 420, 800, 1080];
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.roundRect(x, y, w, h, 34); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.fillStyle = '#E4E6EB'; ctx.beginPath(); ctx.arc(x + 70, y + 70, 34, 0, TAU); ctx.fill();
  ctx.font = font(S, 'sansBold', 34); ctx.fillStyle = '#111'; ctx.textAlign = 'left'; ctx.fillText(p.name || 'paypal.mafia', x + 120, y + 64);
  ctx.font = font(S, 'sans', 26); ctx.fillStyle = '#777'; ctx.fillText(p.sub || 'Sponsored', x + 120, y + 98);
  ctx.save(); ctx.beginPath(); ctx.rect(x, y + 140, w, h - 300); ctx.clip(); cover(ctx, im, [x, y + 140, w, h - 300], 1 + 0.03 * t, p.fx ?? 0.5, p.fy ?? 0.45); ctx.restore();
  ctx.strokeStyle = '#111'; ctx.lineWidth = 5; const iy = y + h - 110;
  ctx.beginPath(); ctx.arc(x + 70, iy, 24, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.arc(x + 150, iy, 24, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x + 210, iy - 22); ctx.lineTo(x + 262, iy); ctx.lineTo(x + 210, iy + 22); ctx.closePath(); ctx.stroke();
  ctx.restore();
}

// ---------------------------------------------------------------- gilded frame with a picture in it {src, box, at} (painting reveal)
export function frame(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const [x, y, w, h] = p.box, b = p.border ?? 70;
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20;
  const g = ctx.createLinearGradient(x - b, y - b, x + w + b, y + h + b); g.addColorStop(0, '#8C6A22'); g.addColorStop(0.3, '#E8C766'); g.addColorStop(0.55, '#A47D2C'); g.addColorStop(0.8, '#F1D98A'); g.addColorStop(1, '#7A5A1C');
  ctx.fillStyle = g; ctx.fillRect(x - b, y - b, w + 2 * b, h + 2 * b); ctx.shadowColor = 'transparent';
  ctx.strokeStyle = 'rgba(60,40,10,.6)'; ctx.lineWidth = 6; ctx.strokeRect(x - b * 0.45, y - b * 0.45, w + b * 0.9, h + b * 0.9);
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); cover(ctx, im, [x, y, w, h], 1, p.fx ?? 0.5, p.fy ?? 0.5); if (p.paint) { ctx.globalCompositeOperation = 'soft-light'; ctx.fillStyle = 'rgba(120,90,40,.35)'; ctx.fillRect(x, y, w, h); } ctx.restore();
  ctx.restore();
}

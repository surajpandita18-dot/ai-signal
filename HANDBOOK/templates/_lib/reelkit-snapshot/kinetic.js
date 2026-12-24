// kinetic: the "editing showcase" kinetic-type language (ref @prasoonnnnnnnn DhCZmMOPxC0, r16, 18 Dec 2026).
// Rule K1: something lands every <= 0.7 s even inside a long shot. All times are local to the scene (like doc.word).
//   kin.sentence   words land one by one into a laid-out sentence block (K2); per-word style n | b (key) | i (serif) | box | mono
//   kin.scramble   text decodes from random glyphs into the real word (names, "honeypot"), optional green name block
//   kin.echo       transparent cut-out with a white outline and trailing outline echoes (the ref's Jensen intro)
//   kin.track      thin red face-tracking box with a small label, jittering like a tracker
//   kin.receipt    headline screenshot card; marker highlight sweeps over rects one after another (K3)
//   kin.chart      stock line drawing itself left to right, red/green, end value label
import { W, H, clamp, lerp, seg, hash, eo, eio, back, col, rgba } from '../core.js';
import { SANS, SERIF, MONO } from './fontkit.js';

const dpr = ctx => { const m = ctx.getTransform(); return Math.hypot(m.a, m.b) || 1; };
function mkCanvas(w, h) { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; }
const GLY = 'ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#%&$@?/<>';
function scrambled(text, k, seed, frame) {   // k 0..1 share of letters resolved (left to right)
  let s = ''; const n = text.length, done = Math.floor(k * n + 1e-6);
  for (let i = 0; i < n; i++) {
    const c = text[i]; if (i < done || c === ' ' || k >= 1) { s += c; continue; }
    s += GLY[Math.floor(hash(i, seed, frame) * GLY.length)];
  }
  return s;
}
function fontFor(st, size, p) {
  if (st === 'i') return SERIF(size * 1.12);
  if (st === 'mono') return MONO(size * 0.82, 700);
  if (st === 'b' || st === 'box') return SANS(size, p.keyWeight ?? 900);
  return SANS(size, p.weight ?? 600);
}

// ---------------------------------------------------------------- kin.sentence
// {words [[text, at, style?] ...] (style: n | b | i | box | mono | scr (scramble in)), x (540), y (top of block, 800), maxW (820),
//  size (64), lineH (1.18), align ('center' | 'left'), color, keyColor ('#F5B800'), boxColor ('#7CFF4F'), boxText ('#000'),
//  dim (0..1: words already landed fade to this alpha when a new line starts, default 1), out (local s), land (0.18 s), rise (26 px)}
export function sentence(t, p, R) {
  const { ctx, S } = R, words = p.words || []; if (!words.length) return;
  const size = p.size ?? 64, maxW = p.maxW ?? 820, lh = size * (p.lineH ?? 1.18), x0 = p.x ?? 540, y0 = p.y ?? 800, al = p.align || 'center';
  const ko = p.out != null ? 1 - eio(seg(t, p.out, p.out + 0.12)) : 1; if (ko <= 0) return;
  ctx.save(); ctx.textBaseline = 'alphabetic';
  // layout (measured each frame; cheap: <= 30 words)
  const items = words.map(([tx, at, st = 'n']) => { ctx.font = fontFor(st, size, p); ctx.letterSpacing = st === 'mono' ? '0px' : '-1px'; return { tx, at, st, w: ctx.measureText(tx).width }; });
  ctx.font = SANS(size, 600); const sp = ctx.measureText(' ').width * 0.9;
  const lines = [[]]; let lw = 0;
  for (const it of items) { const add = (lines.at(-1).length ? sp : 0) + it.w; if (lw + add > maxW && lines.at(-1).length) { lines.push([]); lw = 0; } lines.at(-1).push(it); lw += (lines.at(-1).length > 1 ? sp : 0) + it.w; }
  lines.forEach((ln, li) => {
    const tw = ln.reduce((a, it, i) => a + it.w + (i ? sp : 0), 0); let x = al === 'center' ? x0 - tw / 2 : x0; const y = y0 + li * lh + size;
    for (const it of ln) {
      const u = t - it.at; if (u >= 0) {
        const k = eo(seg(u, 0, p.land ?? 0.18)), a = clamp(u / 0.06) * ko;
        ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y + (1 - k) * (p.rise ?? 26));
        ctx.font = fontFor(it.st, size, p); ctx.letterSpacing = it.st === 'mono' ? '0px' : '-1px'; ctx.textAlign = 'left';
        let tx = it.tx; if (it.st === 'scr') tx = scrambled(it.tx, seg(u, 0, 0.3), 7 + it.at, Math.floor(u * 30));
        if (it.st === 'box') { ctx.fillStyle = col(S, p.boxColor || '#7CFF4F'); const bw = it.w * eo(seg(u, 0, 0.12)); ctx.fillRect(-size * 0.1, -size * 0.86, bw + size * 0.2, size * 1.06); ctx.fillStyle = col(S, p.boxText || '#000000'); }
        else ctx.fillStyle = col(S, it.st === 'b' || it.st === 'i' ? (p.keyColor || '#F5B800') : (p.color || '#FFFFFF'));
        ctx.shadowColor = p.shadow || 'rgba(0,0,0,.55)'; ctx.shadowBlur = 14 * dpr(ctx);
        if (it.st === 'box') ctx.shadowColor = 'transparent';
        ctx.fillText(tx, 0, 0); ctx.restore();
      }
      x += it.w + sp;
    }
  });
  ctx.restore();
  const nl = lines.length; R.key(x0 - (al === 'center' ? maxW / 2 : 0), y0, maxW, nl * lh + size * 0.3, 'sentence', size);
}

// ---------------------------------------------------------------- kin.scramble
// {text, at, dur (0.45), x, y, size (120), font ('sans' | 'serif' | 'mono'), weight (900), color, align, block (colour of a small square
//  before the text, like the ref's green name block), sub (small line under it), subColor, out}
export function scramble(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0; if (t < at) return; const u = t - at;
  const ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.08) : 1; if (ko <= 0) return;
  const size = p.size ?? 120, x = p.x ?? 540, y = p.y ?? 960, al = p.align || 'center';
  const k = seg(u, 0.05, p.dur ?? 0.45), tx = scrambled(String(p.text), k, 3, Math.floor(u * 24));
  ctx.save(); ctx.globalAlpha *= clamp(u / 0.04) * ko; ctx.textBaseline = 'middle'; ctx.textAlign = al;
  ctx.font = p.font === 'serif' ? SERIF(size) : p.font === 'mono' ? MONO(size, 700) : SANS(size, p.weight ?? 900); ctx.letterSpacing = p.ls || '-2px';
  const tw = ctx.measureText(p.text).width, xl = al === 'center' ? x - tw / 2 : al === 'right' ? x - tw : x;
  if (p.block) { ctx.fillStyle = col(S, p.block); const bs = size * 0.62; ctx.fillRect(xl - bs - size * 0.18, y - bs / 2, bs * eo(seg(u, 0, 0.12)), bs); }
  ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 18 * dpr(ctx); ctx.fillStyle = col(S, p.color || '#FFFFFF'); ctx.fillText(tx, x, y);
  if (p.sub) { ctx.shadowBlur = 0; ctx.font = SANS(size * 0.28, 600); ctx.letterSpacing = '1px'; ctx.fillStyle = col(S, p.subColor || 'rgba(255,255,255,.75)'); ctx.textAlign = al; ctx.globalAlpha *= clamp((u - 0.25) / 0.15); ctx.fillText(p.sub, x, y + size * 0.72); }
  ctx.restore(); R.key(xl, y - size * 0.6, tw, size * 1.2, String(p.text), size);
}

// ---------------------------------------------------------------- kin.echo
// {src (transparent PNG cut-out) | media+trim, x (centre), y (bottom of the cut-out), w (760), at, look ('bw' | null), stroke (7), color ('#FFFFFF'),
//  echoes (3), dx (-70 px per echo), dy (0), push (0.05 scale over the shot), echoIn (0.35 s: echoes slide out), drift (px/s of the whole), out}
const OUTL = new Map();
function outlined(im, w, h, stroke, color, fill) {   // silhouette outline (+ optional flat fill) on its own canvas, cached
  const key = im.src + w + 'x' + h + stroke + color + fill; if (OUTL.has(key)) return OUTL.get(key);
  const pad = stroke + 2, c = mkCanvas(w + pad * 2, h + pad * 2), g = c.getContext('2d');
  const sil = mkCanvas(w, h), sg = sil.getContext('2d'); sg.drawImage(im, 0, 0, w, h); sg.globalCompositeOperation = 'source-in'; sg.fillStyle = color; sg.fillRect(0, 0, w, h);
  for (let a = 0; a < 16; a++) { const r = a * Math.PI / 8; g.drawImage(sil, pad + Math.cos(r) * stroke, pad + Math.sin(r) * stroke); }
  if (fill) { const f = mkCanvas(w, h), fg = f.getContext('2d'); fg.drawImage(im, 0, 0, w, h); fg.globalCompositeOperation = 'source-in'; fg.fillStyle = fill; fg.fillRect(0, 0, w, h); g.drawImage(f, pad, pad); }
  else { g.globalCompositeOperation = 'destination-out'; g.drawImage(sil, pad, pad); }
  OUTL.set(key, c); if (OUTL.size > 40) OUTL.delete(OUTL.keys().next().value); return c;
}
export function echo(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const u = t - at;
  const ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.1) : 1; if (ko <= 0) return;
  const im = p.media ? R.frame(p.media, (p.trim || 0) + u) : R.img(p.src); if (!im || !im.width) return;
  const s = 1 + (p.push ?? 0.05) * u, w = (p.w ?? 760) * s, h = w * im.height / im.width, x = (p.x ?? 540) + (p.drift ?? 0) * u, yb = p.y ?? 1920;
  const st = p.stroke ?? 7, n = p.echoes ?? 3, dx = p.dx ?? -70, dy = p.dy ?? 0, ke = eo(seg(u, 0.02, p.echoIn ?? 0.35));
  const ow = Math.round(w / 2), oh = Math.round(h / 2);   // outline built at half res (cheap), drawn scaled
  ctx.save(); ctx.globalAlpha *= ko;
  for (let i = n; i >= 1; i--) {   // echoes: outline only, fading, behind
    const o = outlined(im, ow, oh, Math.max(2, st / 2), p.color || '#FFFFFF', p.echoFill || '#050505'), sc = w / ow;
    ctx.save(); ctx.globalAlpha *= (0.85 - i * 0.18) * ke; ctx.drawImage(o, x - w / 2 + dx * i * ke - (st / 2 + 2) * sc, yb - h + dy * i * ke - (st / 2 + 2) * sc, o.width * sc, o.height * sc); ctx.restore();
  }
  const o = outlined(im, ow, oh, Math.max(2, st / 2), p.color || '#FFFFFF', null), sc = w / ow;
  ctx.drawImage(o, x - w / 2 - (st / 2 + 2) * sc, yb - h - (st / 2 + 2) * sc, o.width * sc, o.height * sc);
  if (p.look === 'bw') ctx.filter = 'grayscale(1) contrast(1.25)';
  ctx.drawImage(im, x - w / 2, yb - h, w, h); ctx.filter = 'none';
  ctx.restore();
}

// ---------------------------------------------------------------- kin.track
// {box [x,y,w,h], at, color ('#FF3B30'), lw (3), label, labelSize (22), jitter (3 px), out, follow [[t, x, y] ...] (local; box moves to these centres)}
export function track(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0; if (t < at) return; const u = t - at;
  const ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.06) : 1; if (ko <= 0) return;
  let [x, y, w, h] = p.box || [390, 560, 300, 360];
  if (p.follow?.length) { const f = p.follow; let a = f[0], b = f.at(-1); for (let i = 0; i < f.length - 1; i++) if (u >= f[i][0] && u <= f[i + 1][0]) { a = f[i]; b = f[i + 1]; } const k = eio(seg(u, a[0], b[0])); x = lerp(a[1], b[1], k) - w / 2; y = lerp(a[2], b[2], k) - h / 2; }
  const fr = Math.floor(u * 12), j = p.jitter ?? 3, jx = (hash(fr, 1) - 0.5) * 2 * j, jy = (hash(fr, 2) - 0.5) * 2 * j;
  const k = eo(seg(u, 0, 0.14)), sc = lerp(1.35, 1, k);
  ctx.save(); ctx.globalAlpha *= clamp(u / 0.04) * ko; ctx.translate(x + w / 2 + jx, y + h / 2 + jy); ctx.scale(sc, sc);
  ctx.strokeStyle = col(S, p.color || '#FF3B30'); ctx.lineWidth = p.lw ?? 3; ctx.strokeRect(-w / 2, -h / 2, w, h);
  ctx.fillStyle = col(S, p.color || '#FF3B30'); ctx.fillRect(-w / 2, -h / 2 - 8, Math.min(w * 0.35, 70), 8);
  if (p.label) { ctx.font = MONO(p.labelSize ?? 22, 700); ctx.textBaseline = 'bottom'; ctx.fillText(p.label, -w / 2, -h / 2 - 12); }
  ctx.restore();
}

// ---------------------------------------------------------------- kin.receipt
// {src, box [x,y,w,h] (card), at, pop (0.25), bg ('#F3F1EA' paper fill behind the whole frame | null), shadow, zoom [s0, s1] (over the shot),
//  hl [[fx, fy, fw, fh, at, dur] ...] (rects as fractions of the image; marker sweeps left->right), hlColor ('#F5B800'), hlAlpha (0.55),
//  focus [fx, fy] (zoom centre, fractions), out}
export function receipt(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0; if (t < at) return; const u = t - at;
  const ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.1) : 1; if (ko <= 0) return;
  const im = R.img(p.src); if (!im || !im.width) return;
  ctx.save(); ctx.globalAlpha *= ko;
  if (p.bg !== null) { ctx.fillStyle = col(S, p.bg || '#F3F1EA'); ctx.fillRect(0, 0, W, H); }
  let [bx, by, bw, bh] = p.box || [60, 640, 960, 0]; if (!bh) bh = bw * im.height / im.width;
  const z = p.zoom || [1, 1.08], s = lerp(z[0], z[1], u / Math.max(0.5, p.dur ?? 3)), k = back(seg(u, 0, p.pop ?? 0.25));
  const [fx, fy] = p.focus || [0.5, 0.5], cx = bx + bw * fx, cy = by + bh * fy;
  ctx.translate(cx, cy); ctx.scale(s * lerp(0.92, 1, clamp(k)), s * lerp(0.92, 1, clamp(k))); ctx.translate(-cx, -cy); ctx.globalAlpha *= clamp(u / 0.08);
  if (p.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,.28)'; ctx.shadowBlur = 40 * dpr(ctx); ctx.shadowOffsetY = 14 * dpr(ctx); }
  ctx.fillStyle = '#FFFFFF'; ctx.fillRect(bx, by, bw, bh); ctx.shadowColor = 'transparent'; ctx.drawImage(im, bx, by, bw, bh);
  ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = rgba(col(S, p.hlColor || '#F5B800'), p.hlAlpha ?? 0.85);
  for (const [hx, hy, hw, hh, ha = 0.3, hd = 0.35] of p.hl || []) { const kk = eio(seg(u, ha, ha + hd)); if (kk > 0) ctx.fillRect(bx + hx * bw, by + hy * bh, hw * bw * kk, hh * bh); }
  ctx.restore();
}

// ---------------------------------------------------------------- kin.chart
// {pts [v0, v1, ...] (values), box [x,y,w,h], at, dur (0.9), color ('#FF3B30'), lw (8), fill (true: soft area under), label (end text), labelSize (64),
//  grid (true), labels [[i, text]] (small tags at point i), glow}
export function chart(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0; if (t < at) return; const u = t - at, v = p.pts || []; if (v.length < 2) return;
  const [x, y, w, h] = p.box || [90, 700, 900, 520], lo = Math.min(...v), hi = Math.max(...v), k = eio(seg(u, 0, p.dur ?? 0.9));
  const X = i => x + w * i / (v.length - 1), Y = val => y + h - h * (val - lo) / Math.max(1e-6, hi - lo);
  const c = col(S, p.color || '#FF3B30');
  ctx.save(); ctx.globalAlpha *= clamp(u / 0.06);
  if (p.grid !== false) { ctx.strokeStyle = 'rgba(255,255,255,.12)'; ctx.lineWidth = 2; for (let g = 0; g <= 4; g++) { ctx.beginPath(); ctx.moveTo(x, y + h * g / 4); ctx.lineTo(x + w, y + h * g / 4); ctx.stroke(); } }
  const n = (v.length - 1) * k, last = Math.floor(n), fr = n - last;
  const path = new Path2D(); path.moveTo(X(0), Y(v[0]));
  for (let i = 1; i <= last; i++) path.lineTo(X(i), Y(v[i]));
  let ex = X(last), ey = Y(v[last]); if (last < v.length - 1) { ex = lerp(X(last), X(last + 1), fr); ey = lerp(Y(v[last]), Y(v[last + 1]), fr); path.lineTo(ex, ey); }
  if (p.fill !== false) { const a = new Path2D(path); a.lineTo(ex, y + h); a.lineTo(x, y + h); a.closePath(); const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, rgba(c, 0.35)); g.addColorStop(1, rgba(c, 0)); ctx.fillStyle = g; ctx.fill(a); }
  ctx.strokeStyle = c; ctx.lineWidth = p.lw ?? 8; ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.shadowColor = c; ctx.shadowBlur = (p.glow ?? 18) * dpr(ctx); ctx.stroke(path);
  ctx.shadowBlur = 0; ctx.fillStyle = c; ctx.beginPath(); ctx.arc(ex, ey, 12, 0, Math.PI * 2); ctx.fill();
  for (const [i, tx] of p.labels || []) if (i <= n) { ctx.font = MONO(26, 700); ctx.fillStyle = '#FFFFFF'; ctx.textAlign = 'center'; ctx.fillText(tx, X(i), Y(v[i]) - 26); }
  if (p.label && k > 0.98) { ctx.font = SANS(p.labelSize ?? 64, 900); ctx.textAlign = 'right'; ctx.fillStyle = c; ctx.fillText(p.label, x + w, y - 24); }
  ctx.restore(); R.key(x, y, w, h, 'chart');
}

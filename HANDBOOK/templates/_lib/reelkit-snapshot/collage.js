// collage: the @asmaijazkhann "studio collage" look (reel DdyxpSRBWIT, 16 Dec 2026 ref from Suraj).
// White studio wall + mustard floor with long soft shadows, photos standing on the floor like props, a phone mock with a
// chat UI and a blue pixel cursor, B&W scanline inserts with a "X BE LIKE:" label, a highlighted document, orange
// handwritten doodles, mixed-weight headlines (thin sans + heavy sans + serif italic). Cuts every 2-4 s are scene changes.
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back, rgba, col, font, text, rrect } from '../core.js';

const ORANGE = '#FF7A1A';

// ---------------------------------------------------------------- studio set: {floorY, wall: [top, bottom], floor: [near, far], spot: {x, y, r}}
export function set(t, p, R) {
  const { ctx } = R, fy = p.floorY ?? 1380;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  let g = ctx.createLinearGradient(0, 0, 0, fy); const wc = p.wall || ['#FFFFFF', '#D8D8D4'];
  g.addColorStop(0, wc[0]); g.addColorStop(1, wc[1]); ctx.fillStyle = g; ctx.fillRect(0, 0, W, fy);
  g = ctx.createLinearGradient(0, fy, 0, H); const fc = p.floor || ['#B89A4E', '#D9BE6E'];
  g.addColorStop(0, fc[0]); g.addColorStop(1, fc[1]); ctx.fillStyle = g; ctx.fillRect(0, fy, W, H - fy);
  ctx.fillStyle = 'rgba(0,0,0,.10)'; ctx.fillRect(0, fy, W, 3);                 // the seam where wall meets floor
  const sp = p.spot || { x: 540, y: 700, r: 900 };                             // soft key light on the wall
  g = ctx.createRadialGradient(sp.x, sp.y, 0, sp.x, sp.y, sp.r); g.addColorStop(0, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, fy);
  g = ctx.createRadialGradient(540, 900, 500, 540, 900, 1400); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(40,40,60,.10)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.restore();
}

// ---------------------------------------------------------------- photo standing on the floor like a prop
// {src, x (centre), floorY, h, w?, at, out, border (white print edge px), bw, shadow: {dx, dy, a}, float, tilt, label}
export function prop(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.4)), ko = p.out != null ? 1 - eo(seg(t, p.out, p.out + 0.25)) : 1;
  if (k <= 0 || ko <= 0) return;
  const im = R.img(p.src); if (!im) return;
  const fy = p.floorY ?? 1380, h = p.h ?? 520, w = p.w ?? h * im.width / im.height, b = p.border ?? 14;
  const x = p.x ?? 540, fl = (p.float ?? 6) * Math.sin(t * 1.6 + (p.seed ?? 0)), y1 = fy - 40 + fl - (1 - k) * 60, y0 = y1 - h;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko;
  // long soft shadow on the floor, thrown down-left (one light, top-right)
  const sd = p.shadow || {}, dx = sd.dx ?? -260, dy = sd.dy ?? 170;
  ctx.save(); ctx.filter = 'blur(14px)'; ctx.fillStyle = `rgba(40,30,10,${sd.a ?? 0.30})`;
  ctx.beginPath(); ctx.moveTo(x - w / 2 - b, fy - 6); ctx.lineTo(x + w / 2 + b, fy - 6); ctx.lineTo(x + w / 2 + b + dx, fy + dy); ctx.lineTo(x - w / 2 - b + dx * 0.9, fy + dy); ctx.closePath(); ctx.fill();
  ctx.filter = 'none'; ctx.restore();
  ctx.save(); ctx.fillStyle = 'rgba(0,0,0,.28)'; ctx.filter = 'blur(10px)'; ctx.beginPath(); ctx.ellipse(x, fy - 4, w * 0.45, 14, 0, 0, TAU); ctx.fill(); ctx.restore();
  ctx.translate(x, y1); ctx.rotate((p.tilt ?? 0) * Math.PI / 180); ctx.translate(-x, -y1);
  ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14;
  ctx.fillStyle = '#FFFFFF'; rrect(ctx, x - w / 2 - b, y0 - b, w + 2 * b, h + 2 * b, 6); ctx.fill(); ctx.shadowColor = 'transparent';
  if (p.bw) ctx.filter = 'grayscale(1) contrast(1.08)';
  ctx.drawImage(im, x - w / 2, y0, w, h); ctx.filter = 'none';
  ctx.restore();
  if (p.label) { const s = p.labelSize ?? 34, ww = text(ctx, p.label, x, fy + 70, { font: font(R.S, 'sansSemi', s), color: '#2A2418', alpha: k * ko }); R.key(x - ww / 2, fy + 70 - s * 0.8, ww, s, p.label, s); }
  R.key(x - w / 2, y0, w, h, p.src, 0);
}

// ---------------------------------------------------------------- B&W scanline insert: {src, kb: {from:{s,x,y}, to:{s,x,y}}, label, labelY, labelSize, dim}
export function bwplate(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return;
  const u = seg(t, 0, (R.scene.t1 - R.scene.t0) || 3), kb = p.kb || {}, f = kb.from || {}, e = kb.to || {};
  const sc = lerp(f.s ?? 1.0, e.s ?? 1.12, u), fx = lerp(f.x ?? 0.5, e.x ?? 0.5, u), fy = lerp(f.y ?? 0.5, e.y ?? 0.5, u);
  const base = Math.max(W / im.width, H / im.height) * sc, dw = im.width * base, dh = im.height * base;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const jx = t < 0.12 ? (hash(Math.floor(t * 60)) - 0.5) * 30 : 0;           // 4-frame glitch on the cut
  ctx.filter = `grayscale(1) contrast(1.15) brightness(${(p.bright ?? 0.92) * (0.96 + 0.04 * Math.sin(t * 37))})`;
  ctx.drawImage(im, clamp(W / 2 - fx * dw, W - dw, 0) + jx, clamp(H / 2 - fy * dh, H - dh, 0), dw, dh); ctx.filter = 'none';
  ctx.fillStyle = `rgba(0,0,0,${p.dim ?? 0.18})`; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(0,0,0,.16)'; for (let y = 0; y < H; y += 5) ctx.fillRect(0, y, W, 2);   // scanlines
  const g = ctx.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.55)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.restore();
  if (p.label) {
    const s = p.labelSize ?? 62, y = p.labelY ?? 880, la = seg(t, p.labelAt ?? 0.15, (p.labelAt ?? 0.15) + 0.08) * (hash(Math.floor(t * 30), 3) > 0.06 || t > 0.6 ? 1 : 0.3);
    ctx.save(); ctx.letterSpacing = '2px'; ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 12;
    const ww = text(ctx, p.label, 492, y, { font: font(R.S, 'title', s), color: '#FFFFFF', alpha: la }); ctx.restore();
    R.key(492 - ww / 2, y - s * 0.8, ww, s, p.label, s);
  }
}

// ---------------------------------------------------------------- phone with a chat
// {x, y, w, h, at, out, name, sub, msgs: [{side:'me'|'bot', text, at, typing (s before at)}], size, input, note}
function wrapLines(ctx, s, maxW) { const out = [[]]; let cur = 0; const sp = ctx.measureText(' ').width; for (const w of String(s).split(' ')) { const ww = ctx.measureText(w).width; if (cur > 0 && cur + sp + ww > maxW) { out.push([]); cur = 0; } out[out.length - 1].push(w); cur += (cur ? sp : 0) + ww; } return out.map(l => l.join(' ')); }
export function phone(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.45)), ko = p.out != null ? 1 - eio(seg(t, p.out, p.out + 0.35)) : 1;
  if (k <= 0 || ko <= 0) return;
  const pw = p.w ?? 600, ph = p.h ?? 1120, x = (p.x ?? 492) - pw / 2, y = (p.y ?? 330) + (1 - k) * 700 + (1 - ko) * 900;
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,.30)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 26; ctx.fillStyle = '#111214'; rrect(ctx, x, y, pw, ph, 86); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.strokeStyle = '#3A3C40'; ctx.lineWidth = 3; rrect(ctx, x + 2, y + 2, pw - 4, ph - 4, 84); ctx.stroke();
  const sx = x + 18, sy = y + 18, sw = pw - 36, sh = ph - 36;
  const g = ctx.createLinearGradient(0, sy, 0, sy + sh); g.addColorStop(0, '#FFFFFF'); g.addColorStop(1, '#ECEEF3'); ctx.fillStyle = g; rrect(ctx, sx, sy, sw, sh, 68); ctx.fill();
  ctx.save(); rrect(ctx, sx, sy, sw, sh, 68); ctx.clip();
  ctx.fillStyle = '#111214'; rrect(ctx, x + pw / 2 - 70, sy + 16, 140, 38, 19); ctx.fill();                 // island
  // header
  const hy = sy + 120; ctx.fillStyle = p.avatar || '#2F6BFF'; ctx.beginPath(); ctx.arc(sx + 70, hy, 30, 0, TAU); ctx.fill();
  text(ctx, p.avatarText || '🤖', sx + 70, hy + 11, { font: font(S, 'sansBold', 30), color: '#FFF' });
  text(ctx, p.name || 'Chat', sx + 116, hy - 4, { font: font(S, 'sansBold', 32), color: '#111', align: 'left' });
  if (p.sub) text(ctx, p.sub, sx + 116, hy + 30, { font: font(S, 'sans', 28), color: '#2E9E54', align: 'left' });
  ctx.fillStyle = 'rgba(0,0,0,.07)'; ctx.fillRect(sx, hy + 58, sw, 2);
  // messages, laid out top-down, scrolled so the newest stays above the input bar
  const fs = p.size ?? 32, lh = fs * 1.3, bw = sw * 0.78, top = hy + 92, bottom = sy + sh - 130; ctx.font = font(S, 'sans', fs);
  const items = []; let yy = 0;
  for (const m of p.msgs || []) {
    const typing = m.typing ? seg(t, m.at - m.typing, m.at - m.typing + 0.15) * (t < m.at ? 1 : 0) : 0;
    const show = t >= m.at ? 1 : 0; if (!show && !typing) continue;
    const L = show ? wrapLines(ctx, m.text, bw - 56) : [''], hh = show ? L.length * lh + 34 : 70;
    items.push({ m, L, y: yy, hh, typing: !show, k: show ? eo(seg(t, m.at, m.at + 0.25)) : typing }); yy += hh + 22;
  }
  const scroll = Math.max(0, top + yy - bottom);
  const sTarget = scroll; // instant scroll is fine at cut rhythm
  for (const it of items) {
    const me = it.m.side === 'me', y0 = top + it.y - sTarget;
    ctx.font = font(S, 'sans', fs); const tw = it.typing ? 110 : Math.max(...it.L.map(l => ctx.measureText(l).width)) + 56;
    const bx = me ? sx + sw - 28 - tw : sx + 28;
    ctx.save(); ctx.globalAlpha *= clamp(it.k * 1.3); const s = lerp(0.9, 1, it.k), ox = me ? bx + tw : bx, oy = y0 + it.hh; ctx.translate(ox, oy); ctx.scale(s, s); ctx.translate(-ox, -oy);
    ctx.fillStyle = me ? '#2F6BFF' : '#E4E6EB'; rrect(ctx, bx, y0, tw, it.hh, 30); ctx.fill();
    if (it.typing) for (let d = 0; d < 3; d++) { ctx.fillStyle = `rgba(80,84,92,${0.35 + 0.5 * (0.5 + 0.5 * Math.sin(t * 9 - d * 0.9))})`; ctx.beginPath(); ctx.arc(bx + 32 + d * 24, y0 + 35, 8, 0, TAU); ctx.fill(); }
    else it.L.forEach((l, j) => text(ctx, l, bx + 28, y0 + 17 + fs + j * lh - 6, { font: font(S, it.m.bold ? 'sansSemi' : 'sans', fs), color: me ? '#FFFFFF' : '#16181C', align: 'left' }));
    ctx.restore();
    if (!it.typing && y0 > sy) R.key(bx, y0, tw, it.hh, it.m.text, fs);
  }
  // input bar
  ctx.fillStyle = '#FFFFFF'; rrect(ctx, sx + 24, sy + sh - 110, sw - 48, 76, 38); ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.10)'; ctx.lineWidth = 2; ctx.stroke();
  text(ctx, p.input || 'Message…', sx + 60, sy + sh - 62, { font: font(S, 'sans', 28), color: '#9A9CA3', align: 'left' });
  ctx.restore(); ctx.restore();
}

// ---------------------------------------------------------------- blue pixel cursor: {path: [[t, x, y], ...], clicks: [t], at, out, size}
const ARROW = ['X', 'XX', 'XOX', 'XOOX', 'XOOOX', 'XOOOOX', 'XOOOOOX', 'XOOOOOOX', 'XOOOOOOOX', 'XOOOOOOOOX', 'XOOOOOXXXX', 'XOOXOOX', 'XOX XOOX', 'XX  XOOX', 'X    XOOX', '     XOOX', '      XX'];
export function cursor(t, p, R) {
  const { ctx } = R; if (p.at != null && t < p.at) return; if (p.out != null && t >= p.out) return;
  const P = p.path || [[0, 540, 900]]; let x = P[0][1], y = P[0][2];
  for (let i = 1; i < P.length; i++) { if (t >= P[i][0]) { x = P[i][1]; y = P[i][2]; continue; } const k = eio(seg(t, P[i - 1][0], P[i][0])); x = lerp(P[i - 1][1], P[i][1], k); y = lerp(P[i - 1][2], P[i][2], k); break; }
  let press = 0; for (const c of p.clicks || []) { const q = (t - c) / 0.35; if (q >= 0 && q <= 1) press = q; }
  const px = (p.size ?? 9) * (press ? lerp(0.85, 1, eo(press)) : 1);
  if (press) { ctx.save(); ctx.strokeStyle = rgba('#2F6BFF', 0.7 * (1 - press)); ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y, 12 + press * 50, 0, TAU); ctx.stroke(); ctx.restore(); }
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 6;
  ARROW.forEach((row, j) => [...row].forEach((c, i) => { if (c === ' ') return; ctx.fillStyle = c === 'X' ? '#FFFFFF' : '#2F6BFF'; ctx.fillRect(x + i * px, y + j * px, px + 0.5, px + 0.5); }));
  ctx.restore();
}

// ---------------------------------------------------------------- mixed-weight headline (centred rows)
// {x, y, rows: [{text, kind: 'light'|'bold'|'serif', size, color, gap}], at, step, out, color}
export function head(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.2) : 1; if (ko <= 0) return;
  let y = p.y ?? 420; const x = p.x ?? 492;
  (p.rows || []).forEach((r, i) => {
    const sz = r.size ?? (r.kind === 'light' ? 44 : 96), role = r.kind === 'serif' ? 'serif' : r.kind === 'light' ? 'sans' : 'title';
    y += (i === 0 ? 0 : (r.gap ?? sz * 1.0));
    const k = eo(seg(t, at + i * (p.step ?? 0.12), at + i * (p.step ?? 0.12) + 0.3)); if (k <= 0) return;
    ctx.save(); ctx.globalAlpha *= k * ko; if (k < 1) ctx.filter = `blur(${(6 * (1 - k)).toFixed(1)}px)`;
    ctx.letterSpacing = r.kind === 'light' ? '0px' : '-2px';
    const ww = text(ctx, r.text, x, y + (1 - k) * 14, { font: font(S, role, sz), color: col(S, r.color || p.color || 'ink', '#111') });
    ctx.restore(); R.key(x - ww / 2, y - sz * 0.8, ww, sz, r.text, sz);
  });
}

// ---------------------------------------------------------------- orange handwritten doodle: {text, x, y, size, rot, at, out, circle: [x,y,w,h], arrow: [x0,y0,x1,y1]}
export function doodle(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.15) : 1; if (t < at || ko <= 0) return;
  const c = p.color || ORANGE;
  if (p.text) {
    const s = p.size ?? 90, k = seg(t, at, at + (p.dur ?? 0.35));
    ctx.save(); ctx.globalAlpha *= ko; ctx.translate(p.x, p.y); ctx.rotate((p.rot ?? -8) * Math.PI / 180);
    ctx.font = font(S, 'serif', s); const ww = ctx.measureText(p.text).width;
    ctx.beginPath(); ctx.rect(-ww / 2 - 10, -s, (ww + 20) * k, s * 1.4); ctx.clip();
    ctx.shadowColor = rgba(c, 0.55); ctx.shadowBlur = 16;
    text(ctx, p.text, 0, 0, { font: font(S, 'serif', s), color: c }); ctx.restore();
    R.key(p.x - ww / 2, p.y - s * 0.8, ww, s, p.text, s);
  }
  const strokeK = (a, d) => seg(t, a, a + d);
  if (p.circle) {
    const [cx, cy, w, h] = p.circle, k = strokeK(at, 0.45), N = 60;
    ctx.save(); ctx.globalAlpha *= ko; ctx.strokeStyle = c; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath();
    for (let i = 0; i <= N * 1.12 * k; i++) { const a = -2.2 + i / N * TAU, j = 1 + 0.04 * Math.sin(i * 0.7) + 0.05 * i / N; const X = cx + Math.cos(a) * w / 2 * j, Y = cy + Math.sin(a) * h / 2 * j; i ? ctx.lineTo(X, Y) : ctx.moveTo(X, Y); }
    ctx.stroke(); ctx.restore();
  }
  if (p.arrow) {
    const [x0, y0, x1, y1] = p.arrow, k = eo(strokeK(at + 0.1, 0.3)), xm = lerp(x0, x1, k), ym = lerp(y0, y1, k);
    ctx.save(); ctx.globalAlpha *= ko; ctx.strokeStyle = c; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x0, y0);
    ctx.quadraticCurveTo((x0 + xm) / 2 + 40, (y0 + ym) / 2 - 40, xm, ym); ctx.stroke();
    if (k >= 1) { const a = Math.atan2(y1 - y0, x1 - x0); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x1 - 34 * Math.cos(a - 0.5), y1 - 34 * Math.sin(a - 0.5)); ctx.moveTo(x1, y1); ctx.lineTo(x1 - 34 * Math.cos(a + 0.5), y1 - 34 * Math.sin(a + 0.5)); ctx.stroke(); }
    ctx.restore();
  }
}

// ---------------------------------------------------------------- document card with one highlighted quote
// {box, at, kicker, title, quote, hl (t the highlight sweeps), size, lines (filler bars before), zoom: [t0, t1, s]}
export function doc(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = eo(seg(t, at, at + 0.35)); if (k <= 0) return;
  const [x, y, w, h] = p.box || [110, 380, 760, 900];
  ctx.save(); ctx.globalAlpha *= k;
  const z = p.zoom ? lerp(1, p.zoom[2], eio(seg(t, p.zoom[0], p.zoom[1]))) : 1, fx = p.focus?.[0] ?? x + w / 2, fy = p.focus?.[1] ?? y + h / 2;
  ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx, -fy + (1 - k) * 60);
  ctx.shadowColor = 'rgba(0,0,0,.18)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18; ctx.fillStyle = '#FFFFFF'; ctx.fillRect(x, y, w, h); ctx.shadowColor = 'transparent';
  let yy = y + 70;
  if (p.kicker) { text(ctx, p.kicker, x + 50, yy, { font: font(S, 'sansSemi', 28), color: '#7A7A72', align: 'left' }); R.key(x + 50, yy - 24, w - 100, 30, p.kicker, 28); yy += 64; }
  if (p.title) { text(ctx, p.title, x + 50, yy, { font: font(S, 'sansBold', 44), color: '#111', align: 'left' }); R.key(x + 50, yy - 36, w - 100, 46, p.title, 44); yy += 60; }
  for (let i = 0; i < (p.lines ?? 4); i++) { ctx.fillStyle = '#E3E3DF'; ctx.fillRect(x + 50, yy, (w - 100) * (0.6 + 0.4 * hash(i, 7)), 16); yy += 40; }
  yy += 30;
  const fs = p.size ?? 40, lh = fs * 1.35; ctx.font = font(S, 'serif', fs); const L = wrapLines(ctx, p.quote || '', w - 100);
  const hk = p.hl != null ? seg(t, p.hl, p.hl + 0.25 * L.length) : 0;
  L.forEach((l, j) => {
    const lw = (ctx.font = font(S, 'serif', fs), ctx.measureText(l).width), lk = clamp(hk * L.length - j);
    if (lk > 0) { ctx.fillStyle = 'rgba(255,214,10,.75)'; ctx.fillRect(x + 44, yy + j * lh - fs * 0.85, (lw + 14) * lk, fs * 1.12); }
    text(ctx, l, x + 50, yy + j * lh, { font: font(S, 'serif', fs), color: '#111', align: 'left' });
  });
  R.key(x + 50, yy - fs, w - 100, L.length * lh, 'quote', fs); yy += L.length * lh + 20;
  for (let i = 0; i < (p.after ?? 3); i++) { if (yy > y + h - 40) break; ctx.fillStyle = '#E3E3DF'; ctx.fillRect(x + 50, yy, (w - 100) * (0.5 + 0.5 * hash(i, 9)), 16); yy += 40; }
  ctx.restore();
}

// ---------------------------------------------------------------- choice pills: {items: [{text, x, y, w, fill, color}], at, pick: {i, t}}
export function choices(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0;
  (p.items || []).forEach((it, i) => {
    const k = back(seg(t, at + i * 0.12, at + i * 0.12 + 0.35)); if (k <= 0) return;
    const w = it.w ?? 360, h = it.h ?? 110, picked = p.pick && p.pick.i === i && t >= p.pick.t, s = lerp(0.85, 1, k) * (picked ? 1 + 0.05 * Math.sin(seg(t, p.pick.t, p.pick.t + 0.3) * Math.PI) : 1);
    ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(it.x, it.y); ctx.scale(s, s);
    ctx.shadowColor = 'rgba(0,0,0,.18)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 10; ctx.fillStyle = it.fill || '#FFFFFF'; rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.fill(); ctx.shadowColor = 'transparent';
    if (picked) { ctx.strokeStyle = '#2F6BFF'; ctx.lineWidth = 6; rrect(ctx, -w / 2, -h / 2, w, h, h / 2); ctx.stroke(); }
    text(ctx, it.text, 0, 16, { font: font(S, 'sansBold', it.size ?? 46), color: it.color || '#111' }); ctx.restore();
    R.key(it.x - w / 2, it.y - h / 2, w, h, it.text, it.size ?? 46);
  });
}

// ================================================================ r10 additions (asma remake, screen by screen)
const BLUE = '#2B5BD7', MINT = ['#8FD0B8', '#5FAF95'];
// ---------------------------------------------------------------- two-tier write-on stack: thin line(s) over a big keyword line(s)
// {x, y, align, small: [..], big: [..], smallSize, bigSize, bigColor, box: 'gold'|'teal'|null, at, step (s/word), out, gap}
// each word appears light grey and darkens to its colour (0.25 s), like the ref
export function stack(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, step = p.step ?? 0.12, ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.12) : 1;
  if (t < at || ko <= 0) return;
  const al = p.align || 'center', x = p.x ?? 492, ss = p.smallSize ?? 34, bs = p.bigSize ?? 92;
  let y = p.y ?? 330, wi = 0; const rows = [];
  for (const s of p.small || []) { rows.push({ s, sz: ss, role: 'sans', c: p.smallColor || '#111111', y }); y += ss * 1.25; }
  y += (p.gap ?? 0) + (p.small?.length ? bs * 0.62 : 0);
  for (const s of p.big || []) { rows.push({ s, sz: bs, role: p.bigRole || 'sansMed', c: p.bigColor || '#111111', y, big: 1 }); y += bs * 1.08; }
  ctx.save(); ctx.globalAlpha *= ko;
  // label box behind the big rows
  const bigRows = rows.filter(r => r.big);
  if (p.box && bigRows.length) {
    ctx.font = font(S, bigRows[0].role, bs); const bw = Math.max(...bigRows.map(r => ctx.measureText(r.s).width)) + 70;
    const by = bigRows[0].y - bs * 0.92, bh = bigRows.length * bs * 1.08 + bs * 0.22, bx = al === 'left' ? x - 35 : al === 'right' ? x - bw + 35 : x - bw / 2;
    const bk = eo(seg(t, at, at + 0.3)); const g = ctx.createLinearGradient(bx, 0, bx + bw, 0);
    if (p.box === 'teal') { g.addColorStop(0, '#7FC8B8'); g.addColorStop(1, '#FFFFFF'); } else { g.addColorStop(0, '#F6EEDC'); g.addColorStop(1, '#E0C98E'); }
    ctx.fillStyle = g; ctx.fillRect(bx, by, bw * bk, bh); ctx.strokeStyle = p.box === 'teal' ? '#5FAF95' : '#C9AE6A'; ctx.lineWidth = 2; ctx.strokeRect(bx, by, bw * bk, bh);
  }
  for (const r of rows) {
    ctx.font = font(S, r.role, r.sz); const words = r.s.split(' '), sp = ctx.measureText(' ').width, ws = words.map(w => ctx.measureText(w).width);
    const tw = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1); let cx = al === 'left' ? x : al === 'right' ? x - tw : x - tw / 2;
    words.forEach((w, j) => {
      const t0 = at + (wi++) * step, k = seg(t, t0, t0 + 0.06), dk = seg(t, t0 + 0.04, t0 + 0.3);
      if (k > 0) { ctx.save(); ctx.globalAlpha *= k; ctx.letterSpacing = r.big ? '-1px' : '0px'; ctx.fillStyle = mixC('#C4C4C4', r.c, dk); ctx.font = font(S, r.role, r.sz); ctx.textAlign = 'left'; ctx.fillText(w, cx, r.y); ctx.restore(); }
      cx += ws[j] + sp;
    });
    R.key(al === 'left' ? x : al === 'right' ? x - tw : x - tw / 2, r.y - r.sz * 0.78, tw, r.sz, r.s, r.sz);
  }
  ctx.restore();
}
function mixC(a, b, k) { const A = [1, 3, 5].map(i => parseInt(a.substr(i, 2), 16)), B = [1, 3, 5].map(i => parseInt(b.substr(i, 2), 16)); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], k))).join(',')})`; }

// ---------------------------------------------------------------- big photo head (sticker) on a cartoon suit body
// {src, crop: [sx, sy, sw, sh], x, y (neck), s, at, pose: 'dance'|'stand'|'idle', walk: [x0, x1, t0, t1], bw, shades: t, tongue}
export function bighead(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0; if (t < at) return;
  const s = p.s ?? 1, wk = p.walk ? eio(seg(t, p.walk[2], p.walk[3])) : 0, x = p.walk ? lerp(p.walk[0], p.walk[1], wk) : (p.x ?? 540), y = p.y ?? 900;
  const ph = t * (p.pose === 'dance' ? 7 : 2.2), sw = p.pose === 'dance' ? Math.sin(ph) : Math.sin(ph) * 0.15;
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  // floor shadow
  if (p.floor) { ctx.save(); ctx.filter = 'blur(12px)'; ctx.fillStyle = 'rgba(40,30,10,.32)'; ctx.beginPath(); ctx.moveTo(-90, 560); ctx.lineTo(90, 560); ctx.lineTo(-160, 760); ctx.lineTo(-360, 760); ctx.fill(); ctx.restore(); }
  const suit = p.body || '#26282E', lw = 34;
  ctx.lineCap = 'round'; ctx.strokeStyle = suit; ctx.lineWidth = lw;
  // legs
  const lg = p.pose === 'dance' ? 0.35 * sw : 0.05 * sw;
  ctx.beginPath(); ctx.moveTo(-40, 330); ctx.lineTo(-60 - 120 * lg, 560); ctx.moveTo(40, 330); ctx.lineTo(70 + 120 * lg, 560); ctx.stroke();
  ctx.fillStyle = '#111'; for (const [fx, d] of [[-60 - 120 * lg, -1], [70 + 120 * lg, 1]]) { ctx.beginPath(); ctx.ellipse(fx + d * 18, 566, 40, 15, 0, 0, TAU); ctx.fill(); }
  // torso (jacket) + shirt + tie
  ctx.fillStyle = suit; rrect(ctx, -105, 60, 210, 290, 60); ctx.fill();
  ctx.fillStyle = '#F2F2F2'; ctx.beginPath(); ctx.moveTo(-34, 60); ctx.lineTo(34, 60); ctx.lineTo(0, 150); ctx.fill();
  ctx.fillStyle = p.tie || '#5B1A2E'; ctx.beginPath(); ctx.moveTo(-9, 70); ctx.lineTo(9, 70); ctx.lineTo(15, 190); ctx.lineTo(0, 210); ctx.lineTo(-15, 190); ctx.fill();
  // arms
  const a1 = p.pose === 'dance' ? -0.9 + 0.6 * sw : 0.25, a2 = p.pose === 'dance' ? 0.9 + 0.6 * Math.sin(ph + 1.3) : -0.25;
  ctx.strokeStyle = suit; ctx.beginPath(); ctx.moveTo(-90, 100); ctx.lineTo(-90 - 150 * Math.cos(a1 + 1.2), 100 + 150 * Math.sin(a1 + 1.2)); ctx.moveTo(90, 100); ctx.lineTo(90 + 150 * Math.cos(-a2 + 1.2), 100 + 150 * Math.sin(-a2 + 1.2)); ctx.stroke();
  ctx.fillStyle = '#E8C4A8'; for (const [hx, hy] of [[-90 - 150 * Math.cos(a1 + 1.2), 100 + 150 * Math.sin(a1 + 1.2)], [90 + 150 * Math.cos(-a2 + 1.2), 100 + 150 * Math.sin(-a2 + 1.2)]]) { ctx.beginPath(); ctx.arc(hx, hy, 20, 0, TAU); ctx.fill(); }
  // head sticker
  const [sx, sy, sww, shh] = p.crop || [0, 0, im.width, im.height], hw = p.headW ?? 300, hh = hw * shh / sww, hy = -hh + 70 + (p.pose === 'dance' ? 10 * Math.abs(sw) : 0);
  ctx.save(); ctx.rotate((p.pose === 'dance' ? 0.08 * sw : 0)); ctx.beginPath(); ctx.ellipse(0, hy + hh / 2, hw / 2 + 10, hh / 2 + 10, 0, 0, TAU); ctx.fillStyle = '#FFFFFF'; ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 18; ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.beginPath(); ctx.ellipse(0, hy + hh / 2, hw / 2, hh / 2, 0, 0, TAU); ctx.clip(); if (p.bw) ctx.filter = 'grayscale(1) contrast(1.1)';
  ctx.drawImage(im, sx, sy, sww, shh, -hw / 2, hy, hw, hh); ctx.filter = 'none';
  if (p.shades != null && t >= p.shades) {                      // pixel "deal with it" shades drop in
    const k = eo(seg(t, p.shades, p.shades + 0.35)), gy = hy + hh * 0.40 - (1 - k) * 260, px = hw / 22;
    const G = ['XXXXXXXXXXXXXXXXXXXX', 'XWWXXXXXX  XWWXXXXXX', 'XXWWXXXXX  XXWWXXXXX', ' XXXXXXX    XXXXXXX ', '  XXXXX      XXXXX  '];
    G.forEach((row, j) => [...row].forEach((c, i) => { if (c === ' ') return; ctx.fillStyle = c === 'W' ? '#FFF' : '#000'; ctx.fillRect(-hw / 2 + px + i * px, gy + j * px, px + 0.5, px + 0.5); }));
  }
  ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- plush mascot (our own drawing: beige felt hood, cream face, pink cheeks)
// {x, y (feet), s, at, blink: t (eyes open), screen: true -> inside a black device on a tulip stand, shadow}
export function mascot(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.35)); if (k <= 0) return;
  const s = (p.s ?? 1) * lerp(0.85, 1, k), x = p.x ?? 540, y = p.y ?? 1250;
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(x, y); ctx.scale(s, s);
  if (p.screen) {
    if (p.stand !== false) {
      ctx.save(); ctx.filter = 'blur(12px)'; ctx.fillStyle = 'rgba(40,30,10,.30)'; ctx.beginPath(); ctx.moveTo(-60, 0); ctx.lineTo(60, 0); ctx.lineTo(-200, 220); ctx.lineTo(-330, 220); ctx.fill(); ctx.restore();
      ctx.strokeStyle = '#111'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, -240); ctx.lineTo(0, -10); ctx.stroke(); ctx.fillStyle = '#111'; ctx.beginPath(); ctx.ellipse(0, -6, 80, 14, 0, 0, TAU); ctx.fill();
    }
    const dy = p.stand !== false ? -560 : -330; ctx.translate(0, dy);
    ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = '#121316'; rrect(ctx, -180, -170, 360, 340, 110); ctx.fill(); ctx.shadowColor = 'transparent';
    ctx.fillStyle = '#2A2C30'; rrect(ctx, -150, -140, 300, 280, 90); ctx.fill(); ctx.save(); rrect(ctx, -150, -140, 300, 280, 90); ctx.clip(); ctx.translate(0, 150); ctx.scale(0.62, 0.62);
    drawPlush(ctx, t, p); ctx.restore();
  } else {
    ctx.save(); ctx.filter = 'blur(16px)'; ctx.fillStyle = 'rgba(0,0,0,.22)'; ctx.beginPath(); ctx.ellipse(0, 8, 190, 30, 0, 0, TAU); ctx.fill(); ctx.restore();
    drawPlush(ctx, t, p);
  }
  ctx.restore();
}
function drawPlush(ctx, t, p) {
  // soft 3D felt figure: body silhouette with key light top-left, rim light right, fur strands, contact AO, face plate with depth
  const body = () => { ctx.beginPath(); ctx.moveTo(-175, 0); ctx.bezierCurveTo(-200, -250, -160, -480, 0, -480); ctx.bezierCurveTo(160, -480, 200, -250, 175, 0); ctx.bezierCurveTo(90, 22, -90, 22, -175, 0); ctx.closePath(); };
  ctx.save(); body(); ctx.clip();
  let g = ctx.createRadialGradient(-80, -380, 20, -20, -220, 420); g.addColorStop(0, '#FBF4E8'); g.addColorStop(0.55, '#E3D6C1'); g.addColorStop(1, '#B9A88E');
  ctx.fillStyle = g; ctx.fillRect(-260, -560, 520, 620);
  g = ctx.createLinearGradient(120, 0, 200, 0); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(255,255,255,.35)'); ctx.fillStyle = g; ctx.fillRect(100, -500, 120, 520);   // rim
  g = ctx.createLinearGradient(0, -60, 0, 20); g.addColorStop(0, 'rgba(90,70,40,0)'); g.addColorStop(1, 'rgba(90,70,40,.35)'); ctx.fillStyle = g; ctx.fillRect(-220, -60, 440, 90);          // AO at the base
  ctx.lineCap = 'round';
  for (let i = 0; i < 900; i++) {                                                // fur strands
    const x = (hash(i, 11) - 0.5) * 380, y = -470 + hash(i, 12) * 480, a = -1.2 + hash(i, 13) * 0.9 + x / 600, L = 8 + 14 * hash(i, 14), lit = 0.5 + 0.5 * (-x - y * 0.4) / 400;
    ctx.strokeStyle = lit > 0.55 ? `rgba(255,250,240,${0.18 + 0.2 * hash(i, 15)})` : `rgba(120,95,60,${0.10 + 0.14 * hash(i, 15)})`; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); ctx.stroke();
  }
  ctx.restore();
  // face plate: inset with inner shadow
  ctx.save(); ctx.shadowColor = 'rgba(110,85,50,.45)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = -6; ctx.fillStyle = '#F8EEDF'; ctx.beginPath(); ctx.ellipse(0, -300, 112, 96, 0, 0, TAU); ctx.fill(); ctx.restore();
  g = ctx.createRadialGradient(-30, -330, 10, 0, -300, 120); g.addColorStop(0, '#FFFBF4'); g.addColorStop(1, '#EFE1CC'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(0, -300, 106, 90, 0, 0, TAU); ctx.fill();
  const open = p.blink == null || t >= p.blink ? (Math.abs(((t * 0.4) % 1) - 0.5) < 0.02 ? 0.15 : 1) : 0.12;
  for (const ex of [-38, 38]) { ctx.fillStyle = '#17130F'; ctx.beginPath(); ctx.ellipse(ex, -308, 10, 12 * open, 0, 0, TAU); ctx.fill(); if (open > 0.5) { ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.beginPath(); ctx.arc(ex - 3, -313, 3, 0, TAU); ctx.fill(); } }
  for (const ex of [-66, 66]) { g = ctx.createRadialGradient(ex, -276, 2, ex, -276, 24); g.addColorStop(0, 'rgba(240,140,140,.8)'); g.addColorStop(1, 'rgba(240,140,140,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.ellipse(ex, -276, 26, 16, 0, 0, TAU); ctx.fill(); }
  ctx.strokeStyle = '#2A211A'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(0, -284, 13, 0.2 * Math.PI, 0.8 * Math.PI); ctx.stroke();
}

// ---------------------------------------------------------------- dock of pixel app icons (generic, no brand logos); click = de-pixelate
// {x, y, at, icons: [{kind:'mail'|'cal'|'cart'|'bank'|'plane'|'food', clickAt}], size, label: {text, sub} (gold bubble above)}
const ICON = {
  mail: (c, s) => { c.fillStyle = '#FFF'; c.fillRect(-s * .4, -s * .28, s * .8, s * .56); c.strokeStyle = '#E5484D'; c.lineWidth = s * .08; c.beginPath(); c.moveTo(-s * .4, -s * .28); c.lineTo(0, s * .05); c.lineTo(s * .4, -s * .28); c.stroke(); },
  cal: (c, s) => { c.fillStyle = '#FFF'; c.fillRect(-s * .36, -s * .34, s * .72, s * .68); c.fillStyle = '#2F6BFF'; c.fillRect(-s * .36, -s * .34, s * .72, s * .18); c.fillStyle = '#2F6BFF'; c.font = `800 ${s * .38}px Inter`; c.textAlign = 'center'; c.fillText('31', 0, s * .26); },
  cart: (c, s) => { c.strokeStyle = '#FFF'; c.lineWidth = s * .07; c.beginPath(); c.moveTo(-s * .38, -s * .28); c.lineTo(-s * .24, -s * .28); c.lineTo(-s * .14, s * .14); c.lineTo(s * .3, s * .14); c.lineTo(s * .36, -s * .16); c.lineTo(-s * .2, -s * .16); c.stroke(); c.fillStyle = '#FFF'; for (const bx of [-s * .1, s * .24]) { c.beginPath(); c.arc(bx, s * .27, s * .06, 0, TAU); c.fill(); } },
  bank: (c, s) => { c.fillStyle = '#FFF'; c.beginPath(); c.moveTo(-s * .38, -s * .12); c.lineTo(0, -s * .36); c.lineTo(s * .38, -s * .12); c.fill(); for (let i = -2; i <= 2; i++) c.fillRect(i * s * .15 - s * .04, -s * .08, s * .08, s * .3); c.fillRect(-s * .4, s * .24, s * .8, s * .08); },
  plane: (c, s) => { c.fillStyle = '#FFF'; c.save(); c.rotate(-0.6); c.fillRect(-s * .4, -s * .05, s * .8, s * .1); c.beginPath(); c.moveTo(-s * .05, -s * .05); c.lineTo(-s * .2, -s * .35); c.lineTo(s * .05, -s * .05); c.moveTo(-s * .05, s * .05); c.lineTo(-s * .2, s * .35); c.lineTo(s * .05, s * .05); c.fill(); c.restore(); },
  food: (c, s) => { c.fillStyle = '#FFF'; c.beginPath(); c.arc(0, s * .04, s * .3, Math.PI, 0); c.fill(); c.fillRect(-s * .36, s * .06, s * .72, s * .07); },
};
const ICBG = { mail: '#FFFFFF', cal: '#FFFFFF', cart: '#FF7A1A', bank: '#1E8E6E', plane: '#2F6BFF', food: '#E5484D' };
export function dock(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.4)); if (k <= 0) return;
  const icons = p.icons || [], n = icons.length, sz = p.size ?? 150, gap = sz * 0.28, w = n * sz + (n - 1) * gap + sz * 0.6, x = p.x ?? 540, y = p.y ?? 1100;
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(x, y); ctx.scale(lerp(0.7, 1, k), lerp(0.7, 1, k));
  const g = ctx.createLinearGradient(0, -sz * 0.7, 0, sz * 0.7); g.addColorStop(0, '#FFFFFF'); g.addColorStop(1, '#C9D6F5');
  ctx.shadowColor = 'rgba(43,91,215,.18)'; ctx.shadowBlur = 30; ctx.fillStyle = g; rrect(ctx, -w / 2, -sz * 0.72, w, sz * 1.44, sz * 0.72); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.strokeStyle = 'rgba(43,91,215,.45)'; ctx.lineWidth = 2; rrect(ctx, -w / 2, -sz * 0.72, w, sz * 1.44, sz * 0.72); ctx.stroke();
  icons.forEach((ic, i) => {
    const ix = -w / 2 + sz * 0.3 + i * (sz + gap) + sz / 2, ik = back(seg(t, at + 0.1 + i * 0.08, at + 0.4 + i * 0.08)); if (ik <= 0) return;
    const sharp = ic.clickAt != null ? seg(t, ic.clickAt, ic.clickAt + 0.25) : 1, cell = lerp(sz / 6, 1, sharp);
    // draw the icon into an offscreen tile, then blit at low res for the mosaic look
    const tile = tileCanvas(sz), tc = tile.getContext('2d'); tc.clearRect(0, 0, sz, sz); tc.save(); tc.translate(sz / 2, sz / 2);
    const im3 = ic.img ? R.img(ic.img) : null;
    if (im3) { const q = sz * (ic.scale ?? 1.12); tc.drawImage(im3, -q / 2, -q / 2, q, q); }
    else { tc.fillStyle = ICBG[ic.kind] || '#2F6BFF'; tc.beginPath(); tc.roundRect(-sz / 2, -sz / 2, sz, sz, sz * 0.24); tc.fill(); (ICON[ic.kind] || ICON.mail)(tc, sz * 0.9); }
    tc.restore();
    ctx.save(); ctx.translate(ix, 0); ctx.scale(ik, ik); ctx.shadowColor = 'rgba(0,0,0,.15)'; ctx.shadowBlur = 12; ctx.shadowOffsetY = 6;
    if (cell > 1.5) { const m = Math.max(2, Math.round(sz / cell)), small = tileCanvas(m, 'm'); const sc = small.getContext('2d'); sc.clearRect(0, 0, m, m); sc.drawImage(tile, 0, 0, m, m); ctx.imageSmoothingEnabled = false; ctx.drawImage(small, -sz / 2, -sz / 2, sz, sz); ctx.imageSmoothingEnabled = true; }
    else ctx.drawImage(tile, -sz / 2, -sz / 2);
    ctx.restore();
    if (ic.label) text(ctx, ic.label, ix, sz * 0.95, { font: font(S, 'sansSemi', 30), color: '#111' });
  });
  ctx.restore();
}
const TILES = {}; function tileCanvas(n, tag = 't') { const kk = tag + n; if (!TILES[kk]) { const c = document.createElement('canvas'); c.width = c.height = n; TILES[kk] = c; } return TILES[kk]; }

// ---------------------------------------------------------------- gold speech bubble: {x, y, w, h, text, sub, at, tail: [x, y]}
export function bubble(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.35)); if (k <= 0) return;
  const w = p.w ?? 620, h = p.h ?? 200, x = (p.x ?? 492) - w / 2, y = p.y ?? 380;
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(x + w / 2, y + h); ctx.scale(k, k); ctx.translate(-(x + w / 2), -(y + h));
  const g = ctx.createLinearGradient(x, y, x + w, y + h); g.addColorStop(0, '#D9B865'); g.addColorStop(1, '#F3E3B0'); ctx.fillStyle = g;
  ctx.shadowColor = 'rgba(0,0,0,.15)'; ctx.shadowBlur = 20; rrect(ctx, x, y, w, h, 46); ctx.fill();
  const tl = p.tail || [x + w / 2, y + h + 60]; ctx.beginPath(); ctx.moveTo(tl[0] - 40, y + h - 2); ctx.lineTo(tl[0], tl[1]); ctx.lineTo(tl[0] + 40, y + h - 2); ctx.fill(); ctx.shadowColor = 'transparent';
  text(ctx, p.text, x + w / 2, y + h * (p.sub ? 0.55 : 0.64), { font: font(S, 'sansMed', p.size ?? 84), color: BLUE });
  if (p.sub) text(ctx, p.sub, x + w / 2, y + h * 0.84, { font: font(S, p.subRole || 'serif', p.subSize ?? 36), color: p.subColor || '#111' });
  ctx.restore(); R.key(x, y, w, h, p.text, p.sub ? 36 : (p.size ?? 84));
}

// ---------------------------------------------------------------- retro blue computer with a pixel-card carousel
// {x, y, s, at, cards: [{label, icon: 'mail'|'form'|'ticket'|'cart'}], swaps: [t...] (card i shows from swaps[i-1]), sparkle}
const PIX = {
  mail: ['XXXXXXXXXXXX', 'XX........XX', 'X.X......X.X', 'X..X....X..X', 'X...XXXX...X', 'X..........X', 'XXXXXXXXXXXX'],
  form: ['XXXXXXXX..', 'X......X..', 'X.XXXX.X..', 'X......X.X', 'X.XXXX.XX.', 'X.....XX..', 'X.XX.XXX..', 'XXXXXXXX..'],
  ticket: ['XXXXXXXXXXXX', 'X....X.....X', '.X...X....X.', 'X....X.....X', '.X...X....X.', 'X....X.....X', 'XXXXXXXXXXXX'],
  cart: ['X...........', 'XXXXXXXXXXXX', '.X.XX.XX.XX.', '.XXXXXXXXXX.', '..XXXXXXXX..', '..X......X..', '..XX....XX..'],
};
export function crt(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.4)); if (k <= 0) return;
  const s = p.s ?? 1, x = p.x ?? 540, y = p.y ?? 1000;
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(x, y); ctx.scale(s * lerp(0.9, 1, k), s * lerp(0.9, 1, k));
  if (p.sparkle !== false) { ctx.save(); ctx.translate(-330, -330); ctx.rotate(t * 0.3); ctx.fillStyle = '#D9B45A'; ctx.beginPath(); for (let i = 0; i < 8; i++) { const r = i % 2 ? 26 : 120, a = i * Math.PI / 4; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.fill(); ctx.restore(); }
  let g = ctx.createLinearGradient(-340, -330, 340, 330); g.addColorStop(0, '#3E6FE0'); g.addColorStop(1, '#9DB8F2');
  ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20; ctx.fillStyle = g; rrect(ctx, -340, -330, 680, 560, 50); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.fillStyle = '#111'; rrect(ctx, -290, -285, 580, 430, 30); ctx.fill(); ctx.fillStyle = '#F4EEDD'; rrect(ctx, -265, -262, 530, 384, 20); ctx.fill();
  ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(160, 175, 110, 14);                                          // drive slot
  ctx.fillStyle = '#111'; ctx.beginPath(); ctx.moveTo(-200, 230); ctx.lineTo(200, 230); ctx.lineTo(240, 290); ctx.lineTo(-240, 290); ctx.fill();
  g = ctx.createLinearGradient(0, 300, 0, 420); g.addColorStop(0, '#3E6FE0'); g.addColorStop(1, '#2B5BD7'); ctx.fillStyle = g; rrect(ctx, -360, 300, 720, 120, 24); ctx.fill();
  ctx.fillStyle = '#9DB8F2'; for (let r = 0; r < 3; r++) for (let c = 0; c < 12; c++) rrect(ctx, -335 + c * 56, 316 + r * 34, 46, 26, 6), ctx.fill();
  // screen carousel
  const cards = p.cards || [], sw = p.swaps || []; let i = 0; for (let j = 0; j < sw.length; j++) if (t >= sw[j]) i = j + 1; i = Math.min(i, cards.length - 1);
  const sk = sw[i - 1] != null ? eo(seg(t, sw[i - 1], sw[i - 1] + 0.3)) : 1;
  ctx.save(); rrect(ctx, -265, -262, 530, 384, 20); ctx.clip();
  ctx.fillStyle = 'rgba(0,0,0,.05)'; for (let yy = -262; yy < 122; yy += 8) for (let xx = -265; xx < 265; xx += 8) if ((xx + yy) % 16 === 0) ctx.fillRect(xx, yy, 3, 3);
  for (const [ci, off] of [[i, (1 - sk) * 530], [i - 1, -sk * 530]]) {
    const c = cards[ci]; if (!c) continue; ctx.save(); ctx.translate(off, 0);
    const P = PIX[c.icon] || PIX.mail, px = 18, pw = P[0].length * px, phh = P.length * px;
    P.forEach((row, rr) => [...row].forEach((ch, cc) => { if (ch === '.') return; ctx.fillStyle = ch === 'X' ? '#2E8F73' : '#9ED9C4'; ctx.fillRect(-pw / 2 + cc * px, -150 + rr * px, px, px); }));
    ctx.fillStyle = '#D9B45A'; const lw = Math.max(170, c.label.length * 24); rrect(ctx, -lw / 2, -150 + phh + 30, lw, 54, 8); ctx.fill();
    ctx.font = '700 30px "JetBrains Mono", monospace'; ctx.fillStyle = '#111'; ctx.textAlign = 'center'; ctx.fillText(c.label, 0, -150 + phh + 67);
    ctx.restore();
  }
  ctx.fillStyle = '#111'; ctx.font = '800 48px Inter'; ctx.textAlign = 'center'; ctx.fillText('‹', -230, -50); ctx.fillText('›', 230, -50);
  ctx.restore(); ctx.restore();
}

// ---------------------------------------------------------------- teetering stack of blue folders: {x, y (bottom), n, at, s}
export function folders(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const n = p.n ?? 12, x = p.x ?? 260, y = p.y ?? 1500, s = p.s ?? 1;
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  for (let i = 0; i < n; i++) {
    const k = back(seg(t, at + i * 0.04, at + i * 0.04 + 0.3)); if (k <= 0) continue;
    const off = Math.sin(t * 2.4 + i * 0.5) * i * 1.6 + (hash(i, 5) - 0.5) * 40, fy = -i * 92 - (1 - k) * 200;
    ctx.save(); ctx.translate(off, fy); ctx.rotate((hash(i, 6) - 0.5) * 0.12 + Math.sin(t * 2.4 + i) * 0.01 * i);
    const g = ctx.createLinearGradient(0, -80, 0, 0); g.addColorStop(0, '#6FA1F0'); g.addColorStop(1, '#3B74DB');
    ctx.fillStyle = '#2F63C8'; rrect(ctx, -170, -98, 120, 30, 10); ctx.fill(); ctx.fillStyle = g; rrect(ctx, -180, -84, 360, 84, 14); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.fillRect(-170, -78, 340, 8); ctx.restore();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- mint staircase + blue loop line from one pixel sneaker to another
// {x, y (base), at, draw: [t0, t1], s}
const SHOE = ['......XXXX....', '....XXWWWXX...', '...XWWXXWWX...', '..XWWWWWWWXXX.', 'XXWWWXXWWWWWWX', 'XWWWWWWWWWWWWX', 'XXXXXXXXXXXXXX', '.XKKKKKKKKKKX.'];
function shoe(ctx, x, y, px) { SHOE.forEach((r, j) => [...r].forEach((c, i) => { if (c === '.') return; ctx.fillStyle = c === 'X' ? '#111' : c === 'K' ? '#555' : '#F4F4F4'; ctx.fillRect(x + i * px, y + j * px, px + .5, px + .5); })); }
export function stairs(t, p, R) {
  const { ctx } = R, at = p.at ?? 0; if (t < at) return; const x = p.x ?? 330, y = p.y ?? 1500, s = p.s ?? 1;
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  const sw = 150, sh = 120;
  for (let i = 0; i < 4; i++) { const g = ctx.createLinearGradient(0, -sh * (i + 1), 0, 0); g.addColorStop(0, MINT[0]); g.addColorStop(1, MINT[1]); ctx.fillStyle = g; ctx.fillRect(i * sw, -sh * (i + 1), sw, sh * (i + 1)); ctx.fillStyle = 'rgba(255,255,255,.35)'; ctx.fillRect(i * sw, -sh * (i + 1), sw, 8); }
  shoe(ctx, -250, -70, 12);
  // loop path: from the shoe, up, a loop, onto the top step
  const pts = []; for (let i = 0; i <= 120; i++) { const u = i / 120; const bx = lerp(-80, 3.5 * sw, u), by = lerp(-40, -sh * 4 - 30, u * u); const la = u > 0.35 && u < 0.65 ? (u - 0.35) / 0.3 : -1; pts.push(la >= 0 ? [bx + Math.sin(la * TAU) * 120 - 0, by - (1 - Math.cos(la * TAU)) * 150] : [bx, by]); }
  const dk = p.draw ? eio(seg(t, p.draw[0], p.draw[1])) : 1, m = Math.max(2, Math.floor(pts.length * dk));
  const g = ctx.createLinearGradient(-80, 0, 3.5 * sw, 0); g.addColorStop(0, '#3D6BE0'); g.addColorStop(1, '#6A92F0');
  ctx.strokeStyle = g; ctx.lineWidth = 34; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.beginPath(); pts.slice(0, m).forEach(([a, b], i) => i ? ctx.lineTo(a, b) : ctx.moveTo(a, b)); ctx.stroke();
  if (dk >= 1) shoe(ctx, 3.5 * sw - 70, -sh * 4 - 90, 12);
  ctx.restore();
}

// ---------------------------------------------------------------- glossy blue hover chair with a faceless round figure + phone; {x, y, s, at, label}
export function hover(t, p, R) {
  const { ctx } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.4)); if (k <= 0) return; const x = p.x ?? 540, y = (p.y ?? 1100) + Math.sin(t * 2) * 14, s = p.s ?? 1;
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(x, y); ctx.scale(s, s);
  ctx.save(); ctx.filter = 'blur(14px)'; ctx.fillStyle = `rgba(0,0,0,${0.22 - Math.sin(t * 2) * 0.04})`; ctx.beginPath(); ctx.ellipse(0, 330 - Math.sin(t * 2) * 14, 260, 34, 0, 0, TAU); ctx.fill(); ctx.restore();
  // figure: round body, round head (no face), tiny arms
  if (p.mascot) { ctx.save(); ctx.translate(-20, 120); ctx.scale(0.78, 0.78); drawPlush(ctx, t, p); ctx.restore(); }
  else {
  ctx.fillStyle = '#F2B860'; ctx.beginPath(); ctx.ellipse(0, -40, 190, 170, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = '#E8C4A8'; ctx.beginPath(); ctx.arc(0, -250, 86, 0, TAU); ctx.fill();
  ctx.fillStyle = '#111'; ctx.beginPath(); ctx.moveTo(-10, -100); ctx.lineTo(10, -100); ctx.lineTo(16, 20); ctx.lineTo(0, 40); ctx.lineTo(-16, 20); ctx.fill(); }
  // chair (glass)
  let g = ctx.createLinearGradient(-280, 0, 280, 0); g.addColorStop(0, 'rgba(127,168,245,.85)'); g.addColorStop(0.5, 'rgba(190,212,250,.7)'); g.addColorStop(1, 'rgba(90,130,230,.9)');
  ctx.save(); ctx.shadowColor = 'rgba(43,91,215,.35)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20; ctx.fillStyle = g; rrect(ctx, -270, 40, 540, 190, 90); ctx.fill(); ctx.restore();
  const sg = ctx.createLinearGradient(0, 40, 0, 230); sg.addColorStop(0, 'rgba(255,255,255,.55)'); sg.addColorStop(0.35, 'rgba(255,255,255,0)'); sg.addColorStop(1, 'rgba(20,40,120,.25)'); ctx.fillStyle = sg; rrect(ctx, -270, 40, 540, 190, 90); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,.7)'; rrect(ctx, -220, 58, 260, 18, 9); ctx.fill();
  ctx.fillStyle = 'rgba(90,130,230,.9)'; rrect(ctx, 150, -60, 120, 40, 20); ctx.fill();                       // armrest console
  ctx.fillStyle = '#9ED9C4'; rrect(ctx, 180, -100, 70, 44, 8); ctx.fill();                                       // screen
  ctx.restore();
}

// ---------------------------------------------------------------- absurd pattern lock (B&W meme stand-in): {cols, rows, at, path: [[c, r]...], dur}
export function patternlock(t, p, R) {
  const { ctx } = R; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#151515'; ctx.fillRect(0, 0, W, H);
  const C = p.cols ?? 10, Rr = p.rows ?? 13, gx = 90, x0 = 540 - (C - 1) * gx / 2, y0 = 520;
  ctx.fillStyle = '#BDBDBD'; ctx.font = '600 64px Inter'; ctx.textAlign = 'center'; ctx.fillText('11:27', 540, 380);
  for (let i = 0; i < C; i++) for (let j = 0; j < Rr; j++) { ctx.strokeStyle = 'rgba(230,230,230,.8)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(x0 + i * gx, y0 + j * gx, 30, 0, TAU); ctx.stroke(); }
  const P = p.path || [], k = seg(t, p.at ?? 0.1, (p.at ?? 0.1) + (p.dur ?? 2)), m = k * (P.length - 1);
  ctx.strokeStyle = '#FFFFFF'; ctx.lineWidth = 10; ctx.lineJoin = 'round'; ctx.beginPath();
  for (let i = 0; i <= Math.floor(m) && i < P.length; i++) { const [c, r] = P[i]; i ? ctx.lineTo(x0 + c * gx, y0 + r * gx) : ctx.moveTo(x0 + c * gx, y0 + r * gx); }
  const fi = Math.floor(m), fr = m - fi; let fx = x0, fy = y0;
  if (P[fi]) { fx = x0 + P[fi][0] * gx; fy = y0 + P[fi][1] * gx; if (P[fi + 1]) { fx = lerp(fx, x0 + P[fi + 1][0] * gx, fr); fy = lerp(fy, y0 + P[fi + 1][1] * gx, fr); } ctx.lineTo(fx, fy); }
  ctx.stroke();
  ctx.fillStyle = 'rgba(232,196,168,.9)'; ctx.beginPath(); ctx.ellipse(fx + 30, fy + 70, 46, 90, -0.3, 0, TAU); ctx.fill();   // fingertip
  ctx.fillStyle = 'rgba(0,0,0,.16)'; for (let y = 0; y < H; y += 5) ctx.fillRect(0, y, W, 2);
  ctx.restore();
}

// ---------------------------------------------------------------- bank screen inside a phone frame: {x, y, at, name, balance, cash}
export function bankphone(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 0.4)); if (k <= 0) return;
  const pw = 560, ph = 1040, x = (p.x ?? 492) - pw / 2, y = p.y ?? 420;
  ctx.save(); ctx.globalAlpha *= clamp(k);
  let g = ctx.createLinearGradient(0, y + ph, 0, H); g.addColorStop(0, 'rgba(124,200,176,.7)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g;
  ctx.beginPath(); ctx.moveTo(x + 40, y + ph - 40); ctx.lineTo(x + pw - 40, y + ph - 40); ctx.lineTo(x + pw + 160, H); ctx.lineTo(x - 160, H); ctx.fill();
  ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 20; ctx.fillStyle = '#111214'; rrect(ctx, x, y, pw, ph, 80); ctx.fill(); ctx.shadowColor = 'transparent';
  g = ctx.createLinearGradient(0, y, 0, y + ph); g.addColorStop(0, '#AFC6F5'); g.addColorStop(1, '#3E6FE0'); ctx.fillStyle = g; rrect(ctx, x + 16, y + 16, pw - 32, ph - 32, 64); ctx.fill();
  ctx.fillStyle = '#111214'; rrect(ctx, x + pw / 2 - 64, y + 34, 128, 34, 17); ctx.fill();
  ctx.fillStyle = '#9ED9C4'; rrect(ctx, x + 60, y + 130, 300, 64, 32); ctx.fill(); text(ctx, p.name || 'Your Account', x + 210, y + 173, { font: font(S, 'sansSemi', 30), color: '#111' });
  ctx.fillStyle = '#DDF3EA'; rrect(ctx, x + 50, y + 260, pw - 100, 260, 34); ctx.fill();
  text(ctx, 'Balance', x + 90, y + 320, { font: font(S, 'sans', 30), color: '#3A5A50', align: 'left' });
  text(ctx, p.balance || '₹7,00,000', x + 90, y + 400, { font: font(S, 'sansBold', 64), color: '#111', align: 'left' });
  ctx.fillStyle = '#FFF'; rrect(ctx, x + 90, y + 430, 280, 62, 31); ctx.fill(); text(ctx, 'Send or Request', x + 230, y + 471, { font: font(S, 'sansSemi', 28), color: '#111' });
  // pixel card
  const cx = x + 80, cy = y + 600, px = 14; ctx.imageSmoothingEnabled = false;
  for (let i = 0; i < 28; i++) for (let j = 0; j < 17; j++) { ctx.fillStyle = (i + j) % 7 === 0 ? '#2A2A2A' : '#111'; ctx.fillRect(cx + i * px, cy + j * px, px, px); }
  ctx.fillStyle = '#D9B45A'; ctx.fillRect(cx + 3 * px, cy + 5 * px, 4 * px, 3 * px); ctx.fillStyle = '#EEE'; for (let i = 0; i < 4; i++) ctx.fillRect(cx + (4 + i * 5) * px, cy + 12 * px, 4 * px, px);
  ctx.restore();
  if (p.cash != null && t >= p.cash) { const ck = back(seg(t, p.cash, p.cash + 0.35)); for (let i = 0; i < 3; i++) for (let j = 0; j < 5; j++) { ctx.save(); ctx.globalAlpha *= clamp(ck); const bx = 130 + i * 70, by = 1280 - j * 26 - (1 - ck) * 80; ctx.fillStyle = '#2E8F57'; ctx.fillRect(bx, by, 150, 22); ctx.fillStyle = '#7CCB8E'; ctx.fillRect(bx + 6, by + 4, 138, 6); ctx.restore(); } }
}

// ---------------------------------------------------------------- real-photo cut-out (PNG with alpha, from macOS Vision subject lift)
// {src, crop: [sx, sy, sw, sh] (of the PNG), x (centre), y (bottom), h, at, bw, shadow, sway, flip, outline}
export function cutout(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0, k = back(seg(t, at, at + 0.35)); if (k <= 0) return;
  const [sx, sy, sw, sh] = p.crop || [0, 0, im.width, im.height], h = p.h ?? 1000, w = h * sw / sh, x = p.x ?? 540, y = (p.y ?? 1500) + (1 - k) * 80;
  const rot = (p.sway ?? 0) * Math.sin(t * 5) * Math.PI / 180;
  ctx.save(); ctx.globalAlpha *= clamp(k);
  if (p.shadow !== false) { ctx.save(); ctx.filter = 'blur(16px)'; ctx.fillStyle = 'rgba(30,25,15,.30)'; ctx.beginPath(); ctx.ellipse(x, y - 6, w * 0.42, 22, 0, 0, TAU); ctx.fill(); ctx.restore(); }
  ctx.translate(x, y); ctx.rotate(rot); if (p.flip) ctx.scale(-1, 1);
  if (p.outline) { ctx.save(); ctx.filter = `drop-shadow(0 0 0 #fff) drop-shadow(0 0 ${p.outline}px #fff) drop-shadow(0 18px 24px rgba(0,0,0,.28))`; ctx.drawImage(im, sx, sy, sw, sh, -w / 2, -h, w, h); ctx.restore(); }
  ctx.filter = (p.bw ? 'grayscale(1) contrast(1.12) ' : '') + 'drop-shadow(0 16px 22px rgba(0,0,0,.25))';
  ctx.drawImage(im, sx, sy, sw, sh, -w / 2, -h, w, h); ctx.filter = 'none';
  ctx.restore();
}

// ---------------------------------------------------------------- glossy 3D prop (PNG render: Fluent 3D emoji MIT / 3dicons CC0)
// {src, x, y (centre), size, at, bob (px), rot (deg), spin (deg/s), shadow (floor y offset or false), out, pop}
export function icon3d(t, p, R) {
  const { ctx } = R, im = R.img(p.src); if (!im) return; const at = p.at ?? 0; if (t < at) return;
  const k = back(seg(t, at, at + (p.pop ?? 0.4))), ko = p.out != null ? 1 - seg(t, p.out, p.out + 0.2) : 1; if (k <= 0 || ko <= 0) return;
  const sz = (p.size ?? 300) * lerp(0.4, 1, k) * lerp(0.8, 1, ko), x = p.x ?? 540, y0 = p.y ?? 960, bob = (p.bob ?? 10) * Math.sin((t - at) * 2.4 + (p.phase ?? 0)), y = y0 + bob;
  ctx.save(); ctx.globalAlpha *= clamp(k) * ko;
  if (p.shadow !== false) { const sy = y0 + sz * 0.5 + (p.shadow ?? 20); ctx.save(); ctx.filter = 'blur(14px)'; ctx.fillStyle = `rgba(30,30,50,${0.22 - bob * 0.006})`; ctx.beginPath(); ctx.ellipse(x, sy, sz * 0.34 * (1 - bob * 0.01), sz * 0.06, 0, 0, TAU); ctx.fill(); ctx.restore(); }
  ctx.translate(x, y); ctx.rotate(((p.rot ?? 0) + (p.spin ?? 0) * (t - at) + 4 * Math.sin((t - at) * 1.7 + (p.phase ?? 0)) * (p.wobble ?? 0.5)) * Math.PI / 180);
  ctx.drawImage(im, -sz / 2, -sz / 2, sz, sz); ctx.restore();
}

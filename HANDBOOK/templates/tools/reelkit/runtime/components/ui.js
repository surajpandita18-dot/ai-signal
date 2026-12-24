// UI parts: chat bubbles, counter roll, bar chart, progress wire, pill / source line, red corner brackets, blue Figma box,
// white card, image card, footage clip, accent title, inline coloured text.
import { W, H, TAU, clamp, lerp, seg, hash, eo, eio, back, ease, rgba, col, font, circle, line, text, mathText, glowOn, rrect, template } from '../core.js';

// ---------------------------------------------------------------- chat bubbles
// bubbles: [{box: [x, y, w, h], side: "right"|"left", at, fill, stroke, text, textAlign, label, words: [[word, t], ...], size}]
// chips: [{text, chip, chipColor, x, y, at, out, slide}] candidate replies; flash: {box, at} a green ring
export function chat(t, p, R) {
  const { ctx, S } = R;
  for (const b of p.bubbles || []) {
    const k = eo(seg(t, b.at, b.at + (b.dur ?? 0.35))); if (k <= 0) continue;
    const [x, y, w, h] = b.box, right = b.side === 'right';
    ctx.save(); ctx.globalAlpha *= clamp(k * 1.4);
    const s = lerp(0.9, 1, k), cx = right ? x + w : x, cy = y + h; ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy);
    ctx.fillStyle = col(S, b.fill || (right ? 'user' : 'bot')); rrect(ctx, x, y, w, h, b.radius ?? 34); ctx.fill();
    ctx.beginPath();
    if (right) { ctx.moveTo(x + w - 50, y + h - 2); ctx.lineTo(x + w + 6, y + h + 18); ctx.lineTo(x + w - 20, y + h - 30); }
    else { ctx.moveTo(x + 50, y + h - 2); ctx.lineTo(x - 6, y + h + 18); ctx.lineTo(x + 20, y + h - 30); }
    ctx.fill();
    if (b.stroke) { ctx.strokeStyle = col(S, b.stroke); ctx.lineWidth = 2; rrect(ctx, x, y, w, h, b.radius ?? 34); ctx.stroke(); }
    const fs = b.size ?? 52, f = font(S, b.role || 'math', fs);
    if (b.text) text(ctx, b.text, right ? x + w - 40 : x + 36, y + h / 2 + fs * 0.32, { font: f, align: right ? 'right' : 'left', color: col(S, b.color || 'white') });
    ctx.restore();
    if (b.label) text(ctx, b.label, x + 28, y - 14, { font: font(S, b.labelRole || 'math', 28), align: 'left', color: col(S, 'grey'), alpha: k });
    let bx = x + 36;                                     // words typed in at their times (the reply)
    for (const [s2, tw] of b.words || []) {
      const dk = eo(seg(t, tw - 0.02, tw + 0.22)); if (dk <= 0) continue;
      const ww = text(ctx, s2, bx, y + h / 2 + fs * 0.32 - (1 - dk) * 46, { font: f, align: 'left', alpha: dk, color: col(S, 'white') }); bx += ww + 16;
    }
    if (k > 0.5) R.key(x, y, w, h, b.text || b.label || 'bubble', fs);
  }
  for (const c of p.chips || []) {
    const a = seg(t, c.at - 0.1, c.at + 0.25) * (1 - (c.out != null ? seg(t, c.out, c.out + 0.35) : 0)); if (a <= 0) continue;
    const yy = c.y - (c.slide && c.out != null ? seg(t, c.out, c.out + 0.35) * c.slide : 0);
    ctx.save(); ctx.globalAlpha *= a;
    const w = text(ctx, c.text, c.x, yy, { font: font(S, 'math', c.size ?? 32), align: 'left', color: col(S, 'white') });
    const cc = col(S, c.chipColor || 'green'); ctx.fillStyle = cc; rrect(ctx, c.x + w + 14, yy - 30, 66, 40, 20); ctx.fill();
    text(ctx, c.chip, c.x + w + 47, yy - 1, { font: font(S, 'math', 26), color: c.chipText || (c.chipColor === 'green' ? '#0E1A12' : '#FFFFFF') });
    ctx.restore(); R.key(c.x, yy - 32, w + 80, 44, c.text, c.size ?? 32);
  }
  if (p.flash) {
    const fl = seg(t, p.flash.at, p.flash.at + 0.15) - seg(t, p.flash.at + 0.3, p.flash.at + 0.7);
    if (fl > 0) { ctx.save(); ctx.globalAlpha *= fl; const c = col(S, p.flash.color || 'green'); ctx.strokeStyle = c; ctx.lineWidth = 4; glowOn(ctx, c, 24); rrect(ctx, ...p.flash.box, 34); ctx.stroke(); ctx.restore(); }
  }
}

// ---------------------------------------------------------------- counter roll: {x, y, size, from, to, t0, t1, ease, format, color, sub: [..], subSize}
export function counter(t, p, R) {
  const { ctx, S } = R, k = ease(p.ease || 'eo', seg(t, p.t0 ?? 0, p.t1 ?? 1));
  const ints = Number.isInteger(p.from ?? 0) && Number.isInteger(p.to), v = lerp(p.from ?? 0, p.to, k);
  const s = template((p.format || '{v:,}').replace(/\{v\}/g, ints ? '{v:0}' : '{v}'), { v });   // integer ranges count in whole numbers
  const sz = p.size ?? 84, x = p.x ?? 492, y = p.y ?? 930;
  const w = text(ctx, s, x, y, { font: font(S, p.role || 'math', sz), color: col(S, p.color || 'orange'), glow: p.glow ?? 18, align: p.align });
  R.key(x - w / 2, y - sz * 0.75, w, sz * 0.95, 'counter', sz);
  (p.sub || []).forEach((l, j) => { const yy = y + (p.subGap ?? 54) + j * 34; text(ctx, l, x, yy, { font: font(S, p.subRole || 'math', p.subSize ?? 28), color: col(S, 'grey') }); R.key(x - 300, yy - 24, 600, 30, l, p.subSize ?? 28); });
}

// ---------------------------------------------------------------- bar chart: sets swap at their times; the top bar lights at `topAt`
// {x, base, bw, gap, hmax, sets: [{at, grow (s), topAt, bars: [[label, v], ...]}], show: 0..1 (keyed), labelSize}
export function bars(t, p, R) {
  const { ctx, S } = R, show = p.show ?? 1; if (show <= 0) return;
  const sets = p.sets || []; let si = 0; for (let k = 0; k < sets.length; k++) if (t >= sets[k].at) si = k;
  const set = sets[si], grow = si === 0 ? 1 : seg(t, set.at, set.at + (set.grow ?? 0.2));
  const x0 = p.x ?? 120, bw = p.bw ?? 104, gap = p.gap ?? 16, base = p.base ?? 612, hmax = p.hmax ?? 112;
  set.bars.forEach(([s, v], j) => {
    const x = x0 + j * (bw + gap), h = hmax * v * grow * show, top = j === 0 && set.topAt != null && t >= set.topAt;
    ctx.save(); ctx.globalAlpha *= show; const c = col(S, p.color || 'blue'); ctx.fillStyle = top ? c : rgba(c, 0.45); if (top) glowOn(ctx, c, 22);
    ctx.fillRect(x, base - h, bw, h); ctx.restore();
    text(ctx, s, x + bw / 2, base + 34, { font: font(S, 'math', p.labelSize ?? 30), color: top ? col(S, 'white') : col(S, 'grey'), alpha: show });
  });
  R.key(x0, base - hmax, set.bars.length * (bw + gap) - gap, hmax + 40, 'bars', p.labelSize ?? 30);
}

// ---------------------------------------------------------------- progress wire: n steps from frame 0 to the seam
// {n, y, x0, x1, sweep: [t0, t1], lit: [t per node], last: {bubble: true, halves: [tL, tR], labels: [..], glint}, race: {from, home: [t0, t1]}, drain: t}
let RACE = null;
export function progress(t, p, R) {
  const { ctx, S } = R, n = p.n ?? 7, y = p.y ?? 1050, x0 = p.x0 ?? 140, x1 = p.x1 ?? 860, PX = k => x0 + k * (x1 - x0) / (n - 1);
  const orange = col(S, p.color || 'orange'), blue = col(S, 'blue'), grey = col(S, 'grey'), bg = col(S, 'bg');
  const sweep = seg(t, p.sweep[0], p.sweep[1]), drain = p.drain ?? 1e9, drainK = seg(t, drain, drain + 0.4);
  const lit = p.lit || [], wireA = t >= drain ? lerp(1, 0.3, drainK) : 1;
  line(ctx, x0, y, x1, y, 3, orange, 0.3);
  if (sweep > 0 && t < R.dur - 1e-4) { const xe = lerp(x0, x1, eio(sweep)); if (wireA > 0.3) line(ctx, x0, y, xe, y, 3, orange, (wireA - 0.3) / 0.7); }
  const fsz = font(S, 'math', 28);
  for (let k = 0; k < n; k++) {
    const x = PX(k), drained = drainK >= 1 - k / n - 1e-6 && t >= drain, ringA = 0.3 + 0.7 * clamp(sweep * n - k);
    const isLast = k === n - 1 && p.last;
    if (!isLast) {
      const fk = lit[k] != null ? (drained ? 0 : eo(seg(t, lit[k], lit[k] + 0.25))) : 0;
      circle(ctx, x, y, 14, { fill: bg, line: grey, lw: 2.5, glow: 0, alpha: ringA * (t >= drain ? lerp(1, 0.3 / Math.max(0.3, ringA), drainK) : 1) });
      if (fk > 0) circle(ctx, x, y, 14 * fk, { fill: blue, glowFill: 24 });
      text(ctx, String(k + 1), x, y + 44, { font: fsz, color: grey, alpha: clamp(ringA + 0.2) });
    } else {
      const L = p.last, [hl, hr] = L.halves || [1e9, 1e9];
      const fl = drained ? 0 : eo(seg(t, hl, hl + 0.25)), fr = drained ? 0 : eo(seg(t, hr, hr + 0.25));
      const glint = seg(t, p.sweep[1] - 0.05, p.sweep[1] + 0.1) - seg(t, p.sweep[1] + 0.15, p.sweep[1] + 0.4);
      ctx.save(); ctx.globalAlpha *= ringA;
      const bx = x - 20, by = y - 14, bw = 40, bh = 28;
      ctx.save(); rrect(ctx, bx, by, bw, bh, 9); ctx.clip();
      if (fl > 0) { glowOn(ctx, blue); ctx.fillStyle = blue; ctx.fillRect(bx, by, bw / 2 * fl, bh); }
      if (fr > 0) { glowOn(ctx, blue); ctx.fillStyle = blue; ctx.fillRect(bx + bw / 2, by, bw / 2 * fr, bh); }
      ctx.restore();
      ctx.strokeStyle = glint > 0 ? '#FFFFFF' : grey; ctx.lineWidth = 2.5; if (glint > 0) glowOn(ctx, '#FFFFFF', 24 * glint);
      rrect(ctx, bx, by, bw, bh, 9); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bx + 10, by + bh); ctx.lineTo(bx + 6, by + bh + 9); ctx.lineTo(bx + 18, by + bh); ctx.stroke();
      ctx.restore();
      (L.labels || []).forEach((s, j) => text(ctx, s, L.labelX ?? 888, y + 42 + j * 32, { font: fsz, color: grey, align: 'right', alpha: clamp(ringA + 0.2) }));
    }
  }
  R.key(x0 - 16, y - 16, x1 - x0 + 32, 70, 'progress', 28);
  const rc = p.race;
  if (rc && t >= rc.from && t < drain + 0.4) {
    if (!RACE) { RACE = []; for (let k = 0; k < 900; k++) RACE.push({ ph: hash(k, 1), sp: 0.35 + hash(k, 2) * 0.9, dy: (hash(k, 3) - 0.5) * 16, r: 1.6 + hash(k, 4) * 2.2 }); }
    const born = seg(t, rc.from, rc.from + 0.5), home = seg(t, rc.home[0], rc.home[1]);
    ctx.save(); ctx.fillStyle = blue; glowOn(ctx, blue, 10);
    for (let k = 0; k < RACE.length; k++) {
      const d = RACE[k]; if (hash(k, 9) > born) continue;
      const u = (d.ph + (t - rc.from) * d.sp) % 2, xr = u < 1 ? u : 2 - u;
      const hk = clamp(home * 1.6 - hash(k, 5) * 0.6); if (hk >= 1) continue;
      const x = lerp(lerp(x0, x1, xr), x0, eio(hk));
      ctx.globalAlpha = 0.75 * (1 - hk * 0.6); ctx.beginPath(); ctx.arc(x, y + d.dy * (1 - hk), d.r, 0, TAU); ctx.fill();
    }
    ctx.restore();
    if (1 - drainK > 0) for (let k = 0; k < n - 1; k++) { if (drainK >= 1 - k / n) continue; circle(ctx, PX(k), y, 14, { fill: blue, glowFill: 30 }); }
  }
}

// ---------------------------------------------------------------- pill and source line
// pill: {text, x, y, align: left|center, fill, color, role, px, at (pop in), maxW}
// strip use (digital-prison): {typeCps: chars per second (types on), pop: false (no scale-in, fade only), caps: true, radius: 4}
export function pill(t, p, R) {
  const { ctx, S } = R, k = p.at != null ? eo(seg(t, p.at, p.at + (p.pop === false ? 5 : 8) / 30)) : 1; if (k <= 0) return;
  const full = p.caps ? String(p.text).toUpperCase() : String(p.text), shown = p.typeCps ? full.slice(0, Math.floor(clamp((t - (p.at ?? 0)) * p.typeCps, 0, full.length))) : full;
  ctx.save();
  let px = p.px || 34; const role = p.role || 'pill';
  ctx.font = font(S, role, px); ctx.letterSpacing = p.letterSpacing || '1px';
  while (ctx.measureText(full).width + 56 > (p.maxW || 792) && px > (p.minPx ?? 20)) { px -= 1; ctx.font = font(S, role, px); }
  const w = ctx.measureText(full).width + 56, h = px * 1.9, cx = p.align === 'center' ? p.x - w / 2 : p.x;
  if (p.pop !== false) { ctx.translate(cx + w / 2, p.y + h / 2); ctx.scale(0.7 + 0.3 * k, 0.7 + 0.3 * k); ctx.translate(-(cx + w / 2), -(p.y + h / 2)); }
  ctx.globalAlpha *= clamp(k * 1.5);
  ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 5;
  ctx.fillStyle = col(S, p.fill || 'pill', '#0A0A0A'); rrect(ctx, cx, p.y, w, h, p.radius ?? h / 2); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.fillStyle = col(S, p.color || 'pillText', '#FFFFFF'); ctx.textBaseline = 'middle'; ctx.fillText(shown, cx + 28, p.y + h / 2 + 1);
  ctx.restore(); R.key(cx, p.y, w, h, full, px);
}
export function source(t, p, R) {
  const { ctx, S } = R, sz = p.size ?? 28, w = text(ctx, p.text, p.x ?? 492, p.y, { font: font(S, p.role || 'sans', sz), color: col(S, p.color || 'grey'), align: p.align || 'center' });
  const x = (p.align || 'center') === 'center' ? (p.x ?? 492) - w / 2 : p.align === 'right' ? p.x - w : p.x; R.key(x, p.y - sz * 0.8, w, sz, p.text, sz);
}

// ---------------------------------------------------------------- red corner brackets (snap between targets with expo-out over 8 f, 1.06 -> 1 settle)
// {targets: [{at, box: [x, y, w, h]}], color, arm, lw, pad}
export function brackets(t, p, R) {
  const { ctx, S } = R, T = p.targets || []; if (!T.length || t < T[0].at) return;
  let i = 0; for (let k = 0; k < T.length; k++) if (t >= T[k].at) i = k;
  const cur = T[i].box, prv = i > 0 ? T[i - 1].box : cur, k = i > 0 ? ease('expo', seg(t, T[i].at, T[i].at + 8 / 30)) : eo(seg(t, T[0].at, T[0].at + 6 / 30));
  const settle = 1 + 0.06 * (1 - seg(t, T[i].at + 8 / 30, T[i].at + 12 / 30)) * (i > 0 || k >= 1 ? 1 : 0);
  const b = cur.map((v, j) => lerp(prv[j], v, k)), pad = p.pad ?? 28, arm = p.arm ?? 40;
  const cx = b[0] + b[2] / 2, cy = b[1] + b[3] / 2, hw = (b[2] / 2 + pad) * settle, hh = (b[3] / 2 + pad) * settle;
  ctx.save(); ctx.strokeStyle = col(S, p.color || 'red'); ctx.lineWidth = p.lw ?? 5; ctx.lineCap = 'square';
  ctx.globalAlpha *= i === 0 ? clamp(k * 1.5) : 1;
  for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
    const x = cx + sx * hw, y = cy + sy * hh; ctx.beginPath(); ctx.moveTo(x - sx * arm, y); ctx.lineTo(x, y); ctx.lineTo(x, y - sy * arm); ctx.stroke();
  }
  ctx.restore(); R.key(cx - hw, cy - hh, 2 * hw, 2 * hh, 'brackets');
}
// ---------------------------------------------------------------- blue Figma-style box: stroke + 16% fill + two square handles + optional tab label; draws in from the left over 5 f
export function figmaBox(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = eo(seg(t, at, at + 5 / 30)); if (k <= 0) return;
  const [x, y, w, h] = p.box, c = col(S, p.color || 'boxBlue', '#316DF0'), ww = w * k;
  ctx.save(); ctx.fillStyle = rgba(c, 0.16); rrect(ctx, x, y, ww, h, 3); ctx.fill();
  ctx.strokeStyle = c; ctx.lineWidth = 2; rrect(ctx, x, y, ww, h, 3); ctx.stroke();
  if (k >= 1) for (const [hx, hy] of [[x, y], [x + w, y + h]]) { ctx.fillStyle = '#FFFFFF'; ctx.fillRect(hx - 3.5, hy - 3.5, 7, 7); ctx.strokeRect(hx - 3.5, hy - 3.5, 7, 7); }
  const lp = p.labelSize ?? 28;   // the tag stays legible on a phone (guard minimum 28 px)
  if (p.label) { ctx.font = font(S, 'sansSemi', lp); const lw = ctx.measureText(p.label).width + 18; ctx.fillStyle = c; rrect(ctx, x, y - lp - 14, lw, lp + 10, 4); ctx.fill(); ctx.fillStyle = '#FFFFFF'; ctx.textBaseline = 'middle'; ctx.fillText(p.label, x + 9, y - lp / 2 - 9); }
  ctx.restore(); R.key(x, y - (p.label ? lp + 14 : 0), w, h + (p.label ? lp + 14 : 0), p.label || 'box', p.label ? lp : 0);
}
// ---------------------------------------------------------------- white UI card (studio-pale): {box, title, sub, at, icon: {text, color, bg}}
export function card(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = back(seg(t, at, at + 8 / 30)); if (k <= 0) return;
  const [x, y, w, h] = p.box, s = lerp(0.96, 1, k);
  ctx.save(); ctx.globalAlpha *= clamp(k); ctx.translate(x + w / 2, y + h / 2); ctx.scale(s, s); ctx.translate(-(x + w / 2), -(y + h / 2));
  ctx.shadowColor = 'rgba(0,0,0,.09)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 10; ctx.fillStyle = col(S, p.fill || 'card', '#F7F7F2'); rrect(ctx, x, y, w, h, 18); ctx.fill();
  ctx.shadowColor = 'transparent'; ctx.strokeStyle = 'rgba(0,0,0,.05)'; ctx.lineWidth = 1; rrect(ctx, x, y, w, h, 18); ctx.stroke();
  let tx = x + 28;
  if (p.icon) { ctx.fillStyle = col(S, p.icon.bg || 'iconBg', '#F3E3DE'); rrect(ctx, x + 24, y + h / 2 - 22, 44, 44, 10); ctx.fill(); text(ctx, p.icon.text || '●', x + 46, y + h / 2 + 9, { font: font(S, 'sansBold', 24), color: col(S, p.icon.color || 'red') }); tx = x + 84; }
  if (p.title) text(ctx, p.title, tx, y + (p.sub ? h / 2 - 4 : h / 2 + 11), { font: font(S, 'sansSemi', 30), align: 'left', color: col(S, 'ink', '#111') });
  if (p.sub) text(ctx, p.sub, tx, y + h / 2 + 30, { font: font(S, 'sansMed', p.subSize ?? 28), align: 'left', color: col(S, 'sub', '#7A7A72') });
  ctx.restore(); R.key(x, y, w, h, p.title || 'card', p.sub ? (p.subSize ?? 28) : 30);
}
// ---------------------------------------------------------------- image card: {src | media, box, at, radius, shadow, caption, kb: {from:{s,x,y}, to:{s,x,y}}, border}
export function imageCard(t, p, R) {
  const { ctx, S } = R, at = p.at ?? 0, k = eo(seg(t, at, at + 8 / 30)); if (k <= 0) return;
  const im = p.media ? R.frame(p.media, (p.trim || 0) + Math.max(0, t - at)) : R.img(p.src); const [x, y, w, h] = p.box;
  ctx.save(); ctx.globalAlpha *= k; const s = lerp(0.94, 1, k); ctx.translate(x + w / 2, y + h / 2); ctx.scale(s, s); ctx.translate(-(x + w / 2), -(y + h / 2));
  if (p.shadow !== false) { ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12; ctx.fillStyle = '#000'; rrect(ctx, x, y, w, h, p.radius ?? 18); ctx.fill(); ctx.shadowColor = 'transparent'; }
  ctx.save(); rrect(ctx, x, y, w, h, p.radius ?? 18); ctx.clip();
  if (im) {
    const kb = p.kb || {}, u = seg(t, at, R.scene.t1 - R.scene.t0), f = kb.from || {}, e = kb.to || {};
    const sc = lerp(f.s ?? 1, e.s ?? 1.04, u), fx = lerp(f.x ?? 0.5, e.x ?? 0.5, u), fy = lerp(f.y ?? 0.5, e.y ?? 0.5, u);
    const base = Math.max(w / im.width, h / im.height) * sc, dw = im.width * base, dh = im.height * base;
    ctx.drawImage(im, clamp(x + w / 2 - fx * dw, x + w - dw, x), clamp(y + h / 2 - fy * dh, y + h - dh, y), dw, dh);
  }
  ctx.restore();
  if (p.border) { ctx.strokeStyle = col(S, p.border); ctx.lineWidth = 3; rrect(ctx, x, y, w, h, p.radius ?? 18); ctx.stroke(); }
  ctx.restore();
  if (p.caption) text(ctx, p.caption, x + w / 2, y + h + 40, { font: font(S, 'sans', 26), color: col(S, 'grey'), alpha: k });
  R.key(x, y, w, h + (p.caption ? 50 : 0), p.src || p.media || 'image', p.caption ? 26 : 0);
}
// ---------------------------------------------------------------- footage: a trimmed mp4 (frames extracted by the build), cross-fades in/out
// {media, box (default full frame), at, until, xfade, trim (s into the clip), rate, kb, dim, radius}
export function footage(t, p, R) {
  const at = p.at ?? 0, until = p.until ?? (R.scene.t1 - R.scene.t0), xf = p.xfade ?? 0.3;
  const a = Math.min(xf > 0 ? seg(t, at - xf / 2, at + xf / 2) : (t >= at ? 1 : 0), xf > 0 ? 1 - seg(t, until - xf / 2, until + xf / 2) : (t < until ? 1 : 0));
  if (a <= 0) return;
  const im = R.frame(p.media, (p.trim || 0) + Math.max(0, t - at) * (p.rate || 1)); if (!im) return;
  const { ctx } = R, box = p.box || [0, 0, W, H], kb = p.kb || { from: { s: 1 }, to: { s: 1.04 } }, u = seg(t, at, until);
  const sc = lerp(kb.from?.s ?? 1, kb.to?.s ?? 1.04, u), fx = lerp(kb.from?.x ?? 0.5, kb.to?.x ?? 0.5, u), fy = lerp(kb.from?.y ?? 0.5, kb.to?.y ?? 0.5, u);
  const base = Math.max(box[2] / im.width, box[3] / im.height) * sc, dw = im.width * base, dh = im.height * base;
  ctx.save(); ctx.globalAlpha *= a; ctx.beginPath(); ctx.roundRect(box[0], box[1], box[2], box[3], p.radius || 0); ctx.clip();
  ctx.drawImage(im, clamp(box[0] + box[2] / 2 - fx * dw, box[0] + box[2] - dw, box[0]), clamp(box[1] + box[3] / 2 - fy * dh, box[1] + box[3] - dh, box[1]), dw, dh);
  if (p.dim) { ctx.fillStyle = `rgba(0,0,0,${p.dim})`; ctx.fillRect(...box); }
  ctx.restore();
}
// ---------------------------------------------------------------- accent title (robot-noir): "Follow a *lost* robot?" with the *word* in the accent colour
// {text, x, y, px, maxW, plate, at (rise in over 10 f), align}
// headline use (digital-prison): mark: "underline" puts a short red bar (ulW x ulH, slides in over 8 f) under the *word*
// instead of colouring it; pop: true scales 1.06 -> 1 over 6 f instead of rising; caps: true.
export function title(t, p, R) {
  const { ctx, S } = R, k = p.at != null ? eo(seg(t, p.at, p.at + (p.pop ? 6 : 10) / 30)) : 1; if (k <= 0) return;
  if (p.caps) p = { ...p, text: String(p.text).toUpperCase() };
  const toks = String(p.text).split(' ').map(w => ({ w: w.replace(/\*/g, ''), acc: /\*/.test(w) }));
  const maxW = p.maxW ?? 816, role = p.role || 'title';
  let size = p.px ?? 108, lines;
  const wrap = (sz, ml) => {
    ctx.font = font(S, role, sz); ctx.letterSpacing = p.letterSpacing || '-2px'; const sp = ctx.measureText(' ').width; let L = [[]], cur = 0;
    for (const tk of toks) { const w = ctx.measureText(tk.w).width; if (cur > 0 && cur + sp + w > maxW) { L.push([]); cur = 0; } L[L.length - 1].push(tk); cur += (cur > 0 ? sp : 0) + w; }
    if (L.length === 2 && p.balance !== false) {     // two lines: break where the longer line is shortest (no one-word orphan)
      let best = null; const ww = toks.map(tk => ctx.measureText(tk.w).width);
      for (let b = 1; b < toks.length; b++) { const a = ww.slice(0, b).reduce((x, y) => x + y + sp, -sp), c = ww.slice(b).reduce((x, y) => x + y + sp, -sp), m = Math.max(a, c); if (m <= maxW && (!best || m < best.m)) best = { b, m }; }
      if (best) L = [toks.slice(0, best.b), toks.slice(best.b)];
    }
    return L;
  };
  // fit1: try one line first, shrinking down to fit1 px; otherwise wrap (balanced) at the full size
  if (p.fit1) { for (let sz = size; sz >= p.fit1; sz -= 2) { const L = wrap(sz, 1); if (L.length === 1) { lines = L; size = sz; break; } } }
  if (!lines) for (; size >= 56; size -= 4) { lines = wrap(size); if (lines.length <= (p.maxLines ?? 2)) break; }
  ctx.save(); ctx.font = font(S, role, size); ctx.letterSpacing = p.letterSpacing || '-2px'; const sp = ctx.measureText(' ').width, lh = size * (p.lh ?? 1.02), dy = p.pop ? 0 : (1 - k) * 34;
  if (p.pop) { const sc = lerp(1.06, 1, k), pcx = p.align === 'center' ? (p.cx ?? 492) : (p.x ?? 64); ctx.translate(pcx, p.y); ctx.scale(sc, sc); ctx.translate(-pcx, -p.y); }
  const UL = p.mark === 'underline';
  const wid = Math.max(...lines.map(l => l.reduce((a, tk) => a + ctx.measureText(tk.w).width, 0) + sp * (l.length - 1)));
  const x0 = p.x ?? 64;
  if (p.plate) { ctx.save(); ctx.globalAlpha *= 0.8 * clamp(k * 1.3); ctx.fillStyle = col(S, p.plate === true ? 'n0' : p.plate); rrect(ctx, x0 - 24, p.y + size * 0.09 - 24 + dy, wid + 48, (lines.length - 1) * lh + size * 0.75 + 48, 22); ctx.fill(); ctx.restore(); }
  ctx.shadowColor = 'rgba(0,0,0,.42)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8; ctx.globalAlpha *= clamp(k * 1.3);
  lines.forEach((ln, j) => {
    let x = p.align === 'center' ? (p.cx ?? 492) - (ln.reduce((a, tk) => a + ctx.measureText(tk.w).width, 0) + sp * (ln.length - 1)) / 2 : x0;
    const yy = p.y + size * 0.82 + j * lh + dy;
    for (const tk of ln) {
      const tw = ctx.measureText(tk.w).width;
      ctx.fillStyle = tk.acc && !UL ? col(S, 'accent', '#FFD23F') : col(S, p.color || 'title', '#FFFFFF'); ctx.fillText(tk.w, x, yy);
      if (tk.acc && UL) {
        const uk = eo(seg(t, (p.at ?? 0) + 3 / 30, (p.at ?? 0) + 11 / 30)), uw = Math.min(tw, p.ulW ?? Math.max(56, Math.min(tw * 0.8, 110)));
        ctx.save(); ctx.shadowColor = 'transparent'; ctx.fillStyle = col(S, p.ulColor || 'red', '#D7261E'); ctx.fillRect(x + (tw - uw) / 2, yy + size * 0.12, uw * uk, p.ulH ?? 5); ctx.restore();
      }
      x += tw + sp;
    }
  });
  ctx.restore(); R.key(p.align === 'center' ? (p.cx ?? 492) - wid / 2 : x0, p.y, wid, lines.length * lh, p.text, size);
}
// inline coloured parts on one line: {parts: [[text, colour], ...], x (centre), y, size, role, glow}
export function textParts(t, p, R) {
  const { ctx, S } = R, f = font(S, p.role || 'math', p.size ?? 150); ctx.save(); ctx.font = f;
  const ws = p.parts.map(q => ctx.measureText(q[0]).width), tw = ws.reduce((a, b) => a + b, 0); ctx.restore();
  let x = (p.x ?? 492) - tw / 2;
  p.parts.forEach(([s, c], k) => { text(ctx, s, x, p.y, { font: f, align: 'left', color: col(S, c), glow: p.glow ?? 22 }); x += ws[k]; });
  R.key((p.x ?? 492) - tw / 2, p.y - (p.size ?? 150) * 0.75, tw, (p.size ?? 150) * 0.95, 'title', p.size ?? 150);
}
// plain text: {text, x, y, size, role, color, align, glow}
export function label(t, p, R) {
  const { ctx, S } = R, sz = p.size ?? 44, w = text(ctx, p.text, p.x ?? 492, p.y, { font: font(S, p.role || 'math', sz), color: col(S, p.color || 'white'), align: p.align || 'center', glow: p.glow });
  const x = (p.align || 'center') === 'center' ? (p.x ?? 492) - w / 2 : p.align === 'right' ? p.x - w : p.x; R.key(x, p.y - sz * 0.75, w, sz * 0.95, p.text, sz);
}
export function mathLabel(t, p, R) {
  const { ctx, S } = R, L = mathText(ctx, S, p.tex, p.x, p.y, p.size ?? 76, { align: p.align, color: col(S, p.color || 'white'), glow: p.glow ?? 12, maxW: p.maxW });
  R.key(L.x0, p.y - L.a, L.w, L.a + L.d, p.tex, L.sz);
}

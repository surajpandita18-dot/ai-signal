// Word-timed captions from the voice (R.lines, absolute times).
// mode "chunk": 1-3 words pop in together (graduate_ml serif, robot-noir Inter Black + stroke); never splits a no-break pair.
// mode "build": word by word, each word blurs in (8 -> 0 px, y +8 -> 0, 6 f) and stays until the card clears (studio-pale).
// Emphasis comes from lines.json markup: *word* = serif italic, **word** = bold, [word] = blue Figma box; `keys` adds accent words.
import { clamp, lerp, seg, eo, col, font, rgba, rrect } from '../core.js';
import { SANS, SERIF } from './fontkit.js';

const norm = w => String(w).toLowerCase().replace(/[^a-z0-9'\-]/g, '').replace(/’/g, "'");
const DEF_FN = ['a', 'the', 'to', 'of', 'and', 'it', 'you', 'with', 'in', 'at', 'each', 'then', 'now', 'but', 'how', 'do', 'that', 'this', 'for', 'about', "it's", 'what', 'is', 'on', 'or', 'into'];
const CACHE = new WeakMap();
export function chunks(ctx, R, p) {
  let c = CACHE.get(p.__src || p); if (c) return c;
  const FN = new Set(p.fn || DEF_FN), PAIRS = (p.pairs || []).map(q => q.map(norm)), KEY = new Set((p.keys || []).map(norm));
  const out = []; ctx.save(); ctx.font = font(R.S, p.role || 'caption', p.size ?? 52);
  const gap = ctx.measureText(' ').width + (p.gapExtra ?? 0), maxN = p.maxWords ?? 3;
  for (const l of R.lines) {
    if ((p.skip || []).includes(l.id)) continue;
    const ws = l.words, n = ws.length, tok = ws.map(w => norm(w.w)); if (!n) continue;
    const noBreak = new Set();
    for (let j = 0; j < n; j++) for (const q of PAIRS) if (q.length > 1 && q.every((x, k) => tok[j + k] === x)) for (let k = 0; k < q.length - 1; k++) noBreak.add(j + k);
    const forced = j => /[.,?!:;]$/.test(ws[j].w);
    const cost = (a, b) => {
      const len = b - a; if (len > maxN && !(len === n && n <= maxN + 1 && p.allowWhole)) return Infinity;
      for (let j = a; j < b - 1; j++) if (forced(j)) return Infinity;
      if (b < n && noBreak.has(b - 1)) return Infinity;
      const wpx = ws.slice(a, b).reduce((s, w) => s + ctx.measureText(w.w).width, 0) + gap * (len - 1);
      if (wpx > (p.maxPx ?? 760) && len > 1) return Infinity;
      let c = 1;
      if (len === 1) c += KEY.has(tok[a]) || forced(a) ? 0.4 : 1.6;
      if (FN.has(tok[b - 1]) && !forced(b - 1)) c += 2.5;
      if (len === 3) c += 0.15;
      return c;
    };
    const best = Array(n + 1).fill(Infinity), from = Array(n + 1).fill(-1); best[0] = 0;
    for (let b = 1; b <= n; b++) for (let a = Math.max(0, b - maxN - 1); a < b; a++) { const v = best[a] + cost(a, b); if (v < best[b]) { best[b] = v; from[b] = a; } }
    const cuts = []; for (let b = n; b > 0; b = from[b]) cuts.unshift([from[b], b]);
    for (const [a, b] of cuts) out.push({ words: ws.slice(a, b), t0: ws[a].t0 });
  }
  ctx.restore();
  out.forEach((c, i) => { const nx = out[i + 1], last = c.words[c.words.length - 1].t1; c.t1 = nx ? Math.min(nx.t0, last + (p.hold ?? 0.45)) : last + 0.4; });
  c = { list: out, KEY }; CACHE.set(p.__src || p, c); return c;
}
// cards for build mode: one line = one card, split at , . ? ! when longer than maxWords (13)
function cards(R, p) {
  let c = CACHE.get(p.__src || p); if (c) return c;
  const out = [];
  for (const l of R.lines) {
    if ((p.skip || []).includes(l.id)) continue;
    let cur = [];
    const flush = () => { if (cur.length) out.push({ words: cur, t0: cur[0].t0 }); cur = []; };
    l.words.forEach((w, j) => {
      cur.push(w);
      const rest = l.words.length - j - 1;
      if (/[.,?!:;]$/.test(w.w) && rest > 0 && (l.words.length > (p.maxWords ?? 13)) && cur.length >= 3) flush();
    });
    flush();
  }
  out.forEach((c, i) => { const nx = out[i + 1]; c.t1 = nx ? nx.t0 : c.words[c.words.length - 1].t1 + 0.6; });
  c = { list: out }; CACHE.set(p.__src || p, c); return c;
}

export function captions(t, p, R) {
  p = p.mode === 'glow' ? { ...(R.S.captionsGlow || {}), ...p } : { ...(R.S.captions || {}), ...p };   // style defaults (mode, role, size, y...), the timeline wins; glow mode reads style.captionsGlow only
  const { ctx, S } = R, T = R.abs;
  if (p.until != null && t >= p.until) return;
  if (p.from != null && t < p.from) return;
  return (p.mode === 'build' ? build : p.mode === 'glow' ? glow : chunk)(T, p, R);
}
function chunk(T, p, R) {
  const { ctx, S } = R, { list, KEY } = chunks(ctx, R, p);
  const ch = list.find(c => T >= c.t0 - 0.04 && T < c.t1); if (!ch) return;
  const sz = p.size ?? 52, x = p.x ?? 492, y = p.y ?? 1170, f = font(S, p.role || 'caption', sz);
  ctx.save(); ctx.font = f; ctx.textBaseline = 'alphabetic';
  if (p.letterSpacing) ctx.letterSpacing = p.letterSpacing;
  const words = ch.words.map(w => (p.replace && p.replace[norm(w.w)]) || w.w), gap = ctx.measureText(' ').width + (p.gapExtra ?? 0);
  const wsum = words.reduce((a, w) => a + ctx.measureText(w).width, 0) + gap * (words.length - 1);
  const pop = eo(seg(T, ch.t0 - 0.04, ch.t0 + 4 / 30));
  if (p.pop === 'scale') { ctx.translate(x, y); ctx.scale(0.94 + 0.06 * pop, 0.94 + 0.06 * pop); ctx.translate(-x, -y); ctx.globalAlpha *= 1; }
  else ctx.globalAlpha *= 0.4 + 0.6 * pop;
  const yy = y + (p.pop === 'scale' ? 0 : (1 - pop) * 6);
  let cx = x - wsum / 2;
  words.forEach((w, j) => {
    const src = ch.words[j], key = KEY.has(norm(src.w)) || src.em === 'b' || src.em === 'i' || src.em === 'box';
    ctx.save();
    ctx.shadowColor = p.shadow?.color || 'rgba(0,0,0,.5)'; ctx.shadowBlur = p.shadow?.blur ?? 8; ctx.shadowOffsetY = p.shadow?.y ?? 3;
    if (p.stroke) { ctx.lineJoin = 'round'; ctx.lineWidth = p.stroke.w ?? 7; ctx.strokeStyle = p.stroke.color || '#000'; ctx.strokeText(w, cx, yy); ctx.shadowColor = 'transparent'; }
    // activeColor (r29 karaoke look): the word being spoken right now is drawn in this colour (from its t0 to the next word's t0)
    const nxt = ch.words[j + 1], live = p.activeColor && T >= src.t0 - 0.03 && T < (nxt ? nxt.t0 - 0.03 : ch.t1);
    ctx.fillStyle = live ? col(S, p.activeColor) : key && p.keyColor ? col(S, p.keyColor) : col(S, p.color || 'white'); ctx.fillText(w, cx, yy); ctx.restore();
    cx += ctx.measureText(w).width + gap;
  });
  ctx.restore();
  R.key(x - wsum / 2, y - sz * 0.8, wsum, sz * 1.05, 'caption: ' + words.join(' '), sz);
}
function build(T, p, R) {
  const { ctx, S } = R, { list } = cards(R, p);
  const cd = list.find(c => T >= c.t0 - 0.04 && T < c.t1 + 4 / 30); if (!cd) return;
  const clear = 1 - seg(T, cd.t1, cd.t1 + 4 / 30);
  const sz = p.size ?? 58, ssz = p.serifSize ?? 70, maxW = p.maxW ?? 760, x = p.x ?? 492;
  const fontOf = w => w.em === 'i' ? font(S, p.serifRole || 'serif', ssz) : w.em === 'b' || w.em === 'box' ? font(S, p.keyRole || 'sansBold', sz) : font(S, p.role || 'sans', sz);
  const colOf = w => w.em ? col(S, p.keyColor || 'ink') : col(S, p.color || 'filler');
  ctx.save();
  const sp = (ctx.font = font(S, p.role || 'sans', sz), ctx.measureText(' ').width);
  const M = cd.words.map(w => { ctx.font = fontOf(w); return ctx.measureText(w.w).width; });
  const rows = [[]]; let cur = 0;
  cd.words.forEach((w, j) => { if (cur > 0 && cur + sp + M[j] > maxW) { rows.push([]); cur = 0; } rows[rows.length - 1].push(j); cur += (cur > 0 ? sp : 0) + M[j]; });
  const ys = rows.length === 1 ? [p.y ?? 330] : (p.y2 || [300, 382]).slice(0, rows.length);
  rows.forEach((row, r) => {
    const rw = row.reduce((a, j) => a + M[j], 0) + sp * (row.length - 1); let cx = x - rw / 2; const y = ys[r] ?? ys[ys.length - 1] + (r - ys.length + 1) * 82;
    row.forEach(j => {
      const w = cd.words[j], k = seg(T, w.t0, w.t0 + 6 / 30);
      if (k > 0) {
        ctx.save(); ctx.globalAlpha *= clamp(k) * clear; ctx.font = fontOf(w); ctx.fillStyle = colOf(w);
        if (k < 1) ctx.filter = `blur(${(8 * (1 - eo(k))).toFixed(2)}px)`;
        ctx.fillText(w.w, cx, y + 8 * (1 - eo(k))); ctx.restore();
        if (w.em === 'box') {                                    // blue keyword box draws in from the left (5 f)
          const bk = eo(seg(T, w.t0, w.t0 + 5 / 30)), c = col(S, 'boxBlue', '#316DF0'), bx = cx - 10, by = y - sz * 0.78, bw = (M[j] + 20) * bk, bh = sz * 1.0;
          ctx.save(); ctx.globalAlpha *= clear; ctx.fillStyle = rgba(c, 0.16); ctx.fillRect(bx, by, bw, bh); ctx.strokeStyle = c; ctx.lineWidth = 2; ctx.strokeRect(bx, by, bw, bh);
          if (bk >= 1) for (const [hx, hy] of [[bx, by], [bx + bw, by + bh]]) { ctx.fillStyle = '#FFF'; ctx.fillRect(hx - 3.5, hy - 3.5, 7, 7); ctx.strokeRect(hx - 3.5, hy - 3.5, 7, 7); }
          ctx.restore();
        }
      }
      cx += M[j] + sp;
    });
    R.key(x - rw / 2, y - sz * 0.8, rw, sz * 1.05, 'caption', sz);
  });
  ctx.restore();
}

// ---------------------------------------------------------------- mode "glow" (@attentioncompound doc look, r13)
// 1-3 word chunks (same DP as chunk mode), white bold grotesk (RK Inter 700) with a two-pass soft black glow, no box, hard swap.
// *serif* words (and every word of a multi-word *serif span*) switch to thin Instrument Serif italic inside the chunk.
// bloom [[t0, t1], ...] (absolute s): white word with a soft white bloom (for near-black frames). hits {word: size | {size, y, color,
// weight, bloom, maxW}}: a chunk holding that word is drawn big (180-260 px), shrunk to maxW. reveal 'word': words appear as spoken.
// Params: size 84, serifSize (size x 1.12), weight 700, x 492, y 960 (the line's vertical centre), maxW 760, color, glow (1 = default
// strength, 0 = off), pop 'none' | 'fade' | 'scale', gap (x space), bloom, hits, reveal, plus chunk mode's pairs / fn / maxWords / skip.
function inWin(T, W) { return Array.isArray(W) && W.some(w => T >= w[0] && T < w[1]); }
function glow(T, p, R) {
  const { ctx, S } = R, size = p.size ?? 84;
  const { list } = chunks(ctx, R, { ...p, role: p.role || 'sansBold', size });
  const ch = list.find(c => T >= c.t0 - 0.02 && T < c.t1); if (!ch) return;
  if ((p.hide || []).some(w => T >= w[0] && T < w[1])) return;   // hide [[t0, t1]]: no caption (a page carries the words itself)
  const inkW = (p.ink || []).find(w => T >= w[0] && T < w[1]);     // ink [[t0, t1, colour?]]: white page, dark serif words, no glow, inkSize (size x 1.2)
  const H = p.hits || {}; let hit = null;
  for (const w of ch.words) { const h = H[norm(w.w)] ?? H[w.w]; if (h != null) { hit = typeof h === 'number' ? { size: h } : h; break; } }
  const sz = hit ? (hit.size ?? 220) : inkW ? (p.inkSize ?? Math.round(size * 1.2)) : size, ssz = hit ? sz * 1.1 : inkW ? Math.round(sz * 1.12) : (p.serifSize ?? Math.round(size * 1.12)), wt = hit?.weight ?? p.weight ?? 700;
  const words = ch.words.map(w => { const t = (p.replace && p.replace[norm(w.w)]) || w.w; return p.upper ? t.toUpperCase() : t; });   // upper: all caps (r14 @founded look)
  const ital = ch.words.map(w => p.allSerif || w.em === 'i' || w.sp === 'i');   // allSerif: every word in RK Serif italic (r18 @asylum_decoded look)
  const F = j => ital[j] ? SERIF(ssz) : SANS(sz, wt);
  ctx.save(); ctx.textBaseline = 'alphabetic';
  const M = words.map((w, j) => { ctx.font = F(j); return ctx.measureText(w).width; });
  ctx.font = SANS(sz, wt); const gap = ctx.measureText(' ').width * (p.gap ?? 0.9);
  let tw = M.reduce((a, b) => a + b, 0) + gap * (words.length - 1);
  const maxW = hit?.maxW ?? p.maxW ?? 760, k = tw > maxW ? maxW / tw : 1;
  const x = p.x ?? 492, yc = hit?.y ?? p.y ?? 960, base = yc + sz * 0.36 * k;
  const m = ctx.getTransform(), dpx = Math.hypot(m.a, m.b);                    // shadowBlur is in device px: follow the draft scale
  const bloom = !inkW && (hit?.bloom || inWin(T, p.bloom)), g = inkW ? 0 : (p.glow ?? 1);
  const pop = p.pop || 'none', pk = eo(seg(T, ch.t0 - 0.02, ch.t0 + 2 / 30));
  if (pop === 'fade') ctx.globalAlpha *= pk;
  ctx.translate(x, yc); ctx.scale(k * (pop === 'scale' ? 0.94 + 0.06 * pk : 1), k * (pop === 'scale' ? 0.94 + 0.06 * pk : 1)); ctx.translate(-x, -yc);
  const col0 = col(S, inkW ? (inkW[2] || '#161616') : (hit?.color || p.color || '#FFFFFF'));
  if (p.plate && !inkW) {   // plate 'rgba(...)': soft feathered dark plate behind the chunk (legible on any picture; r19)
    const pad = sz * 0.34, ph = sz * 1.18;
    ctx.save(); ctx.fillStyle = p.plate; ctx.shadowColor = p.plate; ctx.shadowBlur = (p.plateSoft ?? 28) * dpx;
    const rx = x - tw / 2 - pad, ry = yc - ph / 2, rw = tw + pad * 2;
    if (ctx.roundRect) { ctx.beginPath(); ctx.roundRect(rx, ry, rw, ph, ph * 0.22); ctx.fill(); } else ctx.fillRect(rx, ry, rw, ph);
    ctx.restore();
  }
  let cx = x - tw / 2;
  words.forEach((w, j) => {
    if (p.reveal === 'word' && T < ch.words[j].t0 - 0.02) { cx += M[j] + gap; return; }
    ctx.font = F(j); ctx.fillStyle = col0; const yy = base + (ital[j] ? sz * 0.02 : 0);
    if (g > 0) {
      if (bloom) {   // glowing white word on black: wide soft bloom + tight halo
        ctx.shadowColor = 'rgba(255,255,255,.42)'; ctx.shadowBlur = 64 * g * dpx * sz / 84; ctx.fillText(w, cx, yy);
        ctx.shadowColor = 'rgba(255,255,255,.65)'; ctx.shadowBlur = 20 * g * dpx * sz / 84; ctx.fillText(w, cx, yy);
      } else {       // two-pass soft black glow
        ctx.shadowColor = `rgba(0,0,0,${0.75 * Math.min(1, g)})`; ctx.shadowBlur = 22 * g * dpx * sz / 84; ctx.fillText(w, cx, yy);
        ctx.shadowColor = `rgba(0,0,0,${0.6 * Math.min(1, g)})`; ctx.shadowBlur = 6 * g * dpx * sz / 84; ctx.fillText(w, cx, yy);
      }
      ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0;
    }
    ctx.fillText(w, cx, yy); cx += M[j] + gap;
  });
  ctx.restore();
  R.key(x - tw * k / 2, yc - sz * 0.5 * k, tw * k, sz * 1.0 * k, 'caption: ' + words.join(' '), sz * k);
}

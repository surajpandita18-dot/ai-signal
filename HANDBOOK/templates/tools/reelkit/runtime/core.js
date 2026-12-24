// reelkit core: maths, easing, colour, text and a KaTeX-style mini layout. Shared by every component.
// Lifted from addition-to-chatgpt/reel/film.js (graduate_ml look) and robot-fire-evacuation/reel/film.js, made style-aware.
export const W = 1080, H = 1920, TAU = Math.PI * 2;
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const seg = (t, a, b) => b <= a ? (t >= a ? 1 : 0) : clamp((t - a) / (b - a));
export const hash = (a, b = 0, c = 0) => { const s = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return s - Math.floor(s); };

// ---------------------------------------------------------------- easing (names usable in timeline.json)
export const EASE = {
  lin: k => k,
  eo: k => 1 - Math.pow(1 - k, 3),                  // ease-out cubic
  ei: k => k * k * k,                                // ease-in cubic
  in2: k => k * k,
  eio: k => k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2,
  expo: k => k >= 1 ? 1 : 1 - Math.pow(2, -10 * k),
  back: k => { const c = 1.7; return k <= 0 ? 0 : k >= 1 ? 1 : 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); },
  step: k => k >= 1 ? 1 : 0,
  hold: k => 0,
};
export const ease = (name, k) => (EASE[name] || EASE.lin)(clamp(k));
export const { eo, ei, eio, expo, back } = EASE;

// ---------------------------------------------------------------- animated params: {"keys": [[t, v, ease?], ...]}
// Numbers interpolate (ease of the arriving key), strings/booleans/colours step. Arrays of numbers interpolate element-wise.
export function keyed(v, t) {
  if (!v || typeof v !== 'object' || !Array.isArray(v.keys)) return v;
  const K = v.keys; if (!K.length) return undefined;
  if (t <= K[0][0]) return K[0][1];
  for (let i = 1; i < K.length; i++) {
    if (t < K[i][0]) {
      const [t0, a] = K[i - 1], [t1, b, e] = K[i];
      if (typeof a === 'number' && typeof b === 'number') return lerp(a, b, ease(e || 'eio', (t - t0) / Math.max(1e-6, t1 - t0)));
      if (Array.isArray(a) && Array.isArray(b)) { const k = ease(e || 'eio', (t - t0) / Math.max(1e-6, t1 - t0)); return a.map((x, j) => lerp(x, b[j], k)); }
      if (typeof a === 'string' && typeof b === 'string' && a[0] === '#' && b[0] === '#' && e && e !== 'step') return mixHex(a, b, ease(e, (t - t0) / Math.max(1e-6, t1 - t0)));
      return a;
    }
  }
  return K[K.length - 1][1];
}
// evaluate every animated value inside params (deep), at scene-local time t
export function evalParams(p, t) {
  if (Array.isArray(p)) return p.map(x => evalParams(x, t));
  if (p && typeof p === 'object') {
    if (Array.isArray(p.keys)) return evalParams(keyed(p, t), t);
    const o = {}; for (const k in p) o[k] = (k === 'swaps' || k === 'keys') ? p[k] : evalParams(p[k], t); return o;
  }
  return p;
}
// fade helper: a window {in, out, fi, fo} -> 0..1
export function win(t, a, b, fi = 0.25, fo = 0.25) {
  if (a == null) a = -1e9; if (b == null) b = 1e9;
  if (t < a || t >= b + fo) return 0;
  return Math.min(fi > 0 ? seg(t, a, a + fi) : 1, fo > 0 ? 1 - seg(t, b, b + fo) : (t < b ? 1 : 0));
}

// ---------------------------------------------------------------- colour
export const hexRGB = hex => { const n = parseInt(hex.slice(1, 7), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
export const rgba = (hex, a) => { if (!hex || hex[0] !== '#') return hex; const [r, g, b] = hexRGB(hex); return `rgba(${r},${g},${b},${a})`; };
export function mixHex(a, b, k) { const A = hexRGB(a), B = hexRGB(b); return '#' + A.map((x, i) => Math.round(lerp(x, B[i], k)).toString(16).padStart(2, '0')).join(''); }

// ---------------------------------------------------------------- style access: colour names ("blue") resolve via style.palette
export function col(S, c, fb = '#FFFFFF') { if (c == null) return fb; return (S.palette && S.palette[c]) || c; }
// font spec: role name from style.fonts.roles ("serif", "sans", "sansBold", "title", "math") or a raw CSS font family
export function font(S, role, px, weight) {
  const r = (S.fonts && S.fonts.roles && S.fonts.roles[role]) || { family: role || 'sans-serif', weight: 400 };
  const fb = r.fallback || ", 'Helvetica Neue', Arial, sans-serif";
  return `${r.style === 'italic' ? 'italic ' : ''}${weight || r.weight || 400} ${px}px ${r.family}${fb}`;
}

// ---------------------------------------------------------------- drawing primitives
export function glowOn(ctx, c, b = 24, a = 0.35) { ctx.shadowColor = rgba(c, a); ctx.shadowBlur = b; }
export function rrect(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
export function circle(ctx, x, y, r, o = {}) {
  if (r <= 0) return;
  ctx.save(); ctx.globalAlpha *= o.alpha ?? 1;
  ctx.beginPath(); ctx.arc(x, y, r, 0, TAU);
  if (o.fill) { if (o.glowFill) glowOn(ctx, o.fill, o.glowFill); ctx.fillStyle = o.fill; ctx.fill(); ctx.shadowBlur = 0; }
  if (o.line) { glowOn(ctx, o.line, o.glow ?? 24); ctx.strokeStyle = o.line; ctx.lineWidth = o.lw ?? 6; if (o.dash) ctx.setLineDash(o.dash); ctx.stroke(); }
  ctx.restore();
}
export function line(ctx, x0, y0, x1, y1, w, c, a = 1, glow = 18) {
  if (a <= 0.003) return;
  ctx.save(); ctx.globalAlpha *= a; if (glow) glowOn(ctx, c, glow); ctx.strokeStyle = c; ctx.lineWidth = w; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); ctx.restore();
}
export function dot(ctx, x, y, r, c, a = 1) {
  if (a <= 0.003) return;
  circle(ctx, x, y, r * 1.75, { fill: rgba(c, 0.22), alpha: a });
  circle(ctx, x, y, r, { fill: c, glowFill: 24, alpha: a });
}
export function text(ctx, s, x, y, o = {}) {
  ctx.save(); ctx.font = o.font; ctx.textBaseline = o.baseline || 'alphabetic'; ctx.textAlign = o.align || 'center';
  ctx.fillStyle = o.color || '#FFF'; ctx.globalAlpha *= o.alpha ?? 1;
  if (o.letterSpacing) ctx.letterSpacing = o.letterSpacing;
  if (o.glow) glowOn(ctx, o.color || '#FFFFFF', o.glow);
  if (o.shadow) { ctx.shadowColor = o.shadow.color || 'rgba(0,0,0,.45)'; ctx.shadowBlur = o.shadow.blur ?? 10; ctx.shadowOffsetY = o.shadow.y ?? 4; }
  if (o.stroke) { ctx.lineJoin = 'round'; ctx.lineWidth = o.stroke.w; ctx.strokeStyle = o.stroke.color; ctx.strokeText(s, x, y); ctx.shadowColor = 'transparent'; }
  ctx.fillText(s, x, y); const w = ctx.measureText(s).width; ctx.restore(); return w;
}
export const fmtNum = (x, d = 2) => (Math.round(x * Math.pow(10, d)) / Math.pow(10, d)).toFixed(d).replace(/0+$/, '').replace(/\.$/, '.0');
// "w = {v:1}" -> "w = 0.5" ; {v} -> fmtNum(v, 2); {v:0} -> integer with commas; minus sign typographic
export function template(s, vars) {
  return String(s).replace(/\{(\w+)(?::(\d+|,))?\}/g, (_, k, d) => {
    const v = vars[k]; if (typeof v !== 'number') return v ?? '';
    const sgn = v < 0 ? '−' : '', a = Math.abs(v);
    if (d === ',') return sgn + Math.round(a).toLocaleString('en-US');
    return sgn + (d != null ? (+d === 0 ? String(Math.round(a)) : fmtNum(a, +d)) : fmtNum(a, 2));
  });
}

// ---------------------------------------------------------------- KaTeX-style mini layout
// \t{..} upright text, \frac{a}{b}, \sqrt{a}, _x ^x (or _{..} ^{..}), \L( \R) big parens; single letters italic.
export function parseM(s) {
  let i = 0;
  const grp = () => { if (s[i] === '{') { i++; const g = list(); i++; return g; } const c = s[i++]; return [{ k: 't', s: c, f: /[A-Za-zα-ω]/.test(c) ? 'i' : 'r' }]; };
  const list = () => {
    const out = [];
    while (i < s.length && s[i] !== '}') {
      const c = s[i];
      if (c === '{') { i++; out.push({ k: 'g', c: list() }); i++; continue; }
      if (c === '_' || c === '^') {
        i++; const a = grp(); let prev = out.pop() || { k: 't', s: '', f: 'r' };
        if (prev.k !== 'ss') prev = { k: 'ss', b: prev };
        if (c === '_') prev.sub = a; else prev.sup = a; out.push(prev); continue;
      }
      if (c === '\\') {
        let j = i + 1; while (j < s.length && /[a-zA-Z]/.test(s[j])) j++;
        const cmd = s.slice(i + 1, j); i = j;
        if (cmd === 'frac') { const a = grp(), b = grp(); out.push({ k: 'frac', n: a, d: b }); }
        else if (cmd === 'sqrt') out.push({ k: 'sqrt', c: grp() });
        else if (cmd === 't') { i++; let j2 = i; while (s[j2] !== '}') j2++; out.push({ k: 't', s: s.slice(i, j2), f: 'r' }); i = j2 + 1; }
        else if (cmd === 'L' || cmd === 'R') { out.push({ k: 'big', s: s[i] }); i++; }
        continue;
      }
      if (/[A-Za-zα-ω]/.test(c)) { out.push({ k: 't', s: c, f: 'i' }); i++; continue; }
      let j = i; while (j < s.length && !/[A-Za-zα-ω{}_^\\]/.test(s[j])) j++;
      out.push({ k: 't', s: s.slice(i, j), f: 'r' }); i = j;
    }
    return out;
  };
  return list();
}
function layM(ctx, nodes, sz, F) {
  const boxes = nodes.map(n => layN(ctx, n, sz, F));
  let w = 0; const xs = [];
  for (const b of boxes) { xs.push(w); w += b.w; }
  return { w, a: Math.max(0.75 * sz, ...boxes.map(b => b.a)), d: Math.max(0.25 * sz, ...boxes.map(b => b.d)), draw: (x, y) => boxes.forEach((b, k) => b.draw(x + xs[k], y)) };
}
function layN(ctx, n, sz, F) {
  if (n.k === 'g') return layM(ctx, n.c, sz, F);
  if (n.k === 't') {
    ctx.font = F(n.f, sz); const w = ctx.measureText(n.s).width + (n.f === 'i' ? sz * 0.04 : 0);
    return { w, a: 0.72 * sz, d: 0.22 * sz, draw: (x, y) => { ctx.font = F(n.f, sz); ctx.fillText(n.s, x, y); } };
  }
  if (n.k === 'ss') {
    const b = layN(ctx, n.b, sz, F), sp = n.sup ? layM(ctx, n.sup, sz * 0.7, F) : null, sb = n.sub ? layM(ctx, n.sub, sz * 0.7, F) : null;
    const w = b.w + Math.max(sp ? sp.w : 0, sb ? sb.w : 0) + sz * 0.03;
    return { w, a: Math.max(b.a, sp ? 0.42 * sz + sp.a : 0), d: Math.max(b.d, sb ? 0.24 * sz + sb.d : 0),
      draw: (x, y) => { b.draw(x, y); if (sp) sp.draw(x + b.w + sz * 0.02, y - 0.42 * sz); if (sb) sb.draw(x + b.w + sz * 0.01, y + 0.24 * sz); } };
  }
  if (n.k === 'frac') {
    const nu = layM(ctx, n.n, sz * 0.8, F), de = layM(ctx, n.d, sz * 0.8, F), w = Math.max(nu.w, de.w) + sz * 0.24, ax = 0.26 * sz, g = 0.14 * sz;
    return { w, a: ax + g + nu.d + nu.a, d: -ax + g + de.a + de.d,
      draw: (x, y) => { nu.draw(x + (w - nu.w) / 2, y - ax - g - nu.d); de.draw(x + (w - de.w) / 2, y - ax + g + de.a); ctx.fillRect(x + sz * 0.06, y - ax - sz * 0.025, w - sz * 0.12, sz * 0.05); } };
  }
  if (n.k === 'sqrt') {
    const b = layM(ctx, n.c, sz, F), rw = sz * 0.55, top = b.a + sz * 0.12;
    return { w: b.w + rw + sz * 0.06, a: top + sz * 0.05, d: b.d + sz * 0.05,
      draw: (x, y) => {
        ctx.save(); ctx.lineWidth = sz * 0.05; ctx.lineJoin = 'round'; ctx.strokeStyle = ctx.fillStyle;
        ctx.beginPath(); ctx.moveTo(x + rw * 0.05, y - b.a * 0.35); ctx.lineTo(x + rw * 0.25, y - b.a * 0.45); ctx.lineTo(x + rw * 0.5, y + b.d);
        ctx.lineTo(x + rw * 0.92, y - top); ctx.lineTo(x + rw + b.w + sz * 0.04, y - top); ctx.stroke(); ctx.restore(); b.draw(x + rw, y);
      } };
  }
  if (n.k === 'big') {
    const s2 = sz * 1.75; ctx.font = F('r', s2); const w = ctx.measureText(n.s).width;
    return { w, a: 1.05 * sz, d: 0.55 * sz, draw: (x, y) => { ctx.font = F('r', s2); ctx.fillText(n.s, x, y + 0.36 * sz); } };
  }
  return { w: 0, a: 0, d: 0, draw: () => {} };
}
// mathFont(S): f = 'r' upright | 'i' italic | 'b' bold, from style.fonts.math {r, i, b, fallback}
export function mathFont(S) {
  const m = (S.fonts && S.fonts.math) || { r: 'KaTeX_Main', i: 'KaTeX_Math', b: 'KaTeX_Main' };
  const fb = m.fallback || ", 'STIX Two Math', STIXGeneral, 'Times New Roman', serif";
  return (f, sz) => `${f === 'b' ? 700 : 400} ${sz}px ${m[f] || m.r}${fb}`;
}
// draw a maths string; align 'c' | 'l' | 'r'; shrinks to maxW (never below 30 px). Returns the layout box {w, a, d, x0}.
export function mathText(ctx, S, str, x, y, sz, o = {}) {
  const F = mathFont(S);
  ctx.save(); ctx.textBaseline = 'alphabetic'; ctx.fillStyle = o.color || '#FFF';
  let L = layM(ctx, parseM(str), sz, F);
  if (o.maxW && L.w > o.maxW) { sz = Math.max(30, sz * o.maxW / L.w); L = layM(ctx, parseM(str), sz, F); }
  const x0 = o.align === 'l' ? x : o.align === 'r' ? x - L.w : x - L.w / 2;
  if (o.glow) { ctx.shadowColor = rgba(o.color || '#FFFFFF', 0.35); ctx.shadowBlur = o.glow; }
  ctx.globalAlpha *= o.alpha ?? 1;
  if (ctx.globalAlpha > 0.003) L.draw(x0, y);
  ctx.restore(); return { ...L, x0, sz };
}

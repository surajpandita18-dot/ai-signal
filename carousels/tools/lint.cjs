// Content lint for carousel slides: catches the review mistakes that keep coming back (FEEDBACK.md), in code.
//
//   Per-slide decks (slide-1.html … slide-N.html):  node tools/lint.cjs <dir> <n>
//   Panorama decks (one 10800-wide page):           PAN=metro.html node tools/lint.cjs <dir> <n>
//   Run with NODE_PATH=carousels/diffusion/node_modules (Playwright + fonts live there).
//   Optional: SKIP=widow,sep (skip checks by name) · SLIDES=2,5 (only these slides)
//
// Roles: tag elements with data-role = headline | body | label | art-label | chrome | credit | closer | screenshot.
//   counted toward words: headline, body, label, closer.  Not counted: chrome (NEXT bar, counter, banner, kicker),
//   credit (photo credits, source lines), art-label (map/chart labels, badges, stamps: FEEDBACK v4), anything inside
//   [data-role=screenshot]. Cap 30 a slide; 45 on a slide that has closer text.
//   Untagged text (or a deck with no roles at all) falls back to heuristics by class name and font size; the output says so.
//
// Checks (each prints PASS/FAIL per slide with the offending text):
//   words · font · widow · broken · sep · clear · overlap · img · credit   (see carousels/kit/README.md)
// Exit code 1 on any FAIL.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const [dir, n] = process.argv.slice(2);
if (!dir || !n) { console.error('usage: [PAN=page.html] node tools/lint.cjs <dir> <n>'); process.exit(2); }
const PAN = process.env.PAN;
const SKIP = new Set((process.env.SKIP || '').split(',').filter(Boolean));
const ONLY = process.env.SLIDES ? new Set(process.env.SLIDES.split(',').map(Number)) : null;

// ------------------------------------------------------------------ runs inside the page, once per slide window
function pageLint({ i, n }) {
  const W = 1080, H = 1350, CLEAR = 16;
  const MIN_FS = { headline: 24, body: 24, closer: 24, label: 22, 'art-label': 22, chrome: 22, credit: 22, screenshot: 22 };
  const COUNTED = new Set(['headline', 'body', 'label', 'closer']);
  // heuristic class names (word-boundary match on the class attribute of the element or an ancestor)
  const RE = {
    chrome: /(^|\s)(ctr|counter|ban|banner|next|nextbar|kick|kicker|top|runhead)(\s|$)/,
    shot: /(^|\s)(board|cheat|cheatsheet|checklist|screenshot)(\s|$)/,
    credit: /(^|\s)(cred|credit|credits|pcr|srcl|src|source|sources)(\s|$)/,
    artlabel: /(^|\s)(ml|lbl|label|tag|pk|pkr|badge|stamp|chip)(\s|$)/,
    closer: /(^|\s)(cta|closer)(\s|$)/,
  };
  const LIC_RE = /\b(?:CC[ -]?BY(?:-(?:SA|NC|ND))*(?:[  ]\d\.\d)?|CC-?0|public[  ]domain)/gi;
  const LIC_OK = s => { s = s.toLowerCase().replace(/[\s ]+/g, ' ').replace('cc-0', 'cc0');
    return s === 'public domain' || s === 'cc0' || /^cc by(-sa)? \d\.\d$/.test(s); };
  const hasRoles = !!document.querySelector('[data-role]');
  const short = (t, k = 48) => { t = t.replace(/\s+/g, ' ').trim(); return t.length > k ? t.slice(0, k - 1) + '…' : t; };
  const box = q => ({ left: q.left, right: q.right, top: q.top, bottom: q.bottom });
  const inWin = q => { const cx = (q.left + q.right) / 2, cy = (q.top + q.bottom) / 2; return q.right - q.left > .5 && q.bottom - q.top > .5 && cx >= 0 && cx < W && cy >= 0 && cy < H; };
  const gap = (a, b) => Math.hypot(Math.max(a.left - b.right, b.left - a.right, 0), Math.max(a.top - b.bottom, b.top - a.bottom, 0));
  const isect = (a, b) => ({ left: Math.max(a.left, b.left), right: Math.min(a.right, b.right), top: Math.max(a.top, b.top), bottom: Math.min(a.bottom, b.bottom) });
  const cls = e => (e && e.getAttribute && e.getAttribute('class')) || '';
  const upClass = (el, re) => { for (let e = el; e && e !== document.body; e = e.parentElement) if (re.test(cls(e))) return e; return null; };
  const visCache = new Map();
  const visible = el => { if (visCache.has(el)) return visCache.get(el); let v = true;
    for (let e = el; e && e !== document.documentElement; e = e.parentElement) { const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) { v = false; break; } }
    visCache.set(el, v); return v; };
  const fsOf = el => { const f = parseFloat(getComputedStyle(el).fontSize); const svg = el.closest('svg');
    if (!svg) return f; const m = el.getScreenCTM ? el.getScreenCTM() : null; return m ? f * Math.hypot(m.a, m.b) : f; };
  // ---- ink box of a text fragment (glyph extents, not the taller content box), via canvas metrics
  const cv = document.createElement('canvas').getContext('2d'); const inkC = new Map();
  const ink = (q, el, text) => { const cs = getComputedStyle(el); const font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
    if (cs.textTransform === 'uppercase') text = text.toUpperCase();
    const k = font + '|' + text; let m = inkC.get(k);
    if (!m) { cv.font = font; const t = cv.measureText(text.trim() || 'x'); m = [t.fontBoundingBoxAscent, t.fontBoundingBoxDescent, t.actualBoundingBoxAscent, t.actualBoundingBoxDescent]; inkC.set(k, m); }
    const base = q.top + (q.height - (m[0] + m[1])) / 2 + m[0];
    return { left: q.left, right: q.right, top: base - m[2], bottom: base + m[3] }; };

  // ---- role of a text node's parent element
  let untagged = 0;
  const roleOf = (el, text, fsz) => {
    const tg = el.closest('[data-role]');
    if (tg) return { role: tg.dataset.role, shot: !!el.closest('[data-role="screenshot"]'), how: 'tag' };
    let shot = !!upClass(el, RE.shot);
    const h = r => ({ role: r, shot, how: 'heur' });
    if (el.closest('[data-stamp]')) return h('art-label');
    if (upClass(el, RE.chrome)) return h('chrome');
    if (upClass(el, RE.credit)) return h('credit');
    if (upClass(el, RE.artlabel)) return h('art-label');
    if (shot) return h('screenshot');
    const t = text.trim();
    if (LIC_RE.test(t) || /^(Photos?|Pictured|Quote|Sources?|Estimate|Credits?|Image)\s*:/i.test(t) ||
        (fsz <= 23 && /[A-Za-z][^,]*,.*\b(1[5-9]|20)\d\d\b/.test(t))) { LIC_RE.lastIndex = 0; return h('credit'); }
    LIC_RE.lastIndex = 0;
    if (el.closest('svg')) return h('art-label');
    if (el.closest('[data-art]') && fsz < 24) return h('art-label');
    if (upClass(el, RE.closer)) return h('closer');
    if (fsz >= 44) return h('headline');
    if (fsz >= 24) return h('body');
    return h('label');
  };
  // ---- block = nearest non-inline ancestor; its text = its own text nodes in order, BR → '\n'
  const blockOf = el => { const st = el.closest('svg'); if (st) return el.closest('text') || el;
    for (let e = el; e; e = e.parentElement) { const d = getComputedStyle(e).display; if (d !== 'inline' && d !== 'contents') return e; } return document.body; };
  const blocks = new Map(); const items = [];
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
  while (tw.nextNode()) {
    const nd = tw.currentNode;
    if (nd.nodeType === 1) { if (nd.tagName === 'BR') { const bk = blockOf(nd.parentElement); const B = blocks.get(bk); if (B) { B.items.push({ node: null, start: B.text.length, end: B.text.length + 1 }); B.text += '\n'; } } continue; }
    const el = nd.parentElement; if (!el || ['STYLE', 'SCRIPT', 'TITLE'].includes(el.tagName) || el.closest('svg.grain')) continue;
    const bk = blockOf(el); if (!blocks.has(bk)) blocks.set(bk, { el: bk, items: [], text: '' });
    const B = blocks.get(bk); const raw = nd.textContent;
    const it = { node: nd, el, start: B.text.length, end: B.text.length + raw.length, text: raw, block: B };
    B.text += raw; B.items.push(it);
    if (!raw.trim() || !visible(el)) continue;
    let rs;
    if (el.closest('svg')) rs = [el.getBoundingClientRect()];
    else { const g = document.createRange(); g.selectNodeContents(nd); rs = [...g.getClientRects()]; }
    rs = rs.filter(q => q.width > .5 && q.height > .5);
    if (!rs.some(inWin)) continue;
    it.rects = rs; it.fs = fsOf(el); Object.assign(it, roleOf(el, raw, it.fs)); if (it.how === 'heur' && hasRoles) untagged++;
    it.ink = rs.map(q => ink(q, el, raw)); it.vis = true; items.push(it); B.vis = true;
  }
  const vblocks = [...blocks.values()].filter(B => B.vis);
  const itemAt = (B, idx) => B.items.find(it => it.node && idx >= it.start && idx < it.end);
  const rangeRects = (B, s, e) => {
    const a = B.items.find(it => it.node && s >= it.start && s < it.end), b = B.items.find(it => it.node && e > it.start && e <= it.end);
    if (!a || !b || B.el.closest('svg')) return [];
    const r = document.createRange(); r.setStart(a.node, s - a.start); r.setEnd(b.node, e - b.start);
    return [...r.getClientRects()].filter(q => q.width > .5 && q.height > .5);
  };
  const nLines = (rs, tol) => { const m = rs.map(q => (q.top + q.bottom) / 2).sort((x, y) => x - y); let k = 0, last = -1e9; for (const v of m) if (v - last > tol) { k++; last = v; } return k; };
  const tokens = (B, re) => { const out = []; let m; re.lastIndex = 0; while ((m = re.exec(B.text))) out.push({ t: m[0], s: m.index, e: m.index + m[0].length }); return out; };
  const WORDY = /[\p{L}\p{N}]/u;

  // ---- per-slide flags
  const shotOnSlide = items.some(it => it.shot);
  const closerOnSlide = items.some(it => it.role === 'closer') || (!hasRoles && i === n);
  const C = {};

  C.words = () => {
    const counted = [], exempt = {};
    for (const B of vblocks) for (const tk of tokens(B, /[^\s   ]+/g)) {
      if (!WORDY.test(tk.t)) continue;
      const it = itemAt(B, tk.s); if (!it || !it.vis) continue;
      if (it.shot || !COUNTED.has(it.role)) { const k = it.shot ? 'screenshot' : it.role; exempt[k] = (exempt[k] || 0) + 1; continue; }
      counted.push({ t: tk.t, role: it.role, B });
    }
    const cap = closerOnSlide ? 45 : 30;
    const by = {}; counted.forEach(w => by[w.role] = (by[w.role] || 0) + 1);
    const runs = []; let cur = null; for (const w of counted) { if (!cur || cur.B !== w.B) runs.push(cur = { B: w.B, ws: [] }); cur.ws.push(w.t); }
    return { fail: counted.length > cap ? [`${counted.length} words > cap ${cap}`] : [],
      info: `${counted.length}/${cap}${closerOnSlide ? ' (closer cap)' : ''} [${Object.entries(by).map(([k, v]) => k + ' ' + v).join(', ')}]` +
        (Object.keys(exempt).length ? ` · not counted: ${Object.entries(exempt).map(([k, v]) => k + ' ' + v).join(', ')}` : ''),
      detail: runs.map(r => r.ws.join(' ')) };
  };

  C.font = () => { const out = [], seen = new Set();
    for (const it of items) { const min = MIN_FS[it.role] || 24; if (it.fs + .01 < min && !seen.has(it.block)) { seen.add(it.block);
      out.push(`"${short(it.text, 40)}" ${Math.round(it.fs * 10) / 10}px (${it.role}, min ${min})`); } }
    return { fail: out }; };

  C.widow = () => { const out = [];
    for (const B of vblocks) { if (B.el.closest('svg')) continue;
      const it0 = B.items.find(x => x.vis); if (getComputedStyle(B.el).whiteSpace === 'nowrap') continue;
      let segs = [[]];
      for (const tk of tokens(B, /[^ \t\r\n]+|\n/g)) { if (tk.t === '\n') { segs.push([]); continue; } const it = itemAt(B, tk.s); if (!it || !it.vis) continue;
        const rs = rangeRects(B, tk.s, tk.e); if (rs.length) segs[segs.length - 1].push({ t: tk.t, mid: (rs[0].top + rs[0].bottom) / 2 }); }
      const tol = (it0 ? it0.fs : 24) * .5;
      for (const sg of segs) { if (sg.length < 2) continue;
        const mids = sg.map(w => w.mid).sort((a, b) => a - b); if (nLines(sg.map(w => ({ top: w.mid, bottom: w.mid })), tol) < 2) continue;
        const lastTop = mids[mids.length - 1]; const last = sg.filter(w => lastTop - w.mid <= tol);
        const lineCount = nLines(sg.map(w => ({ top: w.mid, bottom: w.mid })), tol);
        if (lineCount >= sg.filter(w => WORDY.test(w.t)).length) continue;   // a stacked title (one word per line) is a stack, not a widow
        if (last.filter(w => WORDY.test(w.t)).length === 1) out.push(`"${short(sg.map(w => w.t).join(' '), 60)}" → last line "${last.map(w => w.t).join(' ')}"`); }
    }
    return { fail: out }; };

  C.broken = () => { const out = [];
    const PAT = [
      ['hyphenated', /[\p{L}\p{N}]+(?:[-‐–][\p{L}\p{N}]+)+/gu],
      ['licence', /CC[ -]BY(?:-(?:SA|NC|ND))*(?: \d\.\d)?|public domain/gi],
      ['money', /(?:[₹$€£]|Rs\.?)[ ]?\d[\d,.]*(?:[ ]?(?:k|K|M|B|bn|billion|million|trillion|lakh|crore|cr))?(?![\p{L}])/gu],
      ['number+unit', /[~≈]?\d[\d,.½]*[ ](?:%|k|K|M|B|bn|billion|million|thousand|trillion|lakh|crore|cr|px|kg|km|cm|mm|GB|MB|TB|GHz|kW|W|h|hrs?|hours?|mins?|minutes?|s|secs?|seconds?|days?|weeks?|months?|years?|×|x)(?![\p{L}])/gu],
      ['quote', /[“"‘][^“”"‘’\n]{1,80}[”"’]/g],
    ];
    for (const B of vblocks) { if (B.el.closest('svg')) continue; const fsz = (B.items.find(x => x.vis) || {}).fs || 24; const done = [];
      for (const [nm, re] of PAT) for (const tk of tokens(B, re)) {
        if (done.some(([s, e]) => tk.s >= s && tk.e <= e)) continue;
        if (nm === 'quote' && tk.t.split(/[\s ]+/).filter(w => WORDY.test(w)).length > 4) continue;
        const it = itemAt(B, tk.s); if (!it || !it.vis) continue;
        if (nLines(rangeRects(B, tk.s, tk.e), fsz * .5) > 1) { out.push(`${nm} "${tk.t}" breaks across lines`); done.push([tk.s, tk.e]); } } }
    return { fail: out }; };

  C.sep = () => { const out = [];
    for (const B of vblocks) { const T = B.text;
      for (let k = T.indexOf('·'); k >= 0; k = T.indexOf('·', k + 1)) {
        const it = itemAt(B, k); if (!it || !it.vis) continue;
        const ctx = `"${short(T.slice(Math.max(0, k - 14), k + 15), 30)}"`;
        const pre = T[k - 1], post = T[k + 1];
        if ((pre !== undefined && !/\s/.test(pre)) || (post !== undefined && !/\s/.test(post))) { out.push(`${ctx} needs a space on both sides of ·`); continue; }
        if (B.el.closest('svg')) continue;
        let a = k - 1; while (a >= 0 && /\s/.test(T[a])) a--; let b = k + 1; while (b < T.length && /\s/.test(T[b])) b++;
        if (a < 0 || b >= T.length || T[a] === '\n' || T[b] === '\n') continue;
        const [ra] = rangeRects(B, a, a + 1), [rb] = rangeRects(B, b, b + 1);
        const rd = (() => { const g = document.createRange(); g.setStart(it.node, k - it.start); g.setEnd(it.node, k - it.start + 1); return g.getClientRects()[0]; })();
        if (rd && rd.width < .15 * it.fs) { out.push(`${ctx} · has ~no advance width in this font (${rd.width.toFixed(1)}px): it renders off-centre; use another font for the ·`); continue; }
        if (!ra || !rd || !rb || nLines([ra, rd, rb], it.fs * .5) > 1) continue;
        // compare INK gaps (glyph extents from canvas), not advance boxes: some fonts draw · off-centre in its box (Overpass)
        const ix = (q, idx) => { const el = itemAt(B, idx).el, cs = getComputedStyle(el); cv.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
          const m = cv.measureText(T[idx]); return [q.left - m.actualBoundingBoxLeft, q.left + m.actualBoundingBoxRight]; };
        const [, aR] = ix(ra, a), [dL, dR] = ix(rd, k), [bL] = ix(rb, b);
        const gl = dL - aR, gr = bL - dR;
        if (Math.abs(gl - gr) > .25 * it.fs || Math.min(gl, gr) < .12 * it.fs) out.push(`${ctx} uneven spacing around · (${Math.round(gl)}px | ${Math.round(gr)}px)`);
      } }
    return { fail: out }; };

  // chrome elements: outermost element with role chrome
  const chromeEls = (() => { const s = new Set();
    for (const it of items) if (it.role === 'chrome') { let top = null;
      for (let e = it.el; e && e !== document.body; e = e.parentElement) if ((e.dataset && e.dataset.role === 'chrome') || (it.how === 'heur' && RE.chrome.test(cls(e)))) top = e;
      if (top) s.add(top); }
    return [...s]; })();
  const paintedBox = E => { const bs = [];
    for (const it of items) if (E.contains(it.node)) bs.push(...it.ink.filter(inWin));
    for (const e of [E, ...E.querySelectorAll('*')]) { const cs = getComputedStyle(e); if (!visible(e)) continue;
      const bg = cs.backgroundColor !== 'rgba(0, 0, 0, 0)' && cs.backgroundColor !== 'transparent'; const bd = parseFloat(cs.borderTopWidth) > 0 && !/rgba\(.*, 0\)$/.test(cs.borderTopColor);
      if (bg || bd || cs.backgroundImage !== 'none') { const q = e.getBoundingClientRect(); if (inWin(q)) bs.push(q); } }
    if (!bs.length) return null;
    return { left: Math.min(...bs.map(q => q.left)), right: Math.max(...bs.map(q => q.right)), top: Math.min(...bs.map(q => q.top)), bottom: Math.max(...bs.map(q => q.bottom)) }; };

  C.clear = () => { const out = []; let best = [1e9, ''];
    const shapes = [...document.querySelectorAll('svg:not(.grain) :is(circle,ellipse,rect,path,line,polyline,polygon)')].filter(e => !e.hasAttribute('data-bg') && !e.closest('defs,filter,clipPath,mask,pattern') && visible(e));
    for (const E of chromeEls) { if (/(^|\s)(kick|kicker|runhead)(\s|$)/.test(cls(E))) continue;   // running header: word-exempt, but not a pill/counter/NEXT bar
      const P = paintedBox(E); if (!P) continue; const name = short(E.textContent, 24) || E.tagName; const hits = [];
      for (const it of items) { if (E.contains(it.node)) continue; for (const q of it.ink) { if (!inWin(q)) continue; const d = gap(P, q); if (d < 60) hits.push([d, `text "${short(it.text, 24)}"`]); } }
      for (const e of shapes) { if (E.contains(e)) continue; const q = e.getBoundingClientRect(); if (q.right < -40 || q.left > W + 40) continue;
        const cs = getComputedStyle(e); const M = e.getScreenCTM(); const sc = M ? Math.hypot(M.a, M.b) : 1;
        const sw = cs.stroke && cs.stroke !== 'none' ? parseFloat(cs.strokeWidth) * sc : 0;
        if (gap(P, q) - sw / 2 >= 60) continue;
        let d;
        if (e.tagName === 'circle' || e.tagName === 'ellipse') { const cx = (q.left + q.right) / 2, cy = (q.top + q.bottom) / 2, r = Math.min(q.width, q.height) / 2;
          d = gap(P, { left: cx, right: cx, top: cy, bottom: cy }) - r - sw / 2; }
        else if (e.tagName === 'rect') d = gap(P, q) - sw / 2;
        else { d = 1e9; const L = e.getTotalLength(); const step = Math.max(1.5, L / 6000);
          for (let s = 0; s <= L; s += step) { const p = new DOMPoint(e.getPointAtLength(s).x, e.getPointAtLength(s).y).matrixTransform(M);
            if (p.x < -40 || p.x > W + 40) continue; d = Math.min(d, gap(P, { left: p.x, right: p.x, top: p.y, bottom: p.y }) - sw / 2); } }
        hits.push([d, `svg ${e.tagName}`]); }
      hits.sort((a, b) => a[0] - b[0]); const seen = new Set();
      const near = [...hits]; if (near.length && near[0][0] < best[0]) best = [near[0][0], `"${name}" ↔ ${near[0][1]}`];
      for (const [d, w] of hits) { if (d >= CLEAR || seen.has(w)) continue; seen.add(w); if (seen.size > 4) break; out.push(`chrome "${name}" ${Math.round(d)}px from ${w} (min ${CLEAR})`); } }
    return { fail: out, info: chromeEls.length ? (best[0] < 1e9 ? `closest ${Math.round(best[0])}px: ${best[1]}` : 'nothing within 60px') : 'no chrome found' }; };

  C.overlap = () => { const out = [], seen = new Set(); const R = [];
    for (const it of items) for (const q of it.ink) if (inWin(q)) R.push({ q, it });
    for (let a = 0; a < R.length; a++) for (let b = a + 1; b < R.length; b++) { const A = R[a], Bq = R[b];
      if (A.it.block === Bq.it.block) continue; const x = isect(A.q, Bq.q);
      if (x.right - x.left > 1 && x.bottom - x.top > 1) { const k = [A.it.block.el, Bq.it.block.el]; const key = short(A.it.text, 20) + '|' + short(Bq.it.text, 20);
        if (seen.has(key)) continue; seen.add(key); out.push(`"${short(A.it.text, 28)}" overlaps "${short(Bq.it.text, 28)}"`); } }
    return { fail: out }; };

  const imgs = [...document.querySelectorAll('img')].filter(im => visible(im)).map(im => {
    const panel = im.closest('[data-photo]') || (() => { for (let e = im.parentElement; e && e !== document.body; e = e.parentElement) if (getComputedStyle(e).overflow !== 'visible') return e; return im.parentElement; })();
    const pr = panel.getBoundingClientRect(); const V = isect(isect(pr, im.getBoundingClientRect()), { left: 0, right: W, top: 0, bottom: H });
    return { im, panel, V, name: decodeURIComponent((im.getAttribute('src') || '').split('/').pop()) || '(no src)' };
  }).filter(o => o.V.right - o.V.left > 2 && o.V.bottom - o.V.top > 2);

  C.img = () => { const out = [];
    for (const { im, name } of imgs) { const src = (im.getAttribute('src') || '').trim();
      if (!src || src === 'file://') { out.push(`img with empty src`); continue; }
      if (!im.complete || !im.naturalWidth) { out.push(`img not loaded: ${name}`); continue; }
      const r = im.getBoundingClientRect(); const fit = getComputedStyle(im).objectFit; const sx = r.width / im.naturalWidth, sy = r.height / im.naturalHeight;
      const s = fit === 'contain' ? Math.min(sx, sy) : fit === 'none' ? 1 : fit === 'scale-down' ? Math.min(1, sx, sy) : Math.max(sx, sy);
      if (s > 1.6) out.push(`${name} upscaled ${s.toFixed(2)}× (${im.naturalWidth}×${im.naturalHeight} shown at ${Math.round(r.width)}×${Math.round(r.height)}; max 1.6×)`); }
    return { fail: out }; };

  C.credit = () => { const out = [];
    for (const { im, V, name } of imgs) {
      if (im.closest('[data-credit-exempt]')) continue;
      if (V.right - V.left < 120 || V.bottom - V.top < 120) continue;   // icons/avatars too small to be a photo panel
      const cr = items.filter(it => it.role === 'credit' && it.ink.some(q => { const cx = (q.left + q.right) / 2, cy = (q.top + q.bottom) / 2; return cx >= V.left && cx <= V.right && cy >= V.top && cy <= V.bottom; }));
      if (!cr.length) { out.push(`${name}: no credit inside its panel`); continue; }
      const txt = [...new Set(cr.map(it => it.block))].map(B => B.text).join(' ');
      const lic = [...txt.matchAll(LIC_RE)].map(m => m[0]);
      if (!lic.length) out.push(`${name}: credit has no licence ("${short(txt, 50)}")`);
      for (const l of lic) if (!LIC_OK(l)) out.push(`${name}: licence "${l}" not on allowlist (public domain, CC0, CC BY x.x, CC BY-SA x.x)`); }
    return { fail: out }; };

  const res = {};
  for (const k of Object.keys(C)) { try { res[k] = C[k](); } catch (e) { res[k] = { fail: [`check crashed: ${e.message}`] }; } }
  return { res, hasRoles, untagged, shot: shotOnSlide };
}

// ------------------------------------------------------------------ driver
(async () => {
  const b = await chromium.launch(fs.existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const D = path.resolve(dir);
  let fails = 0, badSlides = 0, shots = [], header = false;
  for (let i = 1; i <= +n; i++) {
    if (ONLY && !ONLY.has(i)) continue;
    if (!PAN || i === 1 || (ONLY && i === Math.min(...ONLY))) {
      const f = `${D}/${PAN || `slide-${i}.html`}`;
      if (!fs.existsSync(f)) { console.error(`missing ${f}`); process.exit(2); }
      await p.goto(`file://${f}`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    }
    if (PAN) await p.evaluate(x => { document.body.style.transform = `translateX(${-x}px)`; }, (i - 1) * 1080);
    const r = await p.evaluate(pageLint, { i, n: +n });
    if (!header) { header = true;
      const rel = path.relative(process.cwd(), D); console.log(`lint ${rel.startsWith('..') ? D : rel || '.'} · ${PAN ? `panorama ${PAN}` : 'per-slide'} · ${n} slides`);
      console.log(r.hasRoles ? 'roles: data-role tags (untagged text falls back to heuristics, counted per slide)'
        : 'roles: NO data-role in this deck → HEURISTIC fallback (class names: ctr/ban/next/kick = chrome · cred/pcr/srcl = credit · ml/tag/pk/badge/stamp = art-label · board/checklist = screenshot · cta = closer; source-like text = credit; else font size ≥44 headline, ≥24 body, <24 label). Tag elements with data-role for exact results.');
    }
    if (r.shot) shots.push(i);
    let bad = 0; const lines = [];
    for (const [k, v] of Object.entries(r.res)) {
      if (SKIP.has(k)) continue;
      const ok = !v.fail.length; if (!ok) { bad += v.fail.length; }
      lines.push(`  ${k.padEnd(8)}${ok ? 'PASS' : 'FAIL'}${v.info ? '  ' + v.info : ''}`);
      if (k === 'words' && v.detail) lines.push(`           counted: ${v.detail.join(' | ') || '(none)'}`);
      v.fail.forEach(t => lines.push(`           ✗ ${t}`));
    }
    console.log(`s${i}${r.hasRoles && r.untagged ? ` (${r.untagged} untagged text nodes → heuristics)` : ''}${bad ? `  — ${bad} FAIL` : '  — pass'}`);
    lines.forEach(l => console.log(l));
    fails += bad; if (bad) badSlides++;
  }
  if (shots.length > 1 && !SKIP.has('words')) { fails++; console.log(`deck: FAIL ${shots.length} slides carry screenshot content (s${shots.join(', s')}); one screenshot slide per deck`); }
  await b.close();
  console.log(fails ? `${fails} FAIL (${badSlides} slide${badSlides === 1 ? '' : 's'})` : 'ALL PASS');
  process.exit(fails ? 1 : 0);
})();

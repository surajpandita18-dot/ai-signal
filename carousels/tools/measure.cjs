// Geometry gate for carousel slides. Usage: node measure.cjs <dir with slide-N.html> <n>
// Panorama decks (one wide <prefix>.html): PAN=<prefix>.html node measure.cjs <dir> <n> — each slide is checked in its own 1080 window; the route crossing a seam is not a clip.
// Mark art containers with data-art. Reports: text outside x∈[72,1008], SVG shapes cut by their frame, visual % (union of data-art boxes).
const { chromium } = require('playwright');
const [dir, n] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(require('fs').existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  let fail = 0;
  for (let i = 1; i <= +n; i++) {
    const PAN = process.env.PAN;
    await p.goto(`file://${require('path').resolve(dir)}/${PAN || `slide-${i}.html`}`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(100);
    if (PAN) await p.evaluate(x => { document.body.style.transform = `translateX(${-x}px)`; }, (i - 1) * 1080);
    const r = await p.evaluate((PAN) => {
      const off = q => q.right <= 0 || q.left >= 1080;
      const out = { text: [], clip: [], art: 0 };
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) {
        const t = w.currentNode; if (!t.textContent.trim()) continue;
        const el = t.parentElement; const cs = getComputedStyle(el);
        if (cs.visibility === 'hidden' || +cs.opacity === 0) continue;
        const rects = el.closest('svg') ? [el.getBoundingClientRect()] : (() => { const g = document.createRange(); g.selectNodeContents(t); return [...g.getClientRects()]; })();
        for (const q of rects) if (q.width && !off(q) && (q.left < 71.5 || q.right > 1008.5)) out.text.push(`${t.textContent.trim().slice(0, 30)} [${Math.round(q.left)}–${Math.round(q.right)}]`);
      }
      for (const s of document.querySelectorAll('svg:not(.grain)')) {
        const f = s.getBoundingClientRect();
        for (const e of s.querySelectorAll('rect,circle,path,line,text')) {
          const q = e.getBoundingClientRect(); if (!q.width && !q.height) continue; if (off(q) || (PAN && (q.left < 0 || q.right > 1080))) continue;
          const sw = parseFloat(getComputedStyle(e).strokeWidth) || 0; const tol = sw / 2 + 1;
          if (q.left < Math.max(f.left, 0) - tol || q.top < f.top - tol || q.right > Math.min(f.right, 1080) + tol || q.bottom > f.bottom + tol)
            out.clip.push(`${e.tagName} ${(e.textContent || '').slice(0, 12)} [${Math.round(q.left)},${Math.round(q.top)} → ${Math.round(q.right)},${Math.round(q.bottom)}]`);
        }
      }
      // visual: union of PAINTED boxes inside each [data-art] (never the container's own rect); hairlines <3px skipped
      // per [data-art] root: bounding box of its PAINTED descendants (never the container's own transparent rect; hairlines <3px skipped).
      // visual = union area of those per-root boxes. Mark captions/legends inside art with data-cap to exclude them.
      // page-wide real content (text, SVG shapes except data-bg, images), used to decide if a plain fill is a real frame
      const PAGE = [];
      { const tw0 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (tw0.nextNode()) { const t = tw0.currentNode; if (!t.textContent.trim() || t.parentElement.closest('.top')) continue;
          const el = t.parentElement; if (el.closest('svg')) { PAGE.push(el.getBoundingClientRect()); continue; }
          if (!el.closest('[data-art]')) continue;   // HTML text counts as art content only inside an art root
          const g = document.createRange(); g.selectNodeContents(t); for (const q of g.getClientRects()) PAGE.push(q); }
        for (const e of document.querySelectorAll('svg:not(.grain) :is(rect,circle,path,polygon,ellipse,line), img')) { if (e.hasAttribute('data-bg')) continue;
          const q = e.getBoundingClientRect(); if (q.width >= 3 && q.height >= 3) PAGE.push(q); } }
      const roots = [];
      const painted = e => { if (e.closest('[data-cap]')) return false;
        if (['rect','circle','path','polygon','ellipse','text','IMG'].includes(e.tagName)) return true;
        const cs = getComputedStyle(e); const z = c => !c || c === 'transparent' || /rgba\(.*,\s*0\)$/.test(c);
        return !z(cs.backgroundColor) || cs.backgroundImage !== 'none' || ((parseFloat(cs.borderTopWidth) + parseFloat(cs.borderLeftWidth)) > 0 && !z(cs.borderTopColor)); };
      for (const root of document.querySelectorAll('[data-art]')) {
        const c = root.getBoundingClientRect(); const ov = getComputedStyle(root).overflow !== 'visible' || root.tagName === 'svg';
        const bs = [];
        const push = q => { if (PAN && off(q)) return; if (ov) q = { left: Math.max(q.left, c.left), top: Math.max(q.top, c.top), right: Math.min(q.right, c.right), bottom: Math.min(q.bottom, c.bottom) };
          if (q.right - q.left >= 3 && q.bottom - q.top >= 3) bs.push(q); };
        // plain fills (the root's own background, or anything marked data-bg) count only if real content spans >=80% of them
        const fills = [];
        for (const e of [root, ...root.querySelectorAll('*')]) { if (!painted(e)) continue;
          const rcs = getComputedStyle(e); const framed = parseFloat(rcs.borderTopWidth) > 0 || rcs.outlineStyle !== 'none' || rcs.boxShadow !== 'none';
          const isFill = (e === root && rcs.backgroundColor !== 'rgba(0, 0, 0, 0)' && !['IMG','svg'].includes(e.tagName) && !framed) || e.hasAttribute('data-bg');
          if (isFill) fills.push(e); else push(e.getBoundingClientRect()); }
        const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        while (tw.nextNode()) { const t = tw.currentNode; if (!t.textContent.trim() || t.parentElement.closest('svg') || t.parentElement.closest('[data-cap]')) continue;
          const g = document.createRange(); g.selectNodeContents(t); for (const q of g.getClientRects()) push(q); }
        for (const e of fills) { const F = e.getBoundingClientRect(); const ins = PAGE.filter(q => q.left >= F.left - 2 && q.right <= F.right + 2 && q.top >= F.top - 2 && q.bottom <= F.bottom + 2).filter(q => q.right > F.left && q.left < F.right && q.bottom > F.top && q.top < F.bottom);
          if (!ins.length) continue; const w = Math.min(F.right, Math.max(...ins.map(q => q.right))) - Math.max(F.left, Math.min(...ins.map(q => q.left)));
          const h = Math.min(F.bottom, Math.max(...ins.map(q => q.bottom))) - Math.max(F.top, Math.min(...ins.map(q => q.top)));
          if (w >= .8 * F.width && h >= .8 * F.height) push(F); }
        if (bs.length && !(PAN && bs.every(off))) roots.push({ left: Math.max(0, Math.min(...bs.map(q => q.left))), right: Math.min(1080, Math.max(...bs.map(q => q.right))),
          top: Math.max(0, Math.min(...bs.map(q => q.top))), bottom: Math.min(1350, Math.max(...bs.map(q => q.bottom))) });
      }
      // HTML clipping: text partly cut by an overflow-hidden ancestor (fully hidden is fine)
      out.hclip = [];
      for (const box of document.querySelectorAll('body *')) {
        if (box.closest('svg')) continue; const cs = getComputedStyle(box); if (cs.overflow === 'visible') continue;
        const c = box.getBoundingClientRect(); const tw2 = document.createTreeWalker(box, NodeFilter.SHOW_TEXT);
        while (tw2.nextNode()) { const t = tw2.currentNode; if (!t.textContent.trim()) continue; const g = document.createRange(); g.selectNodeContents(t);
          for (const q of g.getClientRects()) { const inter = q.right > c.left && q.left < c.right && q.bottom > c.top && q.top < c.bottom;
            const inside = q.left >= c.left - 1 && q.right <= c.right + 1 && q.top >= c.top - 1 && q.bottom <= c.bottom + 1;
            if (inter && !inside) out.hclip.push(`${t.textContent.trim().slice(0, 20)} cut by ${box.tagName}`); } }
      }
      // stamp clearance: >=16px from any text, SVG shape, img, and from the edges/outline of any box that contains it
      out.stamp = [];
      for (const st of document.querySelectorAll('[data-stamp]')) {
        const B = st.getBoundingClientRect(); if (PAN && off(B)) continue; const cx = (B.left + B.right) / 2, cy = (B.top + B.bottom) / 2, rr = st.offsetWidth / 2; let min = 1e9, who = '';
        const S = { left: cx - rr, right: cx + rr, top: cy - rr, bottom: cy + rr };
        const gapTo = q => { const dx = Math.max(q.left - cx, cx - q.right, 0), dy = Math.max(q.top - cy, cy - q.bottom, 0); return Math.hypot(dx, dy) - rr; };
        const tw3 = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (tw3.nextNode()) { const t = tw3.currentNode; if (!t.textContent.trim() || st.contains(t) || t.parentElement.closest('.top')) continue;
          const el = t.parentElement; const rs = el.closest('svg') ? [el.getBoundingClientRect()] : (() => { const g = document.createRange(); g.selectNodeContents(t); return [...g.getClientRects()]; })();
          for (const q of rs) { const d = gapTo(q); if (d < min) { min = d; who = t.textContent.trim().slice(0, 20); } } }
        for (const e of document.querySelectorAll('svg:not(.grain) circle, svg:not(.grain) rect, svg:not(.grain) path, img')) { const d = gapTo(e.getBoundingClientRect()); if (d < min) { min = d; who = e.tagName; } }
        for (const e of document.querySelectorAll('body *')) { if (e === st || st.contains(e) || e.closest('svg')) continue;
          const cs = getComputedStyle(e); const q = e.getBoundingClientRect(); if (!(q.left <= cx && cx <= q.right && q.top <= cy && cy <= q.bottom)) continue; if (q.width >= 1070 && q.height >= 1340) continue;
          const ow = cs.outlineStyle !== 'none' ? parseFloat(cs.outlineWidth) : 0; const inset = parseFloat(cs.borderTopWidth) + (ow ? Math.max(0, -parseFloat(cs.outlineOffset)) + ow : 0);
          if (!inset && cs.backgroundColor === 'rgba(0, 0, 0, 0)') continue;
          const d = Math.min(S.left - q.left, q.right - S.right, S.top - q.top, q.bottom - S.bottom) - inset; if (d < min) { min = d; who = 'edge of ' + e.tagName; } }
        if (min < 16) out.stamp.push(`${st.textContent.replace(/\s+/g, ' ').trim().slice(0, 16)} ${Math.round(min)}px from ${who}`);
      }
      out.box = roots.map(q => [q.left, q.top, q.right, q.bottom].map(Math.round).join(',')).join(' + ');
      let cells = 0;
      for (let y = 0; y < 1350; y += 2) for (let x = 0; x < 1080; x += 2) if (roots.some(q => x >= q.left && x < q.right && y >= q.top && y < q.bottom)) cells++;
      out.art = cells * 4 / (1080 * 1350) * 100;
      return out;
    }, !!process.env.PAN);
    const bad = r.text.length || r.clip.length || r.hclip.length || r.stamp.length || r.art < 50;
    if (bad) fail++;
    console.log(`s${i}: visual ${r.art.toFixed(1)}% box ${r.box}${r.art < 50 ? ' FAIL' : ''} | text-out ${r.text.length} | clipped ${r.clip.length + r.hclip.length} | stamp ${r.stamp.length ? 'FAIL' : 'ok'}`);
    r.text.forEach(t => console.log('   text  ', t)); r.clip.forEach(t => console.log('   clip  ', t)); r.hclip.forEach(t => console.log('   hclip ', t)); r.stamp.forEach(t => console.log('   stamp ', t));
  }
  await b.close(); console.log(fail ? `${fail} slide(s) FAIL` : 'ALL PASS'); process.exit(fail ? 1 : 0);
})();

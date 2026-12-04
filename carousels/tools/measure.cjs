// Geometry gate for carousel slides. Usage: node measure.cjs <dir with slide-N.html> <n>
// Mark art containers with data-art. Reports: text outside x∈[72,1008], SVG shapes cut by their frame, visual % (union of data-art boxes).
const { chromium } = require('playwright');
const [dir, n] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  let fail = 0;
  for (let i = 1; i <= +n; i++) {
    await p.goto(`file://${require('path').resolve(dir)}/slide-${i}.html`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(100);
    const r = await p.evaluate(() => {
      const out = { text: [], clip: [], art: 0 };
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) {
        const t = w.currentNode; if (!t.textContent.trim()) continue;
        const el = t.parentElement; const cs = getComputedStyle(el);
        if (cs.visibility === 'hidden' || +cs.opacity === 0) continue;
        const rects = el.closest('svg') ? [el.getBoundingClientRect()] : (() => { const g = document.createRange(); g.selectNodeContents(t); return [...g.getClientRects()]; })();
        for (const q of rects) if (q.width && (q.left < 71.5 || q.right > 1008.5)) out.text.push(`${t.textContent.trim().slice(0, 30)} [${Math.round(q.left)}–${Math.round(q.right)}]`);
      }
      for (const s of document.querySelectorAll('svg:not(.grain)')) {
        const f = s.getBoundingClientRect();
        for (const e of s.querySelectorAll('rect,circle,path,line,text')) {
          const q = e.getBoundingClientRect(); if (!q.width && !q.height) continue;
          const sw = parseFloat(getComputedStyle(e).strokeWidth) || 0; const tol = sw / 2 + 1;
          if (q.left < Math.max(f.left, 0) - tol || q.top < f.top - tol || q.right > Math.min(f.right, 1080) + tol || q.bottom > f.bottom + tol)
            out.clip.push(`${e.tagName} ${(e.textContent || '').slice(0, 12)} [${Math.round(q.left)},${Math.round(q.top)} → ${Math.round(q.right)},${Math.round(q.bottom)}]`);
        }
      }
      // visual: union of data-art boxes on a 4px grid
      const boxes = [...document.querySelectorAll('[data-art]')].map(e => e.getBoundingClientRect());
      let cells = 0;
      for (let y = 0; y < 1350; y += 4) for (let x = 0; x < 1080; x += 4) if (boxes.some(q => x >= q.left && x < q.right && y >= q.top && y < q.bottom)) cells++;
      out.art = cells * 16 / (1080 * 1350) * 100;
      return out;
    });
    const bad = r.text.length || r.clip.length || r.art < 50;
    if (bad) fail++;
    console.log(`s${i}: visual ${r.art.toFixed(1)}%${r.art < 50 ? ' FAIL' : ''} | text-out ${r.text.length} | clipped ${r.clip.length}`);
    r.text.forEach(t => console.log('   text  ', t)); r.clip.forEach(t => console.log('   clip  ', t));
  }
  await b.close(); console.log(fail ? `${fail} slide(s) FAIL` : 'ALL PASS'); process.exit(fail ? 1 : 0);
})();

// Word count + honest visual %: node count2.cjs <dir> <n>
// Words: all visible text except elements marked data-nc (header, counter, NEXT bar, credits, source lines, art labels, stamps).
// Honest visual: union of [data-art] boxes MINUS [data-card] text cards and the NEXT bar (grid sampled every 2px).
const { chromium } = require('playwright'); const path = require('path');
const [dir, n] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 1; i <= +n; i++) {
    await p.goto(`file://${path.resolve(dir)}/slide-${i}.html`); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => {
      const words = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) { const t = w.currentNode; const el = t.parentElement; if (!t.textContent.trim() || el.closest('[data-nc],style,svg')) continue;
        words.push(...t.textContent.split(/\s+/).filter(x => /[A-Za-z0-9$]/.test(x))); }
      const box = s => [...document.querySelectorAll(s)].map(e => e.getBoundingClientRect());
      const art = box('[data-art]'), cut = box('[data-card], .next, .bar');
      let c = 0; for (let y = 0; y < 1350; y += 2) for (let x = 0; x < 1080; x += 2) {
        const inn = q => x >= q.left && x < q.right && y >= q.top && y < q.bottom;
        if (art.some(inn) && !cut.some(inn)) c++; }
      return { n: words.length, words: words.join(' '), vis: c * 4 / 1458000 * 100 };
    });
    console.log(`s${i}: words ${r.n} · honest visual ${r.vis.toFixed(1)}%\n    ${r.words}`);
  }
  await b.close();
})();

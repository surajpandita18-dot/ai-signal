// Render v2 slides: node render2.cjs <dir> <prefix> <n>  → <prefix>-slide-N.png, contact.png, words.txt (counted [data-w] text)
const { chromium } = require('playwright'); const fs = require('fs');
const [dir, prefix, n] = process.argv.slice(2); const D = __dirname + '/' + dir;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const words = [];
  for (let i = 1; i <= +n; i++) {
    await p.goto(`file://${D}/slide-${i}.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
    await p.screenshot({ path: `${D}/${prefix}-slide-${i}.png` });
    const w = await p.evaluate(() => [...document.querySelectorAll('[data-w]')].filter(e => !e.parentElement.closest('[data-w]'))
      .map(e => e.innerText.replace(/\s+/g, ' ').trim()));
    const c = w.join(' ').split(/\s+/).filter(t => /[\p{L}\p{N}]/u.test(t)).length;
    words.push(`s${i} ${c}: ${w.join(' | ')}`);
  }
  fs.writeFileSync(`${D}/words.txt`, words.join('\n') + '\n'); console.log(words.map(l => l.split(':')[0]).join(' · '));
  const imgs = Array.from({ length: +n }, (_, i) => `<img src="data:image/png;base64,${fs.readFileSync(`${D}/${prefix}-slide-${i + 1}.png`).toString('base64')}" style="width:360px;height:450px;margin:6px">`).join('');
  await p.setViewportSize({ width: 1872, height: 940 });
  await p.setContent(`<body style="margin:0;background:#888;display:flex;flex-wrap:wrap">${imgs}</body>`);
  await p.waitForTimeout(400); await p.screenshot({ path: `${D}/contact.png` });
  await b.close(); console.log('rendered');
})();

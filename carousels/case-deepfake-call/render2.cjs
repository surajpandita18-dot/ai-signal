// Render v2 slides: node render2.cjs <dir> <n>  -> <dir>/case-slide-N.png + contact.png
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [dir, n] = process.argv.slice(2); const D = path.resolve(__dirname, dir);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 1; i <= +n; i++) {
    await p.goto(`file://${D}/slide-${i}.html`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
    await p.screenshot({ path: `${D}/case-slide-${i}.png` });
  }
  const imgs = Array.from({ length: +n }, (_, i) => `<img src="data:image/png;base64,${fs.readFileSync(`${D}/case-slide-${i + 1}.png`).toString('base64')}" style="width:360px;height:450px;margin:6px">`).join('');
  await p.setViewportSize({ width: 2244, height: 948 });
  await p.setContent(`<body style="margin:0;background:#888;display:flex;flex-wrap:wrap">${imgs}</body>`);
  await p.waitForTimeout(500); await p.screenshot({ path: `${D}/contact.png` });
  await b.close(); console.log('rendered', n);
})();

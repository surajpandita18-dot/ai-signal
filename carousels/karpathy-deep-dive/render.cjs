const { chromium } = require('playwright');
const path = require('path');
const D = __dirname;
(async()=>{
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
for (let i = 1; i <= 9; i++) {
  await p.goto(`file://${D}/slide-${i}.html`);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(150);
  await p.screenshot({ path: `${D}/karpathy-slide-${i}.png` });
}
// contact sheet
const imgs = Array.from({ length: 9 }, (_, i) => `<img src="file://${D}/karpathy-slide-${i + 1}.png" style="width:360px;height:450px;margin:6px">`).join('');
await p.setViewportSize({ width: 1500, height: 1410 });
await p.setContent(`<body style="margin:0;background:#888;display:flex;flex-wrap:wrap">${imgs}</body>`);
await p.waitForTimeout(300);
await p.screenshot({ path: `${D}/contact.png` });
await b.close();
console.log('rendered');
})();

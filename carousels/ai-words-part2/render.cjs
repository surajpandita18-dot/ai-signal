const { chromium } = require('playwright');
const [dir, prefix, n] = process.argv.slice(2); const D = __dirname + '/' + dir;
(async()=>{
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
for (let i = 1; i <= +n; i++) {
  await p.goto(`file://${D}/slide-${i}.html`);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(120);
  await p.screenshot({ path: `${D}/${prefix}-slide-${i}.png` });
}
const fs=require('fs');
const imgs = Array.from({ length: +n }, (_, i) => `<img src="data:image/png;base64,${fs.readFileSync(`${D}/${prefix}-slide-${i+1}.png`).toString('base64')}" style="width:360px;height:450px;margin:6px">`).join('');
await p.setViewportSize({ width: 1872, height: 1410 });
await p.setContent(`<body style="margin:0;background:#888;display:flex;flex-wrap:wrap">${imgs}</body>`);
await p.waitForTimeout(400);
await p.screenshot({ path: `${D}/contact.png` });
await b.close(); console.log('rendered', dir);
})();

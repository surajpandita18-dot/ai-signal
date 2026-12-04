// Renders v2/slide-N.html → v2/diffusion-slide-N.png + v2/contact.png. Usage: NODE_PATH=node_modules node render-v2.cjs [dir]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const D = path.join(__dirname, process.argv[2] || 'v2');
(async () => {
  const b = await chromium.launch(fs.existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (let i = 1; i <= 10; i++) {
    await p.goto(`file://${D}/slide-${i}.html`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
    await p.screenshot({ path: `${D}/diffusion-slide-${i}.png` });
  }
  const imgs = Array.from({ length: 10 }, (_, i) => `<img src="data:image/png;base64,${fs.readFileSync(`${D}/diffusion-slide-${i + 1}.png`).toString('base64')}" style="width:360px;height:450px;margin:6px">`).join('');
  await p.setViewportSize({ width: 1872, height: 924 });
  await p.setContent(`<body style="margin:0;background:#888;display:flex;flex-wrap:wrap">${imgs}</body>`);
  await p.waitForTimeout(400); await p.screenshot({ path: `${D}/contact.png` });
  await b.close(); console.log('rendered', D);
})();

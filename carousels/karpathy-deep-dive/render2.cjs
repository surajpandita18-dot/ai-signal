// Render v2/slide-N.html → v2/karpathy-slide-N.png + v2/contact.png.  NODE_PATH=../diffusion/node_modules node render2.cjs
const { chromium } = require('playwright'); const fs = require('fs');
const D = __dirname + "/v2", N = 10;
(async () => {
  const b = await chromium.launch(fs.existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (let i = 1; i <= N; i++) {
    await p.goto(`file://${D}/slide-${i}.html`); await p.evaluate(() => document.fonts.ready);
    await p.evaluate(() => Promise.all([...document.images].map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; }))));
    await p.waitForTimeout(150); await p.screenshot({ path: `${D}/karpathy-slide-${i}.png` });
  }
  const imgs = Array.from({ length: N }, (_, i) => `<img src="data:image/png;base64,${fs.readFileSync(`${D}/karpathy-slide-${i + 1}.png`).toString('base64')}" style="width:360px;height:450px;margin:6px">`).join('');
  await p.setViewportSize({ width: 1872, height: 1410 });
  await p.setContent(`<body style="margin:0;background:#888;display:flex;flex-wrap:wrap">${imgs}</body>`);
  await p.waitForTimeout(400); await p.screenshot({ path: `${D}/contact.png` });
  await b.close(); console.log('rendered');
})();

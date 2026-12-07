// Like render-slides.js but makes PNG previews with Playwright (no pdftoppm needed).
// Usage: node render-slides-pw.js <input.html> <out-dir> <name>
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const [, , input, outDir, name] = process.argv;
fs.mkdirSync(outDir, { recursive: true });
(async () => {
  const b = await chromium.launch({ executablePath: process.env.PW_CHROME || undefined });
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + path.resolve(input));
  await p.evaluate(() => document.fonts.ready);
  const issues = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('section.page').forEach((pg, i) => {
      const body = pg.querySelector('.page-body');
      const br = body.getBoundingClientRect();
      body.querySelectorAll('*').forEach(el => {
        const r = el.getBoundingClientRect();
        if (!r.width || !r.height) return;
        if (r.right > br.right + 1 || r.bottom > br.bottom + 1)
          out.push(`slide ${i + 1}: "${(el.textContent || el.tagName).trim().slice(0, 50)}"`);
      });
    });
    return [...new Set(out)];
  });
  console.log(issues.length ? 'OVERFLOW:\n' + issues.join('\n') : 'no overflow');
  await p.pdf({ path: path.join(outDir, name + '.pdf'), width: '1080px', height: '1350px', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  const secs = await p.$$('section.page');
  for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: path.join(outDir, `${name}-p${i + 1}.png`) });
  const imgs = secs.map((_, i) => `<img src="${name}-p${i + 1}.png" style="height:420px">`).join('');
  const sheet = path.resolve(outDir, name + '-contact.html');
  fs.writeFileSync(sheet, `<body style="margin:0;background:#777;display:flex;flex-wrap:wrap;gap:6px;padding:6px;width:1388px">${imgs}</body>`);
  const p2 = await b.newPage({ viewport: { width: 1400, height: 600 } });
  await p2.goto('file://' + sheet);
  await p2.waitForTimeout(300);
  await p2.screenshot({ path: path.join(outDir, name + '-contact.png'), fullPage: true });
  await b.close();
  console.log('slides:', secs.length);
})();

// THINKSAFARI HTML -> PDF renderer.
// Usage: node render-pdf.js <input.html> <out-dir> <name>
// Pages are <section class="page"> elements sized 210x297mm. Prints overflow warnings,
// writes <name>.pdf, per-page PNG previews and a contact sheet.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const { execSync } = require('child_process');

const [, , input, outDir, name] = process.argv;
if (!input || !outDir || !name) { console.error('usage: node render-pdf.js in.html outdir name'); process.exit(1); }
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + path.resolve(input));
  await p.evaluate(() => document.fonts.ready);
  const issues = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('section.page').forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      const mm = pr.width / 210 * 0.42;
      pg.querySelectorAll('.page-body *').forEach(el => {
        const r = el.getBoundingClientRect();
        if (!r.width || !r.height) return;
        if (r.right > pr.right - 12 * mm + 1 || r.bottom > pr.bottom - 14 * mm + 1)
          out.push(`page ${i + 1}: "${(el.textContent || el.tagName).trim().slice(0, 50)}"`);
      });
      // text clipping inside fixed boxes
      pg.querySelectorAll('.page-body *').forEach(el => {
        if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible')
          out.push(`page ${i + 1}: clipped "${el.textContent.trim().slice(0, 40)}"`);
      });
    });
    return [...new Set(out)];
  });
  console.log(issues.length ? 'OVERFLOW:\n' + issues.join('\n') : 'no overflow');
  const pdf = path.join(outDir, name + '.pdf');
  await p.pdf({ path: pdf, width: "1080px", height: "1350px", printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close();
  execSync(`pdftoppm -r 110 -png "${pdf}" "${path.join(outDir, name + '-p')}"`);
  execSync(`pdftoppm -r 40 -png "${pdf}" "${path.join(outDir, 'thumb')}"`);
  const thumbs = fs.readdirSync(outDir).filter(f => f.startsWith('thumb')).sort();
  const b2 = await chromium.launch();
  const p2 = await b2.newPage({ viewport: { width: 1400, height: 600 } });
  const sheet = path.resolve(outDir, '_contact.html');
  fs.writeFileSync(sheet, `<body style="margin:0;background:#777;display:flex;flex-wrap:wrap;gap:6px;padding:6px;width:1388px">${thumbs.map(t => `<img src="${t}" style="height:420px">`).join('')}</body>`);
  await p2.goto('file://' + sheet);
  await p2.waitForTimeout(300);
  await p2.screenshot({ path: path.join(outDir, 'contact.png'), fullPage: true });
  await b2.close();
  thumbs.forEach(t => fs.unlinkSync(path.join(outDir, t)));
  fs.unlinkSync(sheet);
  console.log('pages:', fs.readdirSync(outDir).filter(f => f.startsWith(name + '-p')).length);
})();

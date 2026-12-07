// Before/after sheet for Suraj: two rows of slides, a title + score line above each row.
//   node kit/beforeafter.cjs <before dir> <before prefix> <after dir> <after prefix> <out.jpg|png> "<before score line>" "<after score line>" [before title] [after title]
// Slides are <dir>/<prefix>-slide-1.png, -2.png … (as many as exist). Run with NODE_PATH=carousels/diffusion/node_modules.
// Local images only load from a file:// page, so the sheet is written to a temp HTML file and opened with page.goto (never setContent).
const { chromium } = require('playwright'); const fs = require('fs'), os = require('os'), path = require('path');
const [bd, bp, ad, ap, out, bs = '', as = '', bt = 'BEFORE', at = 'AFTER'] = process.argv.slice(2);
if (!bd || !bp || !ad || !ap || !out) { console.error('usage: node kit/beforeafter.cjs <before dir> <before prefix> <after dir> <after prefix> <out.jpg> "<before score>" "<after score>" [before title] [after title]'); process.exit(2); }
const slides = (d, p) => { const r = []; for (let i = 1; fs.existsSync(path.join(d, `${p}-slide-${i}.png`)); i++) r.push(path.resolve(d, `${p}-slide-${i}.png`)); return r; };
const B = slides(bd, bp), A = slides(ad, ap);
if (!B.length || !A.length) { console.error(`no slides found: before ${B.length} (${bd}/${bp}-slide-N.png), after ${A.length} (${ad}/${ap}-slide-N.png)`); process.exit(1); }
const TW = 216, TH = 270, GAP = 12, PAD = 40, N = Math.max(B.length, A.length);
const width = PAD * 2 + N * TW + (N - 1) * GAP;
const esc = s => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
const dots = s => esc(s).replace(/\s*·\s*/g, ' <span class="d">·</span> ');   // Overpass draws · with zero advance: set it in Plex Mono
const row = (t, score, imgs, c) => `<div class="t" style="color:${c}">${dots(t)}</div><div class="s">${dots(score)}</div>
  <div class="r">${imgs.map(f => `<img src="file://${f}">`).join('')}</div>`;
const html = `<!doctype html><meta charset="utf-8"><style>
  @font-face{font-family:OV;src:url('file://${path.resolve(__dirname, '../diffusion/node_modules/@fontsource/overpass/files/overpass-latin-900-normal.woff2')}');font-weight:900}
  @font-face{font-family:OV;src:url('file://${path.resolve(__dirname, '../diffusion/node_modules/@fontsource/overpass/files/overpass-latin-400-normal.woff2')}');font-weight:400}
  @font-face{font-family:PM;src:url('file://${path.resolve(__dirname, '../diffusion/node_modules/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2')}')}
  .d{font-family:PM;font-weight:400}
  body{margin:0;background:#1E1E1C;color:#fff;font-family:OV,sans-serif;width:${width}px;padding:${PAD}px;box-sizing:border-box}
  .t{font-weight:900;font-size:44px;margin-top:8px}.s{font-size:28px;color:#C9C4B8;margin:6px 0 18px}
  .r{display:flex;gap:${GAP}px;margin-bottom:${PAD}px}.r img{width:${TW}px;height:${TH}px;border-radius:4px;display:block}
</style><body>${row(bt, bs, B, '#FFFFFF')}${row(at, as, A, '#F2B33D')}</body>`;
(async () => {
  const tmp = path.join(os.tmpdir(), `kit-beforeafter-${process.pid}.html`); fs.writeFileSync(tmp, html);
  const b = await chromium.launch(fs.existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {});
  const p = await b.newPage({ viewport: { width, height: 400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready);
  const broken = await p.evaluate(() => Promise.all([...document.images].map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; })))
    .then(() => [...document.images].filter(im => !im.naturalWidth).length));
  if (broken) console.warn(`WARNING ${broken} image(s) did not load`);
  const jpg = /\.jpe?g$/i.test(out);
  await p.screenshot({ path: out, fullPage: true, type: jpg ? 'jpeg' : 'png', ...(jpg ? { quality: 88 } : {}) });
  await b.close(); fs.unlinkSync(tmp);
  console.log(`before/after → ${out} (${B.length} + ${A.length} slides)`);
})();

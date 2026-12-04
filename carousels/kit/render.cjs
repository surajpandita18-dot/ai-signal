// Render a deck to 1080×1350 PNGs + contact.png + strip.png (based on ai-metro-map/renderpan.cjs).
//   Panorama:  node kit/render.cjs <deck.html> <out dir> <prefix> <n>
//   Per-slide: node kit/render.cjs <dir with slide-N.html> <out dir> <prefix> <n> --per-slide
// Run with NODE_PATH=carousels/diffusion/node_modules. Output: <out>/<prefix>-slide-N.png, <out>/contact.png, <out>/strip.png.
const { chromium } = require('playwright'); const fs = require('fs'), os = require('os'), path = require('path');
const [src, out, prefix, n, flag] = process.argv.slice(2);
if (!src || !out || !prefix || !n) { console.error('usage: node kit/render.cjs <deck.html|dir> <out dir> <prefix> <n> [--per-slide]'); process.exit(2); }
const W = 1080, H = 1350, N = +n, per = flag === '--per-slide';
const slidePng = i => path.join(out, `${prefix}-slide-${i}.png`);

// local images only load from a page that is itself a file:// URL, so sheets are written to a temp file (never setContent)
async function sheet(p, body, w, h, file) {
  const tmp = path.join(os.tmpdir(), `kit-sheet-${process.pid}.html`);
  fs.writeFileSync(tmp, `<!doctype html><meta charset="utf-8"><body style="margin:0;background:#888">${body}</body>`);
  await p.setViewportSize({ width: w, height: h }); await p.goto('file://' + tmp);
  await p.evaluate(() => Promise.all([...document.images].map(im => im.complete ? 0 : new Promise(r => { im.onload = im.onerror = r; }))));
  await p.screenshot({ path: file }); fs.unlinkSync(tmp);
}
async function ready(p) {
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const bad = await p.evaluate(() => [...document.images].filter(im => !im.naturalWidth).map(im => im.getAttribute('src')));
  bad.forEach(s => console.warn('WARNING image did not load:', s));
}
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(fs.existsSync('/usr/bin/google-chrome') ? { executablePath: '/usr/bin/google-chrome' } : {});
  const p = await b.newPage({ viewport: { width: per ? W : W * N, height: H }, deviceScaleFactor: 1 });
  if (per) {
    for (let i = 1; i <= N; i++) { await p.goto('file://' + path.resolve(src, `slide-${i}.html`)); await ready(p); await p.screenshot({ path: slidePng(i) }); }
    const imgs = Array.from({ length: N }, (_, i) => `<img src="file://${path.resolve(slidePng(i + 1))}" style="display:block;float:left;width:${W}px;height:${H}px">`).join('');
    await sheet(p, imgs, W * N, H, path.join(out, 'strip.png'));
  } else {
    await p.goto('file://' + path.resolve(src)); await ready(p);
    for (let i = 0; i < N; i++) await p.screenshot({ path: slidePng(i + 1), clip: { x: i * W, y: 0, width: W, height: H } });
    await p.screenshot({ path: path.join(out, 'strip.png') });
  }
  const cols = Math.min(5, N), rows = Math.ceil(N / cols);
  const thumbs = Array.from({ length: N }, (_, i) => `<img src="file://${path.resolve(slidePng(i + 1))}" style="width:360px;height:450px;margin:6px;float:left">`).join('');
  await sheet(p, thumbs, cols * 372, rows * 462, path.join(out, 'contact.png'));
  await b.close(); console.log(`rendered ${N} slides → ${out}`);
})();

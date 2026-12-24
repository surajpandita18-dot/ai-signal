// reelkit cover: draw a thumbnail-style cover (1080x1920 PNG) for frame 0 of a reel.
// usage: node engine/cover.mjs <spec.json> <out.png>
// spec: {title: "5 *papers* every AI engineer must know", sub?: "explained in 2 minutes", bg?: "/abs/frame.jpg", dim?: 0.72,
//        hi?: "#F5B83D", subColor?: "#7C74FF", tag?: "AI EXPLAINED", handle?: "@thinksafari", px?: 132, y?: 560}
// Layout keeps everything inside the 4:5 grid crop (y 285..1635) and away from the reel UI.
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { fileURLToPath } from 'url';
const LEMO = process.env.LEMO_LIB || '/Users/surajpandita/lemo-opuscar';
const { chromium } = createRequire(path.join(LEMO, 'package.json'))('playwright-core');
const KIT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [specPath, out] = process.argv.slice(2);
const S = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const title = esc(S.title).replace(/\*([^*]+)\*/g, '<span class="hi">$1</span>');
const F = f => 'file://' + path.join(KIT, 'fonts', f);
const html = `<!doctype html><html><head><style>
@font-face{font-family:Inter;font-weight:800;src:url(${F('inter-latin-800-normal.woff2')})}
@font-face{font-family:Inter;font-weight:900;src:url(${F('inter-latin-900-normal.woff2')})}
@font-face{font-family:Inter;font-weight:600;src:url(${F('inter-latin-600-normal.woff2')})}
@font-face{font-family:Serif;font-style:italic;src:url(${F('instrument-serif-latin-400-italic.woff2')})}
html,body{margin:0;width:1080px;height:1920px;background:#000;overflow:hidden}
.bg{position:absolute;inset:0;background:${S.bg ? `url(file://${S.bg}) center/cover` : '#000'}}
.dim{position:absolute;inset:0;background:rgba(0,0,0,${S.dim ?? (S.bg ? 0.72 : 0)})}
.wrap{position:absolute;left:70px;right:70px;top:${S.y ?? 560}px;text-align:center}
.tag{display:inline-block;font:600 34px Inter;letter-spacing:4px;color:#000;background:${S.subColor || '#7C74FF'};padding:10px 22px;border-radius:40px;margin-bottom:44px}
.t{font:900 ${S.px ?? 132}px/1.04 Inter;letter-spacing:-3px;color:#fff}
.hi{background:${S.hi || '#F5B83D'};color:#000;padding:0 14px;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sub{margin-top:46px;font:italic 70px/1.1 Serif;color:${S.subColor || '#7C74FF'}}
.h{position:absolute;left:0;right:0;top:1540px;text-align:center;font:600 34px Inter;color:#9a9a9a}
</style></head><body><div class="bg"></div><div class="dim"></div>
<div class="wrap">${S.tag ? `<div class="tag">${esc(S.tag)}</div><br>` : ''}<div class="t">${title}</div>${S.sub ? `<div class="sub">${esc(S.sub)}</div>` : ''}</div>
<div class="h">${esc(S.handle ?? '@thinksafari')}</div></body></html>`;
const tmp = path.join(path.dirname(path.resolve(out)), '.cover.html'); fs.writeFileSync(tmp, html);
const browser = await chromium.launch({ executablePath: process.env.PLAYWRIGHT_CHROME || undefined, args: ['--allow-file-access-from-files'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto('file://' + tmp); await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: out }); await browser.close(); fs.unlinkSync(tmp);
console.log('cover ->', out);

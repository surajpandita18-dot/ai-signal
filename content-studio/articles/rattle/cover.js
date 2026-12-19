const { chromium } = require('playwright'); const path = require('path');
const F = path.join(__dirname, '..', '..', 'last-24-hours-in-ai', 'fonts') + '/';
const R = '#E5383B', B = '#2F6FEB', Y = '#FFC83D', K = '#151515';
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:H;src:url(file://${F}inter-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:H;src:url(file://${F}inter-latin-600-normal.woff2);font-weight:600}
*{margin:0;padding:0;box-sizing:border-box}body{width:1920px;height:1080px;background:#fff;font-family:H;color:${K};position:relative;overflow:hidden}
h1{position:absolute;left:120px;top:150px;width:1000px;font-weight:800;font-size:104px;line-height:1.02;letter-spacing:-.035em}
.sub{position:absolute;left:120px;top:620px;width:1040px;font-weight:600;font-size:42px;line-height:1.3;color:#444}
.by{position:absolute;left:120px;bottom:90px;font-weight:600;font-size:30px;color:#666;display:flex;align-items:center;gap:18px}
.mono{width:60px;height:60px;border-radius:50%;background:#9C4A2E;color:#fff;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center}
</style></head><body>
<h1>AI can now prove its code is correct.</h1>
<div class="sub">It still can't prove you asked for the right thing.<br><span style="color:${R}">What the Rattle headlines missed.</span></div>
<svg style="position:absolute;right:90px;top:170px" width="680" height="820" viewBox="0 0 680 820"><defs><filter id="w"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter></defs>
<g filter="url(#w)" stroke="${K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<rect x="60" y="40" width="440" height="560" rx="26" fill="#fff"/>
<path d="M120 140 L420 140 M120 210 L380 210 M120 280 L410 280 M120 350 L330 350" fill="none"/>
<path d="M130 430 l50 50 l100 -110" fill="none" stroke="#2F9E44" stroke-width="16"/>
<text x="250" y="555" font-family="H" font-size="40" font-weight="800" fill="${K}" stroke="none" text-anchor="middle">PROVED</text>
<rect x="330" y="520" width="300" height="230" rx="22" fill="${Y}" transform="rotate(6 480 635)"/>
<text x="480" y="620" font-family="H" font-size="40" font-weight="800" fill="${K}" stroke="none" text-anchor="middle" transform="rotate(6 480 635)">but is the</text>
<text x="480" y="680" font-family="H" font-size="44" font-weight="800" fill="${R}" stroke="none" text-anchor="middle" transform="rotate(6 480 635)">SPEC right?</text>
</g></svg>
<div class="by"><div class="mono">SP</div>Suraj Pandita · AI Product Manager</div>
</body></html>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const f = path.join(__dirname, '.cover.html'); require('fs').writeFileSync(f, html); await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(__dirname, 'linkedin-article-cover.png') }); await b.close(); console.log('ok'); })();

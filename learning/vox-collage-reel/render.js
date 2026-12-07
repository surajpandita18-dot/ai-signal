// Usage: node render.js <dir> [fps] [onlyTimes comma list]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = process.argv[2];
  const fps = +(process.argv[3] || 30);
  const only = process.argv[4] ? process.argv[4].split(',').map(Number) : null;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  // paper background, rendered once
  await page.goto('file://' + path.join(dir, 'paper.html'));
  await page.screenshot({ path: path.join(dir, 'paper.png') });
  await page.goto('file://' + path.join(dir, process.env.REEL||'reel.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const times = only || Array.from({ length: Math.round((+process.env.DUR||26.5) * fps) }, (_, i) => i / fps);
  let n = 0;
  for (const t of times) {
    await page.evaluate((t) => window.render(t), t);
    const name = only ? `check_${t}.jpg` : `f/${String(n).padStart(4, '0')}.jpg`;
    await page.screenshot({ path: path.join(dir, name), type: 'jpeg', quality: 92 });
    n++;
  }
  await browser.close();
  console.log('frames', n);
})();

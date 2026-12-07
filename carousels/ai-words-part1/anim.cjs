const { chromium } = require('playwright');
(async()=>{
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
await p.goto(`file://${__dirname}/cover-anim.html`);
await p.evaluate(() => document.fonts.ready);
await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
const FPS=30, DUR=7.5;
for (let f=0; f<FPS*DUR; f++){
  await p.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), f*1000/FPS);
  await p.screenshot({ path: `${__dirname}/frames/f${String(f).padStart(4,'0')}.png` });
}
await b.close(); console.log('frames');
})();

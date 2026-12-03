const { chromium } = require('playwright');
const [dir, DUR] = process.argv.slice(2); const D = __dirname + '/' + dir;
(async()=>{
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
await p.goto(`file://${D}/cover-anim.html`);
await p.evaluate(() => document.fonts.ready);
await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
const FPS=30;
for (let f=0; f<FPS*+DUR; f++){
  await p.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), f*1000/FPS);
  await p.screenshot({ path: `${__dirname}/frames/f${String(f).padStart(4,'0')}.png` });
}
await b.close(); console.log('frames');
})();

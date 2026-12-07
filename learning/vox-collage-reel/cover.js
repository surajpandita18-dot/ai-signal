const { chromium } = require('playwright');const path=require('path');
(async()=>{const [reel,t,html,out]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,reel),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.evaluate(([t,html])=>{window.render(+t);document.getElementById('cap').style.display='none';document.getElementById('stage').insertAdjacentHTML('beforeend',html)},[t,html]);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(__dirname,out),type:'jpeg',quality:94});await b.close()})();

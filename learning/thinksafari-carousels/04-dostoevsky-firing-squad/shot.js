const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/slides.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const s=await p.$$('.s');for(let i=0;i<s.length;i++)await s[i].screenshot({path:__dirname+`/dostoevsky-slide-${i+1}.png`});console.log(s.length);await b.close()})();

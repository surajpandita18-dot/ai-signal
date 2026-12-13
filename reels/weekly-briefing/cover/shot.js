const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8765/weekly-briefing/cover/c.html');await p.evaluate(()=>document.fonts.ready);
for(const id of ['a','b']){await p.evaluate(id=>{document.querySelectorAll('body>div').forEach(d=>d.style.display=d.id==id?'block':'none')},id);await p.waitForTimeout(300);await p.screenshot({path:`cover_${id}.jpg`,type:'jpeg',quality:93})}
await b.close()})();

const fs=require('fs'),{chromium}=require('playwright');const D=__dirname;
const names=['robot'];const icons={};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+D+'/stage.html');await pg.evaluate(()=>document.fonts.ready);
await pg.evaluate(t=>{window.init(t,{})},JSON.parse(fs.readFileSync(D+'/fake_tok.json')));await pg.evaluate(()=>window.cover());
await pg.screenshot({path:D+'/cover.png'});await b.close()})();

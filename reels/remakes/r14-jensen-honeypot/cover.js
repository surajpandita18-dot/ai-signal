const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+D+'/stage.html');await p.waitForFunction(()=>window.init);await p.evaluate(()=>document.fonts.ready);
await p.evaluate(t=>window.init(t),JSON.parse(fs.readFileSync(D+'/tok.json')));await p.evaluate(()=>window.coverDraw());await p.screenshot({path:D+'/cover.jpg',type:'jpeg',quality:92});await b.close()})();

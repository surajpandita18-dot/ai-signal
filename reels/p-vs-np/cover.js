const fs=require('fs'),{chromium}=require('playwright');const tok=JSON.parse(fs.readFileSync(__dirname+'/tok.json'));
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});const pg=await b.newPage({viewport:{width:1080,height:1920}});
pg.on('pageerror',e=>console.log('ERR',e.message));await pg.goto('file://'+__dirname+'/stage.html');await pg.waitForFunction(()=>window.init);await pg.evaluate(t=>window.init(t),tok);await pg.evaluate(()=>window.cover());
await pg.screenshot({path:__dirname+'/cover.jpg',type:'jpeg',quality:94});await b.close()})()

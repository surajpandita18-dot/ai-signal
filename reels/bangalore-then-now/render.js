const fs=require('fs'),path=require('path'),{spawn}=require('child_process'),{chromium}=require('playwright');
const D=__dirname, FPS=30;
const tok=JSON.parse(fs.readFileSync(process.env.TOK||D+'/tok.json'));
const names=[];
const icons={};for(const n of names){const s=fs.readFileSync(D+'/node_modules/@tabler/icons/icons/outline/'+n+'.svg','utf8');icons[n]=s.replace(/^[\s\S]*?<svg[^>]*>/,'').replace(/<\/svg>\s*$/,'')}
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});const pg=await b.newPage({viewport:{width:1080,height:1920}});
 pg.on('console',m=>{if(!/GL Driver/.test(m.text()))console.log('PAGE',m.text())});pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto('file://'+D+'/stage.html');await pg.waitForFunction(()=>window.init,null,{timeout:60000});await pg.evaluate(()=>document.fonts.ready);
 const n=await pg.evaluate(([t,i])=>window.init(t,i),[tok,icons]);console.log('scenes',n);
 const mode=process.argv[2];
 if(mode==="stills"){for(const t of process.argv.slice(3).map(Number)){for(let q=1.5;q>0;q-=1/30)await pg.evaluate(t=>window.frame(t),Math.max(0,t-q));await pg.evaluate(t=>window.frame(t),t);await pg.screenshot({path:`${D}/st/s_${t.toFixed(2).padStart(7,"0")}.png`});}await b.close();return}
 const END=tok[tok.length-1].e+1.0, N=Math.round(END*FPS); const F0=mode==='range'?+process.argv[3]:0, F1=mode==='range'?+process.argv[4]:N; const OUT=mode==='range'?D+'/seg.mp4':D+'/video_raw.mp4';
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',OUT]);
 for(let f=F0;f<F1;f++){await pg.evaluate(t=>window.frame(t),f/FPS);const buf=await pg.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(f%300===0)console.log(f,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',END)})();

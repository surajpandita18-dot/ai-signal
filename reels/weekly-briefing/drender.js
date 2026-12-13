const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const D=__dirname;const mode=process.argv[2];const FPS=30;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pg=await b.newPage({viewport:{width:1080,height:1920}});
pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>{const s=m.text();if(!/GL Driver|GPU stall/.test(s))console.log('PAGE',s)});
await pg.goto('http://localhost:8765/weekly-briefing/stage.html');await pg.waitForFunction('window.ready',null,{timeout:120000});
const env=null;const tok=JSON.parse(fs.readFileSync(process.env.TOK||D+'/tok.json'));const dur=tok[tok.length-1].e+2.0;
const n=await pg.evaluate(([a,b,c])=>window.init(a,b,c),[tok,dur,env]);console.log('events',n,'dur',dur.toFixed(2));
await pg.evaluate(()=>document.fonts.ready);
if(mode==='events'){fs.writeFileSync(D+'/events.json',JSON.stringify(await pg.evaluate(()=>window.EV)));await b.close();return}
if(mode==='stills'){fs.mkdirSync(D+'/st',{recursive:true});for(const t of process.argv.slice(3).map(Number)){await pg.evaluate(t=>window.frame(t),t);await pg.screenshot({path:`${D}/st/s_${t.toFixed(2).padStart(6,'0')}.jpg`,type:'jpeg',quality:85})}await b.close();return}
const N=Math.round(dur*FPS);const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',D+'/video_raw.mp4']);
for(let i=0;i<N;i++){await pg.evaluate(t=>window.frame(t),i/FPS);const buf=await pg.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(i,'/',N)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done');await b.close()})();

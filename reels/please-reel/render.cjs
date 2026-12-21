const { chromium } = require('playwright');
const { spawn } = require('child_process');(async()=>{
const dir=process.argv[2], FPS=30;
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+dir+'/reel.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
const total=await p.evaluate(()=>window.TOTAL);
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',''+FPS,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart',dir+'/ai-please-reel.mp4'],{stdio:['pipe','ignore','inherit']});
for(let f=0;f<total*FPS;f++){await p.evaluate(t=>render(t),f/FPS); ff.stdin.write(await p.screenshot({type:'jpeg',quality:92}));}
ff.stdin.end(); await new Promise(r=>ff.on('close',r));
for(const [t,n] of [[1.8,'a'],[13.5,'b'],[27,'c']]){await p.evaluate(t=>render(t),t);await p.screenshot({path:`/tmp/claude-0/s/955341209006/scratchpad/f${n}.png`});}
await b.close();
})();

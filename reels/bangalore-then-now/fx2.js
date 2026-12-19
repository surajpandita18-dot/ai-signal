// ===== v2 physics + cinematic layer (overrides)
function spr(t,f=2.2,z=.38){if(t<=0)return 0;const w=2*Math.PI*f,wd=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(wd*t)+z*w/wd*Math.sin(wd*t))}
let LT=0,SHI=0,CAMX=0,CAMY=0,IMP=-9;const SEEN={};
function appear(key){const k=SHI+'|'+key;if(SEEN[k]===undefined)SEEN[k]=LT;return LT-SEEN[k]}
// text: spring entrance (overshoot), slight rotation settle, parallax opposite to camera
function bigT(s,y,size=110,col='#fff',font='900',box=null,rot=0,x=W/2){const a=appear(s+y);const p=spr(a,2.4,.36);if(p<=0.001)return;
 X.save();X.translate(x-CAMX*1.6,y-CAMY*1.6+(1-p)*90);X.rotate(rot+(1-p)*.12);const sc=.55+.45*p;X.scale(sc,sc);X.globalAlpha=cl(a/.06);X.font=`${font} ${size}px Inter`;const w=X.measureText(s).width;
 if(box){X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=30;X.shadowOffsetY=12;X.fillStyle=box;X.fillRect(-w/2-24,-size*.62,w+48,size*1.24);X.shadowColor='transparent'}
 else{X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=24}
 txt(s,0,size*.04,`${font} ${size}px Inter`,col);X.restore()}
// years: gravity drop + bounce (restitution .38) + squash, camera impulse on landing
function dropY(t,h0=760,T=.26,e=.38){const g=2*h0/(T*T);if(t<T)return{h:h0-0.5*g*t*t,land:-1};let v=g*T*e,tt=t-T,k=0;while(k<4){const fl=2*v/g;if(tt<fl)return{h:v*tt-0.5*g*tt*tt,land:tt+k*0,since:t-T,k};tt-=fl;v*=e;k++}return{h:0,since:t-T,k}}
function yearT(y,lt,yy=420,lab=null){const a=appear('Y'+y);const d=dropY(a);if(a>=.26&&IMP<SH[SHI].s)IMP=SH[SHI].s+.26+(a-a);const si=a>=.26?Math.exp(-(a-.26)*14):0;
 X.save();X.translate(W/2-CAMX*1.6,yy-d.h-CAMY*1.6);X.scale(1+.16*si,1-.2*si);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=40;X.shadowOffsetY=20;txt(String(y),0,0,'300px SerifI',YEL);X.restore();
 if(lab){const p=spr(a-.3,2.4,.4);if(p>0){X.save();X.globalAlpha=cl(p);X.translate(W/2,yy+150+(1-p)*40);txt(lab,0,0,'800 40px Inter','#fff');X.restore()}}
 if(a>.26&&a<.6){X.save();X.globalAlpha=.5*(1-(a-.26)/.34);X.fillStyle=YEL;for(let i=0;i<14;i++){const ang=Math.PI*(i/13),r=(a-.26)*900;X.fillRect(W/2+Math.cos(ang)*r*1.4-4,yy+110-Math.sin(ang)*r*.25,8,8)}X.restore()}}
// area plate: slides in on a spring with overshoot, underline wipes
function plate(n,lt,y=330){const a=appear('P'+n);const p=spr(a,1.9,.42);X.save();X.translate(-(1-p)*1000-CAMX*1.6,-CAMY*1.6);X.font='900 108px Inter';const w=X.measureText(n).width;X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=36;X.shadowOffsetY=14;X.fillStyle=YEL;X.fillRect(60,y-80,w+70,160);X.shadowColor='transparent';txt(n,95,y+4,'900 108px Inter','#111','left');
 const q=cl((a-.25)/.3);X.fillStyle='#fff';X.fillRect(95,y+100,260*ease(q),4);X.globalAlpha=q;txt('BENGALURU',95,y+140,'800 34px Inter','#fff','left');X.restore()}
// cinematic finish: warm/teal wash, vignette, light leak, dust, gate weave
function finish(t,lt,major){X.save();X.globalCompositeOperation='soft-light';X.fillStyle='rgba(255,170,90,.16)';X.fillRect(0,0,W,H*.55);X.fillStyle='rgba(40,110,130,.16)';X.fillRect(0,H*.55,W,H*.45);X.restore();
 const vg=X.createRadialGradient(W/2,H*.45,H*.25,W/2,H*.5,H*.78);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');X.fillStyle=vg;X.fillRect(0,0,W,H);
 if(major&&lt<.7){const k=Math.sin(Math.PI*cl(lt/.7));X.save();X.globalCompositeOperation='screen';const cx=W*(1.1-lt*1.2),g=X.createRadialGradient(cx,H*.3,0,cx,H*.3,W*.9);g.addColorStop(0,`rgba(255,140,40,${.55*k})`);g.addColorStop(.5,`rgba(255,60,30,${.2*k})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,0,W,H);X.restore()}
 const f=Math.floor(t*24);X.save();X.fillStyle='rgba(255,245,220,.5)';for(let i=0;i<3;i++){if(rnd(f*3.3+i)<.6)continue;X.beginPath();X.arc(rnd(f+i*7.7)*W,rnd(f*1.7+i)*H,1+rnd(f+i)*3,0,7);X.fill()}if(rnd(f*.37)>.93){X.fillRect(rnd(f*.9)*W,0,1.5,H)}X.restore()}
function smear(px,a=1){if(px<2)return;const s=snap();const n=7;X.save();X.globalAlpha=a;X.drawImage(s,0,0);X.globalAlpha=1/n;for(let i=0;i<n;i++)X.drawImage(s,(i-(n-1)/2)*px/(n-1),0);X.restore()}
window.frame=async(t)=>{let i=0;for(let k=0;k<SH.length;k++)if(SH[k].s<=t)i=k;const sc=SH[i];const lt=t-sc.s;SHI=i;
 for(const id of sc.v){const v=VID[id];if(!v)continue;const off=(sc.off&&sc.off[id])||0;const want=((lt*(sc.rate||1)+off)%Math.max(.5,v.duration-.1));if(Math.abs(v.currentTime-want)>0.001){v.currentTime=want;await new Promise(r=>{v.onseeked=r})}}
 const SL=1.0,k=Math.floor(lt/SL),nx=SH[i+1]?SH[i+1].s:1e9;const sub=(k>0&&nx-(sc.s+k*SL)>0.4)?k:Math.max(0,k-1);SUBZ=[1,1.12,1.05,1.18][sub%4];SUBX=[0,.1,-.1,.05][sub%4];const llt=lt-sub*SL;LT=lt;
 // handheld camera: layered low-freq sines (inertia), plus landing impulse
 CAMX=Math.sin(t*.9)*5+Math.sin(t*2.3+1)*2.5;CAMY=Math.sin(t*.7+2)*4+Math.cos(t*1.9)*2;const ia=t-IMP;const shk=(ia>0&&ia<.5)?Math.exp(-ia*9)*26*Math.sin(ia*60):0;
 const dir=(i%2?1:-1);const ps=spr(llt,2.3,.5),pz=1+0.085*(1-ps);const wx=sub===0?dir*70*(1-spr(lt,2.6,.55)):0;
 X.save();X.translate(W/2+CAMX+wx,H/2+CAMY+shk);X.rotate(Math.sin(t*.6)*.004);X.scale(pz*1.02,pz*1.02);X.translate(-W/2,-H/2);sc.f(lt,t);X.restore();
 if(sub===0&&lt<.16&&i>0){const v=(1-spr(lt,2.6,.55));smear(260*v*v+40*(1-lt/.16))}else if(sub>0&&llt<.08)smear(90*(1-llt/.08));
 const major=i>0&&SH[i-1]&&T.some(w=>Math.abs(w.s-0.05-sc.s)<.02&&T.indexOf(w)===T.findIndex(z=>z.l===w.l));finish(t,lt,major);
 if(sc.tw)tw2(t);else if(!sc.nocap)capChunk(t,sc.endcap?1000:1150,sc.endcap?86:78);
 if(i>0&&lt<0.08&&(sc.gl||0)>.25)glitch(t,(sc.gl)*(1-lt/0.08),i*13.7);grain(t,.1);{const e=T[T.length-1].e;if(t>e+.2){X.fillStyle=`rgba(0,0,0,${cl((t-e-.2)/.4)})`;X.fillRect(0,0,W,H)}}};

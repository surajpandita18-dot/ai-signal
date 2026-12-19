// ===== documentary engine: 2.5D parallax photos, ink map, timeline ribbon, zoom-through transitions
const VID={};let SH=[],SHI=0,LT=0;const SEEN={};const LAY={};
function A(l,x,occ=0){const ws=T.filter(w=>w.l===l);if(typeof x==='number')return ws[Math.min(x,ws.length-1)].s;let c=0;for(const w of ws){if(clean(w.w)===x){if(c===occ)return w.s;c++}}console.log('NF',l,x);return ws[0].s}
function clean(s){return s.toLowerCase().replace(/[^a-z0-9']/g,'')}
function lineEnd(l){const ws=T.filter(x=>x.l===l);return ws[ws.length-1].e}
function spr(t,f=2.2,z=.38){if(t<=0)return 0;const w=2*Math.PI*f,wd=w*Math.sqrt(1-z*z);return 1-Math.exp(-z*w*t)*(Math.cos(wd*t)+z*w/wd*Math.sin(wd*t))}
function appear(key){const k=SHI+'|'+key;if(SEEN[k]===undefined)SEEN[k]=LT;return LT-SEEN[k]}
const sm=p=>{p=cl(p);return p*p*(3-2*p)};
const ERA={old:'grayscale(1) contrast(1.18) brightness(.82)',sep:'sepia(.65) saturate(.85) contrast(1.12) brightness(.8)',fade:'sepia(.25) saturate(.7) contrast(1.06) brightness(.86)',col:'saturate(1.08) contrast(1.06) brightness(.88)',dark:'saturate(.3) contrast(1.25) brightness(.42)',night:'saturate(.5) contrast(1.2) brightness(.55) hue-rotate(-8deg)'};
// ---------- 2.5D parallax from depth maps
async function mkLayers(k,src){const im=IM[k];const d=await load(src);if(!im||!d)return;const w=im.width,h=im.height;
 const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.drawImage(d,0,0,w,h);const dd=g.getImageData(0,0,w,h).data;
 let mn=255,mx=0;for(let i=0;i<w*h;i+=7){const v=dd[i*4];if(v<mn)mn=v;if(v>mx)mx=v}
 const ci=document.createElement('canvas');ci.width=w;ci.height=h;const gi=ci.getContext('2d');gi.drawImage(im,0,0);const id=gi.getImageData(0,0,w,h).data;const out=[];
 for(const th of [.38,.62,.84]){const o=document.createElement('canvas');o.width=w;o.height=h;const go=o.getContext('2d');const od=go.createImageData(w,h);
  for(let i=0;i<w*h;i++){const v=(dd[i*4]-mn)/(mx-mn+1e-6);const a=cl((v-th)/.07+.5);if(a<=0)continue;const j=i*4;od.data[j]=id[j];od.data[j+1]=id[j+1];od.data[j+2]=id[j+2];od.data[j+3]=a*255}
  go.putImageData(od,0,0);out.push({c:o,d:th})}LAY[k]=out}
function coverO(im,z,fx,fy,ox=0,oy=0){const s=Math.max(W/im.width,H/im.height)*z,dw=im.width*s,dh=im.height*s;X.drawImage(im,(W-dw)*fx+ox,(H-dh)*fy+oy,dw,dh)}
// o: z0,z1 zoom, x0,x1,y0,y1 focal (0..1), par parallax strength, dur seconds of the move
function PX(k,lt,g,o={}){const im=IM[k];if(!im)return;const dur=o.dur||4,p=cl(lt/dur);const q=p;const z=(o.z0||1.08)+((o.z1||1.22)-(o.z0||1.08))*q;
 const fx=(o.x0??.5)+((o.x1??.5)-(o.x0??.5))*q,fy=(o.y0??.5)+((o.y1??.5)-(o.y0??.5))*q;const par=o.par??1;
 X.filter=ERA[g]||g;coverO(im,z,fx,fy);const L=LAY[k];
 if(L&&par>0)for(const l of L){const k2=(l.d-.2)*par;const zl=z*(1+k2*.09*q);const ox=(fx-.5-(o.x0??.5)+.5)*0+((o.x1??.5)-(o.x0??.5))*k2*-220*q+k2*-40*q,oy=k2*30*q;coverO(l.c,zl,fx,fy,ox,oy)}
 X.filter='none'}
function V(id,lt,g,z0=1.1,z1=1.25,dur=4,fx=.5,fy=.5){const v=VID[id];if(!v)return;X.filter=ERA[g]||g;const z=z0+(z1-z0)*cl(lt/dur);const s=Math.max(W/v.videoWidth,H/v.videoHeight)*z,dw=v.videoWidth*s,dh=v.videoHeight*s;X.drawImage(v,(W-dw)*fx,(H-dh)*fy,dw,dh);X.filter='none'}
function fireScreen(lt,a=1,y=.4){const v=VID['17724'];if(!v)return;X.save();X.globalCompositeOperation='screen';X.globalAlpha=a;X.filter='contrast(1.1) saturate(1.3) brightness(.85)';const s=Math.max(W/v.videoWidth,H*(1-y)/v.videoHeight)*1.15,dw=v.videoWidth*s,dh=v.videoHeight*s;X.drawImage(v,(W-dw)/2,H-dh*.97,dw,dh);X.restore();X.filter='none'}
// ---------- type
function serif(s,y,size,col='#fff',lt=99,key=null,x=W/2,al='center'){const a=key?appear(key):lt;const p=sm(a/.6);if(p<=0)return;X.save();X.globalAlpha=p;X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=30;txt(s,x,y+(1-p)*24,`${size}px Serif`,col,al);X.restore()}
function serifI(s,y,size,col='#fff',key=null,x=W/2,al='center'){const a=key?appear(key):99;const p=sm(a/.6);if(p<=0)return;X.save();X.globalAlpha=p;X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=30;txt(s,x,y+(1-p)*24,`${size}px SerifI`,col,al);X.restore()}
function lower3(title,sub,key){const a=appear(key);const p=sm(a/.5);if(p<=0)return;X.save();X.globalAlpha=p;const y=1130;X.fillStyle=YEL;X.fillRect(70,y-70,6,150*p);
 X.shadowColor='rgba(0,0,0,.8)';X.shadowBlur=24;txt(title,100,y-8,'96px Serif','#fff','left');txt(sub,104,y+58,'600 28px Inter','rgba(255,255,255,.85)','left');X.restore()}
function tagS(s,y=1650){X.save();X.globalAlpha=.8;txt(s,W/2,y,'500 24px Inter','rgba(255,255,255,.85)');X.restore()}
const YEL='#E8B44A';
// ---------- timeline ribbon (years)
let RIB=null;
function ribbon(t){if(!RIB)return;const a=t-RIB.t0;const p=spr(a,1.8,.55);X.save();const y=215;X.globalAlpha=.9*cl(a/.3+(RIB.prev?1:0));
 X.strokeStyle='rgba(255,255,255,.55)';X.lineWidth=2;X.beginPath();X.moveTo(70,y);X.lineTo(W-150,y);X.stroke();
 const off=(1-p)*(RIB.dir||1)*120;for(let i=-6;i<=6;i++){const x=W/2-40+i*70+off;if(x<70||x>W-150)continue;X.fillStyle='rgba(255,255,255,.6)';X.fillRect(x-1,y-(i%2?8:16),2,i%2?16:32)}
 X.shadowColor='rgba(0,0,0,.8)';X.shadowBlur=20;X.globalAlpha=1;
 if(RIB.prev&&p<1){X.globalAlpha=1-cl(p*1.4);txt(RIB.prev,W/2-40+off-RIB.dir*0,y+78-(p)*40,'78px SerifI','#fff')}
 X.globalAlpha=cl(p*1.3);txt(RIB.yr,W/2-40,y+78+(1-p)*40,'78px SerifI',YEL);X.restore()}
function setYear(yr,t,dir=1){if(RIB&&RIB.yr===yr)return;if(!RIB||RIB.key!==SHI+yr){RIB={yr,prev:RIB?RIB.yr:null,t0:t,dir,key:SHI+yr}}}
// ---------- ink map (km coords, Bellandur Lake at 0,0)
const MP={kor:[-5.4,-.5],wf:[8.7,-4.3],ec:[-1,9.5],mg:[-6.8,-5]};
let MAPN=null;
function mx(x,cam){return W/2+(x-cam.cx)*55*cam.z} function my(y,cam){return H*.46+(y-cam.cy)*55*cam.z}
function inkLine(pts,cam,p=1,col='#2a2520',wd=4,seed=1,dash=null,doff=0){if(p<=0)return;const n=pts.length;X.save();X.strokeStyle=col;X.lineWidth=wd;X.lineCap='round';X.lineJoin='round';if(dash){X.setLineDash(dash);X.lineDashOffset=doff}X.beginPath();
 const tot=Math.max(1,Math.floor((n-1)*p*20));for(let i=0;i<=tot;i++){const f=i/20,k=Math.min(n-2,Math.floor(f)),u=f-k;const x=pts[k][0]+(pts[k+1][0]-pts[k][0])*u,y=pts[k][1]+(pts[k+1][1]-pts[k][1])*u;const j=(rnd(seed+i*.37)-.5)*.06;
  const sx=mx(x+j,cam),sy=my(y-j,cam);i?X.lineTo(sx,sy):X.moveTo(sx,sy)}X.stroke();X.restore()}
function lakeShape(cam,fire=0,glow=0){const pts=[];for(let i=0;i<40;i++){const a=i/40*Math.PI*2;const r=1+.18*Math.sin(a*3+1)+.1*Math.sin(a*5);pts.push([Math.cos(a)*1.9*r,Math.sin(a)*.85*r+.25*Math.cos(a*2)])}
 X.save();X.beginPath();pts.forEach((q,i)=>{const x=mx(q[0],cam),y=my(q[1],cam);i?X.lineTo(x,y):X.moveTo(x,y)});X.closePath();
 X.fillStyle=fire?`rgb(${150+80*fire},${120-50*fire},${110-80*fire})`:'#8fa7ad';X.fill();X.strokeStyle='#2a2520';X.lineWidth=4;X.stroke();X.clip();
 X.strokeStyle='rgba(30,40,45,.35)';X.lineWidth=2;for(let k=-30;k<30;k++){X.beginPath();X.moveTo(mx(-3,cam),my(k*.12,cam));X.lineTo(mx(3,cam),my(k*.12+.6,cam));X.stroke()}X.restore();
 if(glow>0){X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(mx(0,cam),my(0,cam),0,mx(0,cam),my(0,cam),220*cam.z*glow);g.addColorStop(0,'rgba(255,120,30,.9)');g.addColorStop(1,'rgba(255,60,0,0)');X.fillStyle=g;X.fillRect(0,0,W,H);X.restore()}}
function pin(k,label,sub,cam,p,col='#2a2520'){if(p<=0)return;const [x,y]=MP[k];const sx=mx(x,cam),sy=my(y,cam);const r=14*spr(p*1.2,2,.45);X.fillStyle=col;X.beginPath();X.arc(sx,sy,Math.max(0,r),0,7);X.fill();X.strokeStyle='#EDE4D0';X.lineWidth=4;X.stroke();
 X.save();X.globalAlpha=cl(p*2);const al=x>4?'right':'left',dx=x>4?-26:26;txt(label,sx+dx,sy-8,'64px Serif','#2a2520',al);if(sub)txt(sub,sx+dx,sy+46,'italic 42px Serif','#7a3b22',al);X.restore()}
function flow(from,cam,p,t,col='#3d6f86'){if(p<=0)return;const [x,y]=MP[from];const pts=[[x,y],[x*.66,y*.5+.6],[x*.33,y*.3+.3],[x*.12,y*.1]];inkLine(pts,cam,p,col,7,9,[18,16],-t*60)}
function mapDraw(cam,st,t){X.fillStyle='#EDE4D0';X.fillRect(0,0,W,H);
 X.save();X.globalAlpha=.25;X.strokeStyle='#b9ab8e';X.lineWidth=1;for(let i=-20;i<=20;i++){X.beginPath();X.moveTo(mx(i*2,cam),0);X.lineTo(mx(i*2,cam),H);X.stroke();X.beginPath();X.moveTo(0,my(i*2,cam));X.lineTo(W,my(i*2,cam));X.stroke()}X.restore();
 // ring road + old roads (faint)
 const ring=[];for(let i=0;i<=60;i++){const a=i/60*Math.PI*2;ring.push([-3.5+Math.cos(a)*7.6,-3.2+Math.sin(a)*7.2])}inkLine(ring,cam,st.ring??1,'rgba(42,37,32,.35)',3,3,[10,10]);
 if(st.boom)for(let i=0;i<260*st.boom;i++){const a=rnd(i*1.3)*6.283,r=1.8+rnd(i*2.1)*9;const x=Math.cos(a)*r*1.1-1.5,y=Math.sin(a)*r*.9-1;X.fillStyle=`rgba(42,37,32,${.25+rnd(i)*.35})`;const s=(5+rnd(i*3)*9)*cam.z;X.fillRect(mx(x,cam),my(y,cam),s,s)}
 if(st.drain){for(const k of ['kor','mg'])flow(k,cam,st.drain,t,st.red?'#8a3a24':'#3d6f86');for(const q of [[-7,2.5],[-4,-6.5],[-8.5,-1.5]]){MP.tmp=q;flow('tmp',cam,st.drain,t,st.red?'#8a3a24':'#3d6f86')}}
 if(st.wfL)inkLine([[0,0],[3,-1.5],[6,-3],[8.7,-4.3]],cam,st.wfL,'#2a2520',4,5,[4,10]);
 if(st.ecL)inkLine([[0,0],[-.5,3],[-.8,6],[-1,9.5]],cam,st.ecL,'#2a2520',4,7,[4,10]);
 if(st.korF)flow('kor',cam,st.korF,t);
 lakeShape(cam,st.fire||0,st.glow||0);
 X.save();txt('BELLANDUR',mx(0,cam),my(1.75,cam),`${Math.round(40*Math.min(1.6,cam.z))}px Serif`,'#2a2520');txt('LAKE',mx(0,cam),my(2.45,cam),`${Math.round(40*Math.min(1.6,cam.z))}px Serif`,'#2a2520');X.restore();
 pin('wf','Whitefield',st.wfS,cam,st.wf||0);pin('ec','Electronic City',st.ecS,cam,st.ec||0);pin('kor','Koramangala',st.korS,cam,st.kor||0);pin('mg','City centre',null,cam,st.mg||0,'rgba(42,37,32,.6)');
 // compass + scale note
 X.save();X.globalAlpha=.7;txt('N',W-150,330,'40px Serif','#2a2520');X.fillStyle='#2a2520';X.beginPath();X.moveTo(W-150,355);X.lineTo(W-162,395);X.lineTo(W-138,395);X.fill();txt('Approximate positions',W/2,1720,'italic 26px Serif','#6b5d48');X.restore()}
function camLerp(a,b,p){p=eio(p);return{cx:a.cx+(b.cx-a.cx)*p,cy:a.cy+(b.cy-a.cy)*p,z:a.z*Math.pow(b.z/a.z,p)}}
// ---------- Flipkart day-one card (paper)
function fkCard(lt){const a=appear('fk');const p=spr(a,1.8,.5);X.save();X.translate(W/2,720+(1-p)*120);X.rotate(-.04+(1-p)*.06);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=50;X.shadowOffsetY=24;X.fillStyle='#F1EADB';X.fillRect(-380,-250,760,500);X.shadowColor='transparent';
 X.strokeStyle='rgba(0,0,0,.15)';for(let i=0;i<9;i++){X.beginPath();X.moveTo(-340,-140+i*44);X.lineTo(340,-140+i*44);X.stroke()}
 txt('Day one',0,-185,'italic 52px Serif','#7a3b22');txt('2BHK flat',0,-80,'96px Serif','#1b1a17');const q=cl((a-.4)/.4);X.globalAlpha=q;txt('447-C, 12th Main',0,30,'600 44px Mono','#333');txt('Koramangala 4th Block',0,95,'600 40px Mono','#333');txt('Sept 2007 · selling books online',0,170,'italic 40px Serif','#7a3b22');X.restore()}
// ---------- shot list
function build(){const sh=[];const S=(l,x,f,o={})=>sh.push(Object.assign({s:Math.max(0,A(l,x,o.occ||0)-0.08),f,v:[]},o));
 const M0={cx:0,cy:0,z:3.2},MW={cx:1.6,cy:2.2,z:1.12},MWF={cx:4.5,cy:-2.2,z:1.5},MEC={cx:-.5,cy:4.8,z:1.4},MKOR={cx:-2.6,cy:-.2,z:1.9};
 // L0 hook
 S(0,0,(lt,t)=>{setYear('2018',SH[SHI].s);PX('eut',lt,'night',{z0:1.25,z1:1.4,x0:.55,x1:.62,dur:3,par:1.2});fireScreen(lt,.55,.55);serif('THE ARMY WAS CALLED IN',560,74,'#fff',lt,'h1');tagS('Bellandur Lake · Wikimedia Commons · fire: illustrative footage')},{v:['17724'],off:{'17724':2}});
 S(0,'fight',(lt,t)=>{V('17724',lt,'contrast(1.05) saturate(1.2) brightness(.78)',1.3,1.5,2.5);serif('to fight a fire.',560,96,'#fff',lt,'h2');tagS('Illustrative footage')},{v:['17724'],off:{'17724':4},tr:'fade'});
 S(0,'on',(lt,t)=>{PX('eut',lt,'col',{z0:1.15,z1:1.3,x0:.45,x1:.55,dur:3,par:1.4});serifI('On a lake.',560,130,'#fff','h3');if(t>A(0,'inside')-.05)serifI('Inside Bangalore.',700,84,YEL,'h4')},{tr:'fade'});
 // L1 open question -> map pull-back
 S(1,0,(lt,t)=>{const c=camLerp(M0,MW,lt/3.2);mapDraw(c,{ring:cl(lt/2)},t);serifI('How does a lake catch fire?',520,76,'#2a2520','q')},{tr:'zoomin',noribbon:1});
 S(1,'everything',(lt,t)=>{mapDraw(MW,{ring:1,wf:cl(lt/.6),ec:cl((lt-.2)/.6),kor:cl((lt-.4)/.6),mg:cl((lt-.6)/.6),wfS:'?',ecS:'?',korS:'?'},t)},{noribbon:1});
 // L2 deep past
 S(2,0,(lt,t)=>{setYear('~1000 yrs ago',SH[SHI].s,-1);PX('v1890',lt,'old',{z0:1.1,z1:1.3,x0:.5,x1:.6,y0:.55,y1:.5,dur:4,par:1.6});tagS('Bangalore, c.1890 engraving · Wikimedia Commons (public domain) · illustrative')},{tr:'zoom',fp:[W/2,H*.46]});
 S(2,'villages',(lt,t)=>{PX('eut',lt,'sep',{z0:1.1,z1:1.28,x0:.35,x1:.5,dur:4,par:1.5});serifI('boat festivals',560,92,'#fff','bf');tagS('Bellandur Lake · farming & boat festivals: The News Minute')},{tr:'fade'});
 // L3 Whitefield 1882
 S(3,0,(lt,t)=>{setYear('1882',SH[SHI].s);const c=camLerp(MW,MWF,lt/2.2);mapDraw(c,{ring:1,wfL:cl(lt/1.5),wf:cl((lt-1)/.6),ec:.0,kor:0},t)},{tr:'fade'});
 S(3,'man',(lt,t)=>{PX('pete',lt,'old',{z0:1.15,z1:1.32,x0:.3,x1:.42,dur:4,par:1.6});tagS('Bangalore, 1890s · Wikimedia Commons (public domain)')},{tr:'zoom',fp:[mx(8.7,MWF),my(-4.3,MWF)]});
 S(3,'whitefield',(lt,t)=>{PX('pete',lt,'old',{z0:1.45,z1:1.55,x0:.75,x1:.8,dur:3,par:1.4});lower3('Whitefield','EAST OF THE LAKE · SET UP 1882 · CITIZEN MATTERS','l3')},{tr:'fade'});
 // L4 Electronic City 1978
 S(4,0,(lt,t)=>{setYear('1978',SH[SHI].s);const c=camLerp(MWF,MEC,lt/2.2);mapDraw(c,{ring:1,wf:1,wfS:'1882 · a village',ecL:cl(lt/1.5),ec:cl((lt-1)/.6)},t)},{tr:'fade'});
 S(4,'332',(lt,t)=>{V('41397',lt,'sep',1.15,1.35,4);const a=appear('332');const v=Math.round(332*cl(spr(a,1.2,.8)));serif(String(v),560,240,YEL,lt);serifI('acres of village land',720,64,'#fff','acr');tagS('Keonics, 1978 · Wikipedia / IISc Connect · illustrative footage')},{v:['41397'],off:{'41397':2},tr:'zoom',fp:[mx(-1,MEC),my(9.5,MEC)]});
 S(4,'india\'s',(lt,t)=>{PX('ecf',lt,'fade',{z0:1.1,z1:1.3,x0:.5,x1:.55,y0:.6,y1:.6,dur:4,par:1.3});serifI("India's Silicon Valley",560,80,'#fff','sv');if(t>A(4,'electronic')-.05)lower3('Electronic City','SOUTH OF THE LAKE · SET UP 1978','l4')},{tr:'fade'});
 // L5 tech park, colour arrives
 S(5,0,(lt,t)=>{setYear('late 1990s',SH[SHI].s);PX('itplA',lt,'fade',{z0:1.05,z1:1.22,x0:.5,x1:.5,y0:.25,y1:.4,dur:4,par:1.5})},{tr:'fade'});
 S(5,'giant',(lt,t)=>{PX('itpl2',lt,'col',{z0:1.08,z1:1.25,x0:.45,x1:.55,y0:.3,y1:.35,dur:3,par:1.4});lower3('ITPL','A GIANT TECH PARK · WHITEFIELD','l5')},{tr:'fade'});
 // L6 Flipkart upstream (re-hook)
 S(6,0,(lt,t)=>{setYear('2007',SH[SHI].s);const c=camLerp(MW,MKOR,lt/2);mapDraw(c,{ring:1,wf:1,wfS:'IT hub',ec:1,ecS:'tech hub',kor:cl(lt/.5),korF:cl((lt-.5)/1.2)},t);if(t>A(6,'upstream')-.05)serifI('upstream',my(-.5,c)+150,70,'#3d6f86','up',mx(-2.7,c))},{tr:'fade'});
 S(6,'two',(lt,t)=>{PX('kor',lt,'col',{z0:1.1,z1:1.25,x0:.4,x1:.55,dur:4,par:1.5});tagS('Koramangala · Wikimedia Commons')},{tr:'zoom',fp:[mx(-5.4,MKOR),my(-.5,MKOR)]});
 S(6,'start',(lt,t)=>{PX('kor',lt,'blur(10px) brightness(.45)',{z0:1.25,z1:1.3,par:0});fkCard(lt);tagS('Source: Flipkart Stories (447-C, 12th Main)',1500)},{tr:'fade'});
 S(6,'flipkart',(lt,t)=>{PX('forum',lt,'col',{z0:1.1,z1:1.25,x0:.4,x1:.5,dur:3,par:1.3});lower3('Flipkart','STARTED IN KORAMANGALA · 2007','l6')},{tr:'fade'});
 // L7 boom montage
 S(7,0,(lt,t)=>{setYear('2010s',SH[SHI].s);const c=camLerp(MW,{cx:0,cy:0,z:1.25},lt/3);mapDraw(c,{ring:1,boom:cl(lt/2),wf:1,ec:1,kor:1},t)},{tr:'fade'});
 S(7,'offices',(lt,t)=>{V('a1',lt,'col',1.1,1.25,2)},{v:['a1'],tr:'fade'});
 S(7,'homes',(lt,t)=>{V('a2',lt,'col',1.15,1.3,2)},{v:['a2'],tr:'fade'});
 S(7,'sewage',(lt,t)=>{mapDraw({cx:-2,cy:-.5,z:1.25},{ring:1,boom:1,wf:1,ec:1,kor:1,mg:1,drain:cl(lt/1.2),red:1},t);if(t>A(7,'same')-.05)serifI('the same lake',560,84,'#2a2520','sl')},{tr:'fade'});
 // L8 peak: dark, silence, fire
 S(8,0,(lt,t)=>{setYear('2015',SH[SHI].s);PX('eut',lt,'dark',{z0:1.2,z1:1.32,x0:.55,x1:.6,dur:3,par:1})},{tr:'dip'});
 S(8,'foam',(lt,t)=>{PX('eut',lt,'night',{z0:1.32,z1:1.42,x0:.6,x1:.62,dur:3,par:1});fireScreen(lt,cl(lt/.6),.45);serifI('catches fire.',560,110,'#fff','cf');tagS('Foam fire, May 2015 · Down To Earth · fire: illustrative footage')},{v:['17724'],off:{'17724':1},tr:'white'});
 // L9 again, again, army
 S(9,0,(lt,t)=>{setYear('2016',SH[SHI].s);mapDraw({cx:0,cy:0,z:2.4},{ring:1,boom:1,fire:1,glow:.6+.2*Math.sin(t*9)},t)},{tr:'fade'});
 S(9,'and',(lt,t)=>{setYear('2017',SH[SHI].s);mapDraw({cx:0,cy:0,z:3},{ring:1,boom:1,fire:1,glow:.8+.2*Math.sin(t*9)},t)});
 S(9,'2018',(lt,t)=>{setYear('2018',SH[SHI].s);PX('eut',lt,'night',{z0:1.25,z1:1.4,x0:.55,x1:.62,dur:3,par:1.2});fireScreen(lt,.6,.55);if(t>A(9,'army')-.05)serif('THE ARMY WAS CALLED IN',560,74,'#fff',lt,'h9');tagS('19 Jan 2018 · Scroll / PTI · fire: illustrative footage')},{v:['17724'],off:{'17724':2},tr:'fade'});
 // L10 the you ending, loops to frame 0
 S(10,0,(lt,t)=>{RIB=null;mapDraw(camLerp({cx:0,cy:0,z:1.6},MW,lt/2),{ring:1,boom:.6,wf:1,ec:1,kor:1,wfS:'village → IT hub',ecS:'farmland → tech city',korS:'village → Flipkart'},t)},{tr:'fade',noribbon:1});
 S(10,'even',(lt,t)=>{mapDraw({cx:0,cy:.3,z:2.6},{ring:1,boom:.6,wf:1,ec:1,kor:1,fire:.6},t);serifI('boat festivals → fire',my(3.4,{cx:0,cy:.3,z:2.6}),62,'#7a3b22','bf2')},{tr:'fade',noribbon:1});
 S(10,'what',(lt,t)=>{PX('eut',lt,'night',{z0:1.25,z1:1.3,x0:.55,x1:.58,dur:3,par:1.2});serifI('What will yours become?',560,80,'#fff','end')},{tr:'fade',noribbon:1});
 return sh}
// ---------- runtime
window.init=async(tok)=>{T=tok;for(const[k,v]of Object.entries(files))IM[k]=await load(A_+v);
 for(const[k,f]of [['eut','t_bell_eut'],['v1890','t12'],['pete','s04'],['itplA','t14'],['ecf','s14'],['kor','t02'],['itpl2','s09'],['forum','t03']])await mkLayers(k,'dep/'+f+'.png');
 SH=build();const ids=[...new Set(SH.flatMap(s=>s.v))];for(const id of ids){const v=document.createElement('video');v.muted=true;v.preload='auto';v.src=A_+'wv/'+id+'.webm';await new Promise(ok=>{v.onloadeddata=ok;v.onerror=()=>{console.log('vid err '+id);ok()}});VID[id]=v}return SH.length};
async function seekV(sc,lt){for(const id of sc.v){const v=VID[id];if(!v)continue;const off=(sc.off&&sc.off[id])||0;const want=(lt+off)%Math.max(.5,v.duration-.1);if(Math.abs(v.currentTime-want)>0.001){v.currentTime=want;await new Promise(r=>{v.onseeked=r})}}}
let CAMX=0,CAMY=0;
function drawShot(i,lt,t){SHI=i;LT=lt;const sc=SH[i];X.save();CAMX=Math.sin(t*.8)*4+Math.sin(t*2.1+1)*1.5;CAMY=Math.sin(t*.6+2)*3+Math.cos(t*1.7)*1.5;X.translate(W/2+CAMX,H/2+CAMY);X.rotate(Math.sin(t*.5)*.003);X.scale(1.015,1.015);X.translate(-W/2,-H/2);sc.f(lt,t);X.restore()}
const TRD={fade:.45,zoom:.6,zoomin:.6,dip:.9,white:.35};
window.frame=async(t)=>{let i=0;for(let k=0;k<SH.length;k++)if(SH[k].s<=t)i=k;const sc=SH[i];const lt=t-sc.s;const d=sc.tr?TRD[sc.tr]:0;
 if(i>0&&lt<d){const pv=SH[i-1],plt=t-pv.s;const p=eio(lt/d);
  if(sc.tr==='dip'){if(p<.5){await seekV(pv,plt);drawShot(i-1,plt,t);X.fillStyle=`rgba(0,0,0,${p*2})`;X.fillRect(0,0,W,H)}else{await seekV(sc,lt);drawShot(i,lt,t);X.fillStyle=`rgba(0,0,0,${(1-p)*2})`;X.fillRect(0,0,W,H)}}
  else{await seekV(pv,plt);drawShot(i-1,plt,t);const s=snap();await seekV(sc,lt);
   if(sc.tr==='zoomin'){// current starts small (pull-back feel): incoming grows from 0.6
    drawShot(i,lt,t);const c2=snap();X.drawImage(s,0,0);X.save();X.globalAlpha=p;const z=.7+.3*p;X.translate(W/2,H/2);X.scale(z,z);X.translate(-W/2,-H/2);X.drawImage(c2,0,0);X.restore()}
   else{drawShot(i,lt,t);X.save();X.globalAlpha=1-p;if(sc.tr==='zoom'){const fp=sc.fp||[W/2,H/2];const z=1+p*2.2;X.translate(fp[0],fp[1]);X.scale(z,z);X.translate(-fp[0],-fp[1])}X.drawImage(s,0,0);X.restore();
    if(sc.tr==='white'){X.fillStyle=`rgba(255,235,200,${(1-p)*.8})`;X.fillRect(0,0,W,H)}}}}
 else{await seekV(sc,lt);drawShot(i,lt,t)}
 SHI=i;LT=lt;
 // finish: gentle grade, vignette, grain
 const vg=X.createRadialGradient(W/2,H*.45,H*.28,W/2,H*.5,H*.8);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.5)');X.fillStyle=vg;X.fillRect(0,0,W,H);
 if(!sc.noribbon)ribbon(t);
 capDoc(t);grain(t,.09);
 };
// documentary subtitles: calm, 2-line max, word reveal
function capDoc(t){let l=-1;for(const w of T)if(w.s-0.05<=t)l=w.l;if(l<0)return;if(t>lineEnd(l)+0.3)return;const ws=T.filter(w=>w.l===l);
 // chunk into phrases of <=6 words breaking on punctuation
 const ch=[];let cur=[];ws.forEach((w,i)=>{cur.push(w);if(/[.,?!]$/.test(w.w)||cur.length>=6||i===ws.length-1){ch.push(cur);cur=[]}});let c=ch[0];for(const k of ch)if(k[0].s-0.05<=t)c=k;
 const size=56;X.font=`700 ${size}px Inter`;const sp=size*.28;const wd=c.map(w=>X.measureText(w.w).width);const tw=wd.reduce((a,b)=>a+b,0)+sp*(c.length-1);let x=W/2-tw/2;const y=1400;
 X.save();X.fillStyle='rgba(0,0,0,.5)';X.beginPath();X.roundRect(x-24,y-size*.75,tw+48,size*1.5,14);X.fill();
 c.forEach((w,i)=>{const on=w.s-0.05<=t;X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=8;txt(w.w,x,y,`700 ${size}px Inter`,on?'#fff':'rgba(255,255,255,.35)','left');x+=wd[i]+sp});X.restore()}
window.coverDraw=()=>{SHI=0;LT=9;PX('eut',3,'night',{z0:1.32,z1:1.32,x0:.6,x1:.6,par:0});{X.save();X.globalCompositeOperation='screen';X.filter='contrast(1.1) saturate(1.3) brightness(.85)';const im=IM.fire,sc=Math.max(W/im.width,H*.5/im.height)*1.15;X.drawImage(im,(W-im.width*sc)/2,H-im.height*sc*.97,im.width*sc,im.height*sc);X.restore();X.filter='none'}const vg=X.createRadialGradient(W/2,H*.45,H*.28,W/2,H*.5,H*.8);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.6)');X.fillStyle=vg;X.fillRect(0,0,W,H);
 {const g=X.createLinearGradient(0,0,0,H*.62);g.addColorStop(0,'rgba(0,0,0,.7)');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,0,W,H*.62)}txt('A LAKE IN BANGALORE',W/2,520,'900 82px Inter','#fff');txt('caught fire.',W/2,660,'150px SerifI',YEL);txt('So bad, the Army was called in.',W/2,820,'60px SerifI','#fff');
 txt('Bellandur Lake · fire: illustrative footage',W/2,1660,'500 24px Inter','rgba(255,255,255,.75)');grain(0,.06)};

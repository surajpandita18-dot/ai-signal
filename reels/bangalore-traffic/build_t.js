
// ===== Bangalore traffic: then vs now
for(const k of Object.keys(files))delete files[k];
Object.assign(files,{mg50:'../im/mg1950.jpg',spc:'../im/spcol.jpg',c1900:'../im/comm1900.jpg',mg00:'../im/mg2000.jpg',tv1:'../im/tv1.jpg',tv2:'../im/tv2.jpg',tv3:'../im/tv3.jpg',
 ec:'im/s14.jpg',inf:'im/t18.jpg',itpl:'im/t14.jpg',itpl2:'im/s09.jpg',v1890:'im/t12.jpg'});
const OPT={brig:'../im/brig.jpg',uls:'../im/uls.jpg',metc:'../im/metc.jpg',metd:'../im/metd.jpg',silk:'../im/silk.jpg',mara:'../im/mara.jpg',tv4:'../im/tv4.jpg',tv5:'../im/tv5.jpg',tv6:'../im/tv6.jpg',orr:'../im/orr.jpg',mg1:'../im/mg1.jpg',usgs:'../im/usgs.png'};
const RED='#C8553D',INK='#2a2520',PAPER='#EDE4D0';
function has(k){return !!IM[k]}
function first(...ks){for(const k of ks)if(IM[k])return k;return ks[ks.length-1]}
// big number with spring
function bigNum(s,y,size,col,key,sub,subCol='#fff'){const a=appear(key);const p=spr(a,2,.5);if(a<=0)return;X.save();X.globalAlpha=cl(a/.15);X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=30;
 X.translate(W/2,y);X.scale(.6+.4*p,.6+.4*p);txt(s,0,0,`${size}px Serif`,col);X.restore();if(sub){X.save();X.globalAlpha=cl((a-.25)/.4);X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=20;txt(sub,W/2,y+size*.62,'italic 52px Serif',subCol);X.restore()}}
function fmtIN(n){n=Math.round(n);const s=String(n);if(s.length<=3)return s;const last=s.slice(-3);let rest=s.slice(0,-3);const parts=[];while(rest.length>2){parts.unshift(rest.slice(-2));rest=rest.slice(0,-2)}if(rest)parts.unshift(rest);return parts.join(',')+','+last}
// vehicle dots: each dot = 1,000 vehicles. n dots fall with gravity into a grid.
function vdots(n,a,col,cols=10,size=34,gap=12,top=640,dark=false){const tw=cols*(size+gap)-gap,x0=(W-tw)/2;
 for(let i=0;i<n;i++){const r=Math.floor(i/cols),c=i%cols;const delay=(i/Math.max(n,1))*1.1+rnd(i)*.15;const lt=a-delay;if(lt<=0)continue;
  const ty=top+r*(size+gap);const y0=-60-rnd(i*3)*200;const g=2600;let y=y0+.5*g*lt*lt;let yy=y;if(y>ty){const tb=Math.sqrt(2*(ty-y0)/g);const v=g*tb;const lb=lt-tb;yy=ty-Math.abs(Math.sin(lb*14))*v*.012*Math.exp(-lb*7)}
  X.fillStyle=col;X.beginPath();X.roundRect(x0+c*(size+gap),Math.min(yy,ty),size,size*.62,7);X.fill()}}
// the flood: thousands of dots pour in and fill the frame
function flood(a,n,col){for(let i=0;i<n;i++){const delay=rnd(i*1.7)*2.2;const lt=a-delay;if(lt<=0)continue;const x=rnd(i*2.3)*W;const ty=H-60-(i/n)*H*1.05+rnd(i*5.1)*40;const y0=-40-rnd(i*3.3)*300;const y=Math.min(ty,y0+.5*3200*lt*lt);
  X.fillStyle=col;X.globalAlpha=.85;X.fillRect(x,y,16,10);}X.globalAlpha=1}
// paper card
function paper(){X.fillStyle=PAPER;X.fillRect(0,0,W,H);X.save();X.globalAlpha=.22;X.strokeStyle='#b9ab8e';X.lineWidth=1;for(let i=0;i<W;i+=60){X.beginPath();X.moveTo(i,0);X.lineTo(i,H);X.stroke()}for(let j=0;j<H;j+=60){X.beginPath();X.moveTo(0,j);X.lineTo(W,j);X.stroke()}X.restore()}
// city spread map: built-up cells grow from centre (8% -> 77%)
function spreadMap(frac,t){paper();const cx=W/2,cy=820,R=430;let tot=0,on=0;const cells=[];
 for(let y=-R;y<=R;y+=26)for(let x=-R;x<=R;x+=26){const d=Math.hypot(x,y*1.08)/R+(rnd(x*.31+y*.77)-.5)*.35;if(Math.hypot(x,y)>R)continue;cells.push([x,y,d]);}
 cells.sort((a,b)=>a[2]-b[2]);const n=Math.round(cells.length*frac);
 cells.forEach((c,i)=>{const built=i<n;X.fillStyle=built?RED:'#8fa68a';X.globalAlpha=built?.88:.45;X.fillRect(cx+c[0],cy+c[1],22,22)});X.globalAlpha=1;
 X.strokeStyle=INK;X.lineWidth=4;X.beginPath();X.arc(cx+11,cy+11,R+14,0,7);X.stroke();
 txt(Math.round(frac*100)+'%',W/2,330,'150px Serif',INK);txt('of the city built up',W/2,425,'italic 52px Serif','#7a3b22');
 X.fillStyle=RED;X.fillRect(260,1330-12-60,24,24);txt('built-up',300,1330-60,'600 30px Inter',INK,'left');X.fillStyle='#8fa68a';X.fillRect(560,1330-12-60,24,24);txt('green / open',600,1330-60,'600 30px Inter',INK,'left')}
// lakes map: dots of blue appear (207 lakes in 1973)
function lakesMap(a,keep=1){paper();const cx=W/2,cy=840;for(let i=0;i<207;i++){const ang=rnd(i*1.9)*6.283,r=Math.sqrt(rnd(i*4.7))*440;const x=cx+Math.cos(ang)*r,y=cy+Math.sin(ang)*r*1.05;const p=spr(a-i*.006,2.4,.5);if(p<=0)continue;
  const alive=i<Math.round(207*keep);X.fillStyle=alive?'#4f7f96':'rgba(120,110,95,.35)';X.beginPath();X.ellipse(x,y,Math.max(0,9*p+rnd(i)*7*p),Math.max(0,6*p+rnd(i*2)*4*p),rnd(i)*3,0,7);X.fill()}
 X.strokeStyle='rgba(42,37,32,.5)';X.setLineDash([10,10]);X.lineWidth=3;X.beginPath();X.arc(cx,cy,470,0,7);X.stroke();X.setLineDash([])}
// ring road map: dashed ring tries to draw, almost nothing acquired
function ringMap(a,t){paper();const cx=W/2,cy=760,R=320;X.strokeStyle='rgba(42,37,32,.25)';X.lineWidth=2;for(let i=0;i<14;i++){const an=i/14*6.283;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(an)*R*1.1,cy+Math.sin(an)*R*1.1);X.stroke()}
 X.fillStyle=RED;X.globalAlpha=.5;X.beginPath();X.arc(cx,cy,130,0,7);X.fill();X.globalAlpha=1;
 const p=cl(a/1.6);X.strokeStyle=INK;X.lineWidth=10;X.setLineDash([28,20]);X.lineDashOffset=-t*30;X.beginPath();X.arc(cx,cy,R,-Math.PI/2,-Math.PI/2+p*6.283);X.stroke();X.setLineDash([]);
 txt('Peripheral Ring Road',cx,cy-R-60,'60px Serif',INK);txt('planned 2007',cx,cy-R-10+10,'italic 40px Serif','#7a3b22')}
function acresBar(a){const p=spr(a,1.6,.6);const x0=110,w=W-220,y=1180;X.fillStyle='rgba(42,37,32,.15)';X.fillRect(x0,y,w*p,56);txt('1,810 acres needed',x0,y-40,'600 36px Inter',INK,'left');
 const q=cl((a-.9)/.4);if(q>0){X.fillStyle=RED;X.fillRect(x0,y,Math.max(4,w*3/1810)*q*1.0+0,56);X.globalAlpha=q;txt('3 acquired',x0,y+100,'700 46px Inter',RED,'left');X.strokeStyle=RED;X.lineWidth=3;X.beginPath();X.moveTo(x0+3,y+60);X.lineTo(x0+3,y+76);X.stroke();X.globalAlpha=1}}
// missed-deadline stamps
function stamps(a,n=7){for(let i=0;i<n;i++){const lt=a-i*.16;if(lt<=0)continue;const p=spr(lt,3,.45);const x=170+(i%4)*250+(i>3?125:0),y=620+Math.floor(i/4)*240;X.save();X.translate(x,y);X.rotate(-.15+rnd(i)*.3);X.scale(2-p,2-p);X.globalAlpha=cl(lt/.08);
  X.fillStyle='rgba(241,234,219,.95)';X.fillRect(-100,-80,200,160);X.strokeStyle='rgba(0,0,0,.2)';X.strokeRect(-100,-80,200,160);txt('DEADLINE',0,-38,'600 24px Mono','#555');txt(['2010','2011','2011','2011','2013','2015','2016'][i],0,8,'48px Serif',INK);
  X.strokeStyle=RED;X.lineWidth=7;X.beginPath();X.moveTo(-80,58);X.lineTo(80,-58);X.stroke();txt('MISSED',0,52,'800 26px Inter',RED);X.restore()}}
function hookTitle(s,y,size,key,col='#fff'){const a=appear(key);const p=spr(a,2.4,.5);if(a<=0)return;X.save();X.globalAlpha=cl(a/.12);X.shadowColor='rgba(0,0,0,.85)';X.shadowBlur=36;X.translate(W/2,y);X.scale(1.25-.25*p,1.25-.25*p);txt(s,0,0,`900 ${size}px Inter`,col);X.restore()}
function acreGrid(a,t){paper();const cols=50,cs=17,gap=3,n=1810,rows=Math.ceil(n/cols);const gw=cols*(cs+gap),gh=rows*(cs+gap);const x0=(W-gw)/2,y0=470;
 const kz=eio((a-1.1)/1.2);const z=1+4*kz;const fx=x0+(cs+gap)*1.5,fy=y0+(cs+gap)*.5;X.save();X.translate(fx+(W/2-fx)*kz,fy+(640-fy)*kz);X.scale(z,z);X.translate(-fx,-fy);
 for(let i=0;i<n;i++){const r=Math.floor(i/cols),c=i%cols;const red=i<3;const pa=cl((a-(i/n)*.7)/.15);if(pa<=0)continue;X.fillStyle=red?RED:'rgba(42,37,32,.22)';X.globalAlpha=red?cl((a-.9)/.2):pa;X.fillRect(x0+c*(cs+gap),y0+r*(cs+gap),cs,cs)}X.restore();X.globalAlpha=1;
 txt('1,810 acres needed',W/2,380,'600 44px Inter',INK);const q=cl((a-1.4)/.3);if(q>0){X.save();X.globalAlpha=q;X.fillStyle='rgba(25,23,18,.94)';X.fillRect(80,940,W-160,330);txt('3 of 1,810',W/2,1075,'150px Serif',YEL);txt('acres acquired in 14 years',W/2,1210,'italic 56px Serif','#fff');X.restore()}}
function build(){const sh=[];const S=(l,x,f,o={})=>sh.push(Object.assign({s:Math.max(0,A(l,x,o.occ||0)-0.08),f,v:[]},o));
 // L0 — hook: today's jam, number on screen from frame 0
 S(0,0,(lt,t)=>{setYear('2025',0);PX('tv1',lt,'col',{z0:1.12,z1:1.32,x0:.5,x1:.5,y0:.42,y1:.62,dur:3.3,par:1.8});
  X.save();X.shadowColor='rgba(0,0,0,.85)';X.shadowBlur=40;const p=.92+.08*spr(lt,2.2,.5);X.translate(W/2,560);X.scale(p,p);txt('36 MIN',0,0,'900 170px Inter',YEL);X.restore();
  X.save();X.font='800 50px Inter';const sw=X.measureText('TO DRIVE 10 KM IN BANGALORE').width;X.fillStyle='rgba(0,0,0,.72)';X.beginPath();X.roundRect(W/2-sw/2-28,652,sw+56,80,12);X.fill();txt('TO DRIVE 10 KM IN BANGALORE',W/2,693,'800 50px Inter','#fff');X.restore();{X.save();X.font='800 34px Inter';const pw=X.measureText('SOURCE · TOMTOM TRAFFIC INDEX 2025').width;X.fillStyle=YEL;X.beginPath();X.roundRect(W/2-pw/2-24,770,pw+48,60,30);X.fill();txt('SOURCE · TOMTOM TRAFFIC INDEX 2025',W/2,801,'800 34px Inter','#191712');X.restore()}},{});
 // L1 — hard cut to 1950
 S(1,0,(lt,t)=>{setYear('1950',SH[SHI].s,-1);PX('mg50',lt,'old',{z0:1.05,z1:1.55,x0:.45,x1:.53,y0:.55,y1:.84,dur:3.4,par:1.6});hookTitle('SAME ROAD. 1950.',540,92,'h1');tagS('M.G. Road, Bangalore, 1950 · Wikimedia Commons')},{tr:'white'});
 S(1,'so',(lt,t)=>{PX('mg50',lt+3,'old',{z0:1.05,z1:1.55,x0:.45,x1:.53,y0:.55,y1:.84,dur:3.4,par:1.6});serifI('what happened in between?',560,82,'#fff','wh')},{});
 // L2 — sixties: postcard → lake 1902 → lakes on the 1965 survey map
 S(2,0,(lt,t)=>{setYear('1960s',SH[SHI].s);PX('spc',lt,'fade',{z0:1.1,z1:1.3,x0:.62,x1:.75,y0:.5,y1:.58,dur:2.6,par:1.6});serifI('“pensioners’ paradise”',560,84,'#fff','pp');lower3('South Parade','TODAY’S MG ROAD · OLD POSTCARD','l2')},{tr:'zoom',fp:[W/2,H*.5]});
 S(2,'quiet',(lt,t)=>{PX('uls',lt,'sep',{z0:1.08,z1:1.25,x0:.5,x1:.56,dur:2,par:1.5});tagS('Ulsoor Lake, 1902 · Wikimedia Commons')},{tr:'fade'});
 S(2,'over',(lt,t)=>{lakesMap(lt);bigNum('207',330,170,'#2f5f78','lk2','lakes still there in 1973',INK);tagS('Source: IISc (T.V. Ramachandra), 1973 count',1650)},{tr:'fade',noribbon:1});
 // L3 — 1976 blocks
 S(3,0,(lt,t)=>{setYear('1976',SH[SHI].s);PX('mg50',lt,'blur(14px) grayscale(1) brightness(.32)',{z0:1.3,z1:1.35,par:0});vdots(100,lt-.15,'#EDE4D0');if(t>A(3,'1lakh')-.05)bigNum('1,00,000',430,150,YEL,'lakh','vehicles in the whole city');txt('each block = 1,000 vehicles',W/2,1210,'italic 36px Serif','rgba(255,255,255,.7)');tagS('Source: Deccan Herald, citing Transport Dept')},{tr:'fade'});
 // L4 — jobs → spread
 S(4,0,(lt,t)=>{setYear('1978',SH[SHI].s);PX('brig',lt,'fade',{z0:1.1,z1:1.3,x0:.4,x1:.5,dur:1.6,par:1.6});hookTitle('SO WHY DIDN’T THE ROADS KEEP UP?',560,58,'rh')},{tr:'fade'});
 S(4,'electronic',(lt,t)=>{PX('inf',lt,'col',{z0:1.08,z1:1.24,x0:.5,x1:.56,dur:1.6,par:1.5});lower3('Electronic City','SET UP 1978','l4a')},{tr:'zoom',fp:[W/2,H*.45]});
 S(4,'whitefield',(lt,t)=>{setYear('1990s',SH[SHI].s);PX('itpl',lt,'col',{z0:1.08,z1:1.26,x0:.5,x1:.5,y0:.3,y1:.42,dur:1.6,par:1.6});lower3('Whitefield','ITPL TECH PARK','l4b')},{tr:'zoom',fp:[W/2,H*.45]});
 S(4,'built',(lt,t)=>{const t77=A(4,'77');let f=.08;if(t>t77-.5)f=.08+(.77-.08)*eio((t-t77+.5)/1.1);spreadMap(f,t);txt(t>t77-.1?'1973 → 2016':'1973',W/2,500,'italic 48px Serif','#7a3b22');tagS('Source: IISc land-use study, 1973–2016',1650)},{tr:'fade',noribbon:1});
 // L5 — metro late
 S(5,0,(lt,t)=>{setYear('2006',SH[SHI].s);PX('metd',lt,'fade',{z0:1.08,z1:1.25,x0:.5,x1:.5,y0:.6,y1:.4,dur:2.5,par:1.5});tagS('Namma Metro drilling, MG Road · Wikimedia Commons')},{tr:'fade'});
 S(5,'metro',(lt,t)=>{PX('metc',lt,'col',{z0:1.08,z1:1.22,x0:.4,x1:.5,dur:2.5,par:1.5});serifI('Metro approved: 2006',560,80,'#fff','ma')},{tr:'fade'});
 S(5,'its',(lt,t)=>{setYear('2017',SH[SHI].s);PX('metc',lt+2.5,'blur(8px) brightness(.35)',{z0:1.25,z1:1.3,par:0});stamps(lt);txt('Phase 1 finished in 2017',W/2,1150,'italic 52px Serif','#fff');tagS('Source: The News Minute · Namma Metro Phase 1')},{tr:'fade'});
 // L6 — ring road: 3 of 1,810
 S(6,0,(lt,t)=>{const z=1+.12*cl(lt/3);X.save();X.translate(W/2,760);X.scale(z,z);X.translate(-W/2,-760);ringMap(lt,t);X.restore();tagS('Source: Supreme Court of India, status report, Oct 2021',1650)},{tr:'fade',noribbon:1});
 S(6,'14years',(lt,t)=>{acreGrid(lt,t);tagS('Source: Supreme Court of India, status report, Oct 2021',1650)},{tr:'fade',noribbon:1});
 // L7 — the flood
 S(7,0,(lt,t)=>{setYear('2025',SH[SHI].s);PX('tv5',lt,'col',{z0:1.1,z1:1.25,dur:2,par:1.5})},{tr:'fade'});
 S(7,'today',(lt,t)=>{PX('tv3',lt,'brightness(.35) saturate(.6)',{z0:1.2,z1:1.3,par:0});flood(lt,1400,'#EDE4D0');if(t>A(7,'12crore')-.05)bigNum('1.2 crore',520,170,YEL,'cr','vehicles · 120× 1976');tagS('Source: Karnataka Transport Dept, 2025')},{tr:'white'});
 // L8 — MG Road today → 1950, loop
 S(8,0,(lt,t)=>{setYear('today',SH[SHI].s);PX('mg1',lt,'col',{z0:1.08,z1:1.24,x0:.5,x1:.55,dur:3,par:1.6});lower3('MG Road','TODAY','l8');if(t>A(8,'remember')-.05){const q=cl((t-A(8,'remember')+.05)/.3);X.save();X.globalAlpha=q;X.fillStyle='rgba(0,0,0,.78)';X.beginPath();X.roundRect(170,900,W-340,150,16);X.fill();txt('COMMENT THE JUNCTION',W/2,948,'800 50px Inter','#fff');txt('THAT EATS YOUR TIME',W/2,1006,'800 50px Inter',YEL);X.restore()}},{tr:'fade'});
 S(8,'this',(lt,t)=>{setYear('1950',SH[SHI].s,-1);PX('mg50',lt,'old',{z0:1.06,z1:1.1,x0:.45,x1:.46,y0:.55,y1:.56,dur:3,par:1.4});const wp=eio(lt/.9);if(wp<1){X.save();X.beginPath();X.rect(W*wp,0,W,H);X.clip();PX('mg1',lt+3,'col',{z0:1.24,z1:1.24,x0:.55,x1:.55,par:0});X.restore();X.fillStyle='#fff';X.fillRect(W*wp-3,0,6,H)}serifI('the same road.',560,100,'#fff','sr');{const q=1;X.save();X.globalAlpha=q;X.fillStyle='rgba(0,0,0,.78)';X.beginPath();X.roundRect(170,900,W-340,150,16);X.fill();txt('COMMENT THE JUNCTION',W/2,948,'800 50px Inter','#fff');txt('THAT EATS YOUR TIME',W/2,1006,'800 50px Inter',YEL);X.restore()}},{});
 return sh}
window.init=async(tok)=>{T=tok;for(const[k,v]of Object.entries(files))IM[k]=await load(A_+v);
 for(const[k,v]of Object.entries(OPT)){const im=await load(A_+v);if(im&&im.width>200)IM[k]=im}
 for(const[k,f]of [['mg50','mg1950'],['spc','spcol'],['tv1','tv1'],['tv2','tv2'],['tv3','tv3'],['mg00','mg2000'],['ec','s14'],['itpl','t14'],['itpl2','s09'],['v1890','t12'],['uls','uls'],['metc','metc'],['metd','metd'],['mg1','mg1'],['silk','silk'],['inf','t18'],['brig','brig'],['tv5','tv5']])if(IM[k])await mkLayers(k,'dep/'+f+'.png');
 SH=build();return SH.length};

function capDoc(t){let l=-1;for(const w of T)if(w.s-0.05<=t)l=w.l;if(l<0)return;if(t>lineEnd(l)+0.3)return;const ws=T.filter(w=>w.l===l);
 const size=56;X.font=`700 ${size}px Inter`;const sp=size*.28;const ch=[];let cur=[],cw=0;ws.forEach((w,i)=>{const ww=X.measureText(w.w).width;if(cur.length&&cw+ww>500){ch.push(cur);cur=[];cw=0}cur.push(w);cw+=ww+sp;if(/[.,?!]$/.test(w.w)||i===ws.length-1){ch.push(cur);cur=[];cw=0}});
 let c=ch[0];for(const k of ch)if(k[0].s-0.05<=t)c=k;const wd=c.map(w=>X.measureText(w.w).width);const tw=wd.reduce((a,b)=>a+b,0)+sp*(c.length-1);let x=W/2-tw/2;const y=1400;
 X.save();X.fillStyle='rgba(0,0,0,.55)';X.beginPath();X.roundRect(x-24,y-size*.75,tw+48,size*1.5,14);X.fill();
 c.forEach((w,i)=>{const on=w.s-0.05<=t;X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=8;txt(w.w,x,y,`700 ${size}px Inter`,on?'#fff':'rgba(255,255,255,.35)','left');x+=wd[i]+sp});X.restore()}

function tagS(s,y){y=1490;X.save();X.font='600 30px Inter';const w=X.measureText(s).width;X.fillStyle='rgba(0,0,0,.55)';X.beginPath();X.roundRect(W/2-w/2-18,y-24,w+36,48,10);X.fill();txt(s,W/2,y+1,'600 30px Inter','rgba(255,255,255,.92)');X.restore()}

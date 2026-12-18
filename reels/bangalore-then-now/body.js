// ===== v2 engine
const VID={};let SH=[];
function A(l,x,occ=0){const ws=T.filter(w=>w.l===l);if(typeof x==='number')return ws[Math.min(x,ws.length-1)].s;let c=0;for(const w of ws){if(clean(w.w)===x){if(c===occ)return w.s;c++}}console.log('NF',l,x);return ws[0].s}
function lineEnd(l){const ws=T.filter(x=>x.l===l);return ws[ws.length-1].e}
const GR={bw:'grayscale(1) contrast(1.25) brightness(.8)',dark:'saturate(.75) contrast(1.15) brightness(.55)',warm:'sepia(.45) saturate(1.2) contrast(1.1) brightness(.7)',
 cool:'saturate(.8) hue-rotate(10deg) contrast(1.15) brightness(.6)',red:'grayscale(1) contrast(1.3) brightness(.6)',green:'saturate(1.2) contrast(1.15) brightness(.6)',none:'contrast(1.08) brightness(.8)'};
let SUBZ=1,SUBX=0;
function F(id,lt,g='dark',z0=1.04,z1=1.16,fx=.5,fy=.5,dur=1){const v=VID[id];if(!v)return;X.filter=GR[g]||g;const z=(z0+(z1-z0)*cl(lt/Math.max(dur,0.5)))*SUBZ;fx=cl(fx+SUBX);
 const s=Math.max(W/v.videoWidth,H/v.videoHeight)*z,dw=v.videoWidth*s,dh=v.videoHeight*s;X.drawImage(v,(W-dw)*fx,(H-dh)*fy,dw,dh);X.filter='none';
 if(g==='red')tint('rgba(200,30,40,.55)','multiply');if(g==='green')tint('rgba(120,200,40,.25)','overlay')}
function P(k,lt,g='bw',z0=1.05,z1=1.18,fx=.5,fy=.4,dur=1){const im=IM[k];X.filter=GR[g]||g;cover(im,0,0,W,H,(z0+(z1-z0)*cl(lt/Math.max(dur,.5)))*SUBZ,cl(fx+SUBX),fy);X.filter='none';if(g==='red')tint('rgba(200,30,40,.6)','multiply')}
function shake(t,a){X.translate((rnd(Math.floor(t*30))-.5)*a,(rnd(Math.floor(t*30)+.3)-.5)*a)}
function bigT(s,y,size=110,col='#fff',font='900',box=null,rot=0,x=W/2){X.save();X.translate(x,y);X.rotate(rot);X.font=`${font} ${size}px Inter`;const w=X.measureText(s).width;if(box){X.fillStyle=box;X.fillRect(-w/2-24,-size*.62,w+48,size*1.24)}txt(s,0,size*.04,`${font} ${size}px Inter`,col);X.restore()}
function serifT(s,y,size=200,col='#fff'){txt(s,W/2,y,`${size}px SerifI`,col)}
function stamp(s,y,col='#e0262b',size=78,rot=-.07){X.save();X.translate(W/2,y);X.rotate(rot);X.font=`800 ${size}px Inter`;const w=X.measureText(s).width;X.strokeStyle=col;X.lineWidth=7;X.strokeRect(-w/2-28,-size*.75,w+56,size*1.5);txt(s,0,4,`800 ${size}px Inter`,col);X.restore()}
function plateName(n,r,y=300){X.fillStyle='#76B900';X.fillRect(60,y-60,22,170);txt(n,104,y,'900 92px Inter','#fff','left');txt(r,106,y+82,'600 40px Inter','rgba(255,255,255,.85)','left')}
function tracker(x,y,w,h){X.strokeStyle='#e0262b';X.lineWidth=5;X.strokeRect(x,y,w,h);X.fillStyle='#e0262b';X.fillRect(x,y-14,44,14)}
function card(x,y,w,h,fill='#f5f5f0'){X.fillStyle=fill;X.fillRect(x,y,w,h);brackets(x-16,y-16,w+32,h+32)}
function megaspeed(cx,cy,sc=1){X.save();X.translate(cx,cy);X.scale(sc,sc);X.fillStyle='#f5f5f0';X.fillRect(-260,-75,520,150);txt('MEGASPEED',0,-12,'900 64px Inter','#1d4f91');txt('INTERNATIONAL PTE. LTD. · SINGAPORE',0,42,'600 20px Inter','#1d4f91');X.restore()}
function dossier(lt,y=520,lines=null){const p=ease(lt/.35);X.save();X.translate(W/2,y+(1-p)*80);X.globalAlpha=p;X.rotate(-.03);X.fillStyle='#e9e3d3';X.fillRect(-400,-260,800,560);
 X.fillStyle='#b8322b';X.fillRect(-400,-260,800,70);txt('CONFIDENTIAL · FILE',0,-224,'800 34px Mono','#fff');X.fillStyle='#2a2a2a';X.fillRect(-360,-160,220,260);X.fillStyle='#111';X.fillRect(-360,-70,220,50);txt('NO PHOTO',-250,140,'600 22px Mono','#555');
 const L=lines||[['SUBJECT','ALICE HUANG'],['ROLE','ex-director, Megaspeed'],['CLAIM','spying for China'],['STATUS','ALLEGED']];L.forEach(([a,b],i)=>{txt(a,-100,-130+i*70,'600 24px Mono','#666','left');txt(b,-100,-96+i*70,'800 32px Mono',b==='ALLEGED'?'#b8322b':'#111','left')});
 for(let i=0;i<3;i++){X.fillStyle='#111';X.fillRect(-360,140+i*44,(520+rnd(i)*200)*cl(lt*2-i*.2),24)}X.restore()}
function nvlogo(lt){X.save();X.shadowColor='#76B900';X.shadowBlur=70;X.filter='invert(56%) sepia(80%) saturate(900%) hue-rotate(40deg) brightness(1.05)';fit(IM.nv,W/2,800,110+lt*20);X.restore();X.filter='none'}
// chunk captions
function chunks(l){const ws=T.filter(w=>w.l===l);const out=[];let cur=[];ws.forEach((w,i)=>{cur.push(w);const brk=/[.,?!]$/.test(w.w)||cur.length>=3||(cur.length>=2&&ws[i+1]&&/^(and|but|or|to|with|from|as|while|that|the|a)$/i.test(ws[i+1].w));if(brk||i===ws.length-1){out.push(cur);cur=[]}});return out}
function capChunk(t,y=1150,size=78){let l=-1;for(const w of T)if(w.s-0.05<=t)l=w.l;if(l<0)return;if(t>lineEnd(l)+0.35)return;const ch=chunks(l);let c=ch[0];for(const k of ch)if(k[0].s-0.05<=t)c=k;
 X.font=`900 ${size}px Inter`;{const w0=c.map(w=>X.measureText(w.w.toUpperCase()).width).reduce((a,b)=>a+b,0)+size*.3*(c.length-1);if(w0>940)size=Math.floor(size*940/w0)}
 X.font=`900 ${size}px Inter`;const sp=size*.3;const ws=c.map(w=>X.measureText(w.w.toUpperCase()).width);const tw=ws.reduce((a,b)=>a+b,0)+sp*(c.length-1);let x=W/2-tw/2;
 const sc=1+0.08*(1-cl((t-c[0].s+.05)/.12));X.save();X.translate(W/2,y);X.scale(sc,sc);X.translate(-W/2,-y);
 X.fillStyle='rgba(0,0,0,.55)';X.beginPath();X.roundRect(x-26,y-size*.72,tw+52,size*1.42,18);X.fill();
 c.forEach((w,i)=>{const on=w.s-0.05<=t;X.lineWidth=10;X.strokeStyle='#000';X.font=`900 ${size}px Inter`;X.textAlign='left';X.textBaseline='middle';X.strokeText(w.w.toUpperCase(),x,y);X.fillStyle=on?(t<w.e+0.05?'#FFC83D':'#fff'):'rgba(255,255,255,.35)';X.fillText(w.w.toUpperCase(),x,y);x+=ws[i]+sp});X.restore()}
GR.old='sepia(.85) contrast(1.15) brightness(.72)';GR.vivid='saturate(1.25) contrast(1.1) brightness(.82)';GR.dim='saturate(1.1) contrast(1.1) brightness(.5)';

const YEL='#FFC83D';
function yearT(y,lt,yy=420,lab=null){const p=ease(lt/.25);X.save();X.globalAlpha=p;X.translate(W/2,yy);const s=1.25-.25*p;X.scale(s,s);txt(String(y),0,0,'300px SerifI',YEL);if(lab)txt(lab,0,150,'800 40px Inter','#fff');X.restore()}
function plate(n,lt,y=330){const p=ease(lt/.22);X.save();X.translate(-(1-p)*900,0);X.font='900 108px Inter';const w=X.measureText(n).width;X.fillStyle=YEL;X.fillRect(60,y-80,w+70,160);txt(n,95,y+4,'900 108px Inter','#111','left');txt('BENGALURU',95,y+120,'800 34px Inter','#fff','left');X.restore()}
function knownFor(old,neu,lt,y=420){txt('KNOWN FOR',W/2,y-120,'800 38px Inter','rgba(255,255,255,.8)');X.font='800 76px Inter';const w=X.measureText(old).width;txt(old,W/2,y,'800 76px Inter','rgba(255,255,255,.9)');
 const s=cl((lt-.25)/.3);X.strokeStyle='#e0262b';X.lineWidth=10;X.beginPath();X.moveTo(W/2-w/2-10,y+4);X.lineTo(W/2-w/2-10+(w+20)*s,y+4);X.stroke();if(lt>.55&&neu)bigT(neu,y+150,104,'#111','900',YEL,-.02)}
function tagS(s,y=1600){txt(s,W/2,y,'600 28px Inter','rgba(255,255,255,.75)')}
function split(lt,top,bot,labT,labB){X.save();X.beginPath();X.rect(0,0,W,H/2);X.clip();top(lt);X.restore();X.save();X.beginPath();X.rect(0,H/2,W,H/2);X.clip();bot(lt);X.restore();X.fillStyle=YEL;X.fillRect(0,H/2-5,W,10);
 bigT(labT,140,64,'#111','900',YEL);bigT(labB,H/2+90,64,'#111','900','#fff')}
function Pr(k,lt,g,z0,z1,fx,fy,x,y,w,h){const im=IM[k];if(!im)return;X.filter=GR[g]||g;cover(im,x,y,w,h,(z0+(z1-z0)*cl(lt/2))*SUBZ,cl(fx+SUBX),fy);X.filter='none'}
function Fr(id,lt,g,z0,z1,x,y,w,h){const v=VID[id];if(!v)return;X.filter=GR[g]||g;const z=(z0+(z1-z0)*cl(lt/2))*SUBZ;const s=Math.max(w/v.videoWidth,h/v.videoHeight)*z,dw=v.videoWidth*s,dh=v.videoHeight*s;X.drawImage(v,x+(w-dw)/2,y+(h-dh)/2,dw,dh);X.filter='none'}
function fireOver(a=1){const v=VID['17724'];if(!v)return;X.save();X.globalCompositeOperation='screen';X.globalAlpha=a;const s=Math.max(W/v.videoWidth,H/v.videoHeight)*1.6;X.drawImage(v,(W-v.videoWidth*s)/2,H*.2,v.videoWidth*s,v.videoHeight*s);X.restore()}
// shot builder
function build2(){const sh=[];const S=(l,x,v,f,o={})=>sh.push(Object.assign({s:Math.max(0,A(l,x,o.occ||0)-0.05),v,f},o));
 // L0 hook: THEN vs NOW split
 S(0,0,['a1'],(lt,t)=>{split(lt,l=>Pr('sp',l,'old',1.15,1.3,.5,.45,0,0,W,H/2),l=>Fr('a1',l,'vivid',1.1,1.25,0,H/2,W,H/2),'THEN','NOW')},{gl:.3});
 S(0,'bangalore',['a3'],(lt,t)=>{F('a3',lt,'dim',1.2,1.35);bigT('WHITEFIELD',560,110,'#111','900',YEL,-.03);if(lt>.3)bigT('KORAMANGALA',720,96,'#111','900','#fff',.03);if(lt>.6)bigT('BELLANDUR',870,96,'#111','900',YEL,-.02)},{gl:.2});
 S(0,'something',[],(lt,t)=>{Pr('pete',lt,'old',1.1,1.3,.5,.5,0,0,W,H);bigT('SOMETHING ELSE.',470,100,'#111','900',YEL,-.02)},{gl:.25});
 // L1-3 Whitefield
 S(1,0,[],(lt,t)=>{P('wf',lt,'vivid',1.1,1.25,.5,.5);plate('WHITEFIELD',lt)});
 S(2,0,[],(lt,t)=>{P('pete',lt,'old',1.25,1.4,.3,.5);yearT(1882,lt,430);tagS('Bangalore, 1890s · Wikimedia Commons (public domain)')},{gl:.2});
 S(2,'quiet',[],(lt,t)=>{P('pete',lt,'old',1.5,1.6,.7,.4);bigT('A QUIET',420,96,'#fff');bigT('ANGLO-INDIAN VILLAGE',540,80,'#111','900',YEL,-.02);tagS('Founded 1882 · Citizen Matters')});
 S(3,0,[],(lt,t)=>{P('itpl1',lt,'vivid',1.1,1.3,.5,.5);bigT('THEN A TECH PARK',420,88,'#fff')});
 S(3,'late',[],(lt,t)=>{P('itpl2',lt,'vivid',1.05,1.25,.5,.3);bigT('LATE 1990s',420,120,'#111','900',YEL,-.02)},{gl:.15});
 S(3,'village',['a2'],(lt,t)=>{F('a2',lt,'dim',1.15,1.3);knownFor('Anglo-Indian village','IT HUB',lt,560)},{gl:.15});
 // L4-6 Electronic City
 S(4,0,[],(lt,t)=>{P('ecf',lt,'vivid',1.1,1.3,.5,.6);plate('ELECTRONIC CITY',lt)});
 S(4,'1978',['41397'],(lt,t)=>{F('41397',lt,'old',1.1,1.3);yearT(1978,lt,430);tagS('Illustrative footage')},{gl:.2});
 S(4,'332',['41397'],(lt,t)=>{F('41397',lt,'warm',1.3,1.45,.3);const v=Math.round(332*ease(lt/.5));bigT(String(v),460,260,YEL);bigT('ACRES OF VILLAGE LAND',640,62,'#fff');tagS('Keonics, 1978 · Wikipedia / IISc Connect')});
 S(5,0,[],(lt,t)=>{P('ec2',lt,'dim',1.1,1.3,.5,.5);X.fillStyle='#f5f1e6';const p=ease(lt/.3);X.fillRect(120,380,840*p,250);if(p>.6){X.fillStyle=YEL;X.fillRect(120,380,20,250);txt('R.K. BALIGA',540,470,'900 96px Inter','#111');txt('first chairman, Keonics',540,560,'600 38px Inter','#444')}});
 S(5,'silicon',['1140'],(lt,t)=>{F('1140',lt,'cool',1.1,1.3);bigT("INDIA'S",420,90,'#fff');bigT('SILICON VALLEY',540,104,'#111','900',YEL,-.02)},{gl:.2});
 S(6,0,[],(lt,t)=>{P(IM.inf?'inf':'ec2',lt,'vivid',1.05,1.25,.5,.5);bigT('TODAY',400,90,'#fff');bigT('INFOSYS HQ',520,110,'#111','900',YEL,-.02)});
 // L7-8 Koramangala
 S(7,0,['a4'],(lt,t)=>{if(IM.kor)P('kor',lt,'vivid',1.1,1.25,.5,.5);else F('a4',lt,'dim',1.1,1.25);plate('KORAMANGALA',lt)});
 S(7,'drove',['a3'],(lt,t)=>{F('a3',lt,'old',1.3,1.45,.6);bigT('A VILLAGE',420,110,'#fff');bigT('YOU DROVE PAST',540,88,'#111','900',YEL,-.02)});
 S(7,'factories',['14631'],(lt,t)=>{F('14631',lt,'old',1.1,1.3);bigT('ON THE WAY TO',420,80,'#fff');bigT('THE FACTORIES',540,96,'#111','900','#fff');tagS('Illustrative footage')},{gl:.15});
 S(8,'2007',['a2'],(lt,t)=>{F('a2',lt,'dim',1.3,1.45,.3);yearT(2007,lt,430)},{gl:.2});
 S(8,'flipkart',[],(lt,t)=>{bg('#141414');dots('rgba(255,255,255,.07)',40);const p=ease(lt/.3);X.save();X.translate(W/2,720+(1-p)*80);X.rotate(-.03);X.fillStyle='#f5f1e6';X.fillRect(-380,-230,760,460);X.fillStyle='#2874f0';X.fillRect(-380,-230,760,90);txt('FLIPKART · DAY ONE',0,-184,'800 40px Inter','#fff');
   txt('2BHK flat',0,-60,'900 96px Inter','#111');txt('447-C, 12th Main',0,50,'600 46px Mono','#333');txt('Koramangala 4th Block',0,110,'600 40px Mono','#333');X.restore();tagS("Source: Flipkart Stories · founded 2007",1400)});
 S(8,'there',[],(lt,t)=>{if(IM.forum)P('forum',lt,'vivid',1.1,1.25,.5,.5);else F('a4',lt,'vivid',1.2,1.35);knownFor('village','STARTUP HUB',lt,560)});
 // L9 rehook
 S(9,0,[],(lt,t)=>{bg('#0a0a0a');X.save();shake(t,6);bigT('NOT EVERY STORY',800,92,'#fff');bigT('GOES UP.',940,130,'#fff','900','#e0262b',-.03);X.restore()},{gl:.45});
 // L10-11 Bellandur
 S(10,0,[],(lt,t)=>{P(IM.bell?'bell':'eut',lt,IM.bell?'vivid':'old',1.1,1.3,.5,.5);plate('BELLANDUR LAKE',lt)});
 S(10,'thousand',[],(lt,t)=>{P(IM.bell2?'bell2':'eut',lt,'old',1.3,1.45,.4,.5);bigT('1,000+',440,220,YEL);bigT('YEARS OLD',620,80,'#fff');tagS('Built under the Western Gangas, ~10th century · Wikipedia')},{gl:.15});
 S(10,'villages',['41397'],(lt,t)=>{F('41397',lt,'warm',1.2,1.35,.6);bigT('FARMS.',430,110,'#fff');tagS('Illustrative footage',1660);if(t>A(10,'boat')-0.05)bigT('BOAT FESTIVALS.',570,96,'#111','900',YEL,-.02);tagS('The News Minute, 2017')});
 S(11,0,[],(lt,t)=>{P('eut',lt,'dim',1.15,1.3,.5,.5);yearT(2015,lt,430)},{gl:.2});
 S(11,'caught',['17724'],(lt,t)=>{X.save();shake(t,10*(1-cl(lt/.5))+3);P('eut',lt,'red',1.3,1.45,.5,.6);fireOver(.9);X.restore();bigT('THE LAKE',420,110,'#fff');bigT('CAUGHT FIRE.',560,120,'#fff','900','#e0262b',-.03);tagS('Toxic froth fire, May 2015 · Down To Earth')},{gl:.35});
 // L12 MG Road
 S(12,0,[],(lt,t)=>{bg('#101010');dots('rgba(255,255,255,.06)',40,lt*20);const p=ease(lt/.3);X.save();X.translate(W/2,760);X.scale(.85+.15*p,.85+.15*p);X.rotate(-.02);X.fillStyle='#0d6b3a';X.beginPath();X.roundRect(-420,-190,840,380,28);X.fill();X.strokeStyle='#fff';X.lineWidth=10;X.beginPath();X.roundRect(-398,-168,796,336,20);X.stroke();txt('M.G. ROAD',0,-40,'900 140px Inter','#fff');txt('MAHATMA GANDHI ROAD',0,90,'800 46px Inter','#fff');X.restore()},{gl:.25});
 S(12,'1948',[],(lt,t)=>{P('sp',lt,'old',1.2,1.35,.5,.45);yearT(1948,lt,430,'UNTIL')},{gl:.2});
 S(12,'south',[],(lt,t)=>{P('sp',lt,'old',1.5,1.65,.5,.6);bigT('SOUTH PARADE',460,110,'#111','900',YEL,-.02);tagS('Renamed 26 Feb 1948')});
 // L13-14 you
 S(13,0,['a1'],(lt,t)=>{F('a1',lt,'vivid',1.05,1.2);bigT('YOUR AREA',430,110,'#fff')});
 S(13,'famous',['a3'],(lt,t)=>{F('a3',lt,'vivid',1.2,1.35);bigT('SOMETHING ELSE',430,100,'#111','900',YEL,-.02)});
 S(13,'30',['a2'],(lt,t)=>{F('a2',lt,'vivid',1.3,1.45);const y=Math.round(2026+30*ease(lt/.7));yearT(y,lt,430)},{gl:.15});
 S(14,0,['a4'],(lt,t)=>{F('a4',lt,'vivid',1.1,1.3);bigT('YOUR AREA',420,110,'#fff');bigT('KNOWN FOR: ?',560,100,'#111','900',YEL,-.02)},{endcap:1});
 return sh}
// api
window.init=async(tok)=>{T=tok;for(const[k,v]of Object.entries(files))IM[k]=await load(A_+v);MAP=await (await fetch(A_+'asia.json')).json();SH=build2();
 const ids=[...new Set(SH.flatMap(s=>s.v))];for(const id of ids){const v=document.createElement('video');v.muted=true;v.preload='auto';v.src=A_+'wv/'+id+'.webm';await new Promise((ok)=>{v.onloadeddata=ok;v.onerror=()=>{console.log('vid err '+id);ok()}});VID[id]=v}
 return SH.length};
window.frame=async(t)=>{let i=0;for(let k=0;k<SH.length;k++)if(SH[k].s<=t)i=k;const sc=SH[i];const lt=t-sc.s;
 // seek videos: assume draw uses lt+offset; seek to (lt+off)%dur where off parsed lazily -> we seek to lt and allow draw-time offsets via OFFS
 for(const id of sc.v){const v=VID[id];if(!v)continue;const off=(sc.off&&sc.off[id])||0;const want=((lt*(sc.rate||1)+off)%Math.max(.5,v.duration-.1));if(Math.abs(v.currentTime-want)>0.001){v.currentTime=want;await new Promise(r=>{v.onseeked=r})}}
 const SL=0.8,k=Math.floor(lt/SL),nx=SH[i+1]?SH[i+1].s:1e9;const sub=(k>0&&nx-(sc.s+k*SL)>0.35)?k:Math.max(0,k-1);SUBZ=[1,1.13,1.06,1.2][sub%4];SUBX=[0,.12,-.12,.06][sub%4];const llt=lt-sub*SL;
 X.save();const pz=1+0.07*(1-ease(llt/0.18));X.translate(W/2,H/2);X.scale(pz,pz);X.translate(-W/2,-H/2);sc.f(lt,t);X.restore();
 if(sc.tw)tw2(t);else if(!sc.nocap)capChunk(t,sc.endcap?1000:1150,sc.endcap?86:78);
 if(i>0&&lt<0.1)glitch(t,(sc.gl||0.35)*(1-lt/0.1)*1.5,i*13.7);else if(sub>0&&llt<0.06)glitch(t,.12,i*7+sub);grain(t,.09)};
window.coverDraw=()=>{SUBZ=1;SUBX=0;X.save();X.beginPath();X.rect(0,0,W,H/2);X.clip();X.filter=GR.old;cover(IM.sp,0,0,W,H/2,1.15,.5,.45);X.filter='none';X.restore();
 X.save();X.beginPath();X.rect(0,H/2,W,H/2);X.clip();X.filter=GR.vivid;cover(IM.itpl2,0,H/2,W,H/2,1.05,.5,.35);X.filter='none';X.restore();X.fillStyle=YEL;X.fillRect(0,H/2-6,W,12);
 bigT('THEN',360,70,'#111','900',YEL);bigT('NOW',H/2+110,70,'#111','900','#fff');
 X.fillStyle='rgba(0,0,0,.72)';X.fillRect(0,640,W,330);txt("BANGALORE'S AREAS",W/2,720,'900 92px Inter','#fff');txt('were famous for',W/2,815,'64px SerifI','#fff');bigT('SOMETHING ELSE',905,84,'#111','900',YEL,-.02);grain(0,.06)};

// ===== v2 engine
const VID={};let SH=[];
function A(l,x,occ=0){const ws=T.filter(w=>w.l===l);if(typeof x==='number')return ws[Math.min(x,ws.length-1)].s;let c=0;for(const w of ws){if(clean(w.w)===x){if(c===occ)return w.s;c++}}console.log('NF',l,x);return ws[0].s}
function lineEnd(l){const ws=T.filter(x=>x.l===l);return ws[ws.length-1].e}
const GR={bw:'grayscale(1) contrast(1.25) brightness(.8)',dark:'saturate(.75) contrast(1.15) brightness(.55)',warm:'sepia(.45) saturate(1.2) contrast(1.1) brightness(.7)',
 cool:'saturate(.8) hue-rotate(10deg) contrast(1.15) brightness(.6)',red:'grayscale(1) contrast(1.3) brightness(.6)',green:'saturate(1.2) contrast(1.15) brightness(.6)',none:'contrast(1.08) brightness(.8)'};
function F(id,lt,g='dark',z0=1.04,z1=1.16,fx=.5,fy=.5,dur=1){const v=VID[id];if(!v)return;X.filter=GR[g]||g;const z=z0+(z1-z0)*cl(lt/Math.max(dur,0.5));
 const s=Math.max(W/v.videoWidth,H/v.videoHeight)*z,dw=v.videoWidth*s,dh=v.videoHeight*s;X.drawImage(v,(W-dw)*fx,(H-dh)*fy,dw,dh);X.filter='none';
 if(g==='red')tint('rgba(200,30,40,.55)','multiply');if(g==='green')tint('rgba(120,200,40,.25)','overlay')}
function P(k,lt,g='bw',z0=1.05,z1=1.18,fx=.5,fy=.4,dur=1){const im=IM[k];X.filter=GR[g]||g;cover(im,0,0,W,H,z0+(z1-z0)*cl(lt/Math.max(dur,.5)),fx,fy);X.filter='none';if(g==='red')tint('rgba(200,30,40,.6)','multiply')}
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
 c.forEach((w,i)=>{const on=w.s-0.05<=t;X.lineWidth=10;X.strokeStyle='#000';X.font=`900 ${size}px Inter`;X.textAlign='left';X.textBaseline='middle';X.strokeText(w.w.toUpperCase(),x,y);X.fillStyle=on?(t<w.e+0.05?'#A3E635':'#fff'):'rgba(255,255,255,.35)';X.fillText(w.w.toUpperCase(),x,y);x+=ws[i]+sp});X.restore()}
// shot builder
function build2(){const sh=[];const S=(l,x,v,f,o={})=>sh.push(Object.assign({s:Math.max(0,(typeof l==='number'&&x===null)?l:A(l,x,o.occ||0)-0.05),v,f},o));
 // L0 hook
 S(0,0,[],(lt,t)=>{bg('#050505');X.save();const p=1.06-ease(lt/.25)*.06;X.translate(W/2,H/2);X.scale(p,p);X.translate(-W/2,-H/2);gray(()=>outlineCut(IM.c10,620,1260,1180,9),1.3);X.restore();
   bigT("NVIDIA's CEO.",330,104);bigT('A HONEYPOT?',470,96,'#fff','900','#e0262b',-.03)},{gl:.25});
 S(0,'jensen',[],(lt,t)=>{P('jh10',lt,'bw',1.7,1.85,.58,.28,1);plateName('JENSEN HUANG','CEO, NVIDIA',300);tracker(330,620,420,440)});
 S(0,'fell',[12167],(lt,t)=>{F(12167,lt,'warm',1.1,1.25)});
 S(0,'honeypot',[],(lt,t)=>{X.save();shake(t,14);P('jh9',lt,'bw',1.15,1.3,.45,.25,1);X.globalCompositeOperation='difference';serifT('honeypot',430,250);X.restore()});
 // L1
 S(1,0,[],(lt,t)=>{X.save();shake(t,10);P('jh11',lt,'bw',1.25,1.4,.5,.3,1);X.restore()},{gl:.45});
 S(1,'way',[23219],(lt,t)=>{F(23219,lt,'cool',1.0,1.45,.5,.5,1.2)});
 S(1,'than',[47792],(lt,t)=>{F(47792,lt,'dark',1.1,1.25)});
 // L2
 S(2,0,[49736],(lt,t)=>{F(49736,lt,'dark',1.05,1.2)});
 S(2,'getting',[5339],(lt,t)=>{F(5339,lt,'dark',1.1,1.3,.6)});
 S(2,'played',[5339],(lt,t)=>{F(5339,lt+1,'dark',1.5,1.7,.35)});
 S(2,'or',[],(lt,t)=>{P('jh11',lt,'bw',1.35,1.5,.5,.3,1);tracker(330,560,400,420)});
 S(2,'bigger',[49731],(lt,t)=>{F(49731,lt,'dark',1.1,1.25,.55)});
 S(2,'running',[],(lt,t)=>{bg('#0b0b0b');const g=X.createRadialGradient(W/2,560,50,W/2,560,800);g.addColorStop(0,'#c4161c');g.addColorStop(1,'#3a0507');X.fillStyle=g;X.fillRect(0,0,W,H);
   X.save();shake(t,6);txt('Jensen',W/2,330,'230px Black','#ff3b3b');txt('Huang',W/2,560,'230px Black','#ff3b3b');X.restore();gray(()=>outlineCut(IM.c11,W/2+30,1300,1300,0),1.3)},{gl:.2});
 // L3
 S(3,0,[],(lt,t)=>{bg('#050505');nvlogo(lt)});
 S(3,'focused',[51644],(lt,t)=>{F(51644,lt,'warm',1.15,1.3,.6);X.save();X.filter='blur(6px)';X.restore()});
 S(3,'with',[49001],(lt,t)=>{F(49001,lt,'dark',1.1,1.2);dossier(lt,560)});
 S(3,'spy',[14090],(lt,t)=>{F(14090,lt,'cool',1.1,1.25,.45);stamp('ALLEGED',560)},{gl:.15});
 // L4
 S(4,0,[],(lt,t)=>{bg('#0d0d0d');dots('rgba(255,255,255,.07)',40);const hp=cl(lt/.5);const hl=['Alice Huang: the','executive at the centre','of the Nvidia spy','allegations'];
   X.save();const z=1+lt*.05;X.translate(W/2,500);X.scale(z,z);X.translate(-W/2,-500);X.font='800 66px Inter';hl.forEach((s,i)=>{const yy=330+i*88;if(i==0||i>=2){const a=i==2?X.measureText('of the ').width:0,b=X.measureText(i==0?'Alice Huang:':i==2?'Nvidia spy':'allegations').width;X.fillStyle='#f4a01c';X.fillRect(68+a,yy-40,b*cl(hp*1.6-(i?0.6:0))+8,80)}txt(s,70,yy,'800 66px Inter','#fff','left')});
   txt('As reported by Al Jazeera, SCMP · Nov 2026',70,700,'500 30px Inter','#999','left');X.restore()});
 S(4,'clean',[22997],(lt,t)=>{F(22997,lt,'cool',1.1,1.25)});
 // L5
 S(5,0,[18304],(lt,t)=>{F(18304,lt,'dark',1.15,1.3)});
 S(5,'follow',[18249],(lt,t)=>{F(18249,lt,'dark',1.2,1.4);bigT('FOLLOW THE MONEY →',430,84,'#0b0b0b','900','#A3E635',-.02)},{gl:.12});
 // L6
 S(6,0,[12167],(lt,t)=>{F(12167,lt,'warm',1.2,1.35,.4)});
 S(6,'romance',[51644],(lt,t)=>{F(51644,lt,'warm',1.1,1.2,.65);serifT('romance drama',440,150)});
 S(6,'and',[36318],(lt,t)=>{F(36318,lt,'dark',1.1,1.3)});
 S(6,'alleged',[30979],(lt,t)=>{F(30979,lt,'dark',1.1,1.2);tint('rgba(0,0,0,.55)','source-over');orgChart(lt)});
 // L7
 S(7,0,[],(lt,t)=>{bg('#080808');gray(()=>cover(IM.cap,0,560,W,1000,1.25+lt*.06,.5,.5),1.2,.85);const g=X.createLinearGradient(0,560,0,800);g.addColorStop(0,'#080808');g.addColorStop(1,'rgba(8,8,8,0)');X.fillStyle=g;X.fillRect(0,560,W,240);
   txt('U.S.',80,240,'800 150px Inter','#fff','left');txt('EXPORT',80,390,'800 150px Inter','#fff','left');txt('RULES',80,540,'800 150px Inter','#fff','left')});
 S(7,'lock',[35896],(lt,t)=>{F(35896,lt,'dark',1.1,1.25,.4);bigT('LOCKED',430,120,'#000','800','#fff',-.03);if(t>A(7,'down')-0.05)bigT('DOWN',580,120,'#000','800','#fff',.03)},{gl:.1});
 S(7,'highend',[1140],(lt,t)=>{F(1140,lt,'cool',1.1,1.3)});
 S(7,'going',[13312],(lt,t)=>{F(13312,lt,'dark',1.1,1.2)});
 S(7,'china',[],(lt,t)=>{bg('#0b0b0b');const z=1+ease(lt/1)*.2;drawMap(W/2,760,9.5*z,104,35,'#DE2910','#3a3a3a');X.fillStyle='#FFDE00';const[sx,sy]=proj(96,40,W/2,760,9.5*z,104,35);star(sx,sy,48)});
 // L8
 S(8,0,[30966],(lt,t)=>{F(30966,lt,'none',1.1,1.3,.55)});
 S(8,'company',[28635],(lt,t)=>{F(28635,lt,'dark',1.1,1.2);megaspeed(W/2,520,1.15)});
 S(8,'zero',[28635],(lt,t)=>{F(28635,lt+1,'dark',1.2,1.25);tint('rgba(0,0,0,.4)','source-over');megaspeed(W/2,330,1);card(W/2-260,450,520,330);txt('REVENUE, 2023',W/2,510,'700 30px Inter','#555');txt('$0',W/2,640,'900 170px Inter','#111');tag('Company filings, via Reuters',850,'center')},{gl:.1});
 // L9
 S(8,'revenue',[28635],(lt,t)=>{F(28635,lt+2,'dark',1.3,1.4);tint('rgba(0,0,0,.6)','source-over');X.save();shake(t,12*(1-cl(lt/.3)));txt('$0',W/2,640,'900 420px Inter','#fff');X.restore();tag('Revenue, 2023 · company filings via Reuters',900,'center')},{gl:.25});
 S(8,'year',[18304],(lt,t)=>{F(18304,lt,'none',1.1,1.3);tint('rgba(0,0,0,.35)','source-over');const v=Math.round(294*ease(lt/.6));bigT('$'+v+'M',460,170,'#A3E635');tag('Revenue, 2024 · company filings via Reuters',620,'center')},{gl:.12});
 S(9,0,[39462],(lt,t)=>{F(39462,lt,'dark',1.1,1.3)});
 S(9,'billions',[18249],(lt,t)=>{F(18249,lt+2,'none',1.15,1.35);tint('rgba(0,0,0,.3)','source-over');bigT('BILLIONS',460,150,'#A3E635');tag('Reported: $4.6B–$7.5B · Megaspeed denies wrongdoing',600,'center')},{gl:.12});
 S(9,'nvidia',[47051],(lt,t)=>{F(47051,lt,'cool',1.1,1.3);bigT('NVIDIA CHIPS',460,110,'#fff')});
 // L10
 S(10,0,[22997],(lt,t)=>{F(22997,lt,'dark',1.15,1.25);bigT('WHO RAN IT?',470,130,'#fff','900','#e0262b',-.03)},{gl:.15});
 S(10,'that',[36318],(lt,t)=>{F(36318,lt+2,'dark',1.2,1.3);tint('rgba(0,0,0,.45)','source-over');gpu(W/2,300,140,0);X.strokeStyle='#fff';X.lineWidth=4;X.setLineDash([10,10]);X.beginPath();X.moveTo(W/2,420);X.lineTo(W/2,420+120*ease(lt/.4));X.stroke();X.setLineDash([]);megaspeed(W/2,660,1)});
 S(10,'alice',[49001],(lt,t)=>{F(49001,lt+2,'dark',1.15,1.25);dossier(lt,560,[['SUBJECT','ALICE HUANG'],['ROLE','managing director'],['TENURE','~8 months'],['LEFT','Aug 2025']])});
 // L11
 S(11,0,[48230],(lt,t)=>{F(48230,lt+3,'bw',1.3,1.45);X.save();shake(t,6);bigT('THEN IT GOT WORSE.',470,96,'#fff','900','#e0262b',-.02);X.restore()},{gl:.2});
 S(11,'earthquake',[48230],(lt,t)=>{X.save();shake(t,40*(1-cl(lt/1.2))+6);F(48230,lt,'bw',1.2,1.35);X.restore();X.save();X.translate(W/2,460);X.scale(1+lt*.3,1+lt*.3);for(let i=0;i<3;i++){X.globalAlpha=.5;txt('Earthquake',(i-1)*14,(i-1)*6,'210px SerifI',['#f33','#3f3','#33f'][i])}X.globalAlpha=1;txt('Earthquake',0,0,'210px SerifI','#eee');X.restore()},{gl:.3});
 // L12
 S(12,0,[],(lt,t)=>{bg('#1a1a1a');X.save();X.translate(250,500);X.rotate(-.15);txt('NVIDIA',0,0,'900 230px Inter','rgba(255,255,255,.08)');X.restore();X.fillStyle='#d9d23a';X.beginPath();X.arc(620,820,340+lt*30,0,7);X.fill();outlineCut(IM.c10,680,1250,1300,0);bigT('STEPPED DOWN',430,104,'#fff','900','#000',-.02)});
 S(12,'as',[4832],(lt,t)=>{F(4832,lt,'bw',1.1,1.25)});
 S(12,'nvidias',[47796],(lt,t)=>{F(47796,lt+2.5,'red',1.35,1.5,.3)},{gl:.12});
 S(12,'fourteen',[47796],(lt,t)=>{F(47796,lt,'red',1.1,1.25);X.save();shake(t,8);bigT('↓14%',480,220,'#fff');X.restore();tag('Intraday low, 12 Nov 2026',640,'center')},{gl:.15});
 // L13
 S(13,0,[47214],(lt,t)=>{F(47214,lt,'red',1.1,1.25)});
 S(13,'held',[47792],(lt,t)=>{F(47792,lt+2,'dark',1.15,1.3);if(lt>.6)bigT('SO WHO SAVED HIM?',470,80,'#0b0b0b','900','#fff',-.02)});
 // L14
 S(14,0,[],(lt,t)=>{bg('#b8333a');X.save();X.globalCompositeOperation='multiply';const z=1+lt*.08;X.translate(W/2,H/2);X.scale(z,z);X.translate(-W/2,-H/2);gray(()=>fit(IM.ct,620,1150,1500),1.4);X.restore();bigT('THE PRESIDENT',430,100,'#fff')},{gl:.2});
 S(14,'himself',[22786],(lt,t)=>{F(22786,lt,'red',1.1,1.25)});
 // L15
 S(15,0,[46806],(lt,t)=>{F(46806,lt+1,'dark',1.15,1.3);bigT('THE WHITE HOUSE',430,92,'#fff')});
 S(15,'pushed',[8764],(lt,t)=>{F(8764,lt,'dark',1.1,1.2);const z=1.05+lt*.06;X.save();X.translate(W/2,1300);X.scale(z,z);fit(IM.ct,0,0,1400);X.restore();vign(.5)});
 S(15,'trump',[46806],(lt,t)=>{F(46806,lt,'dark',1.1,1.2);tint('rgba(0,0,0,.4)','source-over');X.fillStyle='#f5f5f0';const p=ease(lt/.3);X.fillRect(160,400,760*p,220);if(p>.6){X.fillStyle='#24457a';X.fillRect(160,400,18,220);txt('JD VANCE',540,480,'900 92px Inter','#111');txt('Vice President of the United States',540,565,'600 32px Inter','#333')}tag('CNN, 23 Nov 2026',680,'center')},{gl:.12});
 S(15,'to',[4809],(lt,t)=>{F(4809,lt,'dark',1.1,1.25)});
 S(15,'nvidias',[38512],(lt,t)=>{F(38512,lt,'dark',1.1,1.3);bigT("NVIDIA'S BOARD",450,92,'#fff')});
 // L16
 S(16,0,[4809],(lt,t)=>{F(4809,lt+2,'dark',1.2,1.4,.3)});
 S(16,'told',[22997],(lt,t)=>{F(22997,lt+1,'cool',1.2,1.35,.6)});
 S(16,'no',[46806],(lt,t)=>{F(46806,lt,'bw',1.2,1.3);tint('rgba(0,0,0,.55)','source-over');X.save();X.translate(W/2,820);const s=1.7-ease(lt/.15)*.7;X.scale(s,s);shake(t,10);txt('NO',0,0,'560px SerifI','#fff');X.restore()},{gl:.2});
 S(16,'national',[46806],(lt,t)=>{F(46806,lt+2,'bw',1.1,1.2);tint('rgba(0,0,0,.45)','source-over');bigT('NO NATIONAL',420,100,'#fff');bigT('SECURITY RISK',540,100,'#fff');tag('Nvidia 8-K filing, 23 Nov 2026',660,'center')});
 // L17
 S(17,0,[],(lt,t)=>{bg('#8fb51c');dots('rgba(255,255,255,.15)',40,lt*30);const p=ease(lt/.35);txt(String(Math.max(1,Math.round(11*ease(lt/.5)))),W/2-120,560,'900 460px Inter','#eef7c8');if(t>A(17,'after')-0.05){txt('days',700,420,'800 110px Inter','#fff','left');txt('after quitting',700,520,'700 52px Inter','#fff','left')}},{gl:.15});
 S(17,'jensen',[],(lt,t)=>{bg('#8fb51c');X.save();X.globalCompositeOperation='multiply';const z=1+lt*.08;X.translate(W/2,1350);X.scale(z,z);gray(()=>fit(IM.cc,0,0,1100),1.2,1.1);X.restore();if(t>A(17,'reinstated')-0.05)stamp('REINSTATED',470,'#fff',88)});
 // L18
 S(18,0,[9607],(lt,t)=>{F(9607,lt,'green',1.1,1.3);const v=Math.round(30*ease(lt/1.4));X.save();shake(t,lt<1.4?4:0);bigT('+'+v+'%',480,240,'#A3E635');X.restore();if(v>=30)tag('CNBC, 23 Nov 2026',650,'center')});
 S(18,'thirty',[9607],(lt,t)=>{F(9607,lt+1.4,'green',1.4,1.6);X.save();shake(t,8*(1-cl(lt/.3)));bigT('+30%',700,330,'#A3E635');X.restore();tag('CNBC, 23 Nov 2026',900,'center')},{gl:.2});
 // L19
 S(19,0,[24621],(lt,t)=>{F(24621,lt,'dark',1.1,1.3)});
 S(19,'twelvehour',[35896],(lt,t)=>{F(35896,lt+2,'bw',1.15,1.3);bigT('12-HOUR',360,120,'#fff');bigT('CLOSED-DOOR',490,104,'#fff');bigT('INTERVIEW',610,104,'#fff');tag('House committees, 1 Dec 2026',720,'center')},{gl:.12});
 S(19,'and',[44049],(lt,t)=>{F(44049,lt,'dark',1.1,1.2);gray(()=>outlineCut(IM.c9,W/2,1350,1200,0),1.2,.95);bigT('PUBLIC',330,110,'#fff');bigT('SENATE HEARING',450,96,'#fff');tag('Senate Banking Committee, 3 Dec 2026',560,'center')});
 S(19,'senate',[44049],(lt,t)=>{F(44049,lt+1,'dark',1.3,1.45,.4);gray(()=>outlineCut(IM.c9,W/2,1300,1500,0),1.2,.95);bigT('SENATE HEARING',430,110,'#fff')});
 // L20-21
 S(20,0,[49001],(lt,t)=>{F(49001,lt,'dark',1.15,1.3);dossier(lt,560);if(lt>.4)stamp('HIDDEN',900)},{gl:.15});
 S(20,'crashed',[47796],(lt,t)=>{F(47796,lt+1,'red',1.3,1.45,.7);X.save();shake(t,8);bigT('↓14%',480,200,'#fff');X.restore()},{gl:.2});
 S(20,'walked',[4832],(lt,t)=>{F(4832,lt+2,'bw',1.15,1.3)});
 S(20,'door',[35896],(lt,t)=>{F(35896,lt+1,'bw',1.25,1.4)},{gl:.15});
 S(21,0,[12877],(lt,t)=>{F(12877,lt,'bw',1.1,1.25,.45)});
 S(21,'keys',[12877],(lt,t)=>{F(12877,lt+1.5,'none',1.5,1.7,.5);bigT('KEYS BACK',460,120,'#0b0b0b','900','#A3E635',-.02)},{gl:.15});
 // L22-23
 S(22,0,[18304],(lt,t)=>{F(18304,lt+2,'dark',1.2,1.35)});
 S(22,'money',[18249],(lt,t)=>{F(18249,lt+1,'dark',1.15,1.3)});
 S(23,0,[22786],(lt,t)=>{F(22786,lt+3,'bw',1.2,1.35)});
 S(23,'show',[35896],(lt,t)=>{F(35896,lt+2,'bw',1.2,1.35)});
 S(23,'it',[21812],(lt,t)=>{F(21812,lt,'none',1.05,1.25,.6);const e=lineEnd(23);const wd=T.filter(w=>w.l===23&&w.s>=A(23,'it')-0.05&&w.s-0.05<=t);X.save();shake(t,5);wd.forEach((w,i)=>bigT(w.w.replace(/[^A-Za-z]/g,'').toUpperCase(),360+i*130,120,'#0b0b0b','900',i==wd.length-1?'#A3E635':'#fff',(i%2?.03:-.03)));X.restore();const f=cl((t-e-.5)/.15);if(f>0){X.fillStyle=`rgba(0,0,0,${f})`;X.fillRect(0,0,W,H)}},{nocap:1});
 return sh}
function orgChart(lt){const p=k=>ease((lt-k)/0.3);X.strokeStyle='#fff';X.lineWidth=3;
 const ln=(a,b,k,dash)=>{const q=p(k);if(q<=0)return;X.setLineDash(dash?[12,10]:[]);X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q);X.stroke();X.setLineDash([])};
 ln([300,420],[300,520],.15);ln([300,620],[300,700],.3);ln([380,340],[620,340],.45,1);ln([700,420],[700,520],.6);ln([700,620],[700,700],.75,1);ln([380,780],[620,780],.9,1);
 if(p(0)>0){X.save();X.beginPath();X.arc(300,320,80,0,7);X.clip();cover(IM.jhc,220,240,160,160,1.3,.5,.2);X.restore();X.strokeStyle='#fff';X.beginPath();X.arc(300,320,80,0,7);X.stroke()}
 if(p(.2)>0)txt('NVIDIA',300,570,'900 60px Inter','#76B900');if(p(.35)>0)gpu(300,780,70,0);
 if(p(.5)>0){X.fillStyle='#2a2a2a';X.beginPath();X.arc(700,320,80,0,7);X.fill();X.fillStyle='#111';X.fillRect(640,300,120,26);txt('A. HUANG',700,430,'700 28px Inter','#fff')}
 if(p(.65)>0)txt('MEGASPEED',700,570,'900 54px Inter','#6fa8ff');if(p(.8)>0){chinaFlag(640,740,120,84);txt('China?',700,870,'800 34px Inter','#fff')}
 if(p(1)>0){X.save();X.translate(500,960);X.rotate(-.05);txt('alleged',0,0,'100px SerifI','#ff4d4d');X.restore()}}
// typewriter for L20-21
function tw2(t){const lines=[20,21];let rows=[];for(const l of lines){const ws=T.filter(w=>w.l===l&&w.s-0.04<=t);if(ws.length)rows.push(ws.map(w=>w.w.toUpperCase()).join(' '))}
 X.font='700 56px Mono';let y=1060;for(const r of rows){const words=r.split(' ');let line='';const out=[];for(const w of words){if(X.measureText(line+' '+w).width>W-140&&line){out.push(line);line=w}else line=line?line+' '+w:w}out.push(line);
  for(const o of out){const rw=X.measureText(o).width;X.fillStyle='rgba(0,0,0,.85)';X.fillRect(60,y-40,rw+30,80);txt(o,75,y,'700 56px Mono','#fff','left');y+=88}}}
// api
window.init=async(tok)=>{T=tok;for(const[k,v]of Object.entries(files))IM[k]=await load(A_+v);MAP=await (await fetch(A_+'asia.json')).json();SH=build2();
 const ids=[...new Set(SH.flatMap(s=>s.v))];for(const id of ids){const v=document.createElement('video');v.muted=true;v.preload='auto';v.src=A_+'wv/'+id+'.webm';await new Promise((ok)=>{v.onloadeddata=ok;v.onerror=()=>{console.log('vid err '+id);ok()}});VID[id]=v}
 return SH.length};
window.frame=async(t)=>{let i=0;for(let k=0;k<SH.length;k++)if(SH[k].s<=t)i=k;const sc=SH[i];const lt=t-sc.s;
 // seek videos: assume draw uses lt+offset; seek to (lt+off)%dur where off parsed lazily -> we seek to lt and allow draw-time offsets via OFFS
 for(const id of sc.v){const v=VID[id];if(!v)continue;const off=(sc.off&&sc.off[id])||0;const want=((lt*(sc.rate||1)+off)%Math.max(.5,v.duration-.1));if(Math.abs(v.currentTime-want)>0.001){v.currentTime=want;await new Promise(r=>{v.onseeked=r})}}
 X.save();const pz=1+0.07*(1-ease(lt/0.18));X.translate(W/2,H/2);X.scale(pz,pz);X.translate(-W/2,-H/2);sc.f(lt,t);X.restore();
 if(sc.tw)tw2(t);else if(!sc.nocap)capChunk(t,sc.endcap?1000:1150,sc.endcap?86:78);
 if(i>0&&lt<0.1)glitch(t,(sc.gl||0.35)*(1-lt/0.1)*1.5,i*13.7);grain(t,.09)};

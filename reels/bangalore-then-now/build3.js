// ===== v2 shot list (cold open on the peak, Flipkart gap, no black cards)
function plateFit(n,lt,y=330){X.font='900 108px Inter';const w=X.measureText(n).width;const s=Math.min(1,820/w);X.save();X.translate(60,y);X.scale(s,s);X.translate(-60,-y);plate(n,lt,y);X.restore()}
function fk(lt,reveal){const a=appear('FK'+reveal);const p=spr(a,2,.45);X.save();X.translate(W/2-CAMX*1.6,740+(1-p)*140);X.rotate(-.03+(1-p)*.08);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=50;X.shadowOffsetY=24;X.fillStyle='#f5f1e6';X.fillRect(-390,-240,780,480);X.shadowColor='transparent';X.fillStyle='#2874f0';X.fillRect(-390,-240,780,92);
 txt('FLIPKART · DAY ONE',0,-194,'800 40px Inter','#fff');txt('2BHK flat',0,-70,'900 100px Inter','#111');
 if(!reveal){txt('WHERE?',0,70,'900 92px Inter','#e0262b');txt('· · ·',0,150,'600 46px Mono','#999')}else{const q=cl((a-.25)/.25);X.globalAlpha=q;txt('447-C, 12th Main',0,40,'600 46px Mono','#333');txt('Koramangala 4th Block',0,105,'700 44px Mono','#111');X.fillStyle=YEL;X.fillRect(-250,135,500*ease(q),10)}X.restore()}
function build2(){const sh=[];const S=(l,x,v,f,o={})=>sh.push(Object.assign({s:Math.max(0,A(l,x,o.occ||0)-0.05),v,f},o));
 // L0 cold open on the peak
 S(0,0,['17724'],(lt,t)=>{F('17724',lt,'contrast(1.05) saturate(1.25) brightness(.72)',1.25,1.45,.5,.55,2);yearT(2015,lt,400);tagS('Illustrative footage',1620)},{off:{'17724':2}});
 S(0,'lake',[],(lt,t)=>{P('eut',lt,'saturate(.7) contrast(1.2) brightness(.6) sepia(.3)',1.15,1.3,.6,.5);bigT('A BANGALORE LAKE',420,92,'#111','900','#fff',-.02);tagS('Bellandur Lake · Wikimedia Commons',1620)});
 S(0,'caught',['17724'],(lt,t)=>{X.save();shake(t,14*(1-cl(lt/.5))+2);F('17724',lt,'contrast(1.1) saturate(1.3) brightness(.75)',1.5,1.7,.5,.6);X.restore();if(lt<.05)IMP=t;bigT('CAUGHT FIRE.',430,124,'#fff','900','#e0262b',-.03);tagS('Illustrative footage',1620)},{off:{'17724':4},gl:.4});
 // L1 thesis
 S(1,0,['a1'],(lt,t)=>{split(lt,l=>Pr('post',l,'sepia(.35) contrast(1.1) brightness(.8)',1.1,1.25,.5,.45,0,0,W,H/2),l=>Fr('a1',l,'vivid',1.1,1.25,0,H/2,W,H/2),'THEN','NOW')});
 S(1,'famous',['a3'],(lt,t)=>{F('a3',lt,'dim',1.2,1.35);bigT('WHITEFIELD',560,110,'#111','900',YEL,-.03);if(lt>.25)bigT('M.G. ROAD',710,100,'#111','900','#fff',.03);if(lt>.5)bigT('KORAMANGALA',860,100,'#111','900',YEL,-.02)},{gl:.2});
 S(1,'something',[],(lt,t)=>{P('v1890',lt,'sepia(.6) contrast(1.15) brightness(.8)',1.2,1.4,.5,.5);bigT('SOMETHING ELSE.',470,100,'#111','900',YEL,-.02);tagS('Bangalore, c.1890 · Wikimedia Commons (public domain)')});
 // L2 the gap everyone gets
 S(2,0,[],(lt,t)=>{P('kor',lt,'blur(14px) brightness(.4)',1.2,1.3);fk(lt,0)});
 S(2,'area',['a3'],(lt,t)=>{F('a3',lt,'old',1.2,1.4,.5,.5,2);bigT('WHICH AREA?',440,120,'#111','900',YEL,-.03)},{gl:.15});
 // L3-4 Whitefield
 S(3,0,[],(lt,t)=>{P('itplA',lt,'vivid',1.05,1.2,.5,.35);plateFit('WHITEFIELD',lt)});
 S(3,'1882',[],(lt,t)=>{P('pete',lt,'old',1.25,1.4,.3,.5);yearT(1882,lt,430);tagS('Bangalore, 1890s · Wikimedia Commons (public domain)')},{gl:.2});
 S(3,'quiet',[],(lt,t)=>{P('pete',lt,'old',1.55,1.7,.75,.4);bigT('ANGLO-INDIAN',430,96,'#111','900',YEL,-.02);bigT('VILLAGE',550,96,'#fff');tagS('Set up 1882 · Citizen Matters')});
 S(4,0,[],(lt,t)=>{P('itpl1',lt,'vivid',1.1,1.3,.5,.5);bigT('TECH PARK',430,110,'#111','900','#fff',.02)});
 S(4,'late',[],(lt,t)=>{P('itpl2',lt,'vivid',1.05,1.25,.5,.3);bigT('LATE 1990s',430,120,'#111','900',YEL,-.02);tagS('ITPL, Whitefield')},{gl:.15});
 S(4,'village',[],(lt,t)=>{P('dell',lt,'vivid',1.1,1.3,.5,.5);knownFor('Anglo-Indian village','IT HUB',lt,560)},{gl:.15});
 // L5 MG Road (no black card: open on the painted postcard)
 S(5,0,[],(lt,t)=>{P('post',lt,'saturate(1.1) contrast(1.08) brightness(.85)',1.15,1.3,.6,.5);const a=appear('sign'),p=spr(a,2.2,.4);X.save();X.translate(W/2-CAMX*1.6,420+(1-p)*-300);X.rotate(-.03+(1-p)*.2);X.fillStyle='#0d6b3a';X.beginPath();X.roundRect(-330,-120,660,240,22);X.fill();X.strokeStyle='#fff';X.lineWidth=8;X.beginPath();X.roundRect(-312,-102,624,204,16);X.stroke();txt('M.G. ROAD',0,-12,'900 110px Inter','#fff');txt('BENGALURU',0,72,'800 34px Inter','#fff');X.restore();tagS('South Parade postcard · Wikimedia Commons (public domain)')});
 S(5,'1948',[],(lt,t)=>{P('sp',lt,'old',1.2,1.35,.5,.45);yearT(1948,lt,430,'UNTIL')},{gl:.2});
 S(5,'south',[],(lt,t)=>{P('post',lt,'saturate(1.1) contrast(1.08) brightness(.8)',1.5,1.65,.3,.55);bigT('SOUTH PARADE',460,110,'#111','900',YEL,-.02);tagS('Renamed 26 Feb 1948')});
 // L6-7 Electronic City
 S(6,0,[],(lt,t)=>{P('ecf',lt,'vivid',1.1,1.3,.5,.6);plateFit('ELECTRONIC CITY',lt)});
 S(6,'1978',['41397'],(lt,t)=>{F('41397',lt,'old',1.1,1.3,.5,.5,2);yearT(1978,lt,430);tagS('Illustrative footage')},{gl:.2});
 S(6,'332',['41397'],(lt,t)=>{F('41397',lt,'warm',1.3,1.45,.3,.5,2);const a=appear('332');const v=Math.round(332*cl(spr(a,1.6,.7)));bigT(String(v),460,260,YEL);bigT('ACRES',650,80,'#fff');tagS('Keonics, 1978 · Wikipedia / IISc Connect')},{off:{'41397':2.5}});
 S(7,0,[],(lt,t)=>{P('inf',lt,'vivid',1.05,1.25,.4,.5,3);bigT('TODAY',400,90,'#fff');if(t>A(7,'infosys')-.05)bigT('INFOSYS HQ',530,110,'#111','900',YEL,-.02);tagS('Infosys · Wikimedia Commons')},{gl:.15});
 // L8 payoff of the gap
 S(8,0,[],(lt,t)=>{P('kor',lt,'blur(14px) brightness(.4)',1.2,1.3);fk(lt,1);tagS('Source: Flipkart Stories · founded 2007',1400)});
 S(8,'koramangala',[],(lt,t)=>{P('kor',lt,'vivid',1.1,1.25,.5,.5);plateFit('KORAMANGALA',lt)},{gl:.2});
 S(8,'drove',['a3'],(lt,t)=>{F('a3',lt,'old',1.3,1.45,.6,.5,2);bigT('A VILLAGE',430,110,'#111','900',YEL,-.02)});
 S(8,'factories',['14631'],(lt,t)=>{F('14631',lt,'old',1.1,1.3);bigT('FACTORIES',430,104,'#fff');tagS('Illustrative footage')},{gl:.15});
 // L9 re-hook, over the lake (no black card)
 S(9,0,[],(lt,t)=>{P('eut',lt,'grayscale(.6) contrast(1.2) brightness(.45)',1.3,1.15,.5,.5);X.save();shake(t,5);bigT('NOT EVERY STORY',800,92,'#fff');bigT('GOES UP.',940,130,'#fff','900','#e0262b',-.03);X.restore()},{gl:.45});
 // L10 Bellandur
 S(10,0,[],(lt,t)=>{P('eut',lt,'saturate(1.15) contrast(1.1) brightness(.85)',1.05,1.25,.5,.5,3);plateFit('BELLANDUR LAKE',lt)});
 S(10,'thousand',[],(lt,t)=>{P('eut',lt,'sepia(.5) contrast(1.1) brightness(.7)',1.4,1.6,.8,.6);const a=appear('k1');const v=Math.round(1000*cl(spr(a,1.6,.7)));bigT((v>=1000?'1,000+':String(v)),440,220,YEL);bigT('YEARS OLD',620,80,'#fff');tagS('Western Ganga era, ~10th century · Wikipedia')});
 S(10,'villages',[],(lt,t)=>{P('v1890',lt,'sepia(.7) contrast(1.15) brightness(.78)',1.3,1.5,.2,.6,3);bigT('FARMS.',430,110,'#fff');if(t>A(10,'boat')-0.05)bigT('BOAT FESTIVALS.',570,96,'#111','900',YEL,-.02);tagS('The News Minute, 2017 · illustration: Bangalore c.1890')});
 // L11 the peak: darker, quieter, then fire
 S(11,0,[],(lt,t)=>{P('eut',lt,'saturate(.4) contrast(1.25) brightness(.4) hue-rotate(-20deg)',1.2,1.45,.6,.55,3);bigT('SEWAGE.',430,120,'#fff')});
 S(11,'2015',[],(lt,t)=>{P('eut',lt,'saturate(.3) contrast(1.3) brightness(.3)',1.45,1.55,.6,.55);yearT(2015,lt,430)},{gl:.2});
 S(11,'foam',['17724'],(lt,t)=>{X.save();shake(t,16*(1-cl(lt/.6))+3);F('17724',lt,'contrast(1.1) saturate(1.35) brightness(.75)',1.4,1.75,.5,.6,2.5);X.restore();if(lt<.05)IMP=t;bigT('THE LAKE',420,110,'#fff');bigT('CAUGHT FIRE.',560,124,'#fff','900','#e0262b',-.03);tagS('Toxic froth fire, May 2015 · Down To Earth · illustrative footage')},{off:{'17724':1},gl:.45});
 // L12-13 you
 S(12,0,['a1'],(lt,t)=>{F('a1',lt,'vivid',1.05,1.2,.5,.5,2);const y=Math.round(2026+30*ease(cl(lt/.6)));yearT(y,lt,430)});
 S(12,'your',['a2'],(lt,t)=>{F('a2',lt,'vivid',1.2,1.35,.5,.5,2);bigT('YOUR AREA',430,120,'#111','900',YEL,-.02)});
 S(13,0,['a4'],(lt,t)=>{F('a4',lt,'vivid',1.1,1.3,.5,.5,3);bigT('YOUR AREA',420,110,'#fff');bigT('KNOWN FOR: ?',560,100,'#111','900',YEL,-.02);},{endcap:1});
 return sh}
function knownFor(old,neu,lt,y=420){X.save();X.translate(-CAMX*1.6,-CAMY*1.6);X.fillStyle='rgba(10,10,10,.72)';X.beginPath();X.roundRect(90,y-175,W-180,250,24);X.fill();txt('KNOWN FOR',W/2,y-120,'800 38px Inter','rgba(255,255,255,.85)');X.font='800 72px Inter';const w=X.measureText(old).width;txt(old,W/2,y,'800 72px Inter','#fff');
 const s=cl((lt-.25)/.3);X.strokeStyle='#e0262b';X.lineWidth=10;X.beginPath();X.moveTo(W/2-w/2-10,y+4);X.lineTo(W/2-w/2-10+(w+20)*s,y+4);X.stroke();X.restore();if(lt>.55&&neu)bigT(neu,y+170,110,'#111','900',YEL,-.02)}

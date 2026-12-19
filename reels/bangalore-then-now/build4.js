// ===== v3 shot list
function lakeFire(lt,z0=1.3,z1=1.45){P('eut',lt,'saturate(.6) contrast(1.2) brightness(.45) sepia(.4)',z0,z1,.6,.5,3);const v=VID['17724'];if(!v)return;X.save();X.globalCompositeOperation='screen';X.filter='contrast(1.1) saturate(1.3) brightness(.8)';const s=Math.max(W/v.videoWidth,H*.6/v.videoHeight)*1.2,dw=v.videoWidth*s,dh=v.videoHeight*s;X.drawImage(v,(W-dw)/2,H-dh*.95,dw,dh);X.restore();X.filter='none'}
function tn(lt,top,bot,a,b){split(lt,top,bot,a,b)}
function build2(){const sh=[];const S=(l,x,v,f,o={})=>sh.push(Object.assign({s:Math.max(0,A(l,x,o.occ||0)-0.05),v,f},o));
 S(0,0,['17724'],(lt,t)=>{F('17724',lt,'contrast(1.05) saturate(1.25) brightness(.72)',1.25,1.45,.5,.55,2);yearT(2015,lt,400);tagS('Illustrative footage',1620)},{off:{'17724':2}});
 S(0,'lake',[],(lt,t)=>{P('eut',lt,'saturate(.7) contrast(1.2) brightness(.6) sepia(.3)',1.15,1.3,.6,.5);bigT('A BANGALORE LAKE',420,92,'#111','900','#fff',-.02);tagS('Bellandur Lake · Wikimedia Commons',1620)});
 S(0,'caught',['17724'],(lt,t)=>{X.save();shake(t,14*(1-cl(lt/.5))+2);F('17724',lt,'contrast(1.1) saturate(1.3) brightness(.75)',1.5,1.7,.5,.6);X.restore();if(lt<.05)IMP=t;bigT('CAUGHT FIRE.',430,124,'#fff','900','#e0262b',-.03);tagS('Illustrative footage',1620)},{off:{'17724':4},gl:.4});
 // L1 stay on the lake, then widen
 S(1,0,[],(lt,t)=>{P('eut',lt,'sepia(.5) contrast(1.1) brightness(.7)',1.35,1.55,.8,.6,3);bigT('1,000+',440,220,YEL);bigT('YEARS OLD',620,80,'#fff');tagS('Western Ganga era, ~10th century · Wikipedia')});
 S(1,'almost',['a1'],(lt,t)=>{tn(lt,l=>Pr('post',l,'sepia(.35) contrast(1.1) brightness(.8)',1.1,1.25,.5,.45,0,0,W,H/2),l=>Fr('a1',l,'vivid',1.1,1.25,0,H/2,W,H/2),'THEN','NOW')},{gl:.15});
 S(1,'twist',[],(lt,t)=>{P('v1890',lt,'sepia(.6) contrast(1.15) brightness(.75)',1.2,1.4,.5,.5,2);bigT('WHITEFIELD',520,100,'#111','900',YEL,-.03);if(lt>.2)bigT('M.G. ROAD',660,92,'#111','900','#fff',.03);if(lt>.4)bigT('ELECTRONIC CITY',800,88,'#111','900',YEL,-.02);if(lt>.6)bigT('KORAMANGALA',940,92,'#111','900','#fff',.02);tagS('Bangalore, c.1890 · Wikimedia Commons (public domain)')},{gl:.2});
 // L2-3 Whitefield
 S(2,0,[],(lt,t)=>{P('itplA',lt,'vivid',1.05,1.2,.5,.35);plateFit('WHITEFIELD',lt)});
 S(2,'1882',[],(lt,t)=>{P('pete',lt,'old',1.25,1.4,.3,.5);yearT(1882,lt,430);tagS('Bangalore, 1890s · Wikimedia Commons (public domain)')},{gl:.2});
 S(2,'quiet',[],(lt,t)=>{P('pete',lt,'old',1.55,1.7,.75,.4);bigT('ANGLO-INDIAN',430,96,'#111','900',YEL,-.02);bigT('VILLAGE',550,96,'#fff');tagS('Set up 1882 · Citizen Matters')});
 S(3,0,[],(lt,t)=>{P('itpl1',lt,'vivid',1.1,1.3,.5,.5);0});
 S(3,'late',[],(lt,t)=>{P('itpl2',lt,'vivid',1.05,1.25,.5,.3);bigT('LATE 1990s',430,120,'#111','900',YEL,-.02);tagS('ITPL, Whitefield')},{gl:.15});
 S(3,'village',[],(lt,t)=>{tn(lt,l=>Pr('pete',l,'old',1.2,1.35,.5,.5,0,0,W,H/2),l=>Pr('dell',l,'vivid',1.1,1.25,.5,.5,0,H/2,W,H/2),'VILLAGE','IT HUB')},{gl:.15});
 // L4 MG Road
 S(4,0,[],(lt,t)=>{P('post',lt,'saturate(1.1) contrast(1.08) brightness(.85)',1.15,1.3,.6,.5);const a=appear('sign'),p=spr(a,2.2,.4);X.save();X.translate(W/2-CAMX*1.6,420+(1-p)*-300);X.rotate(-.03+(1-p)*.2);X.fillStyle='#0d6b3a';X.beginPath();X.roundRect(-330,-120,660,240,22);X.fill();X.strokeStyle='#fff';X.lineWidth=8;X.beginPath();X.roundRect(-312,-102,624,204,16);X.stroke();txt('M.G. ROAD',0,-12,'900 110px Inter','#fff');txt('BENGALURU',0,72,'800 34px Inter','#fff');X.restore();tagS('South Parade postcard · Wikimedia Commons (public domain)')});
 S(4,'1948',[],(lt,t)=>{P('sp',lt,'old',1.2,1.35,.5,.45);yearT(1948,lt,430,'UNTIL')},{gl:.2});
 S(4,'south',[],(lt,t)=>{P('post',lt,'saturate(1.1) contrast(1.08) brightness(.8)',1.5,1.65,.3,.55);bigT('SOUTH PARADE',460,110,'#111','900',YEL,-.02);tagS('Renamed 26 Feb 1948')});
 // L5-6 Electronic City
 S(5,0,[],(lt,t)=>{P('ecf',lt,'vivid',1.1,1.3,.5,.6);plateFit('ELECTRONIC CITY',lt)});
 S(5,'1978',['41397'],(lt,t)=>{F('41397',lt,'old',1.1,1.3,.5,.5,2);yearT(1978,lt,430);tagS('Illustrative footage')},{gl:.2});
 S(5,'332',['41397'],(lt,t)=>{F('41397',lt,'warm',1.3,1.45,.3,.5,2);const a=appear('332');const v=Math.round(332*cl(spr(a,1.6,.7)));bigT(String(v),460,260,YEL);bigT('ACRES',650,80,'#fff');tagS('Keonics, 1978 · Wikipedia / IISc Connect')},{off:{'41397':2.5}});
 S(6,0,['41397'],(lt,t)=>{tn(lt,l=>Fr('41397',l,'old',1.2,1.35,0,0,W,H/2),l=>Pr('inf',l,'vivid',1.05,1.2,.4,.5,0,H/2,W,H/2),'1978','TODAY');if(t>A(6,'infosys')-.05)bigT('INFOSYS HQ',H/2+430,104,'#111','900',YEL,-.02);tagS('Infosys · Wikimedia Commons · top: illustrative',1640)},{off:{'41397':4},gl:.15});
 // L7-8 Koramangala + Flipkart
 S(7,0,[],(lt,t)=>{P('kor',lt,'vivid',1.1,1.25,.5,.5);plateFit('KORAMANGALA',lt)});
 S(7,'village',['a3'],(lt,t)=>{F('a3',lt,'old',1.3,1.45,.6,.5,2);bigT('A VILLAGE',430,110,'#111','900',YEL,-.02);bigT('YOU DROVE PAST',560,80,'#fff')});
 S(7,'factories',['14631'],(lt,t)=>{F('14631',lt,'old',1.1,1.3);bigT('FACTORIES',430,104,'#fff');tagS('Illustrative footage')},{gl:.15});
 S(8,'2007',[],(lt,t)=>{P('forum',lt,'dim',1.2,1.35,.4,.5);yearT(2007,lt,430)},{gl:.2});
 S(8,'flipkart',[],(lt,t)=>{P('kor',lt,'blur(14px) brightness(.4)',1.2,1.3);fk(lt,1);tagS('Source: Flipkart Stories · founded 2007',1400)});
 // L9 re-hook over the lake
 S(9,0,[],(lt,t)=>{P('eut',lt,'grayscale(.6) contrast(1.2) brightness(.45)',1.3,1.15,.5,.5);X.save();shake(t,5);bigT('NOT EVERY STORY',800,92,'#fff');bigT('GOES UP.',940,130,'#fff','900','#e0262b',-.03);X.restore()},{gl:.45});
 // L10 Bellandur past
 S(10,0,[],(lt,t)=>{P('v1890',lt,'sepia(.7) contrast(1.15) brightness(.78)',1.3,1.5,.2,.6,3);bigT('FARMS.',430,110,'#fff');tagS('Illustration: Bangalore c.1890 · Wikimedia Commons')});
 S(10,'bellandur',[],(lt,t)=>{P('eut',lt,'saturate(1.15) contrast(1.1) brightness(.85)',1.05,1.2,.5,.5,3);plateFit('BELLANDUR LAKE',lt);if(t>A(10,'boat')-0.05)bigT('BOAT FESTIVALS.',640,96,'#111','900',YEL,-.02);if(t>A(10,'boat')-0.05)tagS('The News Minute, 2017')},{gl:.15});
 // L11 peak
 S(11,0,[],(lt,t)=>{P('eut',lt,'saturate(.4) contrast(1.25) brightness(.4) hue-rotate(-20deg)',1.2,1.45,.6,.55,3);0});
 S(11,'2015',[],(lt,t)=>{P('eut',lt,'saturate(.3) contrast(1.3) brightness(.3)',1.45,1.55,.6,.55);yearT(2015,lt,430)},{gl:.2});
 S(11,'foam',['17724'],(lt,t)=>{X.save();shake(t,16*(1-cl(lt/.6))+3);lakeFire(lt,1.3,1.5);X.restore();if(lt<.05)IMP=t;bigT('THE LAKE',420,110,'#fff');bigT('CAUGHT FIRE.',560,124,'#fff','900','#e0262b',-.03);tagS('Toxic froth fire, May 2015 · Down To Earth · fire: illustrative footage',1640)},{off:{'17724':1},gl:.45});
 // L12-13 you, ending loops back to the lake fire
 S(12,0,['a2'],(lt,t)=>{F('a2',lt,'vivid',1.05,1.2,.5,.5,2);const y=Math.round(2026+30*ease(cl(lt/.6)));yearT(y,lt,430)});
 S(12,'your',['a4'],(lt,t)=>{F('a4',lt,'vivid',1.2,1.35,.5,.5,2);bigT('YOUR AREA',430,120,'#111','900',YEL,-.02)});
 S(13,0,['a1'],(lt,t)=>{F('a1',lt,'vivid',1.1,1.3,.5,.5,3);bigT('YOUR AREA',420,110,'#fff');bigT('KNOWN FOR: ?',560,100,'#111','900',YEL,-.02);bigT('ANY CITY',700,64,'#fff','900','#e0262b',.02)},{endcap:1});
 return sh}

// ===== documentary v2: lake in every beat, answers the hook, loops
function foamDiagram(lt,t){X.fillStyle='#EDE4D0';X.fillRect(0,0,W,H);const y0=900;
 // water body
 X.fillStyle='#8fa7ad';X.fillRect(120,y0,840,420);X.strokeStyle='#2a2520';X.lineWidth=4;X.strokeRect(120,y0,840,420);
 X.strokeStyle='rgba(30,40,45,.3)';X.lineWidth=2;for(let k=0;k<12;k++){X.beginPath();X.moveTo(130,y0+30+k*32);X.lineTo(950,y0+30+k*32+8);X.stroke()}
 // pipe with flowing sewage
 X.fillStyle='#2a2520';X.fillRect(0,y0-120,260,46);X.save();X.strokeStyle='#8a6a3a';X.lineWidth=14;X.setLineDash([24,18]);X.lineDashOffset=-t*90;X.beginPath();X.moveTo(0,y0-97);X.lineTo(250,y0-97);X.quadraticCurveTo(300,y0-90,300,y0+10);X.stroke();X.restore();
 txt('sewage',90,y0-160,'italic 48px Serif','#2a2520','left');
 // foam builds
 const a=appear('foam');const n=Math.floor(cl(a/2.2)*90);for(let i=0;i<n;i++){const x=150+rnd(i*3.7)*780,r=18+rnd(i*1.9)*34;const y=y0-r*.4-rnd(i*5.1)*Math.min(160,a*70);X.fillStyle=`rgba(255,255,255,${.85-rnd(i)*.25})`;X.strokeStyle='rgba(42,37,32,.35)';X.lineWidth=2;X.beginPath();X.arc(x,y+Math.sin(t*2+i)*3,r,0,7);X.fill();X.stroke()}
 serifI('soap chemicals → foam',560,70,'#2a2520','fd1');
 if(t>A(5,'oils')-.05){const b=appear('oil');for(let i=0;i<8;i++){const x=180+i*100;X.fillStyle=`rgba(40,25,10,${.55*cl(b/.8)})`;X.beginPath();X.ellipse(x,y0+60+(i%2)*40,46,12,0,0,7);X.fill()}serifI('industrial oils → flammable',680,62,'#8a3a24','fd2')}
 txt('Simplified diagram · IISc research on Bellandur foam',W/2,1720,'italic 26px Serif','#6b5d48')}
function build(){const sh=[];const S=(l,x,f,o={})=>sh.push(Object.assign({s:Math.max(0,A(l,x,o.occ||0)-0.08),f,v:[]},o));
 const MC={cx:0,cy:0,z:3.2},MW={cx:1.6,cy:2.2,z:1.12},MKOR={cx:-2.6,cy:-.2,z:1.9};
 const hook=(lt,t,k)=>{setYear('2018',SH[SHI].s);PX('eut',lt,'night',{z0:1.25,z1:1.4,x0:.55,x1:.62,dur:3,par:1.2});fireScreen(lt,.6,.55);serif('THE ARMY WAS CALLED IN',560,74,'#fff',lt,k);tagS('Bellandur Lake · Wikimedia Commons · fire: illustrative footage')};
 // L0: paradox at frame 0
 const open0=(lt,t,k)=>{V('17724',lt,'contrast(1.08) saturate(1.3) brightness(.95)',1.35,1.5,3);X.save();X.globalAlpha=.9;X.fillStyle='rgba(0,0,0,.35)';X.fillRect(0,420,W,330);X.restore();txt('A LAKE IN BANGALORE',W/2,520,'900 78px Inter','#fff');txt('caught fire.',W/2,640,'130px SerifI',YEL);tagS('Illustrative footage')};
 S(0,0,(lt,t)=>{RIB=null;open0(lt,t)},{v:['17724'],off:{'17724':3},noribbon:1});
 S(0,'it',(lt,t)=>hook(lt,t,'h1'),{v:['17724'],off:{'17724':2},tr:'fade'});
 // L1 question + lake's past (stay on the lake)
 S(1,0,(lt,t)=>{RIB=null;const c=camLerp(MC,{cx:0,cy:0,z:2.2},lt/2);mapDraw(c,{ring:cl(lt/2)},t);serifI('How does a lake catch fire?',520,76,'#2a2520','q')},{tr:'zoomin',noribbon:1});
 S(1,'for',(lt,t)=>{setYear('~1000 yrs ago',SH[SHI].s,-1);PX('eut',lt,'sep',{z0:1.1,z1:1.25,x0:.35,x1:.5,dur:3.5,par:1.6});serifI('just water',560,96,'#fff','jw');tagS('Bellandur Lake · ~10th century origins · Wikipedia')},{tr:'zoom',fp:[W/2,H*.46]});
 S(1,'villages',(lt,t)=>{PX('eut',lt,'sep',{z0:1.4,z1:1.55,x0:.8,x1:.7,y0:.6,y1:.6,dur:3,par:1.6});serifI('boat festivals',560,104,'#fff','bf');tagS('Farming & boat festivals · The News Minute')},{tr:'fade'});
 // L2 city grows (fast)
 S(2,0,(lt,t)=>{setYear('1882 →',SH[SHI].s);mapDraw(camLerp({cx:0,cy:0,z:2.2},MW,lt/1.2),{ring:1,boom:cl(lt/1.6)*.5,wf:cl((lt-.3)/.5),ec:cl((lt-.6)/.5),kor:cl((lt-.9)/.5)},t)},{tr:'fade'});
 S(2,'quiet',(lt,t)=>{setYear('late 1990s',SH[SHI].s);PX('itpl2',lt,'col',{z0:1.08,z1:1.25,x0:.45,x1:.55,y0:.3,y1:.35,dur:3,par:1.4});lower3('Whitefield','VILLAGE (1882) → IT HUB','l2a')},{tr:'zoom',fp:[mx(8.7,MW),my(-4.3,MW)]});
 S(2,'village',(lt,t)=>{setYear('1978',SH[SHI].s);PX('ecf',lt,'fade',{z0:1.1,z1:1.28,x0:.5,x1:.55,y0:.6,y1:.6,dur:3,par:1.3});lower3('Electronic City','332 ACRES OF VILLAGE LAND (1978)','l2b')},{tr:'fade'});
 // L3 Koramangala upstream -> Flipkart
 S(3,0,(lt,t)=>{setYear('2007',SH[SHI].s);const c=camLerp(MW,MKOR,lt/1.5);mapDraw(c,{ring:1,boom:.5,wf:1,ec:1,kor:1,korF:cl((lt-.4)/1.2)},t);if(t>A(3,'upstream')-.05)serifI('upstream',my(-.5,c)+150,70,'#3d6f86','up',mx(-2.7,c))},{tr:'fade'});
 S(3,'flipkart',(lt,t)=>{PX('kor',lt,'blur(10px) brightness(.45)',{z0:1.25,z1:1.3,par:0});fkCard(lt);tagS('Flipkart Stories · 447-C, 12th Main, Koramangala',1500)},{tr:'zoom',fp:[mx(-5.4,MKOR),my(-.5,MKOR)]});
 // L4 sewage -> one lake (re-hook)
 S(4,0,(lt,t)=>{setYear('2010s',SH[SHI].s);V('a1',lt,'col',1.1,1.25,2.5)},{v:['a1'],tr:'fade'});
 S(4,'sewage',(lt,t)=>{mapDraw({cx:-2,cy:-.5,z:1.35},{ring:1,boom:1,kor:1,mg:1,drain:cl(lt/1),red:1},t)},{tr:'fade'});
 S(4,'one',(lt,t)=>{mapDraw(camLerp({cx:-2,cy:-.5,z:1.35},{cx:0,cy:0,z:2.6},lt/1.2),{ring:1,boom:1,kor:1,mg:1,drain:1,red:1},t);serifI('one lake.',520,110,'#8a3a24','ol')},{});
 // L5 the answer: foam + oil
 S(5,0,(lt,t)=>{foamDiagram(lt,t)},{tr:'fade',noribbon:1});
 // L6 fire, again, again, army
 S(6,0,(lt,t)=>{setYear('2015',SH[SHI].s);PX('eut',lt,'dark',{z0:1.2,z1:1.32,x0:.55,x1:.6,dur:2.5,par:1})},{tr:'dip'});
 S(6,'foam',(lt,t)=>{PX('eut',lt,'night',{z0:1.32,z1:1.42,x0:.6,x1:.62,dur:3,par:1});fireScreen(lt,cl(lt/.5),.45);serifI('caught fire.',560,110,'#fff','cf');tagS('Foam fire, May 2015 · Down To Earth · fire: illustrative footage')},{v:['17724'],off:{'17724':1},tr:'white'});
 S(6,'again',(lt,t)=>{setYear('2016',SH[SHI].s);mapDraw({cx:0,cy:0,z:2.4},{ring:1,boom:1,fire:1,glow:.6+.2*Math.sin(t*9)},t)},{tr:'fade'});
 S(6,'again',(lt,t)=>{setYear('2017',SH[SHI].s);mapDraw({cx:0,cy:0,z:3},{ring:1,boom:1,fire:1,glow:.85+.2*Math.sin(t*9)},t)},{occ:1});
 S(6,'2018',(lt,t)=>{hook(lt,t,'h6');tagS('19 Jan 2018 · Scroll / PTI · fire: illustrative footage')},{v:['17724'],off:{'17724':2},tr:'fade'});
 // L7 thesis + loop back to frame 0
 S(7,0,(lt,t)=>{RIB=null;mapDraw(camLerp({cx:0,cy:0,z:1.6},MW,lt/1.6),{ring:1,boom:.6,wf:1,ec:1,kor:1,wfS:'village → IT hub',ecS:'farmland → tech city',korS:'village → Flipkart'},t)},{tr:'fade',noribbon:1});
 S(7,'even',(lt,t)=>{RIB=null;open0(lt+1.2,t)},{v:['17724'],off:{'17724':3},tr:'fade',noribbon:1});
 return sh}

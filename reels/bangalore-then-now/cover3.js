window.coverDraw=()=>{SUBZ=1;SUBX=0;CAMX=CAMY=0;LT=5;
 X.filter='saturate(.6) contrast(1.2) brightness(.45) sepia(.4)';cover(IM.eut,0,0,W,H,1.35,.6,.5);X.filter='none';
 X.save();X.globalCompositeOperation='screen';X.filter='contrast(1.1) saturate(1.3) brightness(.8)';cover(IM.fire,0,H*.42,W,H*.58,1.25,.5,.75);X.restore();X.filter='none';
 const vg=X.createRadialGradient(W/2,H*.45,H*.25,W/2,H*.5,H*.8);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.6)');X.fillStyle=vg;X.fillRect(0,0,W,H);{const tg=X.createLinearGradient(0,0,0,H*.5);tg.addColorStop(0,'rgba(0,0,0,.75)');tg.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=tg;X.fillRect(0,0,W,H*.5)}
 txt('2015',W/2,430,'260px SerifI',YEL);
 X.save();X.translate(W/2,660);X.rotate(-.02);X.fillStyle='#fff';X.fillRect(-480,-66,960,132);txt('A BANGALORE LAKE',0,6,'900 86px Inter','#111');X.restore();
 X.save();X.translate(W/2,820);X.rotate(-.03);X.fillStyle='#e0262b';X.fillRect(-420,-80,840,160);txt('CAUGHT FIRE.',0,6,'900 120px Inter','#fff');X.restore();
 txt('and every area here was once',W/2,1000,'58px SerifI','#fff');txt('something else',W/2,1075,'58px SerifI',YEL);
 txt('Illustrative fire footage · photo: Bellandur Lake, Wikimedia Commons',W/2,1640,'600 24px Inter','rgba(255,255,255,.7)');grain(0,.06)};

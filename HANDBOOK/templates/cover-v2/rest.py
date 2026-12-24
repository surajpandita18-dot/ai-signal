import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
import os
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
SRC28=RS+'r28v5-guess-the-tier/out/covers-v2/src/'  # clips shocked/phone @ 2 s
SRC33=RS+'r33-cinematic-montage/out/covers-v2/src/'  # clips ap_910/px_5858 @ 1.5 s
W_=(255,255,255); G=(205,205,205)
def kicker(im,y,txt,col): text(im,y,txt,F('i700',30),col,track=6)
which=sys.argv[1:] or ['r36','r28','r33']

if 'r36' in which:
    AM=(246,198,70)
    O=RS+'r36-interstellar-explained/out/covers-v2'; os.makedirs(O,exist_ok=True); S=RS+'r36-interstellar-explained/assets/stills/'
    # A number: Miller's planet
    im=fill(load(S+'t61.jpg'),cx=0.3,cy=0.5)
    im=grade(im,bright=0.95,contrast=1.08)
    im=vgrad(im,0,900,235,30); im=vgrad(im,1350,1920,0,200); im=vignette(im,0.45)
    kicker(im,270,'INTERSTELLAR · EXPLAINED',AM)
    text(im,320,'1 HOUR HERE',fit('cond','1 HOUR HERE',960,210),W_)
    text(im,530,'= 7 YEARS',F('cond',230),AM)
    text(im,770,'back on Earth.',F('serif',96),W_)
    finish(im,O+'/A.png')
    # B stake: father + daughter
    im=fill(load(S+'t108.jpg'),cx=0.47,cy=0.45)
    im=grade(im,bright=0.95,contrast=1.08,sat=0.9)
    im=vgrad(im,860,1440,0,245); im=band(im,1440,1920,245); im=vgrad(im,0,330,200,0); im=vignette(im,0.4)
    text(im,990,"He promised he'd come back.",fit('serif',"He promised he'd come back.",840,86),W_)
    text(im,1100,'SHE WAITED',F('cond',170),W_)
    text(im,1260,'23 YEARS.',F('cond',190),AM)
    text(im,1452,'INTERSTELLAR  ·  EXPLAINED',F('i700',34),AM,track=5)
    finish(im,O+'/B.png')
    # C two clocks over Gargantua
    im=fill(load(S+'t22.jpg'),cx=0.6,cy=0.5)
    im=grade(im,bright=1.0,contrast=1.1)
    im=vgrad(im,0,760,240,60); im=vgrad(im,1350,1920,0,200); im=vignette(im,0.4)
    kicker(im,270,'INTERSTELLAR · EXPLAINED',AM)
    fs=F('cond',190); fl=F('i700',30)
    text(im,330,'HIS',fl,G,x=290,track=6); text(im,330,'HIS KIDS',fl,G,x=790,track=6)
    text(im,375,'3 HRS',fs,W_,x=290); text(im,375,'23 YRS',fs,AM,x=790)
    rect(im,(538,340,542,560),fill=(255,255,255,140))
    text(im,610,'Same trip. How?',F('serif',96),W_)
    finish(im,O+'/C.png')

if 'r28' in which:
    YL=(255,198,0)
    O=RS+'r28v5-guess-the-tier/out/covers-v2'; os.makedirs(O,exist_ok=True); IC=RS+'r28v5-guess-the-tier/assets/icons/'
    TIERS=[('S',(255,198,0)),('A',(52,199,89)),('B',(10,132,255)),('C',(142,142,147))]
    def board(im,x0,y0,w,rowh,fill_icons=True,gap=14):
        anchor=Image.open(IC+'anchor_3d.png').convert('RGBA'); die=Image.open(IC+'game_die_3d.png').convert('RGBA')
        for i,(t,c) in enumerate(TIERS):
            y=y0+i*(rowh+gap)
            rect(im,(x0,y,x0+w,y+rowh),fill=(18,18,22,225),radius=18)
            rect(im,(x0,y,x0+rowh,y+rowh),fill=c+(255,),radius=18)
            f=F('i900',int(rowh*0.62)); b=f.getbbox(t)
            ImageDraw.Draw(im).text((x0+(rowh-(b[2]-b[0]))//2-b[0],y+(rowh-(b[3]-b[1]))//2-b[1]),t,font=f,fill=(15,15,15))
            if t=='S':
                rect(im,(x0+rowh+22,y+16,x0+w-22,y+rowh-16),outline=YL+(255,),width=5,radius=14)
                f2=F('i900',int(rowh*0.6)); b=f2.getbbox('?'); cx=(x0+rowh+x0+w)//2
                ImageDraw.Draw(im).text((cx-(b[2]-b[0])//2-b[0],y+(rowh-(b[3]-b[1]))//2-b[1]),'?',font=f2,fill=YL)
            elif fill_icons and t in 'AB':
                ic=(anchor if t=='A' else die).resize((int(rowh*0.7),int(rowh*0.7)),Image.LANCZOS)
                im.paste(ic,(x0+rowh+28,y+int(rowh*0.15)),ic)
    # A: the board is the hero, question
    bg=fill(load(SRC28+'s28_shocked.jpg'),cx=0.5,cy=0.45).filter(ImageFilter.GaussianBlur(18))
    im=grade(bg,bright=0.35,sat=0.6); im=vignette(im,0.5)
    kicker(im,268,'THINKING TRAPS · VOL. 1',YL)
    text(im,318,'WHICH ONE IS',fit('cond','WHICH ONE IS',960,150),W_)
    text(im,460,'S TIER?',F('cond',220),YL)
    board(im,110,740,860,150)
    text(im,1420,'5 traps your brain fell for this week.',F('i600',36),W_)
    finish(im,O+'/A.png')
    # B: shocked face + number
    im=fill(load(SRC28+'s28_shocked.jpg'),cx=0.5,cy=0.55,zoom=1.1)
    im=grade(im,bright=0.95,contrast=1.08)
    im=vgrad(im,0,860,245,40); im=vgrad(im,1300,1920,0,220); im=vignette(im,0.45)
    kicker(im,268,'GUESS THE TIER',YL)
    text(im,310,'YOUR BRAIN FELL FOR',fit('cond','YOUR BRAIN FELL FOR',960,120),W_)
    line(im,420,[('5 TRAPS',F('cond',260),YL)])
    text(im,690,'this week. Rank them.',F('serif',80),W_)
    finish(im,O+'/B.png')
    # C: the crossed-out price
    im=fill(load(SRC28+'s28_phone.jpg'),cx=0.6,cy=0.5)
    im=grade(im,bright=0.55,contrast=1.05,sat=0.8); im=vgrad(im,0,700,200,0); im=vgrad(im,1300,1920,0,220); im=vignette(im,0.5)
    kicker(im,268,'THINKING TRAP 2 OF 5',YL)
    rect(im,(120,560,960,1000),fill=(250,250,248,245),radius=36)
    f1=F('i900',120); text(im,600,'₹9,999',f1,(150,150,155),shadow=None)
    b=tw(f1,'₹9,999'); x0=(W-b)//2
    rect(im,(x0-10,668,x0+b+10,682),fill=(230,40,40,255))
    text(im,760,'₹4,999',F('i900',170),(18,18,20),shadow=None)
    text(im,330,'WHY DOES THIS',fit('cond','WHY DOES THIS',960,130),W_)
    text(im,450,'FEEL LIKE A STEAL?',fit('cond','FEEL LIKE A STEAL?',960,96),YL)
    text(im,1060,'One of 5 traps your brain fell for. Guess the tier.',fit('i600','One of 5 traps your brain fell for. Guess the tier.',940,36),W_)
    finish(im,O+'/C.png')

if 'r33' in which:
    GD=(234,192,112)
    O=RS+'r33-cinematic-montage/out/covers-v2'; os.makedirs(O,exist_ok=True); A=RS+'r33-cinematic-montage/assets/'
    # A: the real Wow! printout as proof
    wow=load(A+'commons_File_Wow_signal_jpg.jpg')
    im=Image.new('RGB',(W,H),(10,10,12))
    p=wow.resize((1080,int(1080*wow.height/wow.width)),Image.LANCZOS); p=grade(p,contrast=1.05)
    py=760; im.paste(p,(0,py)); im=vignette(im,0.4)
    text(im,268,'CONTACT · 1960 — 2026',F('i700',30),GD,track=6)
    text(im,320,'WE LISTENED',fit('cond','WE LISTENED',960,200),W_)
    text(im,520,'FOR 60 YEARS.',fit('cond','FOR 60 YEARS.',960,200),W_)
    text(im,py+p.height+30,'1977. One signal. Then silence.',F('serif',70),GD)
    finish(im,O+'/A.png')
    im2=None
    finish(im,O+'/A.png')
    # B: Apollo-era listeners, archive grade
    ap=load(SRC33+'s33_ap_910.jpg')
    im=fill(ap,cx=0.55,cy=0.45)
    im=grade(im,bright=0.9,contrast=1.15,sat=0.25,tint=(70,50,25),tint_a=0.18)
    im=vgrad(im,850,1500,0,240); im=band(im,1500,1920,235); im=vgrad(im,0,330,200,0); im=vignette(im,0.45)
    text(im,960,'CONTACT · 1960 — 2026',F('i700',30),GD,track=6)
    text(im,1010,'Waiting for another',F('serif',96),W_)
    text(im,1110,'MIND',F('cond',260),GD)
    text(im,1370,'to say hello.',F('serif',90),W_)
    finish(im,O+'/B.png')
    # C: dishes at dusk, the gap
    im=fill(load(SRC33+'s33_px_5858.jpg'),cx=0.62,cy=0.5)
    im=grade(im,bright=0.95,contrast=1.1)
    im=vgrad(im,0,900,235,30); im=vgrad(im,1350,1920,0,200); im=vignette(im,0.4)
    text(im,268,'CONTACT · 1960 — 2026',F('i700',30),GD,track=6)
    text(im,320,'NOBODY',F('cond',260),W_)
    text(im,560,'ANSWERED.',fit('cond','ANSWERED.',980,260),W_)
    text(im,830,'So we built one.',F('serif',110),GD)
    finish(im,O+'/C.png')
print('done',which)

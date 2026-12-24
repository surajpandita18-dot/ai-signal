import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
import os
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
ST=RS+'r38-paul-atreides-edit/assets/stills/'
SP=(247,164,62); W_=(255,255,255); G=(215,205,190)

def shifted(img, dy, zoom=1.0, cx=0.5):
    """image filled to width, moved down by dy; gap above filled by blurred copy."""
    base=blurfill(img,blur=50,dark=0.35)
    f=fill(img,cx=cx,cy=0.5,zoom=zoom)
    base.paste(f,(0,dy))
    return vgrad(base,dy-10,dy+220,255,0) if dy>0 else base

def kicker(im,y,txt,col=SP):
    text(im,y,txt,F('i700',30),col,track=6)

# ---------- r29 Dune Part One
O=RS+'r29-dune-explained-p1/out/covers-v2'; os.makedirs(O,exist_ok=True)
IMG=RS+'r29-dune-explained-p1/assets/img/'
# A official still: Paul on Caladan, stake + twist
im=fill(load(ST+'d21_085.jpg'),cx=0.465,cy=0.5)
im=grade(im,bright=1.22,contrast=1.12,sat=1.0)
im=vgrad(im,0,820,230,20); im=vgrad(im,1300,1920,0,200); im=vignette(im,0.5)
kicker(im,270,'DUNE PART ONE · EXPLAINED')
text(im,330,'THE EMPEROR GAVE',fit('cond','THE EMPEROR GAVE',960,150),W_)
text(im,475,'HIS FAMILY A PLANET.',fit('cond','HIS FAMILY A PLANET.',960,150),W_)
text(im,640,'It was a trap.',F('serif',120),SP)
finish(im,O+'/A.png')
# B illustrated: the trap scene, question
im=load(IMG+'s13.jpg').resize((W,H),Image.LANCZOS)
im=shifted(im,330)
im=grade(im,contrast=1.05); im=vgrad(im,1350,1920,0,210); im=vignette(im,0.45)
kicker(im,268,'DUNE PART ONE · EXPLAINED')
text(im,318,'WHY GIFT A PLANET',fit('cond','WHY GIFT A PLANET',960,140),W_)
line(im,455,[('TO A MAN ',fit('cond','TO A MAN YOU FEAR?',960,140),W_),('YOU FEAR?',fit('cond','TO A MAN YOU FEAR?',960,140),SP)])
finish(im,O+'/B.png')
# C illustrated: the box test, stake
im=load(IMG+'s07.jpg').resize((W,H),Image.LANCZOS)
im=shifted(im,340)
im=grade(im,contrast=1.05); im=vgrad(im,1300,1920,0,220); im=vignette(im,0.45)
kicker(im,268,'DUNE PART ONE · EXPLAINED')
text(im,318,'PULL YOUR HAND OUT',fit('cond','PULL YOUR HAND OUT',960,140),W_)
text(im,452,'AND YOU DIE.',F('cond',190),SP)
text(im,650,'The test that starts Dune.',F('serif',68),W_)
finish(im,O+'/C.png')

# ---------- r31 Dune Part Two
O=RS+'r31-dune-explained-p2/out/covers-v2'; os.makedirs(O,exist_ok=True)
IMG=RS+'r31-dune-explained-p2/assets/img/'
# A official: Paul's fist over the crowd
im=fill(load(ST+'p2_c50.jpg'),cx=0.47,cy=0.5)
im=grade(im,bright=0.95,contrast=1.12,sat=0.9)
im=vgrad(im,0,780,240,30); im=vgrad(im,1350,1920,0,210); im=vignette(im,0.45)
kicker(im,270,'DUNE PART TWO · EXPLAINED')
text(im,330,'THE HERO OF DUNE',fit('cond','THE HERO OF DUNE',960,160),W_)
text(im,480,'BECOMES THE',fit('cond','BECOMES THE',960,160),W_)
text(im,630,'VILLAIN.',F('cond',230),SP)
finish(im,O+'/A.png')
# B illustrated: Chani in tears
im=load(IMG+'s18.jpg').resize((W,H),Image.LANCZOS)
im=shifted(im,260,zoom=1.0)
im=grade(im,contrast=1.05); im=vgrad(im,1300,1920,0,220); im=vignette(im,0.45)
kicker(im,268,'DUNE PART TWO · EXPLAINED')
text(im,318,'HE WON THE UNIVERSE.',fit('cond','HE WON THE UNIVERSE.',960,130),W_)
text(im,445,'AND LOST HER.',F('cond',170),SP)
finish(im,O+'/B.png')
# C illustrated: the Baron in the pool, question
im=load(IMG+'s15.jpg').resize((W,H),Image.LANCZOS)
im=grade(im,contrast=1.05); im=vgrad(im,0,700,235,0); im=vignette(im,0.45)
kicker(im,268,'DUNE PART TWO · EXPLAINED')
text(im,318,'PAUL IS A',F('cond',150),W_)
text(im,455,'HARKONNEN?',fit('cond','HARKONNEN?',980,230),SP)
finish(im,O+'/C.png')
print('dune done')

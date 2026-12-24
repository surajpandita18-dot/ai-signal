import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
from dune import shifted, kicker, SP, W_
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
R=RS+'r43-dune-messiah-explained/'; IMG=R+'assets/img/'
O=R+'out/covers-v2'; os.makedirs(O,exist_ok=True)
K='DUNE MESSIAH · EXPLAINED'
# A: emperor alone on the throne, burning planets
im=load(IMG+'s01.jpg').resize((W,H),Image.LANCZOS)
im=shifted(im,300)
im=grade(im,contrast=1.06); im=vgrad(im,1350,1920,0,210); im=vignette(im,0.45)
kicker(im,268,K)
text(im,318,'HE WON.',F('cond',190),W_)
text(im,520,'61 BILLION DIED.',fit('cond','61 BILLION DIED.',960,170),SP)
finish(im,O+'/A.png')
# B: the army, in his name
im=load(IMG+'s06.jpg').resize((W,H),Image.LANCZOS)
im=grade(im,contrast=1.05); im=vgrad(im,0,760,235,0); im=vgrad(im,1350,1920,0,200); im=vignette(im,0.45)
kicker(im,268,K)
text(im,318,'61 BILLION DEAD.',fit('cond','61 BILLION DEAD.',960,160),W_)
text(im,480,'IN HIS NAME.',F('cond',190),SP)
finish(im,O+'/B.png')
# C: alone in the light, couldn't stop it
im=load(IMG+'r31_s30.jpg').resize((W,H),Image.LANCZOS)
im=grade(im,bright=1.08,contrast=1.05); im=vgrad(im,0,760,230,0); im=vgrad(im,1400,1920,0,200); im=vignette(im,0.45)
kicker(im,268,K)
text(im,318,'HE SAW IT COMING.',fit('cond','HE SAW IT COMING.',960,150),W_)
text(im,470,"HE COULDN'T",fit('cond',"HE COULDN'T STOP IT.",960,150),SP)
text(im,620,"STOP IT.",fit('cond',"HE COULDN'T STOP IT.",960,150),SP)
finish(im,O+'/C.png')
print('r43 covers done')

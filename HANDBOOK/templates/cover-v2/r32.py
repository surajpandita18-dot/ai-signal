import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
import os
R='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/r37-painting-decode-01-ambassadors'
O=R+'/out/covers-v2'; os.makedirs(O,exist_ok=True)
FR=R+'/out/covers-v2/src'  # source frames copied here (r37 IG video @ 98.5 s)
GOLD=(236,182,80); WHITE=(255,255,255); GREY=(205,200,190)
paint=load(R+'/assets/ambassadors_9000.jpg')
small=paint.resize((2400,int(2400*paint.height/paint.width)),Image.LANCZOS)

# A: the skull itself, big; stake headline
im=load(FR+'/r37_98.5.jpg')
im=fill(im,cx=0.5,cy=0.56,zoom=1.0)
im=grade(im,bright=0.95,contrast=1.08)
im=vgrad(im,0,760,235,0); im=vgrad(im,1350,1920,0,220); im=vignette(im,0.5)
text(im,300,'PAINTING DECODED · 01',F('i700',30),GOLD,track=6)
text(im,350,'HOLBEIN HID',fit('cond','HOLBEIN HID',900,170),WHITE)
text(im,500,'DEATH',F('cond',300),GOLD,shadow=(0,0,0,230))
text(im,800,'in a portrait of two rich men.',fit('serif','in a portrait of two rich men.',900,84),WHITE)
text(im,1400,'Hans Holbein the Younger',F('i600',32),(235,228,215))
text(im,1444,'The Ambassadors  ·  1533',F('i600',32),(235,228,215))
finish(im,O+'/A.png')

# B: puzzle: the whole painting under a question
im=blurfill(small,blur=60,dark=0.28)
pw=1080; ph=int(pw*small.height/small.width)
p=small.resize((pw,ph),Image.LANCZOS); p=grade(p,contrast=1.05)
py=640; im.paste(p,(0,py))
im=vgrad(im,py-40,py+60,0,0)
text(im,268,'THE AMBASSADORS · 1533',F('i700',28),GOLD,track=6)
line(im,318,[('Can you find the ',F('i900',78),WHITE)])
line(im,410,[('SKULL',F('cond',190),GOLD),(' ?',F('cond',190),WHITE)])
text(im,1700-60,'',F('i500',10),WHITE,shadow=None)
text(im,1500-890+20,'',F('i500',10),WHITE,shadow=None)
text(im,590,'Most people walk right past it.',F('serif',50),GREY,shadow=(0,0,0,255))
finish(im,O+'/B.png')

# C: the man who paid; curiosity gap
face=crop_frac(paint,0.12,0.055,0.34,0.44)
im=fill(face,cx=0.5,cy=0.36)
im=grade(im,bright=0.92,contrast=1.1,sat=0.95)
im=vgrad(im,820,1500,0,235); im=band(im,1500,1920,235); im=vgrad(im,0,330,200,0); im=vignette(im,0.45)
text(im,300,'PAINTING DECODED · 01',F('i700',30),GOLD,track=6)
text(im,1010,'HE PAID FOR',fit('cond','HE PAID FOR',940,190),WHITE)
text(im,1185,'THIS PORTRAIT.',fit('cond','THIS PORTRAIT.',940,190),WHITE)
line(im,1372,[('The painter hid a ',F('serif',78),WHITE),('skull',F('serif',78),GOLD),(' in it.',F('serif',78),WHITE)])
finish(im,O+'/C.png')
print('r32 done')

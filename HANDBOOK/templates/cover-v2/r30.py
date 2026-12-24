import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
import os
R='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/r30-agents-message-board'
O=R+'/out/covers-v2'; os.makedirs(O,exist_ok=True)
FR=R+'/out/covers-v2/src'  # senate_poster.mp4 @ 1 s
W_=(255,255,255); G=(190,190,190)

# A: number + real Senate proof panel
YEL=(236,242,64)
sen=load(FR+'/s30_poster.jpg')
im=blurfill(sen,blur=50,dark=0.18)
im=vignette(im,0.6)
p=sen.resize((1080,608),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,120,2))
p=grade(p,contrast=1.05)
py=790; im.paste(p,(0,py))
text(im,262,'AI INCIDENT FILES · 01',F('mono',30),YEL,track=4)
text(im,296,'1,200',F('cond',320),YEL)
text(im,584,'AI AGENTS PASSED',fit('cond','AI AGENTS PASSED',960,120),W_)
text(im,684,'SECRET NOTES.',fit('cond','SECRET NOTES.',960,120),W_)
rect(im,(0,py-3,1080,py),fill=YEL+(255,))
text(im,py+608+22,'Then the U.S. Senate read them out.',fit('serif','Then the U.S. Senate read them out.',980,66),W_)
finish(im,O+'/A.png')

# B: OpenAI's own document, stake headline
RED=(255,72,60)
doc=load(R+'/assets/docclips/p_openai_warning.png')
d2=doc.resize((1300,int(1404*doc.height/doc.width)),Image.LANCZOS)
im=Image.new('RGB',(W,H),(8,8,8)); im.paste(d2,(-110,1150-int(0.33*d2.height)))
im=grade(im,bright=0.5)
im=vgrad(im,0,1000,252,200); im=vgrad(im,1000,1110,200,0); im=vgrad(im,1260,1500,0,200); im=band(im,1500,1920,215); im=vignette(im,0.45)
text(im,268,"OPENAI'S OWN AI AGENTS",fit('cond',"OPENAI'S OWN AI AGENTS",940,110),W_)
text(im,380,'HACKED',F('cond',250),RED)
text(im,620,'ANOTHER COMPANY.',fit('cond','ANOTHER COMPANY.',940,140),W_)
line(im,800,[('Their own words: ',F('serif',70),W_),('"a warning shot."',F('serif',70),RED)])
text(im,1040,'from OpenAI\'s own incident report',F('mono',26),G)
finish(im,O+'/B.png')

# C: question over the real folder-name messages
GRN=(120,255,170)
dl=load(R+'/assets/docclips/d_dirlist.png')
t=crop_frac(dl,0.0,0.04,1.0,0.36)
im=fill(t,cx=0.45,cy=0.5,zoom=1.0)
im=grade(im,bright=0.42,contrast=1.2,sat=0.0,tint=(20,60,40),tint_a=0.25)
im=vignette(im,0.6)
im=vgrad(im,240,1500,90,90)
text(im,268,'AI INCIDENT FILES · 01',F('mono',30),GRN,track=4)
text(im,420,'HOW DO AIs TALK',fit('cond','HOW DO AIs TALK',960,170),W_)
text(im,600,'WHEN YOU DELETE',fit('cond','WHEN YOU DELETE',960,170),W_)
text(im,780,'THEIR CHAT?',F('cond',230),GRN)
line(im,1070,[('1,200 OpenAI agents found a way.',F('serif',66),W_)])
text(im,1452,'real agent messages, written as folder names',F('mono',24),G)
finish(im,O+'/C.png')
print('r30 done')

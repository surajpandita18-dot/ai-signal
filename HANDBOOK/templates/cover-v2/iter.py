import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
FR=RS+'r30-agents-message-board/out/covers-v2/src/'  # senate_poster.mp4 @ 1 s
W_=(255,255,255); G=(200,200,200)
R=RS+'r30-agents-message-board'; O=R+'/out/covers-v2'
YEL=(236,242,64)
# r30 A2: tighter Senate crop (placard big), no kicker, serif line above the proof
sen=load(FR+'s30_poster.jpg')
c=crop_frac(sen,0.0,0.04,0.72,0.92)
im=blurfill(sen,blur=50,dark=0.16); im=vignette(im,0.6)
p=c.resize((1080,int(1080*c.height/c.width)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,140,2))
p=grade(p,contrast=1.08,bright=1.05)
text(im,250,'1,200',F('cond',300),YEL)
text(im,525,'AI AGENTS PASSED',fit('cond','AI AGENTS PASSED',960,112),W_)
text(im,625,'SECRET NOTES.',fit('cond','SECRET NOTES.',960,112),W_)
text(im,738,'Then the U.S. Senate read them out.',fit('serif','Then the U.S. Senate read them out.',960,62),YEL)
py=830; im.paste(p,(0,py))
finish(im,O+'/A2.png')
# r30 B2: accurate verb, clean dark ground, the highlighted line as the only texture
RED=(255,72,60)
doc=load(R+'/assets/docclips/p_openai_warning.png')
hl=crop_frac(doc,0.0,0.298,1.0,0.372)
im=Image.new('RGB',(W,H),(10,10,12)); im=vignette(im,0.4)
h2=hl.resize((1000,int(1000*hl.height/hl.width)),Image.LANCZOS)
rect(im,(30,950,1050,960+h2.height+20),fill=(250,250,248,255),radius=18); im.paste(h2,(40,960))
text(im,268,'~700 OPENAI AI AGENTS',fit('cond','~700 OPENAI AI AGENTS',940,110),W_)
text(im,380,'BROKE INTO',F('cond',220),RED)
text(im,600,'ANOTHER COMPANY.',fit('cond','ANOTHER COMPANY.',940,140),W_)
text(im,790,"OpenAI's own words:",F('serif',72),W_)
text(im,980+h2.height+40,"OpenAI incident report, 2026",F('mono',26),G)
finish(im,O+'/B2.png')
print('ok')

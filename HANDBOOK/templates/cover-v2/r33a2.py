import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
GD=(234,192,112); W_=(255,255,255)
O=RS+'r33-cinematic-montage/out/covers-v2'; A=RS+'r33-cinematic-montage/assets/'
wow=load(A+'commons_File_Wow_signal_jpg.jpg')
im=Image.new('RGB',(W,H),(10,10,12))
p=wow.resize((1080,int(1080*wow.height/wow.width)),Image.LANCZOS); p=grade(p,contrast=1.05)
py=760; im.paste(p,(0,py)); im=vignette(im,0.4)
text(im,268,'CONTACT · 1960 — 2026',F('i700',30),GD,track=6)
text(im,320,'WE LISTENED',fit('cond','WE LISTENED',960,200),W_)
text(im,520,'FOR 60 YEARS.',fit('cond','FOR 60 YEARS.',960,200),W_)
line(im,py+p.height+26,[('Nobody answered. ',F('serif',70),W_),('So we built one.',F('serif',70),GD)])
finish(im,O+'/A2.png')

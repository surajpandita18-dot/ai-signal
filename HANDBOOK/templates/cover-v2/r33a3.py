import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clib import *
from PIL import ImageOps
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
GD=(234,192,112); W_=(255,255,255)
O=RS+'r33-cinematic-montage/out/covers-v2'; A=RS+'r33-cinematic-montage/assets/'
wow=load(A+'commons_File_Wow_signal_jpg.jpg')
a=np.asarray(wow).astype(np.int16)
red=(a[...,0]-a[...,1]>45)&(a[...,0]-a[...,2]>45)
g=np.asarray(ImageOps.invert(wow.convert('L'))).astype(np.float32)*0.8
out=np.stack([g*0.92,g*0.95,g],-1)
out[red]=[235,70,60]
night=Image.fromarray(np.clip(out,0,255).astype(np.uint8))
im=Image.new('RGB',(W,H),(8,9,12))
p=night.resize((1080,int(1080*night.height/night.width)),Image.LANCZOS)
py=960; im.paste(p,(0,py)); im=vgrad(im,py,py+90,255,0,(8,9,12)); im=vgrad(im,py+p.height-120,py+p.height,0,255,(8,9,12)); im=vignette(im,0.45)
text(im,268,'CONTACT · 1960 — 2026',F('i700',30),GD,track=6)
text(im,318,'WE LISTENED FOR 60 YEARS.',fit('cond','WE LISTENED FOR 60 YEARS.',940,96),(220,220,220))
text(im,440,'NOBODY',F('cond',230),W_)
text(im,650,'ANSWERED.',fit('cond','ANSWERED.',980,230),W_)
text(im,880,'So we built one.',F('serif',100),GD)
text(im,py+p.height-40,"the 1977 'Wow!' signal printout",F('mono',24),(170,170,170))
finish(im,O+'/A3.png')

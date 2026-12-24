"""Make panel views for covers: feed mock (9:16 with IG reel UI), 3:4 grid crop, profile grid mock.
usage: sheets.py OUTDIR label=path [label=path ...]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/Users/surajpandita/Projects/ai-signal/tools/reelkit/fonts/'
def font(w,s): return ImageFont.truetype(F+f'inter-latin-{w}-normal.woff2',s)
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
items=[a.split('=',1) for a in sys.argv[2:]]
def feed(im):
    im=im.convert('RGB').resize((540,960),Image.LANCZOS)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for i in range(220):  # bottom gradient like IG
        d.line([(0,960-i),(540,960-i)],fill=(0,0,0,int(150*(1-i/220))))
    # right icons
    for k,y in enumerate([560,640,720,800]):
        d.ellipse([488,y,520,y+32],outline=(255,255,255,235),width=3)
    # top bar
    d.text((20,22),'Reels',font=font(700,26),fill=(255,255,255,255))
    d.ellipse([20,840,56,876],fill=(200,200,200,255))
    d.text((66,846),'thinksafari  ·  Follow',font=font(600,20),fill=(255,255,255,255))
    d.text((20,888),'caption text goes here ... more',font=font(400,18),fill=(255,255,255,220))
    d.rectangle([20,920,300,930],fill=(255,255,255,90))
    return Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
def grid(im,w=360):
    im=im.convert('RGB').crop((0,240,1080,1680)); return im.resize((w,int(w*4/3)),Image.LANCZOS)
tiles=[]
for lab,p in items:
    im=Image.open(p)
    feed(im).save(f'{out}/{lab}_feed.jpg',quality=85)
    grid(im).save(f'{out}/{lab}_grid.jpg',quality=88)
    tiles.append((lab,grid(im,300)))
# profile mock: IG profile header + 3 col grid, 2px gaps, tiny label strip under each row (outside the image)
cols=3; tw,th=300,400; gap=3; rows=(len(tiles)+cols-1)//cols
W=cols*tw+(cols-1)*gap; H=230+rows*(th+gap+26)
pm=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(pm)
d.ellipse([24,24,134,134],fill=(30,30,30)); d.text((40,64),'TS',font=font(800,36),fill='white')
d.text((160,30),'thinksafari',font=font(700,30),fill='black')
d.text((160,76),'Ordinary on the surface. A universe underneath.',font=font(400,20),fill=(60,60,60))
d.text((160,106),'posts · followers · following',font=font(400,18),fill=(120,120,120))
d.line([(0,190),(W,190)],fill=(220,220,220),width=1); d.text((W//2-30,198),'Reels',font=font(600,20),fill='black')
for i,(lab,t) in enumerate(tiles):
    r,c=divmod(i,cols); x=c*(tw+gap); y=230+r*(th+gap+26)
    pm.paste(t,(x,y)); d.text((x+6,y+th+2),lab,font=font(600,18),fill=(90,90,90))
pm.save(f'{out}/profile_mock.jpg',quality=88)
print('ok',out)

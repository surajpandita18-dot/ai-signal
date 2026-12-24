"""Round-2 panel boards. usage: panel2.py OUTDIR num:label:dir ..."""
import sys, os
sys.path.insert(0,os.path.dirname(__file__))
from sheets_fn import feed, grid, font
from PIL import Image, ImageDraw
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
rows=[]
for a in sys.argv[2:]:
    num,d=a.split(':',1)
    opts=[(k,Image.open(f'{RS}{d}/out/covers-v2/{k}.png')) for k in 'ABC']
    W=3*540+2*20; H=40+960+30+480+40
    b=Image.new('RGB',(W,H),'white'); dr=ImageDraw.Draw(b)
    for i,(k,im) in enumerate(opts):
        x=i*560
        dr.text((x+4,6),f'{num}{k}  feed',font=font(700,26),fill='black')
        b.paste(feed(im),(x,40))
        g=grid(im,360); b.paste(g,(x+90,40+960+30))
        dr.text((x+4,40+960+4),f'{num}{k}  grid tile',font=font(600,20),fill=(80,80,80))
    b.save(f'{out}/reel{num}_options.jpg',quality=86)
    rows.append((num,[(k,grid(im,300)) for k,im in opts]))
# profile mock: each row = one reel's A/B/C, as tiles sit in a 3-col IG profile
tw,th,gap=300,400,3
W=3*tw+2*gap; H=230+len(rows)*(th+gap+26)
pm=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(pm)
d.ellipse([24,24,134,134],fill=(30,30,30)); d.text((40,64),'TS',font=font(800,36),fill='white')
d.text((160,30),'thinksafari',font=font(700,30),fill='black')
d.text((160,76),'Ordinary on the surface. A universe underneath.',font=font(400,20),fill=(60,60,60))
d.line([(0,190),(W,190)],fill=(220,220,220)); d.text((W//2-30,198),'Reels',font=font(600,20),fill='black')
for r,(num,ts) in enumerate(rows):
    for c,(k,t) in enumerate(ts):
        x=c*(tw+gap); y=230+r*(th+gap+26); pm.paste(t,(x,y)); d.text((x+6,y+th+2),f'{num}{k}',font=font(600,18),fill=(90,90,90))
pm.save(f'{out}/profile_mock_all_options.jpg',quality=86)
print('ok')

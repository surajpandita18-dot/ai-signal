import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheets_fn import feed, grid, font
from PIL import Image, ImageDraw
import os
RS='/Users/surajpandita/Projects/ai-signal/series/ig-studio/reels/'
sets=[('2',[('A2','r30-agents-message-board/out/covers-v2/A2.png'),('B2','r30-agents-message-board/out/covers-v2/B2.png'),('A','r30-agents-message-board/out/covers-v2/A.png')]),
      ('7',[('A','r33-cinematic-montage/out/covers-v2/A.png'),('A2','r33-cinematic-montage/out/covers-v2/A2.png')]),
      ('fix',[('1A','r37-painting-decode-01-ambassadors/out/covers-v2/A.png'),('5B','r36-interstellar-explained/out/covers-v2/B.png')])]
os.makedirs('round3',exist_ok=True)  # boards are written to the current folder
for name,opts in sets:
    n=len(opts); b=Image.new('RGB',(n*560,40+960+30+480+40),'white'); d=ImageDraw.Draw(b)
    for i,(k,pth) in enumerate(opts):
        im=Image.open(RS+pth); x=i*560; lab=(k if name=='fix' else name+k)
        d.text((x+4,6),lab+'  feed',font=font(700,26),fill='black'); b.paste(feed(im),(x,40)); b.paste(grid(im,360),(x+90,1030)); d.text((x+4,1004),lab+'  grid tile',font=font(600,20),fill=(80,80,80))
    b.save(f'round3/{name}.jpg',quality=86)
tiles=[('1A','r37-painting-decode-01-ambassadors/out/covers-v2/A.png'),('2A2','r30-agents-message-board/out/covers-v2/A2.png'),('3C','r29-dune-explained-p1/out/covers-v2/C.png'),('4B','r31-dune-explained-p2/out/covers-v2/B.png'),('5B','r36-interstellar-explained/out/covers-v2/B.png'),('6A','r28v5-guess-the-tier/out/covers-v2/A.png'),('7A2','r33-cinematic-montage/out/covers-v2/A2.png'),('2B2','r30-agents-message-board/out/covers-v2/B2.png')]
tw,th,gap=300,400,3; rows=(len(tiles)+2)//3; W=3*tw+2*gap; H=230+rows*(th+gap+26)
pm=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(pm)
d.ellipse([24,24,134,134],fill=(30,30,30)); d.text((40,64),'TS',font=font(800,36),fill='white'); d.text((160,30),'thinksafari',font=font(700,30),fill='black')
d.text((160,76),'Ordinary on the surface. A universe underneath.',font=font(400,20),fill=(60,60,60)); d.line([(0,190),(W,190)],fill=(220,220,220)); d.text((W//2-30,198),'Reels',font=font(600,20),fill='black')
for i,(lab,pth) in enumerate(tiles):
    r,c=divmod(i,3); x=c*(tw+gap); y=230+r*(th+gap+26); pm.paste(grid(Image.open(RS+pth),300),(x,y)); d.text((x+6,y+th+2),lab,font=font(600,18),fill=(90,90,90))
pm.save('round3/profile_mock.jpg',quality=86); print('ok')

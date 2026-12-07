from PIL import Image, ImageDraw
import subprocess
BG=(20,18,16); CR=(239,230,210); GR=(90,84,76)
def canvas(img,active):
    c=Image.new('RGB',(1080,1920),BG); c.paste(img,(0,200))
    d=ImageDraw.Draw(c); n=12; r=7; w_act=44
    x=540-(w_act+(n-1)*(2*r)+(n-1)*12)/2
    for i in range(n):
        if i==active: d.rounded_rectangle([x,143,x+w_act,157],7,fill=CR); x+=w_act+12
        else: d.ellipse([x,143,x+2*r,157],fill=GR); x+=2*r+12
    return c
F=list(range(128,240))
for k,f in enumerate(F):
    canvas(Image.open(f'frames/f{f:04d}.png').convert('RGB'),0).save(f'reel3/cv/c{k:04d}.png')
for n in range(2,13):
    canvas(Image.open(f'reel3/src/reel-slide-{n}.png').convert('RGB'),n-1).save(f'reel3/s{n}.png')
D={2:3,3:4,4:4,5:3.5,6:4,7:3.5,8:2.5,9:3.5,10:4.5,11:4,12:3.5}
X=0.3
args=['ffmpeg','-y','-loglevel','error','-framerate','30','-i','reel3/cv/c%04d.png']
for n,d in D.items(): args+=['-loop','1','-framerate','30','-t',str(d),'-i',f'reel3/s{n}.png']
fc=[f'[{i}:v]fps=30,format=yuv420p,setsar=1[v{i}]' for i in range(len(D)+1)]
cur='v0'; off=len(F)/30
for i,(n,d) in enumerate(D.items(),1):
    off-=X; out=f'x{i}'
    fc.append(f'[{cur}][v{i}]xfade=transition=slideleft:duration={X}:offset={off:.3f}[{out}]')
    cur=out; off+=d
args+=['-filter_complex',';'.join(fc),'-map',f'[{cur}]','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','reel3/case-reel.mp4']
subprocess.run(args,check=True)

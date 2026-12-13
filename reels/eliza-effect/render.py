import json,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30; TOP=300
F='/usr/share/fonts/opentype/inter/'
fb=lambda s:ImageFont.truetype(F+'Inter-Black.otf',s); fs=lambda s:ImageFont.truetype(F+'Inter-SemiBold.otf',s); fr=lambda s:ImageFont.truetype(F+'Inter-Regular.otf',s)
mono=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',46)
T=json.load(open('tok.json')); DUR=T[-1]['e']+1.6
SC=[1,2,2,3,4,5,6,6,7,8,9,9,10,10,10]
IM={i:Image.open(f'full/{i:02d}.png').convert('RGB').resize((1080,1920),Image.LANCZOS) for i in set(SC)}
ls={}
for t in T: ls.setdefault(t['l'],[t['s'],t['e']]); ls[t['l']][1]=t['e']
# scene start times (cut slightly before line start)
starts=[]; prev=None
for l in sorted(ls):
    if SC[l]!=prev: starts.append((max(0,ls[l][0]-0.12) if starts else 0,SC[l])); prev=SC[l]
def scene_at(t):
    k=0
    for i,(s,_) in enumerate(starts):
        if t>=s: k=i
    return k
# header
hdr=Image.new('RGB',(W,TOP),(0,0,0)); d=ImageDraw.Draw(hdr)
d.ellipse((44,40,124,120),fill=(156,28,24)); d.text((84,80),'ts',font=fb(38),fill=(255,236,210),anchor='mm')
d.text((142,48),'Think Safari',font=fb(34),fill=(255,255,255)); d.text((142,90),'@thinksafari',font=fr(28),fill=(140,140,140))
d.text((44,150),"Your chatbot doesn't understand you.",font=fs(40),fill=(255,255,255))
d.text((44,204),"Here's why it feels like it does:",font=fs(40),fill=(255,255,255))
# captions: chunks of up to 3 words, break at punctuation
DISP={'nineteen':'1966','sixty-six,':None}
chunks=[];cur=[]
for i,t in enumerate(T):
    w=t['w']
    if w in DISP:
        if DISP[w] is None:
            cur[-1]['e']=t['e']; chunks.append(cur); cur=[]; continue
        w=DISP[w]
    cur.append({'w':w.upper().strip('"'),'s':t['s'],'e':t['e']})
    nxt=T[i+1] if i+1<len(T) else None
    if len(cur)>=3 or w[-1] in '.,?!' or not nxt or nxt['l']!=t['l'] or (nxt['s']-t['e']>0.25):
        chunks.append(cur); cur=[]
CF=fb(64); Y=TOP+(H-TOP)//2-40
def caption(img,t):
    ch=[c for c in chunks if c[0]['s']-0.05<=t<c[-1]['e']+0.25]
    if not ch: return
    c=ch[-1]; d=ImageDraw.Draw(img)
    words=[x['w'] for x in c]; ws=[d.textlength(w+' ',font=CF) for w in words]; x=(W-sum(ws)+d.textlength(' ',font=CF))/2
    for w,wd,tk in zip(words,ws,c):
        col=(255,228,0) if tk['s']-0.02<=t<tk['e']+0.08 else (255,255,255)
        d.text((x,Y),w,font=CF,fill=col,stroke_width=7,stroke_fill=(0,0,0),anchor='lm'); x+=wd
def card(img,t,t0,t1,lines,ypos):
    if not(t0<=t<t1): return
    a=min(1,(t-t0)/0.2,(t1-t)/0.2); o=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(o)
    bw=max(d.textlength(s,font=mono) for s in lines)+70; bh=70*len(lines)+40; x0=(W-bw)/2
    d.rounded_rectangle((x0,ypos,x0+bw,ypos+bh),14,fill=(240,228,200,int(240*a)))
    for i,s in enumerate(lines): d.text((x0+35,ypos+25+i*70),s,font=mono,fill=(25,20,16,int(255*a)))
    img.paste(o,(0,0),o)
def tag(img,s,t,t0,t1):
    if not(t0<=t<t1): return
    d=ImageDraw.Draw(img); f=fs(28); tw=d.textlength(s,font=f)
    d.rounded_rectangle((W-tw-80,TOP+30,W-40,TOP+82),26,fill=(0,0,0)); d.text((W-tw-60,TOP+56),s,font=f,fill=(255,236,210),anchor='lm')
L=lambda l:ls[l]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','video_raw.mp4'],stdin=subprocess.PIPE)
N=int(DUR*FPS); only=[float(a) for a in sys.argv[1:]]
for fi in range(N) if not only else [int(a*FPS) for a in only]:
    t=fi/FPS; k=scene_at(t); s0=starts[k][0]; s1=starts[k+1][0] if k+1<len(starts) else DUR
    u=(t-s0)/max(.1,s1-s0); im=IM[starts[k][1]]
    z=1.0+0.06*u if k%2==0 else 1.06-0.06*u; cw,chh=1080/z,1620/z
    cx=540+(12*math.sin(k)); cy=830 if starts[k][1]==6 else 960
    fr_=im.crop((cx-cw/2,cy-chh/2,cx+cw/2,cy+chh/2)).resize((1080,1620),Image.BILINEAR)
    if t-s0<0.12 and k>0: fr_=Image.blend(IM[starts[k-1][1]].crop((0,150,1080,1770)),fr_,(t-s0)/0.12)
    img=Image.new('RGB',(W,H)); img.paste(hdr,(0,0)); img.paste(fr_,(0,TOP))
    tag(img,'ELIZA · Joseph Weizenbaum, MIT · 1966',t,L(0)[0],L(2)[1]+0.3)
    card(img,t,L(2)[0]-0.1,L(2)[1]+0.35,['> Men are all alike.','IN WHAT WAY?'],TOP+170)
    if SC[6]==starts[k][1]: pass
    if L(13)[0]-0.1<=t:
        d=ImageDraw.Draw(img); a=min(1,(t-L(13)[0]+0.1)/0.25); y0=TOP+960
        bx=Image.new('RGBA',img.size,(0,0,0,0)); dd=ImageDraw.Draw(bx)
        dd.rounded_rectangle((190,y0,890,y0+290),28,fill=(240,228,200,int(245*a)))
        dd.text((540,y0+62),'COMMENT',font=fb(46),fill=(120,24,20,int(255*a)),anchor='mm')
        dd.text((540,y0+175),'GUIDE',font=fb(150),fill=(25,20,16,int(255*a)),anchor='mm')
        img.paste(bx,(0,0),bx)
    caption(img,t)
    if only: img.save(f'st_{t:05.1f}.jpg',quality=85)
    else: p.stdin.write(img.tobytes())
p.stdin.close(); p.wait(); print('frames',N,'dur',round(DUR,2))

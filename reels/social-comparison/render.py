import json,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS=1080,1920,30; TOP=300
F='/usr/share/fonts/opentype/inter/'
fb=lambda s:ImageFont.truetype(F+'Inter-Black.otf',s); fs=lambda s:ImageFont.truetype(F+'Inter-SemiBold.otf',s); fr=lambda s:ImageFont.truetype(F+'Inter-Regular.otf',s)
mono=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',46)
T=json.load(open('tok.json')); DUR=T[-1]['e']+1.3
# per line: (image, focus y in the 1920 image, shot id). A new shot id = a new cut.
SH=[(1,900,0),(2,960,1),(3,960,2),(4,900,3),(4,1150,4),(5,960,5),(6,1000,6),(7,1050,7),(6,820,8),(8,960,9),(9,900,10),(10,960,11),(1,900,12)]
SC=[x[2] for x in SH]
HL=[("88% felt *amazing.*","For about ten seconds."),
    ("Then came the question:","\"And *Sharma ji's son?*\""),
    ("Same 88%.","Now it feels *small.*"),
    ("Leon Festinger, 1954:","*social comparison.*"),
    ("No clear yardstick?","We use the *people nearby.*"),
    ("Not strangers.","People *just like us.*"),
    ("Bronze medalists look","*happier* than silver."),
    ("Silver vs gold.","Bronze vs *nothing.*"),
    ("Same podium.","Different *yardstick.*"),
    ("Your salary felt fine.","Until *that post.*"),
    ("Comparing isn't the problem.","The *yardstick* is."),
    ("Who are you","*measuring* against?"),
    ("Who are you","*measuring* against?")]
IM={i:Image.open(f'full/{i:02d}.png').convert('RGB').resize((1080,1920),Image.LANCZOS) for i in set(x[0] for x in SH)}
FOC={x[2]:(x[0],x[1]) for x in SH}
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
HF=fb(54); HDR={}
def header(l):
    if l in HDR: return HDR[l]
    h=hdr.copy(); d=ImageDraw.Draw(h)
    for row,txt in enumerate(HL[l]):
        x=44; parts=txt.split('*')
        for k,p in enumerate(parts):
            if not p: continue
            d.text((x,138+row*70),p,font=HF,fill=(255,214,0) if k%2 else (255,255,255)); x+=d.textlength(p,font=HF)
    HDR[l]=h; return h
def line_at(t):
    k=0
    for l in sorted(ls):
        if t>=ls[l][0]-0.12: k=l
    return k
# captions: chunks of up to 3 words, break at punctuation
DISP={'eighty-eight':'88%','percent,':None,'Ninety-four.':'94%.'}
chunks=[];cur=[]
for i,t in enumerate(T):
    w=t['w']
    if w in DISP:
        if DISP[w] is None:
            if cur: cur[-1]['e']=t['e']; chunks.append(cur); cur=[]
            else: chunks[-1][-1]['e']=t['e']
            continue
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
    u=(t-s0)/max(.1,s1-s0); ii,cy=FOC[starts[k][1]]; im=IM[ii]
    z=1.0+0.07*u if k%2==0 else 1.07-0.07*u; cw,chh=1080/z,1620/z
    cx=540+(12*math.sin(k)); cy=min(max(cy,chh/2),1920-chh/2)
    fr_=im.crop((cx-cw/2,cy-chh/2,cx+cw/2,cy+chh/2)).resize((1080,1620),Image.BILINEAR)
    if t-s0<0.12 and k>0: pi,py=FOC[starts[k-1][1]]; py=min(max(py,810),1110); fr_=Image.blend(IM[pi].crop((0,py-810,1080,py+810)),fr_,(t-s0)/0.12)
    img=Image.new('RGB',(W,H)); img.paste(header(line_at(t)),(0,0)); img.paste(fr_,(0,TOP))
    tag(img,'Festinger · Human Relations · 1954',t,L(3)[0],L(4)[1]+0.3)
    tag(img,'Medvec, Madey & Gilovich · JPSP · 1995',t,L(6)[0],L(8)[1]+0.3)
    caption(img,t)
    if only: img.save(f'st_{t:05.1f}.jpg',quality=85)
    else: p.stdin.write(img.tobytes())
p.stdin.close(); p.wait(); print('frames',N,'dur',round(DUR,2))

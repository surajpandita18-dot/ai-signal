import json,subprocess,sys,math,re
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30; TOP=300
F='/usr/share/fonts/opentype/inter/'
fb=lambda s:ImageFont.truetype(F+'Inter-Black.otf',s); fs=lambda s:ImageFont.truetype(F+'Inter-SemiBold.otf',s); fr=lambda s:ImageFont.truetype(F+'Inter-Regular.otf',s)
T=json.load(open('tok.json')); DUR=T[-1]['e']+1.4
SC=[1,2,3,4,5,6,7,8,9,10,11,11]          # line -> scene
CY={3:1100}                               # per-scene crop centre (scene 3: keep the card above the captions)
IM={i:Image.open(f'full/{i:02d}.png').convert('RGB') for i in set(SC)}
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def at(ph):
    p=[n(x) for x in ph.split()]
    for i in range(len(T)-len(p)+1):
        if all(n(T[i+j]['w'])==p[j] for j in range(len(p))): return T[i]['s']
    raise KeyError(ph)
ls={}
for t in T: ls.setdefault(t['l'],[t['s'],t['e']]); ls[t['l']][1]=t['e']
starts=[]; prev=None
for l in sorted(ls):
    if SC[l]!=prev: starts.append((max(0,ls[l][0]-0.12) if starts else 0,SC[l])); prev=SC[l]
def scene_at(t):
    k=0
    for i,(s,_) in enumerate(starts):
        if t>=s: k=i
    return k
# header headline per beat: (start time, text with *accent*)
HL=[(0,"Everyone says the *opposite.*"),(ls[1][0]-.12,"1951. A simple *test.*"),(ls[2][0]-.12,"Which line *matches?*"),
    (ls[3][0]-.12,"The room was *acting.*"),(ls[4][0]-.12,"Asch was testing *conformity.*"),(at('so what does'),"What does he *say?*"),
    (ls[5][0]-.12,"1 in 3 went *along.*"),(at('three in four'),"3 in 4 caved *once.*"),(ls[6][0]-.12,"Nobody *questions* the plan."),
    (ls[7][0]-.12,"Results *vary.*"),(at('but one detail'),"But one detail *stuck.*"),(ls[8][0]-.12,"One person *disagrees.*"),
    (ls[9][0]-.12,"Be the second *voice.*"),(ls[10][0]-.12,"Who goes *first?*")]
HF=fb(64); Y0=TOP-112
def header(txt):
    h=Image.new('RGB',(W,TOP),(0,0,0)); d=ImageDraw.Draw(h)
    d.ellipse((44,40,124,120),fill=(156,28,24)); d.text((84,80),'ts',font=fb(38),fill=(255,236,210),anchor='mm')
    d.text((142,48),'Think Safari',font=fb(34),fill=(255,255,255)); d.text((142,90),'@thinksafari',font=fr(28),fill=(140,140,140))
    x=44
    for k,part in enumerate(txt.split('*')):
        if not part: continue
        d.text((x,Y0),part,font=HF,fill=(255,228,0) if k%2 else (255,255,255)); x+=d.textlength(part,font=HF)
    assert x<1030,txt
    return h
HDR={s:header(s) for _,s in HL}
def hl_at(t):
    s=HL[0][1]
    for t0,x in HL:
        if t>=t0: s=x
    return HDR[s]
chunks=[];cur=[]
for i,t in enumerate(T):
    w=t['w']; cur.append({'w':w.upper().strip('"'),'s':t['s'],'e':t['e']})
    nxt=T[i+1] if i+1<len(T) else None
    if len(cur)>=3 or w[-1] in '.,?!' or not nxt or nxt['l']!=t['l'] or (nxt['s']-t['e']>0.25): chunks.append(cur); cur=[]
CF=fb(64); Y=TOP+(H-TOP)//2-40
def caption(img,t):
    ch=[c for c in chunks if c[0]['s']-0.05<=t<c[-1]['e']+0.25]
    if not ch: return
    c=ch[-1]; d=ImageDraw.Draw(img)
    words=[x['w'] for x in c]; ws=[d.textlength(w+' ',font=CF) for w in words]; x=(W-sum(ws)+d.textlength(' ',font=CF))/2
    for w,wd,tk in zip(words,ws,c):
        col=(255,228,0) if tk['s']-0.02<=t<tk['e']+0.08 else (255,255,255)
        d.text((x,Y),w,font=CF,fill=col,stroke_width=7,stroke_fill=(0,0,0),anchor='lm'); x+=wd
def tag(img,s,t,t0,t1):
    if not(t0<=t<t1): return
    d=ImageDraw.Draw(img); f=fs(28); tw=d.textlength(s,font=f)
    d.rounded_rectangle((W-tw-80,TOP+30,W-40,TOP+82),26,fill=(0,0,0)); d.text((W-tw-60,TOP+56),s,font=f,fill=(255,236,210),anchor='lm')
L=lambda l:ls[l]
def crop(sc,k,u):
    im=IM[sc]; z=1.0+0.06*u if k%2==0 else 1.06-0.06*u; cw,chh=1080/z,1620/z
    cx=540+(12*math.sin(k)); cy=CY.get(sc,960)
    return im.crop((cx-cw/2,cy-chh/2,cx+cw/2,cy+chh/2)).resize((1080,1620),Image.BILINEAR)
p=None if len(sys.argv)>1 else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','video_raw.mp4'],stdin=subprocess.PIPE)
N=int(DUR*FPS); only=[float(a) for a in sys.argv[1:]]
for fi in range(N) if not only else [int(a*FPS) for a in only]:
    t=fi/FPS; k=scene_at(t); s0=starts[k][0]; s1=starts[k+1][0] if k+1<len(starts) else DUR
    fr_=crop(starts[k][1],k,(t-s0)/max(.1,s1-s0))
    if t-s0<0.25 and k>0:
        pk=k-1; ps0=starts[pk][0]; fr_=Image.blend(crop(starts[pk][1],pk,1.0),fr_,(t-s0)/0.25)
    img=Image.new('RGB',(W,H)); img.paste(hl_at(t),(0,0)); img.paste(fr_,(0,TOP))
    tag(img,'Solomon Asch · 1951, 1956',t,L(4)[0],L(5)[1]+0.3)
    tag(img,'Bond & Smith · 133 studies · 1996',t,L(7)[0],L(7)[1]+0.3)
    tag(img,'Asch · Scientific American · 1955',t,L(8)[0],L(8)[1]+0.3)
    caption(img,t)
    if only: img.save(f'st_{t:05.1f}.jpg',quality=85)
    else: p.stdin.write(img.tobytes())
if p: p.stdin.close(); p.wait()
print('frames',N,'dur',round(DUR,2))

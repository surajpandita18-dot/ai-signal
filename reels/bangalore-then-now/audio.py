import os, json, subprocess, re, numpy as np, soundfile as sf, scipy.signal as ss
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'; K=os.environ.get('SFX','../sfxkit/sounds/')
tok=json.load(open(D+'tok2.json')); n=lambda s:re.sub(r'[^a-z0-9%]','',s.lower())
def at(ph,k=1):
    p=[n(x) for x in ph.split()];c=0
    for i in range(len(tok)-len(p)+1):
        if all(n(tok[i+j]['w'])==p[j] for j in range(len(p))):
            c+=1
            if c==k: return tok[i]['s']
    raise KeyError(ph)
SR=48000; END=tok[-1]['e']+1.0; N=int(END*SR)
def L(p):
    x,r=sf.read(K+p+'.wav'); x=x if x.ndim==1 else x.mean(1); return ss.resample_poly(x,SR,r) if r!=SR else x
sfx=np.zeros(N)
def add(x,t,g=1.0):
    a=int(t*SR); e=min(N,a+len(x)); sfx[a:e]+=g*x[:e-a]
starts={}
for t in tok: starts.setdefault(t['l'],t['s'])
def wf(l,word,occ=0):
    c=0
    for x in tok:
        if x['l']==l and n(x['w'])==word:
            if c==occ: return x['s']
            c+=1
    raise KeyError(word)
add(L('booms-and-bass/boom-hit-medium'),0.0,0.45); add(L('booms-and-bass/bass-rumble-medium'),0.0,0.3)
for l,w in [(0,'2015'),(2,'1882'),(4,'1948'),(5,'1978'),(8,'2007'),(11,'2015')]: add(L('impacts/impact-medium-firm'),wf(l,w)+0.21,0.5); add(L('digital/digital-blip-clear'),wf(l,w)+0.24,0.15)
add(L('booms-and-bass/boom-hit-soft'),wf(0,'caught'),0.5)
add(L('whooshes/whoosh-fast-medium'),wf(1,'twist')-0.08,0.35)
for k in range(4): add(L('pops/pop-small-in'),wf(1,'twist')+k*0.2,0.3)
for l in [2,4,5,7,10]: add(L('whooshes/whoosh-fast-hard'),starts[l]-0.12,0.3)
add(L('tones/tone-ding-high'),wf(3,'hub'),0.3); add(L('tones/tone-ding-high'),wf(7,'koramangala'),0.35)
add(L('digital/digital-process-subtle'),wf(5,'332'),0.3)
add(L('booms-and-bass/boom-drop-strong'),starts[9],0.5); add(L('risers-and-fallers/faller-1s-strong'),starts[9]-0.9,0.3)
add(L('risers-and-fallers/riser-1s-soft'),wf(11,'foam')-1.0,0.4); add(L('booms-and-bass/boom-hit-medium'),wf(11,'foam'),0.55); add(L('booms-and-bass/bass-rumble-medium'),wf(11,'foam'),0.45)
add(L('impacts/impact-medium-firm'),wf(13,'what'),0.35)
shots=json.load(open(D+'shots.json'))
for k,(st,gl) in enumerate(shots[1:]):
    add(L('whooshes/whoosh-fast-soft' if k%2 else 'swipes/swipe-fast-soft'),max(0,st-0.08),0.16)
ss_=[x[0] for x in shots]+[END]
for a_,b_ in zip(ss_,ss_[1:]):
    k=1
    while a_+k*1.0<b_-0.4: add(L('swipes/swipe-fast-soft'),a_+k*1.0-0.05,0.08); k+=1
# music: Curiosity (Mixkit Free License), skip intro, loop with crossfade, high-pass (original bed has little bass)
m,r=sf.read(os.environ.get('MUSIC','../mixkit/t235.mp3')); m=m if m.ndim==1 else m.mean(1); m=ss.resample_poly(m,SR,r)[int(0*SR):int(len(m)-1*SR)]
xf=int(2*SR); out=m.copy()
while len(out)<N+SR:
    ramp=np.linspace(0,1,xf); out=np.concatenate([out[:-xf],out[-xf:]*(1-ramp)+m[:xf]*ramp,m[xf:]])
mus=out[:N]; mus=mus/(np.sqrt(np.mean(mus**2))+1e-9)*0.1
fd=np.ones(N); fd[:int(.4*SR)]=np.linspace(0,1,int(.4*SR)); fd[-int(1.5*SR):]=np.linspace(1,0,int(1.5*SR)); mus*=fd
env=np.ones(N); a0,a1=int(starts[11]*SR),int((wf(11,'foam')-0.05)*SR); env[a0:a1]=0.35; env[:int(1.2*SR)]*=1.6; env[a1:a1+int(2*SR)]*=1.3; env=np.convolve(env,np.ones(2400)/2400,'same'); mus*=env
sf.write(D+'music.wav',mus.astype(np.float32),SR); sf.write(D+'sfx.wav',sfx.astype(np.float32),SR)
import sys; vol=sys.argv[1] if len(sys.argv)>1 else '0.3'
fc=("[0:a]aresample=48000,highpass=f=80,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,apad,atrim=0:%.3f,asplit=2[v][vk];"
    "[1:a]highpass=f=60,lowpass=f=12000,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=20:release=450[md];"
    "[2:a]volume=0.9[s];[v][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=9[a]")%(END,vol)
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo2.wav','-i',D+'music.wav','-i',D+'sfx.wav','-filter_complex',fc,'-map','[a]','-ar','48000',D+'mix2.wav'],check=True)
# measure music under speech
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo2.wav','-i',D+'music.wav','-filter_complex',"[0:a]aresample=48000,apad,asplit=2[v][vk];[1:a]highpass=f=150,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=20:release=450[md];[v]volume=0[z];[z][md]amix=inputs=2:normalize=0[a]"%vol,'-map','[a]','-t','%.2f'%END,D+'m_only.wav'],check=True)
v,_=sf.read(D+'vo2.wav'); v=ss.resample_poly(v,SR,24000); mo,_=sf.read(D+'m_only.wav')
r=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
d=[r(v,t['s'],t['e'])-r(mo,t['s'],t['e']) for t in tok if t['e']-t['s']>.15]
print('vol',vol,'voice over music (dB) median',round(float(np.median(d)),1))

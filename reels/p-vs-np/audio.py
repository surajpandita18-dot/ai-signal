import os, json, subprocess, re, numpy as np, soundfile as sf, scipy.signal as ss
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'; K=os.environ.get('SFX','../sfx-kit/sounds/')
tok=json.load(open(D+'tok.json')); n=lambda s:re.sub(r'[^a-z0-9%]','',s.lower())
def at(ph,k=1):
    p=[n(x) for x in ph.split()];c=0
    for i in range(len(tok)-len(p)+1):
        if all(n(tok[i+j]['w'])==p[j] for j in range(len(p))):
            c+=1
            if c==k: return tok[i]['s']
    raise KeyError(ph)
SR=48000; END=tok[-1]['e']+1.2; N=int(END*SR)
def L(p):
    x,r=sf.read(K+p+'.wav'); x=x if x.ndim==1 else x.mean(1); return ss.resample_poly(x,SR,r) if r!=SR else x
sfx=np.zeros(N)
def add(x,t,g=1.0):
    a=int(t*SR); e=min(N,a+len(x)); sfx[a:e]+=g*x[:e-a]
starts={}
for t in tok: starts.setdefault(t['l'],t['s'])
add(L('cinematic-hits/cinematic-drum-big'),0.0,0.45)
for l in range(1,17): add(L('whooshes/whoosh-fast-soft'),starts[l]-0.12,0.4)
add(L('mechanical/mechanical-lock-light'),at('bank'),0.5)
add(L('pops/pop-medium-in'),at('sudoku'),0.45)
add(L('digital/digital-denied'),at('try again'),0.3)
add(L('digital/digital-scan-subtle'),at('scan'),0.35); add(L('tones/tone-ding-high'),at('seconds'),0.35)
add(L('pops/pop-medium-in'),at('called p'),0.45); add(L('pops/pop-large-in'),at('called np'),0.45)
add(L('pops/pop-small-bubble'),at('inside np'),0.45)
add(L('digital/digital-scan-subtle'),at('checking stays'),0.3); add(L('tones/tone-ding-mid'),at('under a second'),0.3)
add(L('risers-and-fallers/riser-2s-soft'),at('explode')-1.6,0.4); add(L('cinematic-hits/cinematic-slam-big'),at('explode'),0.35)
add(L('booms-and-bass/boom-hit-soft'),at('universe'),0.45)
for ph in ['stephen','leonid','richard']: add(L('pops/pop-small-in'),at(ph),0.45)
add(L('data/data-number-land'),at('twentyone'),0.4)
tf=at('solve just')
for i in range(21): add(L('data/data-tick'),tf+i*.11+.12,0.35)
add(L('booms-and-bass/boom-drop-soft'),at('falls'),0.4)
add(L('data/data-bar-grow'),at('most mathematicians'),0.35)
add(L('data/data-countup-medium'),at('million'),0.3); add(L('money/money-register'),at('dollar'),0.3)
add(L('digital/digital-breach'),at('encryption'),0.35)
add(L('digital/digital-process-subtle'),at('proofs'),0.25); add(L('shimmers/shimmer-short-soft'),at('instantly'),0.35)
add(L('cinematic-hits/cinematic-drum-big'),starts[16],0.3)
# music: Curiosity (Mixkit Free License), skip intro, loop with crossfade, high-pass (original bed has little bass)
m,r=sf.read(os.environ.get('MUSIC','../mixkit/t609.mp3')); m=m if m.ndim==1 else m.mean(1); m=ss.resample_poly(m,SR,r)[int(0*SR):int(len(m)-1*SR)]
xf=int(2*SR); out=m.copy()
while len(out)<N+SR:
    ramp=np.linspace(0,1,xf); out=np.concatenate([out[:-xf],out[-xf:]*(1-ramp)+m[:xf]*ramp,m[xf:]])
mus=out[:N]; mus=mus/(np.sqrt(np.mean(mus**2))+1e-9)*0.1
fd=np.ones(N); fd[:int(.4*SR)]=np.linspace(0,1,int(.4*SR)); fd[-int(1.5*SR):]=np.linspace(1,0,int(1.5*SR)); mus*=fd
sf.write(D+'music.wav',mus.astype(np.float32),SR); sf.write(D+'sfx.wav',sfx.astype(np.float32),SR)
import sys; vol=sys.argv[1] if len(sys.argv)>1 else '0.3'
fc=("[0:a]aresample=48000,highpass=f=80,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,apad,atrim=0:%.3f,asplit=2[v][vk];"
    "[1:a]highpass=f=60,lowpass=f=12000,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=20:release=450[md];"
    "[2:a]volume=0.9[s];[v][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=9[a]")%(END,vol)
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo.wav','-i',D+'music.wav','-i',D+'sfx.wav','-filter_complex',fc,'-map','[a]','-ar','48000',D+'mix.wav'],check=True)
# measure music under speech
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo.wav','-i',D+'music.wav','-filter_complex',"[0:a]aresample=48000,apad,asplit=2[v][vk];[1:a]highpass=f=150,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=20:release=450[md];[v]volume=0[z];[z][md]amix=inputs=2:normalize=0[a]"%vol,'-map','[a]','-t','%.2f'%END,D+'m_only.wav'],check=True)
v,_=sf.read(D+'vo.wav'); v=ss.resample_poly(v,SR,24000); mo,_=sf.read(D+'m_only.wav')
r=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
d=[r(v,t['s'],t['e'])-r(mo,t['s'],t['e']) for t in tok if t['e']-t['s']>.15]
print('vol',vol,'voice over music (dB) median',round(float(np.median(d)),1))

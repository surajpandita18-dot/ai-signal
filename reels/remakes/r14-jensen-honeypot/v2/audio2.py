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
add(L('digital/digital-scramble'),0.0,0.35)
add(L('impacts/impact-medium-firm'),wf(0,'jensen'),0.4)
add(L('digital/digital-glitch-clear'),wf(0,'normal'),0.3)
for l in [1,2,3,5,6,7,8,9,10,12,13,15,16,18,19,20,22]: add(L('digital/digital-glitch-subtle'),starts[l]-0.05,0.25)
add(L('whooshes/whoosh-fast-soft'),wf(2,'or')-0.1,0.3)
add(L('booms-and-bass/boom-hit-soft'),wf(2,'running'),0.35)
add(L('impacts/impact-light-firm'),wf(3,'spy'),0.4)
add(L('money/money-coin-drop'),starts[5]+0.2,0.3)
add(L('pops/pop-small-in'),wf(6,'and')+0.2,0.3); add(L('pops/pop-small-in'),wf(6,'and')+0.7,0.3); add(L('pops/pop-small-in'),wf(6,'and')+1.2,0.3)
add(L('impacts/impact-medium-firm'),wf(7,'lock'),0.35); add(L('impacts/impact-medium-firm'),wf(7,'down'),0.35)
add(L('whooshes/whoosh-fast-medium'),wf(7,'china')-0.1,0.35)
add(L('digital/digital-blip-clear'),wf(8,'zero'),0.35)
add(L('digital/digital-process-subtle'),wf(9,'billions'),0.3)
add(L('risers-and-fallers/riser-1s-soft'),wf(11,'earthquake')-1.0,0.35)
add(L('booms-and-bass/boom-drop-strong'),wf(11,'earthquake'),0.55); add(L('booms-and-bass/bass-rumble-medium'),wf(11,'earthquake'),0.45)
add(L('digital/digital-power-down'),wf(12,'nvidias'),0.3)
add(L('impacts/impact-medium-firm'),wf(14,'president'),0.4)
add(L('booms-and-bass/boom-hit-medium'),wf(16,'no'),0.5)
add(L('whooshes/whoosh-fast-hard'),starts[17]-0.1,0.35)
add(L('impacts/impact-light-firm'),wf(17,'reinstated'),0.4)
add(L('tones/tone-ding-high'),starts[18]+0.6,0.3)
for l in [20,21]:
    for x in tok:
        if x['l']==l: add(L('keyboard/keyboard-letter-soft'),x['s'],0.25)
for x in tok:
    if x['l']>=22: add(L('keyboard/keyboard-letter-soft'),x['s'],0.18)
shots=json.load(open(D+'shots.json'))
for k,(st,gl) in enumerate(shots[1:]):
    add(L('whooshes/whoosh-fast-soft' if k%2 else 'swipes/'+sorted(os.listdir(K+'swipes'))[0][:-4]),max(0,st-0.08),0.16)
    if gl>=0.15: add(L('digital/digital-glitch-subtle'),st,0.2)
add(L('money/'+[f for f in sorted(os.listdir(K+'money')) if 'register' in f or 'cash' in f][0][:-4]) if [f for f in os.listdir(K+'money') if 'register' in f or 'cash' in f] else L('tones/tone-ding-high'),wf(18,'thirty'),0.4)
add(L('risers-and-fallers/riser-1s-soft'),wf(13,'held')+0.2,0.35)
# music: Curiosity (Mixkit Free License), skip intro, loop with crossfade, high-pass (original bed has little bass)
m,r=sf.read(os.environ.get('MUSIC','../mixkit/t303.mp3')); m=m if m.ndim==1 else m.mean(1); m=ss.resample_poly(m,SR,r)[int(0*SR):int(len(m)-1*SR)]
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
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo2.wav','-i',D+'music.wav','-i',D+'sfx.wav','-filter_complex',fc,'-map','[a]','-ar','48000',D+'mix2.wav'],check=True)
# measure music under speech
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo2.wav','-i',D+'music.wav','-filter_complex',"[0:a]aresample=48000,apad,asplit=2[v][vk];[1:a]highpass=f=150,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=20:release=450[md];[v]volume=0[z];[z][md]amix=inputs=2:normalize=0[a]"%vol,'-map','[a]','-t','%.2f'%END,D+'m_only.wav'],check=True)
v,_=sf.read(D+'vo2.wav'); v=ss.resample_poly(v,SR,24000); mo,_=sf.read(D+'m_only.wav')
r=lambda x,a,b:20*np.log10(np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))+1e-9)
d=[r(v,t['s'],t['e'])-r(mo,t['s'],t['e']) for t in tok if t['e']-t['s']>.15]
print('vol',vol,'voice over music (dB) median',round(float(np.median(d)),1))

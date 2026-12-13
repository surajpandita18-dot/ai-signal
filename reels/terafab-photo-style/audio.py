import json, subprocess, re, numpy as np, soundfile as sf, scipy.signal as ss
D='/tmp/claude-0/s/190000304180/scratchpad/bm/r/'; K='/tmp/claude-0/s/190000304180/scratchpad/sfxkit/sounds/'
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
add(L('cinematic-hits/cinematic-drum-big'),0.0,0.5)
for l in [1,2,3,5,6,7,8,9,10,11,12,13,14,15,18]: add(L('whooshes/whoosh-fast-soft'),starts[l]-0.12,0.45)
add(L('whooshes/whoosh-medium-medium'),at('terafab')-0.2,0.5); add(L('shimmers/shimmer-short-soft'),at('terafab'),0.35)
for ph in ['central parks','seventeen hundred','two percent','two hundred billion','fifty times']: add(L('cinematic-hits/cinematic-slam-big'),at(ph),0.32)
for ph in ['samsung','tsmc','micron','tesla','spacex','grok','optimus']: add(L('pops/pop-small-in'),at(ph),0.45)
add(L('risers-and-fallers/riser-2s-soft'),starts[15]-2.0,0.5)
for ph in ['build the biggest','make fifty','send most']: add(L('tones/tone-ding-mid'),at(ph),0.25)
add(L('cinematic-hits/cinematic-drum-massive'),starts[18],0.4)
# music: Curiosity (Mixkit Free License), skip intro, loop with crossfade, high-pass (original bed has little bass)
m,r=sf.read('/tmp/claude-0/s/190000304180/scratchpad/mixkit/t464.mp3'); m=m if m.ndim==1 else m.mean(1); m=ss.resample_poly(m,SR,r)[int(0*SR):int(len(m)-1*SR)]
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

import os,json,re,subprocess,numpy as np,soundfile as sf,scipy.signal as ss,sys
D=os.path.dirname(os.path.abspath(__file__))+'/';K=D+'../sfxkit/sounds/'
tok=json.load(open(D+'tok2.json'));n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
SR=48000;END=tok[-1]['e']+1.0;N=int(END*SR)
def L(p):
    x,r=sf.read(K+p+'.wav');x=x if x.ndim==1 else x.mean(1);return ss.resample_poly(x,SR,r) if r!=SR else x
sfx=np.zeros(N)
def add(x,t,g=1.0):
    a=int(max(0,t)*SR);e=min(N,a+len(x));sfx[a:e]+=g*x[:e-a]
def wf(l,w,occ=0):
    c=0
    for x in tok:
        if x['l']==l and n(x['w'])==w:
            if c==occ:return x['s']
            c+=1
    raise KeyError((l,w))
st={};[st.setdefault(x['l'],x['s']) for x in tok]
# hook
add(L('booms-and-bass/bass-rumble-long'),0,.35);add(L('cinematic-hits/cinematic-drum-big'),wf(0,'army'),.35)
add(L('whooshes/whoosh-slow-soft'),wf(0,'it')-.3,.3);add(L('cinematic-hits/cinematic-thunder-big'),0.0,.3)
add(L('foley/foley-paper-slide'),wf(1,'how')-.1,.45);add(L('whooshes/whoosh-slow-soft'),wf(1,'for')-.45,.35)
add(L('foley/foley-paper-slide'),wf(2,'then')-.1,.45)
for w in ['quiet','village']: add(L('whooshes/whoosh-slow-soft'),wf(2,w)-.4,.3)
add(L('foley/foley-paper-slide'),st[3]-.1,.45);add(L('foley/foley-card-slide'),wf(3,'flipkart')-.1,.5)
add(L('booms-and-bass/boom-hit-soft'),wf(4,'sewage'),.35);add(L('booms-and-bass/boom-hit-medium'),wf(4,'one'),.35)
add(L('everyday-props/props-drip'),st[5]+.2,.4);add(L('risers-and-fallers/riser-2s-soft'),wf(5,'flammable')-1.2,.3)
add(L('booms-and-bass/bass-sub-drop-medium'),st[6]-.05,.4)
add(L('cinematic-hits/cinematic-thunder-big'),wf(6,'foam')+.05,.5);add(L('booms-and-bass/bass-rumble-medium'),wf(6,'foam'),.4)
for o in [0,1]: add(L('booms-and-bass/boom-hit-medium'),wf(6,'again',o),.35)
add(L('cinematic-hits/cinematic-drum-big'),wf(6,'army'),.45)
add(L('foley/foley-paper-slide'),st[7]-.1,.4);add(L('booms-and-bass/boom-hit-soft'),wf(7,'even'),.35)
# music: Echoes (Mixkit), skip quiet intro, loop
m,r=sf.read(D+'../mixkit/t188.mp3');m=m if m.ndim==1 else m.mean(1);m=ss.resample_poly(m,SR,r)[int(16*SR):]
out=m.copy();xf=int(2*SR)
while len(out)<N+SR:
    ramp=np.linspace(0,1,xf);out=np.concatenate([out[:-xf],out[-xf:]*(1-ramp)+m[:xf]*ramp,m[xf:]])
mus=out[:N];mus=mus/(np.sqrt(np.mean(mus**2))+1e-9)*0.1
env=np.ones(N)
a0=int((wf(5,'flammable')+.4)*SR);a1=int((wf(6,'foam')-.05)*SR)
env[a0:a1]=0.2;env[a1:int((wf(6,'army')+2)*SR)]=1.35;env[:int(2.5*SR)]=1.3
env=np.convolve(env,np.ones(4800)/4800,'same');fd=np.ones(N);fd[:int(.3*SR)]=np.linspace(0,1,int(.3*SR));fd[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR));mus*=env*fd
sf.write(D+'music.wav',mus.astype(np.float32),SR);sf.write(D+'sfx.wav',sfx.astype(np.float32),SR)
vol=sys.argv[1] if len(sys.argv)>1 else '1.6'
fc=("[0:a]aresample=48000,highpass=f=80,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,aecho=0.8:0.5:40:0.08,apad,atrim=0:%.3f,asplit=2[v][vk];"
 "[1:a]highpass=f=40,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=30:release=600[md];"
 "[2:a]volume=0.9[s];[v][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=9[a]")%(END,vol)
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo2.wav','-i',D+'music.wav','-i',D+'sfx.wav','-filter_complex',fc,'-map','[a]','-ar','48000',D+'mix2.wav'],check=True)
print('ok',END)

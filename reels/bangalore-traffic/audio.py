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
# sfx
def wfc(l,w):
    for x in tok:
        if x['l']==l and n(x['w']).startswith(w):return x['s']
    raise KeyError((l,w))
add(L('cinematic-hits/cinematic-drum-big'),0.0,.4);add(L('booms-and-bass/boom-hit-medium'),0.02,.3)
add(L('mechanical/mechanical-shutter-heavy'),st[1]-.05,.55);add(L('booms-and-bass/bass-sub-drop-medium'),st[1]-.05,.35)
add(L('reverse-whooshes/reverse-whoosh-medium-soft'),st[2]-.5,.3);add(L('foley/foley-paper-slide'),wfc(2,'quiet')-.1,.3)
for i in range(8): add(L('pops/pop-small-in'),wfc(2,'over')+.05+i*.1,.12)
add(L('booms-and-bass/boom-hit-soft'),st[3]-.05,.35)
for i in range(10): add(L('writing-and-drawing/writing-chalk-tick'),st[3]+.2+i*.11,.18)
add(L('booms-and-bass/boom-hit-medium'),wfc(3,'1lakh'),.35)
for w in ['electronic','whitefield']: add(L('whooshes/whoosh-slow-soft'),wfc(4,w)-.3,.3)
add(L('risers-and-fallers/riser-2s-soft'),wfc(4,'77')-1.6,.3);add(L('booms-and-bass/boom-hit-medium'),wfc(4,'77'),.35)
add(L('foley/foley-paper-slide'),st[5]-.1,.3)
for i in range(7): add(L('impacts/impact-light-firm'),wfc(5,'its')+.05+i*.16,.35)
add(L('writing-and-drawing/writing-marker-tick'),st[6]+.1,.3);add(L('risers-and-fallers/riser-2s-soft'),wfc(6,'14years')-.3,.25);add(L('booms-and-bass/bass-sub-drop-medium'),wfc(6,'3acres'),.5)
add(L('cinematic-hits/cinematic-drum-big'),wfc(7,'today'),.4);add(L('booms-and-bass/bass-rumble-medium'),wfc(7,'today'),.35);add(L('booms-and-bass/boom-hit-medium'),wfc(7,'12crore'),.4)
add(L('whooshes/whoosh-slow-soft'),st[8]-.3,.3);add(L('mechanical/mechanical-shutter-heavy'),wfc(8,'this')-.05,.45)
# traffic bed (synth): low rumble + distant horns while on modern shots
rng=np.random.default_rng(3)
def bed(t0,t1,g):
    a=int(t0*SR);b=min(N,int(t1*SR));m=b-a
    if m<=0:return
    br=np.cumsum(rng.standard_normal(m));br=ss.sosfilt(ss.butter(2,[60,500],'bandpass',fs=SR,output='sos'),br);br/=np.abs(br).max()+1e-9
    env=np.minimum(1,np.minimum(np.arange(m)/(.3*SR),(m-np.arange(m))/(.4*SR)));x=br*.5*env
    for k in range(int((t1-t0)*1.3)):
        h0=int(rng.uniform(0,max(1,m-SR)));d=int(rng.uniform(.18,.5)*SR);f=rng.uniform(380,520);tt=np.arange(d)/SR
        hn=np.sign(np.sin(2*np.pi*f*tt))*.5+np.sin(2*np.pi*f*1.26*tt)*.5;hn=ss.sosfilt(ss.butter(2,[300,2500],'bandpass',fs=SR,output='sos'),hn)
        e=np.minimum(1,np.minimum(tt/.02,(tt[-1]-tt)/.05));x[h0:h0+d]+=hn*e*rng.uniform(.06,.14)
    sfx[a:b]+=g*x
bed(0,st[1],.55);bed(st[7],st[8],.45);bed(st[8],wfc(8,'this'),.4)
# music: Echoes (Mixkit), skip quiet intro, loop
m,r=sf.read(D+'../mixkit/t565.mp3');m=m if m.ndim==1 else m.mean(1);m=ss.resample_poly(m,SR,r)[int(0*SR):]
out=m.copy();xf=int(2*SR)
while len(out)<N+SR:
    ramp=np.linspace(0,1,xf);out=np.concatenate([out[:-xf],out[-xf:]*(1-ramp)+m[:xf]*ramp,m[xf:]])
mus=out[:N];mus=mus/(np.sqrt(np.mean(mus**2))+1e-9)*0.1
env=np.ones(N)
env[:int(st[1]*SR)]=0.6;env[int((wfc(6,'3acres')-.2)*SR):int((st[7]+.2)*SR)]=0.35;env[int(st[7]*SR):int(st[8]*SR)]=1.2;env[int(wfc(8,'this')*SR):]=1.35
env=np.convolve(env,np.ones(4800)/4800,'same');fd=np.ones(N);fd[:int(.3*SR)]=np.linspace(0,1,int(.3*SR));fd[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR));mus*=env*fd
sf.write(D+'music.wav',mus.astype(np.float32),SR);sf.write(D+'sfx.wav',sfx.astype(np.float32),SR)
vol=sys.argv[1] if len(sys.argv)>1 else "0.28"
fc=("[0:a]aresample=48000,highpass=f=80,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,aecho=0.8:0.5:40:0.08,apad,atrim=0:%.3f,asplit=2[v][vk];"
 "[1:a]highpass=f=40,volume=%s[m];[m][vk]sidechaincompress=threshold=0.03:ratio=2.5:attack=30:release=600[md];"
 "[2:a]volume=0.9[s];[v][md][s]amix=inputs=3:normalize=0,alimiter=limit=0.9,loudnorm=I=-14:TP=-1.5:LRA=9[a]")%(END,vol)
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'vo2.wav','-i',D+'music.wav','-i',D+'sfx.wav','-filter_complex',fc,'-map','[a]','-ar','48000',D+'mix2.wav'],check=True)
print('ok',END)

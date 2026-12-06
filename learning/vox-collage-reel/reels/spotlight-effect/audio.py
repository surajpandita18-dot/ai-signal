import numpy as np, soundfile as sf
SR=44100;D=55.5;N=int(SR*D);rng=np.random.default_rng(3)
t=np.arange(N)/SR
def mtof(m):return 440*2**((m-69)/12)
# --- music: 92 bpm, Cmaj7 Am7 Fmaj7 G6, pluck arps + pad
bpm=72;beat=60/bpm;mus=np.zeros(N)
chords=[[45,48,52,57,60],[41,45,48,53,57],[48,52,55,60,64],[43,47,50,55,59]]
def pluck(f,dur,amp):
    n=int(dur*SR);tt=np.arange(n)/SR
    env=np.exp(-tt*2.6)*(1-np.exp(-tt*400))
    return amp*env*(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*9)+.12*np.sin(2*np.pi*3*f*tt)*np.exp(-tt*14))
pat=[0,2,4,2,1,3,4,3]
step=beat;k=0;tm=0.0
while tm<D-0.5:
    ch=chords[int(tm/(beat*4))%4];m=ch[pat[k%8]]+12
    s=pluck(mtof(m),2.6,.16*(0.8+0.2*rng.random()));i=int(tm*SR);e=min(N,i+len(s));mus[i:e]+=s[:e-i]
    tm+=step;k+=1
for bar in range(int(D/(beat*4))+1):
    i0=int(bar*beat*4*SR);n=int(beat*4*SR*1.1);tt=np.arange(n)/SR
    env=np.minimum(1,tt/0.8)*np.minimum(1,(beat*4*1.1-tt)/0.6)
    for m in chords[bar%4][:3]:
        for det in (-0.12,0.12):
            s=.035*env*np.sin(2*np.pi*mtof(m+12+det)*tt);e=min(N,i0+n);mus[i0:e]+=s[:e-i0]
    # soft low pulse on beats 1 and 3
    for b in (0,2):
        j=i0+int(b*beat*SR);nn=int(.35*SR);tt2=np.arange(nn)/SR
        s=.06*np.exp(-tt2*9)*np.sin(2*np.pi*(55+40*np.exp(-tt2*30))*tt2);e=min(N,j+nn)
        if j<N:mus[j:e]+=s[:e-j]
fade=np.ones(N);fo=int(1.5*SR);fade[-fo:]=np.linspace(1,0,fo);fade[:int(.3*SR)]=np.linspace(0,1,int(.3*SR));mus*=fade
sw=np.ones(N);i0,i1=int(45.5*SR),int(47*SR);sw[i0:i1]=np.linspace(1,1.4,i1-i0);sw[i1:]=1.4;mus*=sw
sf.write('music5.wav',(mus/np.abs(mus).max()*.8).astype(np.float32),SR)
# --- sfx
sfx=np.zeros(N)
def add(tt,s):
    i=int(tt*SR);e=min(N,i+len(s));sfx[i:e]+=s[:e-i]
def pop():
    n=int(.09*SR);k=np.arange(n);x=rng.uniform(-1,1,n);lp=np.convolve(x,np.ones(6)/6,'same')
    return .5*(.55*lp*np.exp(-k/(SR*.018))+.45*np.sin(2*np.pi*(900-3000*k/n)*k/SR)*np.exp(-k/(SR*.03)))
def thud():
    n=int(.4*SR);k=np.arange(n);f=85*np.exp(-k/(SR*.15))+45;ph=2*np.pi*np.cumsum(f)/SR
    x=np.convolve(rng.uniform(-1,1,n),np.ones(20)/20,'same')
    return .9*(np.sin(ph)*np.exp(-k/(SR*.09))+1.6*x*np.exp(-k/(SR*.03)))
def scrib(d):
    n=int(d*SR);k=np.arange(n);x=np.convolve(rng.uniform(-1,1,n),np.ones(3)/3,'same')
    return .22*x*np.sin(np.pi*k/n)*(.6+.4*np.sin(2*np.pi*9*k/SR))
def click():
    n=int(.03*SR);return .35*rng.uniform(-1,1,n)*np.exp(-np.arange(n)/(SR*.004))
for x in [3.3,3.5,7.6,9.5,10.2,13.7,16.2,16.6,19.5,28.8,35.0,38.9,39.0,41.4,47.0]:add(x,[v*.55 for v in pop()])
for x in [.1,21.4,25.45,50.6]:add(x+.03,thud())
for x,d in [(5.0,.4),(19.6,.5),(35.4,.6)]:add(x,scrib(d))
for x in [47.4,48.4,49.4]:add(x,scrib(.22))
for x in [21.4,21.5,21.6,21.7,21.8]+[43.6+.06*i for i in range(17)]:add(x,click())
sf.write('sfx5.wav',(sfx/np.abs(sfx).max()*.8).astype(np.float32),SR)
print('ok')

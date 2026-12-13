import json,numpy as np,soundfile as sf,noisereduce as nr
from pedalboard import Pedalboard,HighpassFilter,PeakFilter,HighShelfFilter,LowShelfFilter,Compressor,Limiter,Gain
x,sr=sf.read('vo.wav'); x=(x if x.ndim==1 else x.mean(1)).astype(np.float32)
tok=json.load(open('tok.json'))
# 1) denoise: profile from in-segment non-word moments, then gentle non-stationary pass
spk=np.zeros(len(x),bool)
for t in tok: spk[max(0,int((t['s']-.03)*sr)):min(len(x),int((t['e']+.06)*sr))]=True
nz=x[(~spk)&(np.abs(x)>1e-5)]
y=nr.reduce_noise(y=x,sr=sr,y_noise=nz if len(nz)>sr*.3 else None,stationary=True,prop_decrease=.85)
y=nr.reduce_noise(y=y,sr=sr,stationary=False,prop_decrease=.35)
# 2) word-gap gate (-20 dB between words), 25 ms fades
g=np.full(len(y),.1,np.float32); f=int(.025*sr)
for t in tok:
    a=max(0,int((t['s']-.05)*sr)); b=min(len(y),int((t['e']+.08)*sr)); g[a:b]=1
g=np.convolve(g,np.ones(f)/f,'same').astype(np.float32); y=y*g
# 3) clarity EQ + dynamics
pb=Pedalboard([HighpassFilter(105),LowShelfFilter(180,-2.0,.7),PeakFilter(320,-4.5,1.0),PeakFilter(3200,4.5,.8),PeakFilter(6800,-2.0,3.0),HighShelfFilter(10000,2.0,.7),
    Compressor(threshold_db=-22,ratio=3,attack_ms=6,release_ms=90),Compressor(threshold_db=-10,ratio=6,attack_ms=2,release_ms=50),Limiter(threshold_db=-2)])
y=pb(y.reshape(1,-1),sr)[0]
sf.write('voice_fix.wav',y/np.abs(y).max()*.9,sr)

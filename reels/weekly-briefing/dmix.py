import json,numpy as np,soundfile as sf,soxr
from scipy.signal import butter,sosfilt
SR=48000
v,sr=sf.read('voice_clean.wav'); v=v if v.ndim==1 else v.mean(1)
tok=json.load(open('tok.json')); DUR=tok[-1]['e']+2.0; N=int(DUR*SR)
voice=np.zeros(N); voice[:min(N,len(v))]=v[:N]
t=np.arange(N)/SR; rng=np.random.default_rng(2)
lp=lambda x,f:sosfilt(butter(4,f,'low',fs=SR,output='sos'),x); hp=lambda x,f:sosfilt(butter(4,f,'high',fs=SR,output='sos'),x)
# dark drone: low fifth + slow beating, filtered noise air; pulse every 2 s (news-briefing tension)
dr=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*55.4*t)+.45*np.sin(2*np.pi*82.4*t)+.25*np.sin(2*np.pi*110.3*t))*(0.75+.25*np.sin(2*np.pi*t/9))
air=lp(hp(rng.standard_normal(N),300),1400)*.08
pulse=np.zeros(N); 
for k in np.arange(0.5,DUR,2.0):
    a=int(k*SR); n=int(.5*SR); e=np.exp(-np.arange(n)/SR/0.12)
    if a+n<N: pulse[a:a+n]+=np.sin(2*np.pi*48*np.arange(n)/SR)*e*.9
mus=lp(dr,300)*.5+air+pulse*.35
mus*=np.clip(t/1.5,0,1)*np.clip((DUR-t)/1.8,0,1)
# ticks at each scene change (start of each line)
fx=np.zeros(N); starts=sorted({min(o['s'] for o in tok if o['l']==l) for l in set(o['l'] for o in tok)})
for s in starts:
    a=int(max(0,s-.12)*SR); n=int(.04*SR); click=hp(rng.standard_normal(n),2500)*np.exp(-np.arange(n)/SR/.006)
    fx[a:a+n]+=click*.35
    b=a+int(.03*SR); m=int(.09*SR); fx[b:b+m]+=np.sin(2*np.pi*1760*np.arange(m)/SR)*np.exp(-np.arange(m)/SR/.025)*.06
# duck music under voice
win=int(.05*SR); env=np.sqrt(np.convolve(voice**2,np.ones(win)/win,'same'))
k=np.clip(env/(env.max()*.15),0,1); sm=np.convolve(k,np.ones(int(.25*SR))/int(.25*SR),'same')
mus*=1-.7*sm
musL=mus/np.abs(mus).max()*.075; fxL=fx/np.abs(fx).max()*.22
import numpy as _n; act=sm>.5; print("music under voice dB",round(20*_n.log10(_n.sqrt(_n.mean(musL[act]**2))/_n.sqrt(_n.mean(voice[act]**2))),1),"fx dB",round(20*_n.log10(_n.sqrt(_n.mean(fxL**2))/_n.sqrt(_n.mean(voice[act]**2))),1))
mix=voice+musL+fxL; mix/=np.abs(mix).max()*1.05
sf.write('mix.wav',np.stack([mix,mix],1),SR); print('ok',DUR)

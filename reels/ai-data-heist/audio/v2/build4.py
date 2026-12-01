# Voice v4 = v3 minus two hidden repeats, plus per-line pacing (PSOLA, pitch kept): faster on dense facts, slower on reveals.
# Writes voice-v4-raw.wav and f34.json (v3 time -> v4 time points).
import json, numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
SR=48000
x,_=sf.read('v2/voice-v3-raw.wav',dtype='float32')
M3=json.load(open('v2/map3.json'))['segments']; T=json.load(open('../video/src/timeline.json')); LN={l['id']:l for l in T['lines']}
def o2n3(t):
    for s in M3:
        if s['oa']<=t<=s['ob'] and s['kind'] not in ('hold','cut'):
            return s['na'] if s['ob']==s['oa'] else s['na']+(t-s['oa'])*(s['nb']-s['na'])/(s['ob']-s['oa'])
    return None
STRETCH=[(s['na'],s['nb']) for s in M3 if s['kind']=='stretch']
FAST=1/1.05; SLOW=1.05; MID=1/1.035
PACE={**{k:FAST for k in ['r03-06','r03-07','r03-08','r03-10','r04-02','r04-05','r04-16','r04-19','r05-12','r05-14','r05-16','r06-02','r06-12','r06-13','r06-16','r07-02']},
      **{k:MID for k in ['r07-07','r07-08','r07-09']},
      **{k:SLOW for k in ['r02-03','r02-04','r02-05','r02-06','r04-11','r04-13','r04-14','r06-03','r06-07','r06-14','r07-03','r07-04','r07-05','r07-11']}}
CUTS=[(126.90,128.78,'repeat: so the companies read'),(455.30,457.55,'repeat: that decides where your chats')]
ops=[]
for lid,fac in PACE.items():
    a,b=o2n3(LN[lid]['s']),o2n3(LN[lid]['e'])
    if a is None or b is None: continue
    a-=0.04; b+=0.06
    if any(not(b<=sa or a>=sb) for sa,sb in STRETCH): continue
    if any(not(b<=c0 or a>=c1) for c0,c1,_ in CUTS):  # keep tempo off spans that contain a cut
        continue
    ops.append(('tempo',a,b,fac,lid))
ops += [('cut',c0,c1,0,n) for c0,c1,n in CUTS]
ops.sort(key=lambda o:o[1])
def xf(a,b,ms=20):
    k=min(int(ms/1000*SR),len(a),len(b))
    if k<2: return np.concatenate([a,b])
    return np.concatenate([a[:-k],a[-k:]*np.linspace(1,0,k)+b[:k]*np.linspace(0,1,k),b[k:]])
out=np.zeros(0,np.float32); t=0.0; pts=[(0.0,0.0)]
for kind,a,b,fac,lab in ops:
    if a<t: continue
    out=xf(out,x[int(t*SR):int(a*SR)]) if len(out) else x[:int(a*SR)].copy()
    pts.append((a,len(out)/SR))
    if kind=='cut':
        t=b; pts.append((b,len(out)/SR)); continue
    seg=x[int(a*SR):int(b*SR)].astype(np.float64)
    snd=parselmouth.Sound(seg,sampling_frequency=SR)
    y=call(snd,"Lengthen (overlap-add)",75,400,fac).values[0].astype(np.float32)
    out=xf(out,y); t=b; pts.append((b,len(out)/SR))
out=xf(out,x[int(t*SR):]); pts.append((len(x)/SR,len(out)/SR))
sf.write('v2/voice-v4-raw.wav',out,SR,subtype='FLOAT')
json.dump({'points':pts,'ops':[o[:4]+(o[4],) for o in ops]},open('v2/f34.json','w'),indent=1)
n_t=sum(1 for o in ops if o[0]=='tempo'); print(f'{n_t} lines re-paced, 2 repeats cut; v3 {len(x)/SR:.2f}s -> v4 {len(out)/SR:.2f}s')

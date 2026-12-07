# QC round-2 polish on the voice stem: remove the stray "s" in line 9, level rides, mid-range lift on 4 re-recorded lines.
import json, subprocess, numpy as np, soundfile as sf
SR=48000
x,_=sf.read('v2/voice-stem.wav',dtype='float32')
M=json.load(open('v2/map3.json'))['segments']
# 1. stray "s": fill 367.30-368.70 with room tone taken from the quietest 0.5 s nearby
qa=int(360.0*SR); w=int(0.5*SR); hop=int(0.05*SR)
best=min(range(qa,qa+int(30*SR)-w,hop),key=lambda i: float(np.mean(x[i:i+w]**2)))
room=x[best:best+w]
a,b=int(367.30*SR),int(368.70*SR); fill=np.tile(room,(b-a)//w+2)[:b-a]
k=int(0.02*SR); fill[:k]=x[a:a+k]*np.linspace(1,0,k)+fill[:k]*np.linspace(0,1,k); fill[-k:]=fill[-k:]*np.linspace(1,0,k)+x[b-k:b]*np.linspace(0,1,k)
x[a:b]=fill
# 2. level rides (dB) with 150 ms ramps
g=np.zeros(len(x))
def ride(t0,t1,db,r=0.15):
    i0,i1,R=int(t0*SR),int(t1*SR),int(r*SR); s=np.full(i1-i0,db); c=0.5-0.5*np.cos(np.linspace(0,np.pi,R)); s[:R]*=c; s[-R:]*=c[::-1]; g[i0:i1]+=s
ride(21.53,25.70,2.75); ride(116.79,122.03,1.5); ride(529.5,539.77,1.5)
x=(x*10**(g/20)).astype(np.float32)
sf.write('v2/v-pol.wav',x,SR,subtype='FLOAT')
spans=[(s['na'],s['nb']) for s in M if s['kind']=='stretch' and any(f'line {n}:' in s['note'] for n in (5,10,11,12))]
en='+'.join(f"between(t,{a:.2f},{b:.2f})" for a,b in spans)
subprocess.run(['ffmpeg','-v','error','-y','-i','v2/v-pol.wav','-af',f"equalizer=f=600:t=q:w=0.9:g=1.5:enable='{en}',alimiter=limit=-1.5dB:level=false",'-c:a','pcm_s24le','v2/voice-stem-final.wav'],check=True)
print('spans', [(round(a,1),round(b,1)) for a,b in spans])

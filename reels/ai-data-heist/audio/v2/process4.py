# Voice v4 chain = process3 (breath, chain A, emphasis/rides, C) + polish, with every time mapped old->v3->v4.
import json, subprocess, numpy as np, soundfile as sf
SR=48000
M3=json.load(open('v2/map3.json'))['segments']; F=json.load(open('v2/f34.json'))['points']
T=json.load(open('../video/src/timeline.json')); LN={l['id']:l for l in T['lines']}
def f(t):
    for (a0,b0),(a1,b1) in zip(F,F[1:]):
        if a0<=t<=a1: return b0+(t-a0)*((b1-b0)/(a1-a0) if a1>a0 else 0)
    return t
def o2n3(t):
    for s in M3:
        if s['oa']<=t<=s['ob'] and s['kind'] not in ('hold','cut'):
            return s['na'] if s['ob']==s['oa'] else s['na']+(t-s['oa'])*(s['nb']-s['na'])/(s['ob']-s['oa'])
    return t
o2n4=lambda t: f(o2n3(t))
run=lambda c: subprocess.run(c,shell=True,check=True)
run('uv run --python 3.12 --with praat-parselmouth --with numpy python v2/breath.py v2/voice-v4-raw.wav v2/v4-br.wav -18 2>/dev/null')
run('''ffmpeg -v error -y -i v2/v4-br.wav -filter_complex "[0:a]highpass=f=75:poles=2,afftdn=nr=6:nf=-72:tn=1,atrim=start_sample=1200,asetpts=N/SR/TB,apad=pad_len=1200,equalizer=f=280:t=q:w=1.1:g=-3.5,lowshelf=f=120:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-18dB:ratio=2:attack=15:release=200:knee=6:detection=rms:makeup=1,acrossover=split=5500:order=4th[lo][hi];[hi]acompressor=threshold=-40dB:ratio=4:attack=1:release=50:knee=3:detection=peak[hid];[lo][hid]amix=inputs=2:normalize=0[o]" -map "[o]" -c:a pcm_f32le v2/v4-pre.wav''')
y,_=sf.read('v2/v4-pre.wav',dtype='float32'); g=np.zeros(len(y))
def ramp(a,b,db,r):
    ia,ib,R=int(a*SR),int(b*SR),int(r*SR); s=np.full(ib-ia,db,dtype=float)
    if R>0 and len(s)>2*R: c=0.5-0.5*np.cos(np.linspace(0,np.pi,R)); s[:R]*=c; s[-R:]*=c[::-1]
    g[ia:ib]+=s
REPL=[(s['oa'],s['ob']) for s in M3 if s['kind']=='stretch']
for a,b,db in [(23.48,23.80,2.0),(81.93,82.17,1.5),(268.99,269.29,1.5),(300.20,300.48,1.5),(498.18,498.52,2.0),(526.88,527.12,2.0),(550.18,550.56,1.5)]:
    if any(oa<=a<=ob for oa,ob in REPL): continue
    ramp(o2n4(a)-0.02,o2n4(b)+0.02,db,0.025)
for lid in ['r03-01','r04-01','r05-01','r06-01']: ramp(o2n4(LN[lid]['s'])-0.05,o2n4(LN[lid]['e'])+0.1,1.0,0.15)
for lid in ['r05-06','r05-14','r06-08','r06-12']: ramp(o2n4(LN[lid]['s'])-0.05,o2n4(LN[lid]['e'])+0.1,-1.0,0.15)
# polish (QC round 2), v3 times -> v4
for a,b,db in [(21.53,25.70,2.75),(116.79,122.03,1.5),(529.5,539.77,1.5)]: ramp(f(a),f(b),db,0.15)
y=(y*10**(g/20)).astype(np.float32)
# stray "s" in line 9 (v3 367.30-368.70) -> room tone
a,b=int(f(367.30)*SR),int(f(368.70)*SR); w=int(0.5*SR)
qa=int(f(360.0)*SR); best=min(range(qa,qa+int(25*SR)-w,int(0.05*SR)),key=lambda i: float(np.mean(y[i:i+w]**2)))
fill=np.tile(y[best:best+w],(b-a)//w+2)[:b-a]; k=int(0.02*SR)
fill[:k]=y[a:a+k]*np.linspace(1,0,k)+fill[:k]*np.linspace(0,1,k); fill[-k:]=fill[-k:]*np.linspace(1,0,k)+y[b-k:b]*np.linspace(0,1,k); y[a:b]=fill
sf.write('v2/v4-emph.wav',y,SR,subtype='FLOAT')
spans=[(f(s['na']),f(s['nb'])) for s in M3 if s['kind']=='stretch' and any(f'line {n}:' in s['note'] for n in (5,10,11,12))]
en='+'.join(f"between(t,{a:.2f},{b:.2f})" for a,b in spans)
run(f"""ffmpeg -v error -y -i v2/v4-emph.wav -af "volume=11dB,equalizer=f=600:t=q:w=0.9:g=1.5:enable='{en}',alimiter=limit=-1.5dB:attack=3:release=60:level=false:latency=true" -c:a pcm_s24le v2/voice-stem-v4.wav""")
o=subprocess.run(['ffmpeg','-i','v2/voice-stem-v4.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
print([l.strip() for l in o.splitlines() if l.strip().startswith(('I:','LRA:'))][-2:])

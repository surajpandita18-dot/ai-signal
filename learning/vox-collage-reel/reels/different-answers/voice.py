import numpy as np, soundfile as sf, json, sys
from kokoro_onnx import Kokoro
import os; d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
names=['af_heart','am_michael','bf_emma','am_fenrir','af_bella','bm_george']
np.savez(d+'kmodel/voices.bin',**{n:np.fromfile(d+f'kmodel/{n}.bin',dtype=np.float32).reshape(510,1,256) for n in names})
k=Kokoro(d+'kmodel/model_fp16.onnx',d+'kmodel/voices.bin.npz')
voice=sys.argv[1] if len(sys.argv)>1 else 'af_heart'
lines=["Ask AI the same question twice.","You will get two different answers.","It's not broken. It's rolling dice.","AI writes one word at a time.","For each word, it has a shortlist, with odds.","Goa: forty percent. Paris: thirty. Japan: twenty.","Then it rolls loaded dice.","Usually the favourite wins. Sometimes, it doesn't.","Why on purpose? Always picking the favourite sounds robotic.","So here's the trick. For facts, ask twice.","If the answers don't match, don't trust either."]
gaps=[.3,.5,.6,.35,.3,.45,.35,.55,.6,.35,0]
out=[];t=.35;segs=[];sr=24000
out.append(np.zeros(int(sr*t),dtype=np.float32))
for ln,g in zip(lines,gaps):
    import re
    parts=[x for x in re.split(r'(?<=[.?!])\s+',ln) if x]
    chunks=[]
    for ptxt in parts:
        a,sr=k.create(ptxt,voice=voice,speed=1.0,lang='en-us')
        if len(a)==0: a,sr=k.create(ptxt.replace(',',':'),voice=voice,speed=1.0,lang='en-us')
        if len(a)==0: raise SystemExit('silent: '+ptxt)
        nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-200):nz[-1]+800]
        chunks+= [a,np.zeros(int(sr*.14),dtype=np.float32)]
    a=np.concatenate(chunks[:-1])
    segs.append([round(t,3),round(t+len(a)/sr,3),ln]); out.append(a); t+=len(a)/sr
    out.append(np.zeros(int(sr*g),dtype=np.float32)); t+=g
sf.write(d+f'vo3_{voice}.wav',np.concatenate(out),sr)
json.dump(segs,open(d+f'segs3_{voice}.json','w'),indent=0)
print(voice,round(t,2)); [print(s) for s in segs]

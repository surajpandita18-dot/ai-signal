import numpy as np, soundfile as sf, json, sys
from kokoro_onnx import Kokoro
import os; d=os.path.dirname(os.path.abspath(__file__))+'/'
names=['af_heart','am_michael','bf_emma','am_fenrir','af_bella','bm_george']
np.savez(d+'kmodel/voices.bin',**{n:np.fromfile(d+f'kmodel/{n}.bin',dtype=np.float32).reshape(510,1,256) for n in names})
k=Kokoro(d+'kmodel/model_fp16.onnx',d+'kmodel/voices.bin.npz')
voice=sys.argv[1] if len(sys.argv)>1 else 'af_heart'
lines=["Ask an AI your friend's birthday.","It answers. Totally confident.","And totally wrong.","Why?","Because it never looked anything up.","It's playing a giant game of autocomplete.","Which word usually comes next?","Facts it has seen a thousand times? It nails them.","A fact it saw once?","It guesses. In exactly the same confident voice.","That's a hallucination.","So when it matters, ask: what's your source?"]
gaps=[.25,.35,.55,.3,.5,.3,.55,.5,.3,.6,.7,.0]
out=[];t=.35;segs=[];sr=24000
out.append(np.zeros(int(sr*t),dtype=np.float32))
for ln,g in zip(lines,gaps):
    a,sr=k.create(ln,voice=voice,speed=1.0,lang='en-us')
    # trim silence
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-200):nz[-1]+800]
    segs.append([round(t,3),round(t+len(a)/sr,3),ln]); out.append(a); t+=len(a)/sr
    out.append(np.zeros(int(sr*g),dtype=np.float32)); t+=g
sf.write(d+f'vo_{voice}.wav',np.concatenate(out),sr)
json.dump(segs,open(d+f'segs_{voice}.json','w'),indent=0)
print(voice,round(t,2)); [print(s) for s in segs]

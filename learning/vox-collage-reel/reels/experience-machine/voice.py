import numpy as np, soundfile as sf, json, sys
from kokoro_onnx import Kokoro
import os; d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
names=['af_heart','am_michael','bf_emma','am_fenrir','af_bella','bm_george']
np.savez(d+'kmodel/voices.bin',**{n:np.fromfile(d+f'kmodel/{n}.bin',dtype=np.float32).reshape(510,1,256) for n in names})
k=Kokoro(d+'kmodel/model_fp16.onnx',d+'kmodel/voices.bin.npz')
FIX=[('nˈɑːzɪk','nˈoʊzɪk'),('lˈɛt ɪt lˈaɪv','lˈɛt ɪt lˈɪv')]
voice=sys.argv[1] if len(sys.argv)>1 else 'af_heart'
lines=['In 1974, a philosopher named Robert Nozick asked a strange question.', 'Imagine a machine that gives you any life you want.', "You would feel like you're writing a great novel. Falling in love. Winning.", 'None of it would be real. But you would never know.', 'Would you plug in?', "Nozick bet you wouldn't.", "Because we don't just want to feel things. We want to actually do them.", 'Today, AI can write your speech. Your poem. Your birthday message.', 'It might even be better than yours.', 'But your mother never kept your cards because they were good.', 'She kept them because you made them.', "Use the machine. Just do not let it live for you."]
gaps=[0.6, 0.5, 0.6, 0.8, 0.9, 0.5, 1.0, 0.5, 0.9, 0.4, 1.1, 0]
out=[];t=.35;segs=[];sr=24000
out.append(np.zeros(int(sr*t),dtype=np.float32))
for ln,g in zip(lines,gaps):
    import re
    parts=[x for x in re.split(r'(?<=[.?!])\s+',ln) if x]
    chunks=[]
    for ptxt in parts:
        ph=k.tokenizer.phonemize(ptxt,'en-us')
        for bad,good in FIX:ph=ph.replace(bad,good)
        a,sr=k.create(ph,voice=voice,speed=0.92,lang='en-us',is_phonemes=True)
        if len(a)==0: a,sr=k.create(ptxt.replace(',',':'),voice=voice,speed=0.92,lang='en-us')
        if len(a)==0: raise SystemExit('silent: '+ptxt)
        nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-200):nz[-1]+800]
        chunks+= [a,np.zeros(int(sr*.14),dtype=np.float32)]
    a=np.concatenate(chunks[:-1])
    segs.append([round(t,3),round(t+len(a)/sr,3),ln]); out.append(a); t+=len(a)/sr
    out.append(np.zeros(int(sr*g),dtype=np.float32)); t+=g
sf.write(d+f'vo4_{voice}.wav',np.concatenate(out),sr)
json.dump(segs,open(d+f'segs4_{voice}.json','w'),indent=0)
print(voice,round(t,2)); [print(s) for s in segs]

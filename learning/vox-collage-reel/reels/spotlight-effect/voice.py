import numpy as np, soundfile as sf, json, sys
from kokoro_onnx import Kokoro
import os; d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
names=['am_fenrir']
np.savez(d+'kmodel/voices.bin',**{n:np.fromfile(d+f'kmodel/{n}.bin',dtype=np.float32).reshape(510,1,256) for n in names})
k=Kokoro(d+'kmodel/model.onnx',d+'kmodel/voices.bin.npz')
FIX=[('dʒaɪlˈoʊvɪtʃ','ɡˈɪləvɪtʃ')]
voice=sys.argv[1] if len(sys.argv)>1 else 'am_fenrir'
lines=["You think everyone noticed. They didn't.", 'At Cornell University, psychologist Thomas Gilovich asked students to do something mortifying.', "Walk into a room of classmates, wearing a T-shirt with a singer's face on it. A singer they found deeply uncool.", 'Then he asked them: how many people noticed the shirt?', 'They guessed about half the room.', 'The real answer? About a quarter.', 'Half of what they feared.', 'Psychologists call this the spotlight effect.', "You are the main character in your own life. So you assume you are the main character in everyone else's too.", 'But everyone else is busy worrying about their own T-shirt.', 'Think of your brain as an AI trained on one person’s data: yours.', 'Of course it predicts that everyone is watching you.', 'So wear the shirt. Ask the question. Post the video.', 'And send this to the friend who overthinks everything.']
gaps=[0.7, 0.4, 0.6, 0.6, 0.5, 0.4, 0.8, 0.8, 0.5, 0.7, 0.4, 0.9, 0.6, 0]
out=[];t=.35;segs=[];sr=24000
out.append(np.zeros(int(sr*t),dtype=np.float32))
for ln,g in zip(lines,gaps):
    import re
    parts=[x for x in re.split(r'(?<=[.?!])\s+',ln) if x]
    chunks=[]
    for ptxt in parts:
        ph=k.tokenizer.phonemize(ptxt,'en-us')
        for bad,good in FIX:ph=ph.replace(bad,good)
        a,sr=k.create(ph,voice=voice,speed=0.95,lang='en-us',is_phonemes=True)
        if len(a)==0: a,sr=k.create(ptxt.replace(',',':'),voice=voice,speed=0.95,lang='en-us')
        if len(a)==0: raise SystemExit('silent: '+ptxt)
        nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-200):nz[-1]+800]
        chunks+= [a,np.zeros(int(sr*.14),dtype=np.float32)]
    a=np.concatenate(chunks[:-1])
    segs.append([round(t,3),round(t+len(a)/sr,3),ln]); out.append(a); t+=len(a)/sr
    out.append(np.zeros(int(sr*g),dtype=np.float32)); t+=g
sf.write(d+f'r5/vo_{voice}.wav',np.concatenate(out),sr)
json.dump(segs,open(d+f'r5/segs_{voice}.json','w'),indent=0)
print(voice,round(t,2)); [print(s) for s in segs]

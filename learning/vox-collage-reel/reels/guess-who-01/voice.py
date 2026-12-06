import numpy as np, soundfile as sf, json, sys
from kokoro_onnx import Kokoro
import os; d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
names=['am_fenrir']
np.savez(d+'kmodel/voices.bin',**{n:np.fromfile(d+f'kmodel/{n}.bin',dtype=np.float32).reshape(510,1,256) for n in names})
k=Kokoro(d+'kmodel/model.onnx',d+'kmodel/voices.bin.npz')
FIX=[]
voice=sys.argv[1] if len(sys.argv)>1 else 'am_fenrir'
lines=['She landed in America at fifteen, barely speaking English.', 'Her mother worked as a cashier. She worked in Chinese restaurants after school.', 'She won a scholarship to one of the best universities in the world. Physics.', "But her parents had just opened a dry-cleaning shop, and their English wasn't enough to run it.", 'So every weekend, she went home and ran the counter. For years.', 'Later, one question took over her life: how do children learn to see?', 'A child sees millions of things before age three. Computers back then learned from a few thousand pictures.', "The problem wasn't the algorithm, she thought. It was the data.", 'So she set out to label the visible world. Millions of images, sorted by tens of thousands of strangers online, a few cents a task.', 'Grants got rejected. At her first big conference, it was a poster in a corner. She kept going.', 'She turned it into a yearly contest. In twenty twelve, one team used an unfashionable idea: neural networks, trained on her data.', 'Their error rate: fifteen percent. The next best: twenty-six. The field changed direction almost overnight.', "From a dry cleaner's counter to giving AI its eyes.", 'Who is she? Guess in the comments.']
gaps=[0.6, 0.6, 0.7, 0.4, 0.9, 0.6, 0.5, 0.8, 0.7, 0.8, 0.6, 0.9, 0.6, 0]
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
sf.write(d+f'r6/vo_{voice}.wav',np.concatenate(out),sr)
json.dump(segs,open(d+f'r6/segs_{voice}.json','w'),indent=0)
print(voice,round(t,2)); [print(s) for s in segs]

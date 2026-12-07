# Verbatim pass: a disfluent initial prompt makes Whisper keep stumbles, false starts and repeats.
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
raw=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
au=np.frombuffer(raw,np.int16).astype(np.float32)/32768
m=WhisperModel('medium.en',device='cpu',compute_type='int8')
P="Umm, so, so the the, uh, I- I mean, like, the Common Cr- Common Crawl, you know, it it was, hmm, Lapine, LAION."
segs,_=m.transcribe(au,language='en',word_timestamps=True,initial_prompt=P,condition_on_previous_text=False,vad_filter=False,beam_size=5,temperature=0)
out=[]
for s in segs:
    print(f'[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}',flush=True)
    out+=[{'w':w.word.strip(),'s':round(w.start,3),'e':round(w.end,3),'p':round(w.probability,2)} for w in s.words]
json.dump(out,open(sys.argv[2],'w'),indent=0)

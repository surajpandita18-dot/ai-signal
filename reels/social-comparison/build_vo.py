import json,re,difflib,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
L=json.load(open('lines.json')); m=WhisperModel('small.en',device='cpu',compute_type='int8')
COMMA,SENT=0.14,0.28; n=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
out=[];T=[];t=0;worst=[]
for i,(s,p) in enumerate(L):
    x,sr=sf.read(f'l_{i:02d}.wav'); x=x.astype(np.float32)
    nz=np.where(np.abs(x)>np.abs(x).max()*0.04)[0]; x=x[max(0,nz[0]-int(.02*sr)):nz[-1]+int(.07*sr)]
    W=[w for sg in m.transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),word_timestamps=True,beam_size=5)[0] for w in sg.words]
    toks=s.split(); a=[n(w) for w in toks]; b=[n(w.word) for w in W]
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False); st=[None]*len(toks); en=[None]*len(toks)
    for bl in sm.get_matching_blocks():
        for k in range(bl.size): st[bl.a+k]=W[bl.b+k].start; en[bl.a+k]=W[bl.b+k].end
    worst.append((round(sm.ratio(),2),i))
    dur=len(x)/sr; known=[k for k in range(len(toks)) if st[k] is not None]
    for k in range(len(toks)):  # interpolate unmatched
        if st[k] is None:
            lo=max([j for j in known if j<k],default=None); hi=min([j for j in known if j>k],default=None)
            t0=en[lo] if lo is not None else 0.0; t1=st[hi] if hi is not None else dur
            gl=[j for j in range(len(toks)) if st[j] is None and (lo is None or j>lo) and (hi is None or j<hi)]
            q=gl.index(k); w=(t1-t0)/len(gl); st[k]=t0+q*w; en[k]=t0+(q+1)*w
    cuts=[]
    for k in range(len(toks)-1):
        pz=SENT if toks[k][-1] in '.?!' else COMMA if toks[k][-1] in ',;:' else 0
        if not pz: continue
        lo=int(max(en[k]-.03,0)*sr); hi=min(max(int((st[k+1]+.03)*sr),lo+int(.04*sr)),len(x)-1); win=int(.01*sr)
        best=min(range(lo,max(lo+1,hi-win),win//2),key=lambda q:np.sqrt(np.mean(x[q:q+win]**2)))
        cuts.append((best+win//2,pz,k))
    segs=[];prev=0;shift=[0.0]*len(toks);f=int(.008*sr)
    for c,pz,k in cuts:
        seg=x[prev:c].copy(); seg[-f:]*=np.linspace(1,0,f)
        if prev: seg[:f]*=np.linspace(0,1,f)
        segs+=[seg,np.zeros(int(pz*sr),np.float32)]; prev=c
        for j in range(k+1,len(toks)): shift[j]+=pz
    seg=x[prev:].copy()
    if prev: seg[:f]*=np.linspace(0,1,f)
    segs.append(seg); y=np.concatenate(segs)
    for k,w in enumerate(toks): T.append({'w':w,'s':round(t+st[k]+shift[k],3),'e':round(t+en[k]+shift[k],3),'l':i})
    out+=[y,np.zeros(int(p*0.8*sr),np.float32)]; t+=len(y)/sr+p
y=np.concatenate(out); y=y/np.abs(y).max()*0.9; sf.write('vo.wav',y,sr); json.dump(T,open('tok.json','w'))
print('total',round(len(y)/sr,1),'tokens',len(T),'wpm',round(len(T)/(len(y)/sr)*60)); print('worst match',sorted(worst)[:4])

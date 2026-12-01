import json, re, difflib, subprocess, numpy as np, parselmouth
W=json.load(open('rerecord-words.json'))
n=lambda x: re.sub(r'[^a-z0-9]','',x.lower())
SCRIPT={
 1:"In September 2022, an artist uploaded a photo of her own face to a website. It searched one of the biggest image collections ever built for AI. And it found two photos she knew very well.",
 2:"Medical photos. Taken by her doctor. Meant for her medical file. Nobody else.",
 3:"It sounds like a heist. But nobody broke a window. Nobody cracked a safe. And when courts finally looked at how AI gets trained… they couldn't agree.",
 4:"So what exactly was taken? From whom? And what does it mean if you live in India? I dug into the court cases. Here's what I found.",
 5:"Nobody asked her. Nobody told her. And it's not clear anyone in this chain broke a law. Hold on to that sentence. It keeps coming back.",
 6:"Impossible. Not hard. Not expensive. Impossible.",
 7:"Read that again. According to that judge, the training was legal. The pirate library wasn't. I read that part twice.",
 8:"And Lapine? No lawsuit that I could find. No settlement. Authors and publishers got about three thousand dollars a book. She got nothing.",
 9:"Lapine's photos were public by accident. Most of ours are public on purpose. So let's talk about you.",
 10:"Same app. Same photos. Different rights, depending on where you live.",
 11:"The door was open. Nobody put up a sign. On the internet, silence is starting to look a lot like yes.",
 12:"This video is public. The words you're hearing right now… could already be on their way into the next model. Nobody broke a window. Nobody cracked a safe. The door was just… open.",
}
# rough windows from the transcript (seconds in rerecord-raw)
CAND={1:[(1.6,12.6),(217.5,234.0)],2:[(12.6,20.5),(234.6,243.15),(243.15,250.9)],3:[(20.5,39.6),(251.4,272.5)],
 4:[(40.7,53.3),(272.7,284.8)],5:[(56.2,69.8),(72.1,82.9),(286.9,299.0)],6:[(83.8,90.0),(300.4,306.5)],
 7:[(90.9,102.3),(306.5,318.5)],8:[(108.7,120.4),(326.6,337.2)],9:[(121.5,131.4),(132.0,140.6),(141.1,149.2),(338.1,346.3)],
 10:[(150.2,156.9),(348.4,355.6)],11:[(167.4,176.8),(177.3,186.7),(357.4,366.8)],12:[(198.0,215.2),(368.4,382.9)]}
snd=parselmouth.Sound('rerecord-raw.m4a') if False else None
subprocess.run(['ffmpeg','-v','error','-y','-i','rerecord-raw.m4a','-ac','1','-ar','16000','rr16.wav'],check=True)
snd=parselmouth.Sound('rr16.wav')
def st(f): return 12*np.log2(f/100.0)
res={}
for L,cands in CAND.items():
    target=[n(x) for x in SCRIPT[L].split() if n(x)]
    for (a,b) in cands:
        ws=[w for w in W if a<=w['s']<b]
        # drop "line N" markers
        ws=[w for i,w in enumerate(ws) if not (n(w['w'])=='line' or (i>0 and n(ws[i-1]['w'])=='line'))]
        # keep last occurrence if the take restarts: align and take the window best matching the target
        toks=[n(w['w']) for w in ws]
        best=None
        for i in range(len(toks)):
            sm=difflib.SequenceMatcher(None,target,toks[i:],autojunk=False)
            r=sm.ratio()
            if best is None or r>best[0]+0.02: best=(r,i)
        r,i=best; ws=ws[i:]
        sm=difflib.SequenceMatcher(None,target,[n(w['w']) for w in ws],autojunk=False)
        last=max(bl.b+bl.size for bl in sm.get_matching_blocks() if bl.size) if ws else 0
        ws=ws[:last]
        s0=ws[0]['s']-0.08; e0=ws[-1]['e']+0.2
        seg=snd.extract_part(s0,e0); p=seg.to_pitch(time_step=0.01,pitch_floor=70,pitch_ceiling=350)
        f=p.selected_array['frequency']; f=f[f>0]; s=st(f)
        rng=float(np.percentile(s,95)-np.percentile(s,5)) if len(s) else 0
        # ending fall: last voiced 300ms vs the line median
        tail=s[-30:] if len(s)>30 else s
        fall=float(np.median(s)-np.median(tail[-10:])) if len(s) else 0
        conf=float(np.mean([w['p'] for w in ws]))
        dur=e0-s0; rate=len(ws)/dur
        miss=[x for x in difflib.ndiff(target,[n(w['w']) for w in ws]) if x[0] in '+-']
        score=60*sm.ratio()+15*conf+1.5*min(rng,12)+2*max(min(fall,5),0)
        res.setdefault(L,[]).append(dict(a=round(s0,2),b=round(e0,2),match=round(sm.ratio(),2),conf=round(conf,2),range=round(rng,1),fall=round(fall,1),rate=round(rate,2),dur=round(dur,2),diff=' '.join(miss)[:90],score=round(score,1)))
for L in res:
    print(f"Line {L}")
    for c in sorted(res[L],key=lambda c:-c['score']): print('  ',c)
json.dump(res,open('takes.json','w'),indent=1)

# Voice casting: same 3 lines, 5 voices. Pacing per sentence: (text, speed, pause_after_s).
import sys, numpy as np, soundfile as sf, torch
LINES = {
 'suspense': [("It sounds like a heist.",0.92,0.55),("But nobody broke a window.",0.88,0.45),("Nobody cracked a safe.",0.85,0.9)],
 'facts':    [("A nonprofit called Common Crawl has been copying the open web since 2008.",1.06,0.3),("More than three hundred billion pages.",1.04,0.25),("Free to download.",1.0,0.8)],
 'emotion':  [("Nobody asked her.",0.9,0.5),("Nobody told her.",0.88,0.6),("And it's not clear anyone in this chain broke a law.",0.93,0.9)],
}
SR=24000
def cat(parts): return np.concatenate([np.concatenate([a,np.zeros(int(p*SR),np.float32)]) for a,p in parts])
which=sys.argv[1]
if which=='kokoro':
    from kokoro import KPipeline
    for lang,voices in (('b',['bm_george']),('a',['am_michael','af_heart'])):
        pipe=KPipeline(lang_code=lang)
        for v in voices:
            for k,L in LINES.items():
                parts=[]
                for t,sp,p in L:
                    a=np.concatenate([np.asarray(r.audio) for r in pipe(t,voice=v,speed=sp)]).astype(np.float32); parts.append((a,p))
                sf.write(f'cast/{v}_{k}.wav',cat(parts),SR); print(v,k)
else:
    from chatterbox.tts import ChatterboxTTS
    m=ChatterboxTTS.from_pretrained(device='mps')
    for name,ref in (('cb_default',None),('cb_suraj','cast/ref-suraj.wav')):
        for k,L in LINES.items():
            parts=[]
            for t,sp,p in L:
                ex=0.7 if k!='facts' else 0.5; cfg=0.35 if k!='facts' else 0.5   # lower cfg = slower, more deliberate
                w=m.generate(t,audio_prompt_path=ref,exaggeration=ex,cfg_weight=cfg) if ref else m.generate(t,exaggeration=ex,cfg_weight=cfg)
                parts.append((w.squeeze(0).cpu().numpy().astype(np.float32),p))
            sf.write(f'cast/{name}_{k}.wav',cat([(np.interp(np.arange(0,len(a),m.sr/SR),np.arange(len(a)),a).astype(np.float32),p) for a,p in parts]),SR); print(name,k)

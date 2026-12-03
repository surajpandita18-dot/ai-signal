# QC every generated chunk: Whisper transcript vs the script, speaking rate, trailing junk.
# usage: uv run --python 3.12 --with faster-whisper --with numpy python qc.py
import json, glob, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
P = json.load(open('plan.json'))
import os
m = WhisperModel('medium.en', device=os.environ.get('WDEV','cpu'), compute_type=os.environ.get('WCT','int8'))
ONES = {'0':'zero','1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine'}
def norm(s):
    s = s.lower().replace('’', "'").replace('-', ' ')
    s = re.sub(r'\b(\w) (?=\w\b)', r'\1', s)          # "a n i" -> "ani"
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    return [w for w in s.split() if w]
def score(ref_variants, hyp):
    h = norm(hyp)
    return max(difflib.SequenceMatcher(None, norm(r), h, autojunk=False).ratio() for r in ref_variants)
try: Q = json.load(open('qc.json'))
except FileNotFoundError: Q = {}
JOBS = [(f"{p['id']}_{k}", f"lines/{p['id']}_{k}_t*.wav", c) for p in P for k, c in enumerate(p['chunks'])]
IT = ["I'm Suraj Pandita, an AI product manager.", "On ThinkSafari, I dig into how AI actually works,", "and who it affects.", "This one starts with a photo."]
JOBS += [(f'intro_{k}', f'intro/i{k}_t*.wav', dict(say=t.replace('ThinkSafari', 'Think Safari'), text=t)) for k, t in enumerate(IT)]
for key, pat, c in JOBS:
        for f in sorted(glob.glob(pat)):
            if f in Q: continue
            au = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout, np.int16).astype(np.float32)/32768
            segs, _ = m.transcribe(au, language='en', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
            segs = list(segs); words = [dict(w=w.word.strip(), s=w.start, e=w.end, p=w.probability) for s in segs for w in s.words]
            hyp = ' '.join(w['w'] for w in words)
            acc = score([c['say'], c['text']], hyp)
            dur = len(au)/16000; sp = (words[0]['s'], words[-1]['e']) if words else (0, dur)
            wps = len(norm(c['say'])) / max(0.3, sp[1]-sp[0])
            tail = dur - sp[1]
            # trailing energy after the last word = possible babble
            t_au = au[int(sp[1]*16000)+1600:]
            tail_db = 10*np.log10(np.mean(t_au**2)+1e-12) if len(t_au) > 1600 else -99
            Q[f] = dict(key=key, acc=round(acc,3), wps=round(wps,2), dur=round(dur,2), speech=[round(sp[0],2), round(sp[1],2)],
                        tail_db=round(float(tail_db),1), hyp=hyp, words=words)
            if len(Q) % 10 == 0: json.dump(Q, open('qc.json','w'))
            print(f"{key} {f[-7:-4]} acc {acc:.2f} wps {wps:.1f} tail {tail_db:.0f}dB  {hyp[:70] if acc<0.92 else ''}", flush=True)
json.dump(Q, open('qc.json','w'))
bad = {}
for f, q in Q.items():
    ok = q['acc'] >= 0.92 and 1.6 <= q['wps'] <= 6.0 and q['tail_db'] < -25
    best = bad.get(q['key'])
    bad.setdefault(q['key'], [])
    bad[q['key']].append((ok, q['acc'], f))
fails = [k for k, v in bad.items() if not any(o for o, _, _ in v)]
print('chunks', len(bad), 'failing', len(fails)); print(' '.join(fails))
open('fails.txt','w').write(' '.join(fails))

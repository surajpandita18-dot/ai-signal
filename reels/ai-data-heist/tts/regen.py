# one model load, many takes: python regen.py "<keys for takes 0-2>" "<keys for takes 3-4>"
import sys, os, zlib, json, numpy as np, soundfile as sf, torch
from chatterbox.tts import ChatterboxTTS
P = json.load(open('plan.json')); C = {f"{p['id']}_{k}": (p, c) for p in P for k, c in enumerate(p['chunks'])}
jobs = [(k, t) for k in sys.argv[1].split() for t in (0, 1, 2)] + [(k, t) for k in sys.argv[2].split() for t in (3, 4)]
m = ChatterboxTTS.from_pretrained(device='mps')
for n, (key, take) in enumerate(jobs):
    out = f'lines/{key}_t{take}.wav'
    if os.path.exists(out) or key not in C: continue
    p, c = C[key]
    torch.manual_seed(zlib.crc32(key.encode()) + 1000 * take)
    ex = min(0.85, p['ex'] + (0.05 if len(c['say'].split()) <= 5 and p['mood'] in 'SEP' else 0))
    w = m.generate(c['say'], exaggeration=ex, cfg_weight=p['cfg'], temperature=0.8 if take < 3 else 0.7)
    a = w.squeeze(0).cpu().numpy().astype(np.float32); sf.write(out, a, m.sr); del w; torch.mps.empty_cache()
    print(f'{n+1}/{len(jobs)} {key} t{take} {len(a)/m.sr:.1f}s', flush=True)

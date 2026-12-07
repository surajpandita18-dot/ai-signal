# Generate every chunk of plan.json with Chatterbox (default voice = voice D).
# usage: python gen.py [take] [id_chunk ...]   (no ids = all chunks that have no take yet)
import sys, os, json, zlib, time, numpy as np, soundfile as sf, torch
from chatterbox.tts import ChatterboxTTS
P = json.load(open('plan.json'))
take = int(sys.argv[1]) if len(sys.argv) > 1 else 0
only = set(sys.argv[2:])
os.makedirs('lines', exist_ok=True)
m = ChatterboxTTS.from_pretrained(device='mps')
t0 = time.time(); n = 0
for p in P:
    for k, c in enumerate(p['chunks']):
        key = f"{p['id']}_{k}"
        out = f'lines/{key}_t{take}.wav'
        if only and key not in only: continue
        if not only and os.path.exists(out): continue
        torch.manual_seed(zlib.crc32(key.encode()) + 1000 * take)
        # a quote or a fact chunk inside an emotional line keeps the line's mood; short punches get a little more push
        ex = min(0.85, p['ex'] + (0.05 if len(c['say'].split()) <= 5 and p['mood'] in 'SEP' else 0))
        w = m.generate(c['say'], exaggeration=ex, cfg_weight=p['cfg'], temperature=0.75 if take else 0.8)
        a = w.squeeze(0).cpu().numpy().astype(np.float32); sf.write(out, a, m.sr); del w; torch.mps.empty_cache()
        n += 1
        print(f"{key} t{take} {len(a)/m.sr:.1f}s  [{n} done, {time.time()-t0:.0f}s]", flush=True)
print('done', n)

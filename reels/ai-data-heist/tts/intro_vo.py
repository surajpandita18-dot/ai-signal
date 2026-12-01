# Brand intro narration (voice D), 3 takes per chunk; QC picks the best later via qc.py-style scoring in assemble.
import os, zlib, numpy as np, soundfile as sf, torch
from chatterbox.tts import ChatterboxTTS
CHUNKS = [  # text spoken, exaggeration, cfg
 ("I'm Suraj Pandita, an AI product manager.", 0.55, 0.40),
 ("On Think Safari, I dig into how AI actually works,", 0.55, 0.40),
 ("and who it affects.", 0.65, 0.32),
 ("This one starts with a photo.", 0.70, 0.30),
]
os.makedirs('intro', exist_ok=True)
m = ChatterboxTTS.from_pretrained(device='mps')
for k, (txt, ex, cfg) in enumerate(CHUNKS):
    for take in range(3):
        out = f'intro/i{k}_t{take}.wav'
        if os.path.exists(out): continue
        torch.manual_seed(zlib.crc32(f'intro{k}'.encode()) + 1000 * take)
        w = m.generate(txt, exaggeration=ex, cfg_weight=cfg, temperature=0.8)
        a = w.squeeze(0).cpu().numpy().astype(np.float32); sf.write(out, a, m.sr); del w; torch.mps.empty_cache()
        print(out, round(len(a) / m.sr, 2), flush=True)

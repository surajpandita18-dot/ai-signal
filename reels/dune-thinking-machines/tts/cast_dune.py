# Voice casting test for the Dune video: the same 4 lines in Suraj's cloned voice
# from two reference clips (A = Blueprint reel, 1 = Cross Road 8), plus Chatterbox's default voice.
#
# On the Mac, from reels/dune-thinking-machines/tts/:
#   1. Put the two reference clips in ../voice-ref/  (ref-suraj-A.wav, ref-suraj-1.wav)
#   2. python cast_dune.py
#   3. Listen to cast/*.wav and pick the one that sounds most like you and least like AI.
import os, numpy as np, soundfile as sf, torch
from chatterbox.tts import ChatterboxTTS

# (text, exaggeration, cfg_weight, pause after in seconds)
LINES = {
 'hook':    [("No computers. No phones. No A I.", 0.55, 0.40, 0.6),
             ("That's the world of Dune.", 0.55, 0.35, 0.9)],
 'facts':   [("Stanford's A I Index tracks the notable A I models each year.", 0.45, 0.50, 0.3),
             ("In twenty twenty-four, nearly nine in ten came from companies.", 0.45, 0.50, 0.8)],
 'quote':   [("Once men turned their thinking over to machines in the hope that this would set them free.", 0.45, 0.40, 0.4),
             ("But that only permitted other men with machines to enslave them.", 0.50, 0.35, 1.0)],
 'ending':  [("Because the commandment was never really about the machine.", 0.60, 0.30, 0.9),
             ("It was about the mind.", 0.65, 0.30, 1.5)],
}
REFS = {'suraj-A': '../voice-ref/ref-suraj-A.wav', 'suraj-1': '../voice-ref/ref-suraj-1.wav', 'default': None}

dev = 'mps' if torch.backends.mps.is_available() else 'cpu'
m = ChatterboxTTS.from_pretrained(device=dev)
os.makedirs('cast', exist_ok=True)
for name, ref in REFS.items():
    if ref and not os.path.exists(ref):
        print('missing', ref, '- skipping'); continue
    for key, lines in LINES.items():
        parts = []
        for i, (text, ex, cfg, pause) in enumerate(lines):
            torch.manual_seed(1000 + i)
            kw = dict(exaggeration=ex, cfg_weight=cfg, temperature=0.75)
            if ref: kw['audio_prompt_path'] = ref
            a = m.generate(text, **kw).squeeze(0).cpu().numpy().astype(np.float32)
            parts += [a, np.zeros(int(pause * m.sr), np.float32)]
        sf.write(f'cast/{name}_{key}.wav', np.concatenate(parts), m.sr)
        print('wrote', f'cast/{name}_{key}.wav', flush=True)
print('done: listen to cast/ and pick suraj-A, suraj-1 or default')

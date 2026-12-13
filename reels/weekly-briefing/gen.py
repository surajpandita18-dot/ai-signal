# TTS: one wav per line of lines.json (Chatterbox Turbo, fixed seed + reference voice for a consistent narrator)
import torch, torchaudio as ta, json, sys, os
from chatterbox.tts_turbo import ChatterboxTurboTTS
torch.set_num_threads(4); torch.manual_seed(7)
REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voice_ref.wav')
m = ChatterboxTurboTTS.from_pretrained(device='cpu'); m.prepare_conditionals(REF, norm_loudness=False)
L = json.load(open('lines.json')); only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None
for i, (s, p) in enumerate(L):
    if only and i not in only: continue
    w = m.generate(s); ta.save(f'l_{i:02d}.wav', w, m.sr); print(i, round(w.shape[-1] / m.sr, 2), flush=True)

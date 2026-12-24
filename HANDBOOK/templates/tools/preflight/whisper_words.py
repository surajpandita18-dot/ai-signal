"""Word timestamps for preflight.py. Runs inside uv (faster-whisper is in the uv cache, offline):
    uv run --offline --with faster-whisper python whisper_words.py <16k-mono.wav> <out.json> [model] [threads]
Writes [[start, end, word, probability], ...]. No initial_prompt, ever (it hides mis-hearings).
Audio goes in as a numpy array: faster-whisper's own decoder (PyAV) breaks with the cached av version."""
import json, sys, time, wave

import numpy as np
from faster_whisper import WhisperModel

wav, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "large-v3"
threads = int(sys.argv[4]) if len(sys.argv) > 4 else 8
t0 = time.time()
w = wave.open(wav)
a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
try:   # Apple GPU (ctranslate2's MPS backend): ~4x faster than 8 CPU threads on the M3
    m = WhisperModel(model, device="mps", compute_type="float16")
    dev = "mps"
except Exception:
    m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=threads)
    dev = "cpu"
segs, _ = m.transcribe(a, language="en", word_timestamps=True, beam_size=1,
                       condition_on_previous_text=False)
W = [[round(x.start, 3), round(x.end, 3), x.word, round(x.probability, 3)] for s in segs for x in (s.words or [])]
json.dump({"model": model, "device": dev, "seconds": round(time.time() - t0, 1), "words": W}, open(out, "w"))

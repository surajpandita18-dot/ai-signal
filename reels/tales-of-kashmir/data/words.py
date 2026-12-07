# Word timings of the cut voice (data/voice-edit.wav) -> data/words.json. Needs faster-whisper (Python <= 3.13).
import json, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'data/voice-edit.wav', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
m = WhisperModel(sys.argv[1] if len(sys.argv) > 1 else 'medium.en', device='cpu', compute_type='int8')
P = "I'm a Kashmiri Pandit. My family migrated from Kashmir, and I grew up in Jammu. Lal Ded. Lalla. 14th century."
segs, _ = m.transcribe(audio, language='en', word_timestamps=True, initial_prompt=P, condition_on_previous_text=False,
                       vad_filter=True, vad_parameters=dict(min_silence_duration_ms=250))
words = []
for s in segs:
    print(f'[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}', flush=True)
    words += [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3), 'p': round(w.probability, 2)} for w in s.words]
json.dump(words, open('data/words.json', 'w'), indent=0)

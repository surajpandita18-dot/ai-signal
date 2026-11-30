import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
raw = subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32)/32768
m = WhisperModel('medium.en', device='cpu', compute_type='int8')
P = "Lapine. LAION-5B. Have I Been Trained. Common Crawl. Epoch AI. Mira Murati. Sora. Books3. LibGen. Meta's LLaMA. Anthropic. Claude. Proof News. MrBeast. PewDiePie. Marques Brownlee. ANI. Delhi High Court. robots.txt. DPIIT. fair dealing. fair use."
segs, _ = m.transcribe(audio, language='en', word_timestamps=True, initial_prompt=P, condition_on_previous_text=False, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=300))
out=[]; lines=[]
for s in segs:
    line=f'[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}'
    print(line, flush=True); lines.append(line)
    out += [{'w': w.word.strip(), 's': round(w.start,3), 'e': round(w.end,3), 'p': round(w.probability,2)} for w in s.words]
json.dump(out, open(sys.argv[2],'w'), indent=0)
open(sys.argv[2].replace('.json','.txt'),'w').write('\n'.join(lines))

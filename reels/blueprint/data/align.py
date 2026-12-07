# Align a real voice recording to data/script.json and write data/timing.json.
# Usage: python data/align.py path/to/voice.m4a   (needs: pip install faster-whisper numpy; ffmpeg on PATH)
# Whisper gives word times for what was actually said; each script word takes the time of the matching
# spoken word. Script words with no match are spread evenly between their matched neighbours.
import json, re, subprocess, sys, difflib
import numpy as np
from faster_whisper import WhisperModel

voice = sys.argv[1]
lines = json.load(open('data/script.json'))

# script tokens, same parsing as estimate.py
words = []
for li, l in enumerate(lines):
    for ci, chunk in enumerate(l['text'].split('|')):
        for tok in chunk.split():
            style = 'n'
            m = re.match(r'^(["“]?)([*_])(.+)\2(["”.,?!:]*)$', tok)
            if m:
                style = 'b' if m.group(2) == '*' else 's'; tok = m.group(1) + m.group(3) + m.group(4)
            words.append({"w": tok, "line": li, "chunk": ci, "style": style})

raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voice, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
duration = len(audio) / 16000
prompt = ' '.join(re.sub(r'[*_|]', '', l['text']) for l in lines)
model = WhisperModel(sys.argv[2] if len(sys.argv) > 2 else 'small', device='cpu', compute_type='int8')
segs, _ = model.transcribe(audio, language='en', word_timestamps=True, initial_prompt=prompt[:800])
heard = [w for s in segs for w in s.words]

norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
sm = difflib.SequenceMatcher(None, [norm(w['w']) for w in words], [norm(h.word) for h in heard], autojunk=False)
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        words[a + k]['s'] = round(heard[b + k].start, 3); words[a + k]['e'] = round(heard[b + k].end, 3)
# fuzzy pass for near-misses inside unmatched gaps (e.g. "kholo" heard as "kolo")
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'replace':
        for i in range(i1, i2):
            best = max(range(j1, j2), key=lambda j: difflib.SequenceMatcher(None, norm(words[i]['w']), norm(heard[j].word)).ratio())
            if difflib.SequenceMatcher(None, norm(words[i]['w']), norm(heard[best].word)).ratio() >= 0.6:
                words[i]['s'] = round(heard[best].start, 3); words[i]['e'] = round(heard[best].end, 3)

# interpolate the rest
matched = [i for i, w in enumerate(words) if 's' in w]
print(f'matched {len(matched)}/{len(words)} script words to the voice')
anchors = [(-1, 0.0)] + [(i, words[i]['s']) for i in matched] + [(len(words), duration)]
for (i0, t0), (i1, t1) in zip(anchors, anchors[1:]):
    gap = i1 - i0 - 1
    if gap <= 0: continue
    t0 = words[i0]['e'] if i0 >= 0 else t0
    step = max(0.12, (t1 - t0) / (gap + 1))
    for k in range(1, gap + 1):
        s = t0 + step * (k - 0.5); words[i0 + k]['s'] = round(s, 3); words[i0 + k]['e'] = round(s + step * 0.8, 3)
for i in range(1, len(words)):  # keep times monotonic
    if words[i]['s'] < words[i - 1]['s']: words[i]['s'] = words[i - 1]['s'] + 0.01
    words[i]['e'] = max(words[i]['e'], words[i]['s'] + 0.08)

scenes = []
for li, l in enumerate(lines):
    lw = [w for w in words if w['line'] == li]
    scenes.append({"scene": l['scene'], "s": lw[0]['s'], "e": lw[-1]['e']})
out = {"duration": round(max(duration, words[-1]['e']) + 1.2, 2),
       "words": [{k: w[k] for k in ('w', 's', 'e', 'line', 'chunk', 'style')} for w in words], "lines": scenes}
json.dump(out, open('data/timing.json', 'w'), indent=0)
for s in scenes: print(f"{s['s']:6.2f}–{s['e']:6.2f}  {s['scene']}")
print('duration', out['duration'])

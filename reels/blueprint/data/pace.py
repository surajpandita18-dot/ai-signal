# Add silent holds after chosen lines so important visuals stay on screen longer.
# Reads data/timing-voice.json (written by align.py, copy it there) + data/voice-clean.m4a,
# writes data/timing.json + data/voice-paced.m4a. Usage: python3 data/pace.py
import json, subprocess
HOLD = {'promise': 0.6, 'code': 0.8, 'voice': 1.1, 'keyline': 1.3, 'result': 1.1, 'summary': 1.1}
END_HOLD = 1.5  # extra time on the CTA after the last word
T = json.load(open('data/timing-voice.json'))
L = T['lines']
cuts = []  # (time in original audio, seconds of silence to insert)
for i, l in enumerate(L[:-1]):
    if l['scene'] in HOLD:
        cuts.append((round((l['e'] + L[i + 1]['s']) / 2, 3), HOLD[l['scene']]))
def shift(t):
    return round(t + sum(d for c, d in cuts if t >= c), 3)
for w in T['words']: w['s'], w['e'] = shift(w['s']), shift(w['e'])
for l in L: l['s'], l['e'] = shift(l['s']), shift(l['e'])
T['duration'] = round(shift(T['duration']) + END_HOLD, 3)
json.dump(T, open('data/timing.json', 'w'), indent=1)
# audio: pieces of the voice with silence between
parts, prev, fc = [], 0.0, []
for k, (c, d) in enumerate(cuts + [(None, 0)]):
    end = f':end={c}' if c else ''
    fc.append(f'[0:a]atrim=start={prev}{end},asetpts=PTS-STARTPTS[p{k}]')
    parts.append(f'[p{k}]')
    if d: fc.append(f'anullsrc=r=48000:cl=mono,atrim=0:{d}[s{k}]'); parts.append(f'[s{k}]')
    prev = c
fc.append(''.join(parts) + f'concat=n={len(parts)}:v=0:a=1,aformat=sample_rates=48000:channel_layouts=mono[o]')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'data/voice-clean.m4a', '-filter_complex', ';'.join(fc), '-map', '[o]',
                '-c:a', 'aac', '-b:a', '192k', 'data/voice-paced.m4a'], check=True)
print('holds at', cuts, '-> duration', T['duration'])

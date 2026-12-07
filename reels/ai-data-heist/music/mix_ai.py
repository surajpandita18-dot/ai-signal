# Final mix for the AI-voice cut: voice stem + ducked music bed + film SFX + intro/end-card SFX cues,
# two-pass loudnorm to -14 LUFS / -1.5 dBTP, muxed onto video/out/Final.mp4.
import json, subprocess, re, math
W = json.load(open('../video/src/warp.json')); IN, EC = W['intro'], W['endcard']
DUR = W['duration']
C = json.load(open('../video/src/intro/cues.json'))
cues = []
for c in C['Intro']['sfx']:
    rel = c.get('rel', '')
    m = re.match(r'(\w+)\s*([+-])\s*([\d.]+)', rel)
    t = (IN[m.group(1)] + (1 if m.group(2) == '+' else -1) * float(m.group(3))) if m else c['at']
    cues.append((IN['start'] + t, c['sfx'], c['vol']))
for c in C['EndCard']['sfx']:
    cues.append((EC['start'] + c['at'], c['sfx'], c['vol']))
ins = ['-i', '../tts/voice-ai-stem.wav', '-i', 'bed-ai.wav', '-i', 'sfx-ai.wav']
f = ['[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=%.3f,asplit=3[vk][vm][vk2]' % DUR,
     '[1:a]volume=-12dB,equalizer=f=3000:t=q:w=1.0:g=-4,equalizer=f=900:t=q:w=1.2:g=-2,asplit=2[b][b2]',
     '[b][vk]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=800:makeup=1[bd]',
     '[b2][vk2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=800:makeup=1[bdm]',
     '[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-2dB,apad=whole_dur=%.3f[fx]' % DUR]
labels = ['[vm]', '[bd]', '[fx]']
for i, (t, name, vol) in enumerate(cues):
    ins += ['-i', f'../video/public/sfx/{name}']
    d = int(t * 1000)
    f.append(f'[{3+i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={20*math.log10(vol)+6:.1f}dB,adelay={d}|{d}[c{i}]')
    labels.append(f'[c{i}]')
f.append(''.join(labels) + f'amix=inputs={len(labels)}:duration=first:normalize=0,atrim=0:{DUR:.3f}[m]')
open('/tmp/mix_ai.filter', 'w').write(';'.join(f))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-/filter_complex', '/tmp/mix_ai.filter', '-map', '[m]', 'mix-ai-pre.wav', '-map', '[bdm]', 'bed-ai-ducked.wav'], check=True)
print('cues', [(round(t, 2), n) for t, n, _ in cues])

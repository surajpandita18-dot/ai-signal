# Music bed for the AI-voice cut: the old-timeline cue sheet (bed.py) mapped through video/src/warp.json,
# with the final v4 gains/fades. Hotel Lalo is offset so its breakdown still lands on "that judge gave his answer".
import glob, subprocess, json, sys
sys.path.insert(0, '../audio/v2'); from warp_lib import to_new, P
DUR = P[-1][0]
def tr(name): return [f for f in glob.glob(f'tracks/*{name}*/*.wav') if 'STEMS' not in f][0]
TL = json.load(open('../video/src/timeline.json'))
LS = {l['id']: l for l in TL['lines']}
SEG_OLD = [  # track, start, end (old timeline), fade_in, fade_out, gain_dB (v4 values)
 ('Behind the Curtain', 0.0, 40.3, 0.5, 0.25, -3),   # cuts on the intro's first frame
 ('Life in Bits', 41.2, 92.4, 0.8, 0.4, -4),        # story piano starts under 'Her name online is Lapine.'
 ('Unseen', 92.84, 179.9, 0.05, 0.4, -4),
 ('Hotel Lalo', 180.32, 344.7, 0.05, 2.5, -3),
 ('Unfinished Stories', 344.91, 463.9, 0.05, 1.0, -3),
 ('Unsettling Mystery', 464.2, 566.8, 0.05, 1.5, -1.5),
 ('A Soft Trace', 567.6, 642.9, 1.0, 1.0, 0),
 ('Behind the Curtain', 643.3, 651.85, 1.5, 0.05, 0),
]
DIPS_OLD = [(16.2, 17.8, 0.35, 0.3), (109.2, 113.0, 0.0, 0.08), (309.2, 311.6, 0.25, 0.2), (457.0, 462.2, 0.3, 0.6), (520.2, 523.0, 0.0, 0.1)]
SEG = []
for n, a, b, fi, fo, g in SEG_OLD:
    na, nb = to_new(a), to_new(b); off = 0.0
    if n == 'Hotel Lalo':   # keep the breakdown hit: track time at the hit stays what it was on the old timeline
        hit_old = LS['r04-12']['s']; off = max(0.0, (hit_old - a) - (to_new(hit_old) - na))
    SEG.append((n, round(off, 3), round(na, 3), round(nb, 3), fi, fo, g))
W = json.load(open('../video/src/warp.json')); IN, EC = W['intro'], W['endcard']
# brand theme (A Soft Trace, same instrument for intro and end card): low under the intro voice, gone for 'This one starts with a photo.'
SEG.append(('A Soft Trace', 0.0, round(IN['start'] + 0.4, 3), round(IN['start'] + IN['photoAt'] + 0.35, 3), 1.2, 0.4, 7))
SEG.append(('A Soft Trace', 6.0, round(EC['start'] + 0.5, 3), round(EC['start'] + EC['dur'], 3), 1.5, 1.4, 4))
DUR = W['duration']
DIPS = [(round(to_new(a), 3), round(to_new(b), 3), lv, r) for a, b, lv, r in DIPS_OLD]
ins = []; f = []
for i, (n, off, a, b, fi, fo, g) in enumerate(SEG):
    ins += ['-i', tr(n)]; d = b - a
    f.append(f"[{i}:a]atrim={off}:{off+d},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d={fi},afade=t=out:st={d-fo:.3f}:d={fo},volume={g}dB,adelay={int(a*1000)}|{int(a*1000)}[s{i}]")
expr = '1'
for (a, b, lv, r) in reversed(DIPS):
    expr = f"if(between(t,{a-r},{b+r}),if(lt(t,{a}),1-(1-{lv})*(t-{a-r})/{r},if(gt(t,{b}),{lv}+(1-{lv})*(t-{b})/{r},{lv})),{expr})"
f.append(''.join(f'[s{i}]' for i in range(len(SEG))) + f"amix=inputs={len(SEG)}:normalize=0:duration=longest,apad=whole_dur={DUR},atrim=0:{DUR},volume='{expr}':eval=frame[o]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(f), '-map', '[o]', '-ar', '48000', 'bed-ai.wav'], check=True)
json.dump({'segments': SEG, 'dips': DIPS}, open('bed-ai.json', 'w'), indent=1)
print('bed-ai.wav', DUR, SEG)

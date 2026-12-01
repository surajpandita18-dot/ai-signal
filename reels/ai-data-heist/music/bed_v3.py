# Music bed for the full documentary: one Epidemic track per section, placed on the locked timeline,
# with fades, per-track gain and deliberate drop-outs. Output: bed.wav (48 kHz stereo, 656.2 s).
import glob, subprocess, json
DUR = 679.635
def tr(name): return [f for f in glob.glob(f'tracks/*{name}*/*.wav') if 'STEMS' not in f][0]
SEG = [  # track, track_offset, start, end, fade_in, fade_out, gain_dB
 ('Behind the Curtain', 0, 0.00, 46.75, 0.5, 1.5, -3),     # cold open: slow investigative build
 ('Life in Bits', 0, 45.75, 100.12, 2.0, 0.4, -4),         # Lapine: sparse solo piano
 ('Unseen', 0, 100.56, 188.82, 0.05, 0.4, -4),            # Ch1 The Hunger: builds with the numbers
 ('Hotel Lalo', 0, 189.24, 359.73, 0.05, 2.5, -3),       # Ch2 heist: dark jazz; its breakdown lands at 'that judge gave his answer'
 ('Unfinished Stories', 0, 360.38, 482.62, 0.05, 1.0, -3),# Ch3 Your Turn: uneasy pulse
 ('Unsettling Mystery', 0, 482.92, 588.92, 0.05, 1.5, -1.5),# Ch4 Courtroom: low strings
 ('A Soft Trace', 0, 589.72, 663.65, 1.0, 1.0, 0),        # Ending: warm resolve
 ('Behind the Curtain', 0, 664.04, 675.21, 1.5, 0.05, 0),# bookend: the cold-open theme returns, then hard cut
]
DIPS = [  # start, end, level (0 = silence), ramp
 (19.71, 21.48, 0.35, 0.3),    # "Nobody else."
 (116.87, 121.92, 0.0, 0.08),  # re-hook "Impossible. Not hard. Not expensive. Impossible."
 (318.62, 320.78, 0.25, 0.2),  # "Read that again."
 (475.72, 480.92, 0.3, 0.6),   # personal test: "So I checked mine."
 (539.88, 542.74, 0.0, 0.1),   # "The door was open. Nobody put up a sign." in silence
]
ins=[]; f=[]
for i,(n,off,a,b,fi,fo,g) in enumerate(SEG):
    ins += ['-i', tr(n)]; d=b-a
    f.append(f"[{i}:a]atrim={off}:{off+d},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d={fi},afade=t=out:st={d-fo:.3f}:d={fo},volume={g}dB,adelay={int(a*1000)}|{int(a*1000)}[s{i}]")
expr='1'
for (a,b,lv,r) in reversed(DIPS):
    expr=f"if(between(t,{a-r},{b+r}),if(lt(t,{a}),1-(1-{lv})*(t-{a-r})/{r},if(gt(t,{b}),{lv}+(1-{lv})*(t-{b})/{r},{lv})),{expr})"
f.append(''.join(f'[s{i}]' for i in range(len(SEG)))+f"amix=inputs={len(SEG)}:normalize=0:duration=longest,apad=whole_dur={DUR},atrim=0:{DUR},volume='{expr}':eval=frame[o]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(f),'-map','[o]','-ar','48000','bed-v3.wav'],check=True)
json.dump({'segments':SEG,'dips':DIPS},open('bed-v3.json','w'),indent=1)
print('bed.wav done')

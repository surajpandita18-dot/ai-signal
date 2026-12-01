import subprocess, re, sys
sys.path.insert(0,'audio/v2'); from warp_lib import to_new, P
src='video/out/Doc.mp4'
o=subprocess.run(['ffmpeg','-i',src,'-af','silencedetect=n=-55dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
ends=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]; starts=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]
# chunks = non-silent regions: from each silence_end to next silence_start
chunks=[]
if starts and starts[0]>0.05: chunks.append((0.0,starts[0]))
for e in ends:
    nxt=[s for s in starts if s>e]
    chunks.append((max(0,e-0.03), (nxt[0]+0.05) if nxt else e+3))
f=[]
for i,(a,b) in enumerate(chunks):
    d=int(to_new(a)*1000)
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,adelay={d}|{d}[c{i}]")
DUR=P[-1][0]
f.append(''.join(f'[c{i}]' for i in range(len(chunks)))+f"amix=inputs={len(chunks)}:normalize=0:duration=longest,apad=whole_dur={DUR},atrim=0:{DUR}[o]")
open('/tmp/sfx3.filter','w').write(';'.join(f))
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-/filter_complex','/tmp/sfx3.filter','-map','[o]','music/sfx-v3.wav'],check=True)
print(len(chunks),'sfx chunks placed; duration',DUR)

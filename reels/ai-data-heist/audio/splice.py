# Replace slips in voice-edit.wav with pickup takes, keeping every slot's exact length (timeline stays locked).
import subprocess, json
SLOTS = [  # (edit_start, edit_end, pickup_start, pickup_end, note)
 (231.23, 234.05, 3.42, 6.50, "court filing made public in 2025"),
 (264.35, 266.30, 11.80, 13.25, "In June 2025,"),
 (413.40, 415.62, 35.55, 37.65, "PewDiePie, Marques Brownlee"),
 (532.48, 533.95, 15.62, 16.85, "In December 2025,"),
]
parts=[]; f=[]; t=0.0; i=0
for (a,b,pa,pb,_) in SLOTS:
    f.append(f"[0:a]atrim={t}:{a},asetpts=PTS-STARTPTS[k{i}]"); parts.append(f"[k{i}]"); i+=1
    slot=b-a; src=pb-pa; tempo=max(1.0, src/slot)
    f.append(f"[1:a]atrim={pa}:{pb},asetpts=PTS-STARTPTS,atempo={tempo:.4f},afade=t=in:d=0.015,afade=t=out:st={min(src/tempo,slot)-0.02:.3f}:d=0.02,apad=whole_dur={slot:.3f},atrim=0:{slot:.3f}[k{i}]"); parts.append(f"[k{i}]"); i+=1
    print(f"{_}: slot {slot:.2f}s, take {src:.2f}s, tempo {tempo:.3f}")
    t=b
f.append(f"[0:a]atrim=start={t},asetpts=PTS-STARTPTS[k{i}]"); parts.append(f"[k{i}]"); i+=1
f.append(''.join(parts)+f"concat=n={i}:v=0:a=1[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','voice-edit.wav','-i','pickup-raw.m4a','-filter_complex',';'.join(f),'-map','[o]','-ar','48000','-ac','1','voice-edit2.wav'],check=True)
d=lambda p: float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
print('before',d('voice-edit.wav'),'after',d('voice-edit2.wav'))

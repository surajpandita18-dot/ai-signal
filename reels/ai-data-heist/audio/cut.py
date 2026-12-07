# Removes retakes/repeats from voice-raw.m4a. Ranges are [start, end) in raw seconds.
import json, subprocess
CUTS = [
 (0.0, 1.75, "lead-in"),
 (82.40, 90.70, "REC02 first take of 'Nobody asked her... broke a law'"),
 (225.60, 241.10, "REC04 first Atlantic take (paused mid-sentence)"),
 (311.25, 313.90, "REC04 'but he said that doesn't make and metas'"),
 (347.40, 350.05, "REC04 'a US appeals court cover and'"),
 (375.70, 378.20, "REC05 first 'Chapter three, your turn'"),
 (387.80, 390.25, "REC05 'since 2004' slip"),
 (413.60, 422.75, "REC05 'In India Meta's...' stumbles"),
 (501.95, 527.30, "REC05 dead air while checking phone"),
 (532.30, 537.20, "REC05 test line (b): setting was on, keep (a)"),
 (539.40, 540.44, "REC06 first 'Chapter 4 The courtroom'"),
 (615.50, 618.35, "REC06 'any work that can access legally' slip"),
 (626.05, 630.90, "REC06 DPIIT repeat"),
 (651.90, 655.75, "REC07 first 'So who is getting paid? Your data had always'"),
 (659.11, 661.20, "REC07 'Reddit signed a data'"),
 (693.70, 695.80, "REC07 'switch it off if you don't want to want'"),
 (735.70, 749.40, "REC07 ending retakes"),
 (759.60, 9999, "tail"),
]
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voice-raw.m4a'],capture_output=True,text=True).stdout)
keep=[]; t=0.0
for a,b,_ in sorted(CUTS):
    if a>t: keep.append((t,a))
    t=max(t,b)
if t<dur: keep.append((t,dur))
# filtergraph: trim each kept piece, 12 ms fades, concat
f=[]; 
for i,(a,b) in enumerate(keep):
    f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.012}:d=0.012[k{i}]")
f.append(''.join(f"[k{i}]" for i in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i','voice-raw.m4a','-filter_complex',';'.join(f),'-map','[o]','-ar','48000','-ac','1','voice-edit.wav'],check=True)
# remap word timestamps into edited time
W=json.load(open('words-raw.json')); out=[]; off=0.0; segmap=[]
for a,b in keep: segmap.append((a,b,off)); off+=b-a
for w in W:
    for a,b,o in segmap:
        if a<=w['s']<b: out.append({**w,'s':round(w['s']-a+o,3),'e':round(min(w['e'],b)-a+o,3)}); break
json.dump(out,open('words.json','w'),indent=0)
json.dump({'keep':keep,'cuts':CUTS},open('edl.json','w'),indent=1)
print(f"raw {dur:.1f}s -> edited {off:.1f}s, {len(keep)} pieces, {len(out)} words")

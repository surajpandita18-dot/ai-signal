#!/bin/bash
# Voice + Kashmiri bed. Voice: cleaned and levelled phrase by phrase. Bed: follows data/music-curve.json, carved at
# 900 Hz and 3.2 kHz, ducked under the voice. Final: two-pass linear loudnorm to -14 LUFS / -1.5 dBTP.
# Usage: bash data/mix.sh [bed_volume]   (needs out/silent.mp4 from render.mjs)
set -e
BED=${1:-0.65}
D=$(python3 -c "import json;print(json.load(open('data/timeline.json'))['duration'])")
ffmpeg -v error -y -i data/voice-edit.wav -af "highpass=f=75,afftdn=nf=-50:nr=10:tn=1,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.4:g=2,highshelf=f=9000:g=1.5,deesser=i=0.25,acompressor=threshold=-24dB:ratio=3:attack=6:release=120:makeup=3,dynaudnorm=f=300:g=21:p=0.9:m=3,loudnorm=I=-15:TP=-1.5:LRA=7" -ar 48000 data/voice-clean.wav
CURVE=$(python3 -c "
import json
k=json.load(open('data/music-curve.json'))
e=str(k[-1][1])
for (t0,g0),(t1,g1) in reversed(list(zip(k,k[1:]))):
    e=f'if(lt(t,{t1}),{g0}+({g1}-{g0})*(t-{t0})/({t1}-{t0}+0.0001),{e})'
print(e)")
MLEN=$(ffprobe -v error -show_entries format=duration -of csv=p=0 data/music-kashmir.mp3)
MSS=$(python3 -c "print(max(0, min(56, $MLEN - $D - 0.5)))")
ffmpeg -v error -y -ss $MSS -i data/music-kashmir.mp3 -af "atrim=0:$D,asetpts=PTS-STARTPTS,volume='$CURVE':eval=frame,afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($D-1.3)"):d=1.3" -ar 48000 -ac 2 data/music-bed.wav
MIX="[0:a]aformat=channel_layouts=stereo,apad,asplit=2[vk][vm];[1:a]volume=${BED},equalizer=f=3200:t=q:w=1.0:g=-5,equalizer=f=900:t=q:w=1.2:g=-3[b];[b][vk]sidechaincompress=threshold=0.02:ratio=5:attack=25:release=600:makeup=1[bd];[vm][bd]amix=inputs=2:duration=shortest:normalize=0,atrim=0:${D}"
ffmpeg -v error -y -i data/voice-clean.wav -i data/music-bed.wav -filter_complex "$MIX[m]" -map "[m]" data/mix-pre.wav
M=$(ffmpeg -i data/mix-pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | python3 -c "
import sys,json,re; t=sys.stdin.read(); j=json.loads(t[t.rindex('{'):t.rindex('}')+1])
print(f\"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}\")")
ffmpeg -v error -y -i out/silent.mp4 -i data/mix-pre.wav -filter_complex "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11:${M}:linear=true[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest out/tales-of-kashmir-lal-ded.mp4
ffmpeg -i out/tales-of-kashmir-lal-ded.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2

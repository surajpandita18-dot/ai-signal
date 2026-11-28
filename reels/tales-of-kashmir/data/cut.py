# Cut the best takes (data/edl.json) out of the raw recording: graded video -> public/media/talk.mp4,
# voice -> data/voice-edit.wav, and the output-time map -> data/cuts.json.  Usage: python3 data/cut.py
import json, os, re, subprocess, tempfile
E = json.load(open('data/edl.json')); SRC = os.path.expanduser(E['source'])
GRADE = ("hqdn3d=2.5:2.5:4:4,eq=gamma=1.38:contrast=1.08:saturation=1.04,"
         "curves=master='0/0.02 0.25/0.30 0.6/0.68 1/0.97',"
         "colorbalance=rs=0.04:bs=-0.04:rm=0.03:bm=-0.03,vignette=PI/5,scale=1080:1920,fps=30,setsar=1")
# speech islands from silencedetect, to know how much quiet room tone follows each take
out = subprocess.run(['ffmpeg', '-i', SRC, '-vn', '-af', 'silencedetect=n=-42dB:d=0.25', '-f', 'null', '-'], capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', out)]  # speech resumes here
tmp = tempfile.mkdtemp(); vlist, alist, cuts, t = [], [], [], 0.0
LEAD = E.get('lead', 0)
if LEAD:
    n = round(LEAD * 30)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{E['clips'][0]['in']}", '-i', SRC, '-an', '-vf', GRADE + f',tpad=stop_mode=clone:stop_duration={LEAD}',
                    '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', f'{tmp}/lead.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono', '-t', f'{n / 30:.4f}', f'{tmp}/lead.wav'], check=True)
    vlist.append(f'{tmp}/lead.mp4'); alist.append(f'{tmp}/lead.wav'); t = n / 30
for i, c in enumerate(E['clips']):
    nxt = min([s for s in starts if s > c['out'] + 0.02] or [c['out'] + 5])
    quiet = max(0.0, nxt - c['out'] - 0.08)          # room tone we can keep after the take
    keep = min(c['gap'], quiet, c.get('room', 99)); freeze = c['gap'] - keep
    dur = c['out'] - c['in'] + keep
    n = round((dur + freeze) * 30); tot = n / 30          # whole frames, so sound and picture never drift
    v = f'{tmp}/v{i:02d}.mp4'; a = f'{tmp}/a{i:02d}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{c['in']}", '-t', f'{dur:.3f}', '-i', SRC, '-an',
                    '-vf', GRADE + (f',tpad=stop_mode=clone:stop_duration={freeze:.3f}' if freeze > 0 else ''),
                    '-frames:v', str(n), '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', v], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{c['in']}", '-t', f'{dur:.3f}', '-i', SRC, '-vn', '-ac', '1', '-ar', '48000',
                    '-af', f"afade=t=in:d=0.025,afade=t=out:st={dur - 0.04:.3f}:d=0.04,apad=whole_dur={tot:.4f},atrim=0:{tot:.4f}", a], check=True)
    vlist.append(v); alist.append(a)
    cuts.append({'i': i, 'in': c['in'], 'out': c['out'], 's': round(t, 3), 'speech_e': round(t + c['out'] - c['in'], 3),
                 'e': round(t + tot, 4), 'card': c.get('card')})
    t += tot
    print(f"{i:2d} raw {c['in']:7.2f}-{c['out']:7.2f}  ->  {cuts[-1]['s']:6.2f}-{cuts[-1]['e']:6.2f}  (room {keep:.2f}s, freeze {freeze:.2f}s)", flush=True)
open(f'{tmp}/v.txt', 'w').write(''.join(f"file '{v}'\n" for v in vlist))
os.makedirs('public/media', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/v.txt', '-c', 'copy', 'public/media/talk.mp4'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + sum([['-i', a] for a in alist], []) +
               ['-filter_complex', ''.join(f'[{k}:a]' for k in range(len(alist))) + f'concat=n={len(alist)}:v=0:a=1[o]', '-map', '[o]', 'data/voice-edit.wav'], check=True)
json.dump({'duration': round(t, 3), 'cuts': cuts}, open('data/cuts.json', 'w'), indent=1)
print('total', round(t, 2), 's')

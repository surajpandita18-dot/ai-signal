#!/usr/bin/env python3
"""reelkit cover <reel-dir> : open the finished reel on a designed cover: frame 0 = the thumbnail, held "hold" s (default 1.0) with a slow 5% push
(the voice plays on under it), then it dissolves over "fade" s (0.25) into the video. hold 0 = frame 0 only.
Reads <reel-dir>/cover.json: {"title": "5 *papers* every AI engineer must know", "sub": "...", "tag": "...", "bg_at": 2.2, ...}
  (all keys of engine/cover.mjs; "bg_at" = take a dimmed frame of the reel at that second as the background; omit for pure black).
Rewrites out/<name>-ig.mp4 and -yt.mp4 in place (video re-encoded, audio copied) and writes out/cover.jpg."""
import json, os, subprocess, sys
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main(R):
    R = os.path.abspath(R); spec = json.load(open(f'{R}/cover.json'))
    name = json.load(open(f'{R}/timeline.json')).get('name', os.path.basename(R)) if os.path.exists(f'{R}/timeline.json') else os.path.basename(R)
    reels = [f'{R}/out/{name}-{v}.mp4' for v in ('ig', 'yt') if os.path.exists(f'{R}/out/{name}-{v}.mp4')]
    if not reels: sys.exit(f'no out/{name}-ig.mp4 in {R}')
    os.makedirs(f'{R}/build', exist_ok=True)
    if 'bg_at' in spec:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(spec['bg_at']), '-i', reels[0], '-frames:v', '1', f'{R}/build/cover_bg.jpg'], check=True)
        spec['bg'] = f'{R}/build/cover_bg.jpg'
    json.dump(spec, open(f'{R}/build/cover_spec.json', 'w'))
    png = f'{R}/build/cover.png'
    subprocess.run(['node', f'{KIT}/engine/cover.mjs', f'{R}/build/cover_spec.json', png], check=True)
    hold, fade = float(spec.get('hold', 1.0)), float(spec.get('fade', 0.25))
    for mp4 in reels:
        tmp = mp4[:-4] + '.cover.mp4'
        if hold > 0:
            fc = (f"[1:v]format=rgba,scale=w='trunc(1080*(1+0.05*t/{hold})/2)*2':h=-2:eval=frame,crop=1080:1920,"
                  f"fade=t=out:st={hold - fade}:d={fade}:alpha=1[c];[0:v][c]overlay=0:0:eof_action=pass:enable='lte(t,{hold})'[v]")
            src = ['-loop', '1', '-t', str(hold), '-framerate', '30', '-i', png]
        else:
            fc, src = "[0:v][1:v]overlay=0:0:enable='eq(n\\,0)'[v]", ['-i', png]
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp4, *src, '-filter_complex', fc,
                        '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
                        '-c:a', 'copy', tmp], check=True)
        os.replace(tmp, mp4)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', png, '-q:v', '2', f'{R}/out/cover.jpg'], check=True)
    print('cover on frame 0 of', ', '.join(os.path.basename(m) for m in reels))

if __name__ == '__main__': main(sys.argv[1])

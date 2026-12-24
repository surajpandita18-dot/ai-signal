# reelkit mux: picture copied (never re-encoded), the already-mastered mix.wav (mix.py: -14 LUFS, true peak <= -1.5 dBTP)
# encoded to AAC 256k, faststart. Then the AAC's true peak is measured (audio only, about 1 s); if AAC overshoot took it
# above -1 dBTP, the audio alone is limited lower and encoded again (rare). Variants are APFS clones of the final (22 Dec 2026:
# never hardlinks: writing into a hardlinked variant overwrote the final, r27). ig=(picture, out): the IG file is muxed from its
# own picture (encoded at IG settings in the render pass) with the same audio; over max_mb it is re-encoded to fit (rare).
#   python mux.py video.mp4 mix.wav out.mp4 [--variant path ...]
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def measure(path):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); P = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)
    return (float(I[-1]) if I else None), (float(P[-1]) if P else None)

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip() or 0)

def enc(video, wav, out):
    vd = dur(video); tmp = out + '.part.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
           '-af', f'apad=whole_dur={vd:.3f}', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f'{vd:.3f}', '-movflags', '+faststart', tmp]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode or not os.path.getsize(tmp): raise SystemExit('mux failed: ' + p.stderr[-400:])
    os.replace(tmp, out)

def mux(video, wav, out, variants=(), log=print, ig=None, max_mb=90):
    enc(video, wav, out); I, TP = measure(out); n = 0; used = wav
    while TP is not None and TP > -1.0 and n < 2:   # AAC overshoot: limit the wav lower, re-encode the audio only
        import numpy as np, soundfile as sf, loud
        a, sr = sf.read(wav, dtype='float32'); ceil = -1.5 - (TP + 1.0) - 0.2 * (n + 1)
        a, _ = loud.limit(a, ceil, sr); w2 = wav.replace('.wav', f'_tp{n}.wav'); sf.write(w2, a, sr)
        log(f'   mux: AAC true peak {TP} dBTP, limiting the audio to {ceil:.2f} and encoding it again'); enc(video, w2, out); I, TP = measure(out); n += 1; used = w2
    for v in variants:
        if os.path.abspath(v) == os.path.abspath(out): continue
        tmp = v + '.part'
        if os.path.exists(tmp): os.remove(tmp)
        if subprocess.run(['cp', '-c', out, tmp], capture_output=True).returncode:
            import shutil; shutil.copyfile(out, tmp)
        os.replace(tmp, v)   # replaces the path (an old hardlink is broken, never written through)
    rep = {'lufs': I, 'true_peak_db': TP, 'reencodes': n}
    if ig:
        pic, igo = ig; enc(pic, used, igo); mb = os.path.getsize(igo) / 1e6
        if mb > max_mb:   # rare: size the bitrate to fit, scratch file, then replace
            d = dur(igo); kb = int((max_mb * 0.95 * 8000) / d) - 256; tmp = igo + '.fit.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', igo, '-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{kb}k', '-maxrate', f'{int(kb * 1.5)}k',
                            '-bufsize', f'{kb * 2}k', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', tmp], check=True)
            os.replace(tmp, igo); log(f'   mux: IG file was {mb:.0f} MB > {max_mb}: re-encoded at {kb} kb/s'); mb = os.path.getsize(igo) / 1e6
        rep['ig'] = {'file': igo, 'mb': round(mb, 1)}
    log(f'   mux: {os.path.basename(out)} {I} LUFS, true peak {TP} dBTP (picture copied' + (f', {len(variants)} cloned variant(s)' if variants else '')
        + (f', IG file from its own picture: {rep["ig"]["mb"]} MB' if ig else '') + ')')
    return rep

if __name__ == '__main__':
    a = sys.argv[1:]; vs = [a[i + 1] for i, x in enumerate(a) if x == '--variant']
    print(json.dumps(mux(a[0], a[1], a[2], vs)))

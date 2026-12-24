# reelkit teardown: turn a reference reel (a local video file, or a folder of frames) into teardown.json + sheets,
# so a remake starts from measured beats instead of guesses.
#   reelkit teardown <video.mp4 | frames-dir | URL> [--out dir] [--thresh 10] [--transcript] [--ml]
# --ml: also runs TransNetV2 + PySceneDetect (tools/remake-venv) and keeps the union of all three cut lists; each beat gets
#       'votes' (how many detectors saw its opening cut). Cuts with 1 vote are the ones to check on cuts_dense.jpg.
#       Always writes SHOTMAP.tsv (one row per beat, empty on_screen/source/url/ts columns for the asset agent).
# Video:  ffmpeg scdet finds the cuts; dense frames (-0.2, -0.067, +0.067, +0.2 s) around each cut; 1 fps contact sheet;
#         one keyframe per beat (its middle) on a beat sheet; first-3-seconds hook strip at 6 fps; stats (cuts/min, beat lengths).
# Frames: ref/*.jpg whose names carry seconds ("03.5.jpg", "t=12.0s.jpg", "f_0012.4.jpg") become the beats in that order;
#         frames without a number are spaced 1 s apart. No cut detection (there is no video).
# URL:    nothing is downloaded (house rule). Save the reel or screenshots locally and pass that path.
import glob, json, os, re, shutil, statistics, subprocess, sys

def sh(cmd): return subprocess.run(cmd, capture_output=True, text=True)
def probe(v):
    o = json.loads(sh(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_format', '-show_streams', v]).stdout)
    vs = next(s for s in o['streams'] if s['codec_type'] == 'video'); n, d = vs.get('avg_frame_rate', '30/1').split('/')
    return float(o['format']['duration']), float(n) / max(1.0, float(d)), int(vs['width']), int(vs['height']), any(s['codec_type'] == 'audio' for s in o['streams'])

def cuts(v, thresh):
    e = sh(['ffmpeg', '-hide_banner', '-nostats', '-i', v, '-vf', f'scdet=threshold={thresh}:sc_pass=0', '-an', '-f', 'null', '-']).stderr
    ts = [float(x) for x in re.findall(r'lavfi\.scd\.time:\s*([\d.]+)', e)]
    if not ts:   # older ffmpeg: fall back to select gt(scene)
        e = sh(['ffmpeg', '-hide_banner', '-i', v, '-vf', f"select='gt(scene,{thresh / 100})',showinfo", '-an', '-f', 'null', '-']).stderr
        ts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', e)]
    out = []
    for t in sorted(ts):
        if not out or t - out[-1] > 0.15: out.append(round(t, 3))
    return out

def grab(v, t, p, w=360):
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, t):.3f}', '-i', v, '-frames:v', '1', '-vf', f'scale={w}:-2', '-q:v', '3', p])
    return p if os.path.exists(p) else None

def sheet(files, out, cols, w=270, labels=None):
    from PIL import Image, ImageDraw
    files = [f for f in files if f]
    if not files: return None
    im0 = Image.open(files[0]); h = w * im0.height // im0.width; rows = (len(files) + cols - 1) // cols
    S = Image.new('RGB', (cols * w, rows * (h + 26)), (18, 18, 22)); d = ImageDraw.Draw(S)
    for i, f in enumerate(files):
        im = Image.open(f).convert('RGB').resize((w, h)); x, y = (i % cols) * w, (i // cols) * (h + 26)
        S.paste(im, (x, y + 26)); d.text((x + 6, y + 6), (labels[i] if labels else os.path.basename(f))[:44], fill=(235, 235, 235))
    S.save(out, quality=88); return out

def secs_of(name, i):
    m = re.findall(r'(\d+(?:\.\d+)?)', os.path.splitext(os.path.basename(name))[0])
    return float(m[-1]) if m else float(i)

def main(src, opts):
    if re.match(r'https?://', src):
        print('teardown: URLs are not downloaded (no downloads rule). Save the reel locally (or screenshots into a folder) and pass that path.'); sys.exit(2)
    src = os.path.abspath(src); o = opts.index('--out') + 1 if '--out' in opts else 0
    out = os.path.abspath(opts[o]) if o else (src if os.path.isdir(src) else os.path.splitext(src)[0] + '_teardown')
    thresh = float(opts[opts.index('--thresh') + 1]) if '--thresh' in opts else 10.0
    os.makedirs(out, exist_ok=True); fr = f'{out}/frames'; shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
    T = {'source': src}
    if os.path.isdir(src):
        fs = sorted([f for f in glob.glob(f'{src}/*') if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))], key=lambda f: secs_of(f, 0))
        if not fs: print('teardown: no images in', src); sys.exit(2)
        ts = [secs_of(f, i) for i, f in enumerate(fs)]; dur = ts[-1] + 1.0
        beats = [{'i': i, 't0': ts[i], 't1': ts[i + 1] if i + 1 < len(ts) else dur, 'key': fs[i]} for i in range(len(fs))]
        T.update(mode='frames', dur=round(dur, 2), cuts=ts[1:])
        T['sheets'] = {'beats': sheet(fs, f'{out}/beats.jpg', 6, labels=[f"{b['i']:02d}  {b['t0']:.1f}s" for b in beats])}
    else:
        dur, fps, w, h, aud = probe(src); C = cuts(src, thresh); votes = {c: 1 for c in C}
        if '--ml' in opts:
            venv = os.path.expanduser('~/Projects/ai-signal/tools/remake-venv/bin/python')
            r = sh([venv, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ml_cuts.py'), src])
            try: ML = json.loads(r.stdout.strip().splitlines()[-1])
            except Exception: ML = {'error': r.stderr[-300:]}
            T['ml'] = {k: (len(v) if isinstance(v, list) else v) for k, v in ML.items()}
            for key in ('transnet', 'scenedetect'):
                for t in ML.get(key, []):
                    near = [c for c in votes if abs(c - t) <= 0.12]
                    if near: votes[near[0]] += 1
                    else: votes[t] = 1
            C = sorted(votes)
        edges = [0.0] + C + [dur]
        from concurrent.futures import ThreadPoolExecutor
        pool = ThreadPoolExecutor(4)   # frame grabs are many short ffmpeg seeks: 4 at a time (light, Mac-guard safe)
        G = lambda *a: pool.submit(grab, src, *a)
        beats = []
        for i in range(len(edges) - 1):
            a, b = edges[i], edges[i + 1]
            beats.append({'i': i, 't0': round(a, 3), 't1': round(b, 3), 'len': round(b - a, 3), 'votes': votes.get(a, 3) if i else 3, 'key': G((a + b) / 2, f'{fr}/beat_{i:03d}.jpg')})
        dense = [G(c + dt, f'{fr}/cut{k:03d}_{dt:+.3f}.jpg', 240) for k, c in enumerate(C) for dt in (-0.2, -0.067, 0.067, 0.2)]
        one = [G(t + 0.02, f'{fr}/s_{t:05.1f}.jpg', 240) for t in [float(x) for x in range(int(dur) + 1)] if t < dur]
        hook = [G(t / 6, f'{fr}/hook_{t:02d}.jpg', 240) for t in range(min(18, int(dur * 6)))]
        for b in beats: b['key'] = b['key'].result()
        dense, one, hook = [f.result() for f in dense], [f.result() for f in one], [f.result() for f in hook]
        pool.shutdown()
        L = [b['len'] for b in beats]
        T.update(mode='video', dur=round(dur, 2), fps=round(fps, 2), size=[w, h], audio=aud, thresh=thresh, cuts=C,
                 stats={'beats': len(beats), 'cuts_per_min': round(len(C) / dur * 60, 1), 'beat_len_mean': round(statistics.mean(L), 2),
                        'beat_len_median': round(statistics.median(L), 2), 'beat_len_min': round(min(L), 2), 'beat_len_max': round(max(L), 2),
                        'first_cut': C[0] if C else None, 'cuts_in_first_3s': sum(1 for c in C if c < 3),
                        'cuts_to_check': sum(1 for c in C if votes.get(c, 1) == 1) if '--ml' in opts else None})
        T['sheets'] = {'contact_1fps': sheet(one, f'{out}/contact_1fps.jpg', 10, 180, [os.path.basename(f)[2:-4] + 's' for f in one if f]),
                       'beats': sheet([b['key'] for b in beats], f'{out}/beats.jpg', 6, labels=[f"{b['i']:02d}  {b['t0']:.2f}-{b['t1']:.2f}s" for b in beats]),
                       'cuts_dense': sheet(dense, f'{out}/cuts_dense.jpg', 8, 180) if dense else None,
                       'hook_6fps': sheet(hook, f'{out}/hook_6fps.jpg', 9, 200, [f'{t / 6:.2f}s' for t in range(len(hook))])}
        if '--transcript' in opts and aud:
            wav = f'{out}/audio16k.wav'; sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', '16000', wav])
            code = ("import json,sys\nfrom faster_whisper import WhisperModel\nm=WhisperModel('small',device='cpu',compute_type='int8')\n"
                    "seg,_=m.transcribe(sys.argv[1],language='en',word_timestamps=True)\n"
                    "print(json.dumps([{'t0':round(s.start,2),'t1':round(s.end,2),'text':s.text.strip(),'words':[[w.word.strip(),round(w.start,2),round(w.end,2)] for w in (s.words or [])]} for s in seg]))")
            r = sh(['uv', 'run', '--offline', '--with', 'faster-whisper', 'python', '-c', code, wav])
            try:
                T['transcript'] = json.loads(r.stdout.strip().splitlines()[-1]); n = sum(len(s['words']) for s in T['transcript'])
                T['stats']['words_per_sec'] = round(n / max(0.1, dur), 2)
                for b in beats: b['said'] = ' '.join(w[0] for s in T['transcript'] for w in s['words'] if b['t0'] <= w[1] < b['t1'])
            except Exception as e: T['transcript_error'] = str(e)[:200] + r.stderr[-300:]
    T['beats'] = beats
    with open(f'{out}/SHOTMAP.tsv', 'w') as fh:
        fh.write('n\tt0\tt1\tlen\tvotes\tsaid\ton_screen\tsource\turl\tts\tkeyframe\n')
        for b in beats:
            fh.write(f"{b['i'] + 1}\t{b['t0']}\t{b['t1']}\t{b.get('len', '')}\t{b.get('votes', '')}\t{b.get('said', '')}\t\t\t\t\t{os.path.basename(b['key'] or '')}\n")
    T['shotmap'] = f'{out}/SHOTMAP.tsv'
    T['remake_hint'] = 'Map each beat to a role in your style file (hook, concept, number, compare, evidence, cta, loop) and give it a sentence anchor (@sN~phi).'
    json.dump(T, open(f'{out}/teardown.json', 'w'), indent=1)
    st = T.get('stats', {})
    print(f"teardown: {len(beats)} beats over {T['dur']} s" + (f", {st.get('cuts_per_min')} cuts/min, beat median {st.get('beat_len_median')} s" if st else '') + f" -> {out}/teardown.json")
    for k, v in T['sheets'].items():
        if v: print(f'   {k}: {v}')

if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])

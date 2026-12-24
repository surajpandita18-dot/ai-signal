#!/usr/bin/env python3
# painting-decode: one public-domain painting, decoded on camera (ByMuseum "Gardening on Sunday" format).
#   python3 build.py <reel-dir> --init                 # copy the sample episode.json + shot-planning grid
#   python3 build.py <reel-dir> grid                   # build/grid_preview.jpg: the painting with a 10% grid (plan boxes on it)
#   python3 build.py <reel-dir> voice                  # Kokoro, cached per line (waits for the mac-guard lock)
#   python3 build.py <reel-dir> timing                 # caption chunks + lines.json + SRT (seconds, no lock)
#   python3 build.py <reel-dir> stills 0,4.5,20        # check framing on single frames (seconds, no lock)
#   python3 build.py <reel-dir> draft                  # timing + mix + 540p picture + mux -> out/<name>-draft.mp4 (lock)
#   python3 build.py <reel-dir> final                  # 1080p -> out/<name>.mp4, cover.png, -ig.mp4 (scratch encode, mv), -yt.mp4 (lock)
#   python3 build.py <reel-dir> all                    # voice + timing + draft + final
# Every heavy step (Kokoro, renders, encodes) holds the mac-guard queue lock (~/.cache/voice-job.lock) and waits its turn.
import fcntl, json, os, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
TTS = os.path.expanduser('~/Projects/ai-signal/scripts/ai-data-heist/tts/.venv/bin/python')
CV = os.path.expanduser('~/Projects/ai-signal/tools/remake-venv/bin/python')
LOCK = os.path.expanduser('~/.cache/voice-job.lock')

def run(cmd): print('$', ' '.join(cmd), flush=True); r = subprocess.call(cmd); r and sys.exit(f'failed: {cmd[1:3]}')

class guard:
    """hold the mac-guard heavy-job lock for the duration of a with-block"""
    def __init__(s, label): s.label = label
    def __enter__(s):
        os.makedirs(os.path.dirname(LOCK), exist_ok=True)
        s.fd = os.open(LOCK, os.O_RDWR | os.O_CREAT, 0o644); t0 = time.time(); last = -60
        while True:
            try: fcntl.flock(s.fd, fcntl.LOCK_EX | fcntl.LOCK_NB); break
            except BlockingIOError:
                if time.time() - t0 - last >= 60:
                    last = time.time() - t0
                    try: who = open(LOCK).read().strip()
                    except Exception: who = '?'
                    print(f'[guard] queued behind: {who} ({int(last)}s)', flush=True)
                time.sleep(2)
        os.ftruncate(s.fd, 0); os.lseek(s.fd, 0, 0); os.write(s.fd, f'pid {os.getpid()}: {s.label}'.encode())
        print(f'[guard] lock held: {s.label} (waited {int(time.time() - t0)}s)', flush=True)
        # tell mac-guard's voice_guard (loaded in the Chatterbox venv) that this job already holds the lock, so the
        # clone.py child does not queue behind its own parent (r37 v2: that deadlocked for 4 min)
        os.environ['VOICE_GUARD_HELD'] = str(os.getpid())
    def __exit__(s, *a): os.environ.pop('VOICE_GUARD_HELD', None); os.ftruncate(s.fd, 0); fcntl.flock(s.fd, fcntl.LOCK_UN); os.close(s.fd)

def main():
    R = os.path.abspath(sys.argv[1]); st = sys.argv[2] if len(sys.argv) > 2 else 'all'
    if st == '--init':
        os.makedirs(f'{R}/assets', exist_ok=True); os.makedirs(f'{R}/out', exist_ok=True)
        if not os.path.exists(f'{R}/episode.json'): shutil.copy(f'{HERE}/sample/episode.json', f'{R}/episode.json')
        print('edit', f'{R}/episode.json'); return
    E = json.load(open(f'{R}/episode.json')); name = E.get('name', os.path.basename(R))
    os.makedirs(f'{R}/out', exist_ok=True); os.makedirs(f'{R}/build', exist_ok=True)
    if st == 'grid':
        run([CV, '-I', f'{HERE}/pd_grid.py', R]); return
    if st in ('voice', 'all') and E.get('voice', {}).get('engine') == 'chatterbox':   # Voice 3 (pd_cbvoice.py)
        run(['python3', f'{HERE}/pd_cbvoice.py', R, 'job'])
        with guard(f'{name} chatterbox voice'):
            run(['zsh', os.path.expanduser('~/Projects/ai-signal/tools/voice-clone/run_until_done.sh'),
                 os.path.expanduser(f'~/Projects/ai-signal/tools/voice-clone/jobs/{name}-cb.json')])
        run(['python3', f'{HERE}/pd_cbvoice.py', R, 'pick'])
        run(['python3', f'{HERE}/pd_cbvoice.py', R, 'align'])
    elif st in ('voice', 'all'):
        with guard(f'{name} kokoro voice'): run([TTS, f'{HERE}/pd_audio.py', R, 'voice'])
    if st in ('timing', 'draft', 'final', 'all'):
        run([TTS, f'{HERE}/pd_audio.py', R, 'timing'])
    if st == 'stills':
        run([CV, f'{HERE}/pd_render.py', R, '--stills', sys.argv[3]] + (['--draft'] if '--draft' in sys.argv else [])); return
    if st in ('draft', 'all'):
        run([TTS, f'{HERE}/pd_audio.py', R, 'mix'])
        with guard(f'{name} 540p draft render'):
            run([CV, f'{HERE}/pd_render.py', R, '--draft'])
            run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/build/picture_draft.mp4', '-i', f'{R}/build/mix.wav', '-c:v', 'copy',
                 '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{R}/out/{name}-draft.mp4'])
        print('DRAFT ->', f'{R}/out/{name}-draft.mp4')
    if st in ('final', 'all', 'ig'):   # 'ig' = only redo the IG/YT encode from an existing final
        if st != 'ig': run([TTS, f'{HERE}/pd_audio.py', R, 'mix'])
        with guard(f'{name} 1080p final render' if st != 'ig' else f'{name} ig encode'):
            fin = f'{R}/out/{name}.mp4'
            if st != 'ig':
              run([CV, f'{HERE}/pd_render.py', R, '--cover'])
              run([CV, f'{HERE}/pd_render.py', R])
              run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/build/picture.mp4', '-i', f'{R}/build/mix.wav', '-c:v', 'copy',
                 '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', fin])
              os.remove(f'{R}/build/picture.mp4')   # the master now holds it; keeps peak disk use to one copy (r37: <1 GB free)
            # IG encode: made in scratch, then moved (never encode onto a hardlink of the final; r27 lesson).
            # Painting texture is expensive at crf 19 (r32: 132 MB), so it is a 2-pass encode sized to ~88 MB.
            scratch = f'{R}/build/ig_encode_tmp.mp4'
            dur = float(json.load(open(f'{R}/build/timing.json'))['duration'])
            kb = int(min(12000, (88e6 * 8 / dur - 192e3) / 1000))
            vopt = ['-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kb}k', '-maxrate', f'{int(kb * 1.6)}k', '-bufsize', f'{kb * 3}k',
                    '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '30', '-passlogfile', f'{R}/build/x264pass']
            run(['ffmpeg', '-v', 'error', '-y', '-i', fin] + vopt + ['-pass', '1', '-an', '-f', 'mp4', os.devnull])
            run(['ffmpeg', '-v', 'error', '-y', '-i', fin] + vopt + ['-pass', '2', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                 '-movflags', '+faststart', scratch])
            ig = f'{R}/out/{name}-ig.mp4'
            if os.path.exists(ig): os.remove(ig)
            shutil.move(scratch, ig)
            yt = f'{R}/out/{name}-yt.mp4'
            if os.path.exists(yt): os.remove(yt)
            try: os.link(ig, yt)            # same bytes as the IG file: a hard link costs no disk (r37, ~1 GB free)
            except OSError: shutil.copyfile(ig, yt)
        mb = os.path.getsize(ig) / 1e6
        print(f'FINAL -> {fin}\nIG    -> {ig} ({mb:.1f} MB{"  > 100 MB!" if mb > 100 else ""})\nYT    -> {yt}\nCOVER -> {R}/out/cover.png')

if __name__ == '__main__': main()

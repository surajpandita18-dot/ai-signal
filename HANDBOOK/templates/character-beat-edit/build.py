#!/usr/bin/env python3
"""character-beat-edit: a music-driven fast-cut character edit made from official film STILLS.

One edit.json (shots on a musical grid + grades + texts + music options) -> picture rendered by code
(PIL/numpy crop + punch-in + shake + flash + duotone grade + grain), streamed straight into ffmpeg
(no frame files on disk), then one audio mux per music option.

Run with a python that has numpy + PIL (tools/remake-venv/bin/python):
  build.py <reel-dir>                      # 540p draft of every picture variant + every music mux
  build.py <reel-dir> --final              # 1080x1920 picture(s) + IG encodes, made in the scratch dir, then mv'd to out/
  build.py <reel-dir> --sheet              # contact sheet of every shot (crop check), no video
  build.py <reel-dir> --only main          # one picture variant
Grid: a shot's "at" is in grid units (edit.json "unit": 8 = 32nd notes, 8 per beat). seconds = at * 60 / bpm / unit.
Each picture variant has its own bpm (e.g. 123 = the reference clock, 120 = an even BPM for in-app trending audio).
Renders wait for the mac-guard heavy-job lock (~/.cache/voice-job.lock).
"""
import argparse, fcntl, json, math, os, random, shutil, subprocess, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 30
LOCK = os.path.expanduser('~/.cache/voice-job.lock')
SCRATCH = os.environ.get('CBE_SCRATCH') or os.path.join(os.environ.get('TMPDIR', '/tmp'), 'cbe-scratch')

# ---------- grades: gradient maps over an S-curved luminance ----------
PAL = {
    # (position, rgb 0..1) stops
    'orange': [(0, (0.02, 0.01, 0.00)), (0.30, (0.30, 0.07, 0.01)), (0.55, (0.80, 0.33, 0.05)),
               (0.80, (0.97, 0.56, 0.16)), (1, (1.0, 0.86, 0.62))],
    # olive/forest mids, acid yellow-green only in the top highlights (22 Dec QA: the old lime ramp read neon)
    'green':  [(0, (0.00, 0.015, 0.00)), (0.30, (0.05, 0.13, 0.01)), (0.60, (0.21, 0.39, 0.06)),
               (0.86, (0.38, 0.57, 0.10)), (0.97, (0.54, 0.77, 0.19)), (1, (0.84, 0.95, 0.55))],
    'ember':  [(0, (0.02, 0.00, 0.00)), (0.35, (0.38, 0.06, 0.02)), (0.65, (0.86, 0.36, 0.10)),
               (1, (1.0, 0.85, 0.66))],
}


def gradient_map(lum, stops):
    xs = np.array([s[0] for s in stops]); out = np.empty(lum.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(lum, xs, np.array([s[1][c] for s in stops]))
    return out


def grade(img, kind, params=None):
    """img: PIL RGB -> float32 HxWx3 0..1"""
    p = params or {}
    a = np.asarray(img, np.float32) / 255.0
    lum = a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
    lo, hi = p.get('lo', 0.04), p.get('hi', 0.92)               # levels
    lum = np.clip((lum - lo) / (hi - lo), 0, 1)
    k = p.get('contrast', 1.35)                                   # S-curve
    lum = 1 / (1 + np.exp(-k * 4 * (lum - p.get('pivot', 0.5))))
    lum = (lum - lum.min()) / max(1e-6, lum.max() - lum.min())
    lum = lum ** p.get('gamma', 1.0)
    if kind in PAL:
        out = gradient_map(lum, PAL[kind])
        mix = p.get('keep', 0.10)                                 # a little of the original colour keeps faces alive
        if mix:
            out = out * (1 - mix) + a * mix
        return np.clip(out, 0, 1)
    a = np.clip(a * p.get('exp', 1.0), 0, 1)                      # exposure for the natural grades
    if kind == 'warm':        # natural, teal-orange, crushed blacks (the reference's film-still portrait)
        out = a.copy()
        out = (out - 0.05) / 0.9
        out[..., 0] *= 1.10; out[..., 2] *= 0.78
        sat = p.get('sat', 1.05); g = out.mean(-1, keepdims=True); out = g + (out - g) * sat
        out = np.clip(out, 0, 1); out = out ** 1.12
        return np.clip(out, 0, 1)
    if kind == 'cool':        # natural, desaturated steel teal (the reference's army shot)
        g = a.mean(-1, keepdims=True); out = g + (a - g) * p.get('sat', 0.35)
        out[..., 0] *= 0.88; out[..., 2] *= 1.08
        out = np.clip((out - 0.04) / 0.9, 0, 1) ** 1.1
        return np.clip(out, 0, 1)
    raise SystemExit(f'unknown grade {kind}')


def look(out, L):
    """global finish after the per-shot grade (edit.json "look"): sat = saturation multiplier, black = level crushed to 0"""
    if not L:
        return out
    if L.get('sat', 1.0) != 1.0:
        g = (out * np.array([0.299, 0.587, 0.114], np.float32)).sum(-1, keepdims=True)
        out = g + (out - g) * L['sat']
    b = L.get('black', 0.0)
    if b:
        out = (out - b) / (1 - b)
    return np.clip(out, 0, 1)


# ---------- helpers ----------
def ease_out(x):
    return 1 - (1 - x) ** 3


def lock(label):
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    fd = os.open(LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    t0 = time.time(); said = -60
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB); break
        except BlockingIOError:
            if time.time() - t0 - said >= 60:
                said = time.time() - t0; print(f'[heavy-guard] queued: {label}', file=sys.stderr, flush=True)
            time.sleep(1)
    os.ftruncate(fd, 0); os.write(fd, f'{label} pid {os.getpid()}'.encode())
    return fd


def unlock(fd):
    fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def shot_frames(E, bpm, phase=0.0):
    """list of (shot, f0, f1) frame ranges at FPS for this bpm; phase (s) shifts the grid (the ref's beat 0 is at -0.024 s)"""
    unit = E.get('unit', 8)
    sec = lambda u: max(0.0, u * 60.0 / bpm / unit + (phase if u else 0.0))
    shots = E['shots']; total = E['length'] * 60.0 / bpm / unit + phase
    starts = []
    for i, s in enumerate(shots):
        if 'frames_at' in s:
            starts.append(s['frames_at'])
        else:
            starts.append(int(round(sec(s['at']) * FPS)))
    nF = int(round(total * FPS))
    out = []
    for i, s in enumerate(shots):
        f0 = starts[i]; f1 = starts[i + 1] if i + 1 < len(shots) else nF
        if f1 <= f0:
            f1 = f0 + 1
        out.append((s, f0, f1))
    # fix overlaps created by the 1-frame minimum
    for i in range(1, len(out)):
        if out[i][1] < out[i - 1][2]:
            s, f0, f1 = out[i]; out[i] = (s, out[i - 1][2], max(f1, out[i - 1][2] + 1))
    return out, nF, sec


# ---------- picture ----------
class Painter:
    def __init__(self, R, E, W, H):
        self.R, self.E, self.W, self.H = R, E, W, H
        self.cache = {}
        self.src_h = int(H * 1.30)          # graded sources sized so a 1.3x punch never upsamples the crop

    def source(self, s):
        key = (s['img'], s['grade'], json.dumps(s.get('gp', {}), sort_keys=True))
        if key not in self.cache:
            im = Image.open(f"{self.R}/assets/stills/{s['img']}").convert('RGB')
            sc = self.src_h / im.height
            if sc < 1:
                im = im.resize((int(im.width * sc), self.src_h), Image.LANCZOS)
            g = look(grade(im, s['grade'], s.get('gp')), self.E.get('look'))
            self.cache[key] = Image.fromarray((g * 255).astype(np.uint8))
        return self.cache[key]

    def frame(self, s, k, n, gi):
        """k = frame index inside the shot, n = shot length in frames, gi = global frame"""
        src = self.source(s)
        sw, sh = src.size
        z0, z1 = s.get('push', [1.0, 1.06])
        t = k / max(1, n - 1)
        z = (z0 + (z1 - z0) * t) * s.get('zoom', 1.0)
        if s.get('hit'):                                          # punch-in that settles in ~4 frames
            z *= 1 + 0.10 * max(0.0, 1 - ease_out(min(1, k / 4)))
        ch = sh / z; cw = ch * self.W / self.H
        if cw > sw:                                              # very tall crop: limit by width
            cw = sw / z * s.get('zoom', 1.0) ** 0; ch = cw * self.H / self.W
        fx, fy = s.get('f', [0.5, 0.5])
        dx, dy = s.get('drift', [0, 0])
        cx = fx * sw + dx * t * cw; cy = fy * sh + dy * t * ch
        if s.get('hit') and k < 6:                                # shake on the hit, decaying
            rnd = random.Random(gi * 7919 + 13)
            amp = 0.018 * (1 - k / 6)
            cx += rnd.uniform(-1, 1) * amp * cw; cy += rnd.uniform(-1, 1) * amp * ch
        x0 = min(max(cx - cw / 2, 0), sw - cw); y0 = min(max(cy - ch / 2, 0), sh - ch)
        im = src.resize((self.W, self.H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
        if s.get('flip'):
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        return im


def text_layer(txt, W, H, style):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    size = int(style.get('size', 0.066) * W)
    font = ImageFont.truetype(style.get('font', '/System/Library/Fonts/Supplemental/Futura.ttc'), size,
                              index=style.get('font_index', 4))
    track = int(style.get('tracking', 0.18) * size)
    chars = list(txt)
    widths = [d.textlength(c, font=font) for c in chars]
    total = sum(widths) + track * (len(chars) - 1)
    x = (W - total) / 2; y = style.get('y', 0.70) * H
    shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(shadow)
    for c, w in zip(chars, widths):
        ds.text((x, y), c, font=font, fill=(0, 0, 0, 170), anchor='lm')
        d.text((x, y), c, font=font, fill=tuple(style.get('color', [255, 248, 236])) + (255,), anchor='lm')
        x += w + track
    shadow = shadow.filter(ImageFilter.GaussianBlur(size * 0.18))
    return Image.alpha_composite(shadow, lay)


def render_picture(R, E, var, W, H, out_path, label):
    bpm = var['bpm']
    frames, nF, sec = shot_frames(E, bpm, var.get('phase', 0.0))
    P = Painter(R, E, W, H)
    texts = []
    if var.get('texts'):
        for tx in E.get('texts', []):
            texts.append((int(round(sec(tx['from']) * FPS)), int(round(sec(tx['to']) * FPS)),
                          text_layer(tx['text'], W, H, {**E.get('text_style', {}),
                                                        **{k: tx[k] for k in ('y', 'size') if k in tx}})))
    # grain + vignette, precomputed
    rng = np.random.default_rng(7)
    gs = E.get('grain', 0.045)
    grains = [rng.normal(0, gs, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    grains = [np.asarray(Image.fromarray(((g + 0.5) * 255).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR),
                         np.float32) / 255 - 0.5 for g in grains]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = (1 - E.get('vignette', 0.30) * np.clip(r - 0.45, 0, 1) ** 1.6)[..., None].astype(np.float32)
    flashes = {}
    for s, f0, f1 in frames:
        if s.get('flash'):
            flashes[f0] = 0.75; flashes[f0 + 1] = max(flashes.get(f0 + 1, 0), 0.30)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16' if W >= 1080 else '22',
           '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out_path]
    fd = lock(label)
    try:
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        gi = 0
        for s, f0, f1 in frames:
            n = f1 - f0
            for k in range(n):
                im = P.frame(s, k, n, gi)
                for a, b, lay in texts:
                    if a <= gi < b:
                        alpha = min(1.0, (gi - a + 1) / 2)
                        if alpha < 1:
                            lay2 = lay.copy(); lay2.putalpha(lay.getchannel('A').point(lambda v: int(v * alpha)))
                        else:
                            lay2 = lay
                        im = Image.alpha_composite(im.convert('RGBA'), lay2).convert('RGB')
                a = np.asarray(im, np.float32) / 255
                a = a * vig + grains[gi % len(grains)][..., None] * (0.6 + 0.4 * a)
                if gi in flashes:
                    fl = flashes[gi]; a = a * (1 - fl) + np.array(E.get('flash_rgb', [1.0, 0.93, 0.82]), np.float32) * fl
                pr.stdin.write((np.clip(a, 0, 1) * 255).astype(np.uint8).tobytes())
                gi += 1
        pr.stdin.close(); pr.wait()
    finally:
        unlock(fd)
    return nF


# ---------- audio ----------
def mux(R, E, var, music, video, out_path, scratch):
    bpm = var['bpm']; _, nF, sec = shot_frames(E, bpm, var.get('phase', 0.0))
    dur = nF / FPS
    wav = f'{scratch}/mix_{var["id"]}_{music["id"] if music else "none"}.wav'
    if music:
        tempo = bpm / music['src_bpm']
        f = [f"atrim=start={music['start']}:duration={dur * tempo + 0.5}", 'asetpts=PTS-STARTPTS']
        if abs(tempo - 1) > 1e-4:
            f.append(f'atempo={tempo:.5f}')
        f.append(f'atrim=duration={dur}')
        dip = E.get('dip')
        if dip:
            a, b = sec(dip['from']), sec(dip['to'])
            f.append(f"volume=volume='if(between(t,{a:.3f},{b:.3f}),{10 ** (dip.get('db', -9) / 20):.3f},1)':eval=frame")
            f.append(f"lowpass=f={dip.get('lowpass', 700)}:enable='between(t,{a:.3f},{b:.3f})'")
        lift = music.get('head_lift_db')       # loop seam: lift a soft first beat so the restart lands hard
        if lift:
            hs, x = music.get('head_lift_s', 0.15), 0.02
            gl = 10 ** (lift / 20)
            f.append(f"volume=volume='if(lt(t,{hs - x:.3f}),{gl:.3f},if(lt(t,{hs:.3f}),{gl:.3f}+(1-{gl:.3f})*(t-{hs - x:.3f})/{x},1))':eval=frame")
        f.append(f"volume={music.get('gain_db', 0)}dB")
        f.append(f'afade=t=out:st={dur - 0.03:.3f}:d=0.03')
        chain = ','.join(f)
        inputs = ['-i', os.path.expanduser(music['file'])]
        fc = f'[0:a]{chain}[m]'
        boom = E.get('boom')
        if boom and music.get('boom', True):
            inputs += ['-i', os.path.expanduser(boom['file'])]
            ms = int(sec(boom['at']) * 1000)
            fc += f";[1:a]atrim=duration={boom.get('dur', 1.6)},afade=t=out:st={boom.get('dur', 1.6) - 0.4}:d=0.4,volume={boom.get('gain_db', -6)}dB,adelay={ms}|{ms}[b];[m][b]amix=inputs=2:normalize=0:duration=first[x]"
            last = 'x'
        else:
            last = 'm'
        fc += f';[{last}]aresample=48000[o]'
        raw = wav.replace('.wav', '.raw.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[o]', '-ac', '2',
                        '-t', f'{dur:.3f}', raw], check=True)
        # two-pass loudness: a 9 s clip is too short for loudnorm's dynamic mode, so measure, add gain, limit
        m = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', raw, '-af', 'ebur128', '-f', 'null', '-'],
                           capture_output=True, text=True).stderr
        I = float(m.split('Summary:')[1].split('I:')[1].split('LUFS')[0])
        g = E.get('lufs', -14.0) - I
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af',
                        f'volume={g:.2f}dB,alimiter=limit=0.75:attack=1:release=40:level=false',
                        '-ar', '48000', wav], check=True)
        os.remove(raw)
    else:   # silent bed: IG needs an audio stream; the trending song is added in the app
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-t', f'{dur:.3f}', wav], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out_path],
                   check=True)
    os.remove(wav)


def sheet(R, E, var, out_path):
    frames, nF, sec = shot_frames(E, var['bpm'], var.get('phase', 0.0))
    W, H = 180, 320
    P = Painter(R, E, W, H)
    cols = 12; rows = (len(frames) + cols - 1) // cols
    im = Image.new('RGB', (cols * W, rows * (H + 16)), 'black'); d = ImageDraw.Draw(im)
    for i, (s, f0, f1) in enumerate(frames):
        fr = P.frame(s, (f1 - f0) // 2, f1 - f0, f0)
        x, y = (i % cols) * W, (i // cols) * (H + 16)
        im.paste(fr, (x, y + 16)); d.text((x + 2, y + 2), f"{i + 1} {f0 / FPS:.2f} {(f1 - f0)}f {s['img'][:14]}", fill='yellow')
    im.save(out_path, quality=85)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('reel'); ap.add_argument('--final', action='store_true'); ap.add_argument('--sheet', action='store_true')
    ap.add_argument('--only', default=None)
    ap.add_argument('--edit', default='edit.json', help='edit file in the reel dir (e.g. edit-jackloop.json for a re-cut to another song)')
    ap.add_argument('--outdir', default='out', help='output dir, relative to the reel dir (e.g. out/jackloop)')
    a = ap.parse_args()
    R = os.path.abspath(a.reel); E = json.load(open(f'{R}/{a.edit}'))
    OUT = f'{R}/{a.outdir}'
    os.makedirs(OUT, exist_ok=True)
    scratch = f"{SCRATCH}/{os.path.basename(R)}"; os.makedirs(scratch, exist_ok=True)
    variants = [v for v in E['variants'] if not a.only or v['id'] == a.only]
    if a.sheet:
        sheet(R, E, variants[0], f'{OUT}/shots_sheet.jpg'); print(f'{OUT}/shots_sheet.jpg'); return
    W, H = (1080, 1920) if a.final else (540, 960)
    tag = '' if a.final else '-draft'
    times = {}
    for v in variants:
        t0 = time.time()
        pic = f'{scratch}/pic_{v["id"]}{tag}.mp4'
        render_picture(R, E, v, W, H, pic, f'{E["slug"]} picture {v["id"]}{tag}')
        musics = [m for m in E['music'] if m['id'] in v.get('music', [])] or [None]
        if v.get('also_silent') and None not in musics:   # same picture, silent bed, for adding the song in the IG app
            musics.append(None)
        for m in musics:
            name = f"{E['slug']}-{v['id']}" + (f"-{m['id']}" if m else ('-nomusic' if v.get('also_silent') else '')) + tag + '.mp4'
            tmp = f'{scratch}/{name}'
            mux(R, E, v, m, pic, tmp, scratch)
            shutil.move(tmp, f'{OUT}/{name}')
            print('wrote', f'{OUT}/{name}')
        os.remove(pic)
        times[v['id']] = round((time.time() - t0) / 60, 2)
    print('minutes per variant', times)


if __name__ == '__main__':
    main()

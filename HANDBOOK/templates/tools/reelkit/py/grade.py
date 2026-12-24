#!/usr/bin/env python3
"""reelkit grade: one global film grade over a finished render, in one ffmpeg pass (picture only; audio is copied if present).

  python grade.py <in.mp4> <out.mp4> [--preset attention-doc] [--strength 1.0] [--crf 18] [--x264 faster] [--no-grain]
  python grade.py --still <in.png> <out.png> [--preset ...]     # grade one frame (for tuning against reference stills)
  python grade.py --list                                         # list presets

Timeline option (the build applies it to the rendered picture before the mux, drafts included):
  "post_grade": "attention-doc"   or   {"preset": "attention-doc", "strength": 0.8, "grain": false, "vignette": 0.7}

Chain (all in RGB at BT.709, then back to BT.709 yuv420p):
  1. eq saturation (slight mid desaturation; the S-curve adds saturation back to the extremes)
  2. curves: S-curve with crushed blacks (toe), per-channel warm highlights / neutral shadows
  3. bloom: highlights above a knee, blurred (sigma scales with width), warm-tinted, screen-blended
  4. oval vignette: a multiply mask (elliptical, smoothstep falloff) generated at the video size
  5. fine moving luma grain (temporal + uniform)
Every preset value is scaled by --strength (0 = untouched, 1 = preset, >1 = stronger)."""
import json, os, subprocess, sys, tempfile, hashlib

PRESETS = {
    # @attentioncompound doc look (r13 ref De9yb6rMm2s): crushed blacks, S-curve contrast, warm highlights, slight mid desat,
    # blooming highlights, heavy oval vignette on everything, fine moving grain. Tuned on r11 frames vs ref shots 41/59/80/128.
    'attention-doc': {
        # measured (mean of the 4 tuning frames, 0-255): ref p1 9.7 p50 48-85 p95 193-218 p99 220-241 std 60-67 sat .36-.55 warm-hi +11..+18
        # r11 raw: p1 10.7 p50 60 p95 162 p99 198 std 49 warm-hi -4 | graded: p1 5.5 p50 55 p95 196 p99 229 std 62 sat .36 warm-hi +17.6
        'sat': 0.94,                # eq saturation before the curve (the S-curve pushes saturation back up at the ends)
        'toe': 0.055,               # input level crushed to black (the bottom ~5 %)
        'floor': 0.0,               # output level at the toe
        'mid': 0.08,                # mid-tone lift (ref faces sit brighter than ours)
        'contrast': 0.16,           # S strength around mid grey
        'shoulder': 0.84,           # input level that already reaches ~0.985 (bright, blooming highlights)
        'warm': 0.035,              # highlights: +R, -B (per-channel curve offset at 0.75-0.9)
        'shadow_tint': 0.0,         # + = warm shadows, - = cool shadows
        'bloom': 0.40,              # screen opacity of the blurred highlight layer
        'bloom_knee': 0.62,         # bloom starts above this level
        'bloom_sigma': 0.026,       # blur sigma as a fraction of the frame width
        'vignette': 0.50,           # darkening at the corners (0..1)
        'vig_inner': 0.50,          # ellipse radius (fraction of the half-axes) where the falloff starts
        'vig_outer': 1.45,          # where it reaches full strength
        'vig_round': 0.62,          # 0 = follow the frame aspect (tall oval on 9:16), 1 = a circle; in between = soft oval
        'lift': 0.035,              # black floor after the vignette (~9/255 in RGB; the ref never sits at pure 0)
        'grain': 7,                 # luma noise strength (ffmpeg noise c0s), temporal
    },
    # gentler variant for reels that only need the doc finish (same family, about half as strong)
    'doc-soft': {
        'sat': 0.97, 'toe': 0.03, 'floor': 0.0, 'mid': 0.04, 'contrast': 0.09, 'shoulder': 0.92, 'warm': 0.02, 'shadow_tint': 0.0,
        'bloom': 0.2, 'bloom_knee': 0.7, 'bloom_sigma': 0.022, 'vignette': 0.32, 'vig_inner': 0.55, 'vig_outer': 1.5, 'vig_round': 0.6,
        'lift': 0.025, 'grain': 4,
    },
}
NEUTRAL = {'lift': 0.0, 'mid': 0.0, 'sat': 1.0, 'toe': 0.0, 'floor': 0.0, 'contrast': 0.0, 'shoulder': 1.0, 'warm': 0.0, 'shadow_tint': 0.0, 'bloom': 0.0,
           'vignette': 0.0, 'grain': 0}
SHAPE = ('bloom_knee', 'bloom_sigma', 'vig_inner', 'vig_outer', 'vig_round')   # not scaled by strength


def preset(name='attention-doc', strength=1.0, **over):
    if isinstance(name, dict): over = {**name, **over}; name = over.pop('preset', 'attention-doc'); strength = over.pop('strength', strength)
    P = dict(PRESETS[name])
    for k, v in NEUTRAL.items():
        if k in P: P[k] = v + (P[k] - v) * strength
    for k, v in over.items():
        if v is False and k in ('grain', 'bloom', 'vignette'): P[k] = 0
        elif v is not None and (k in P or k in NEUTRAL or k in SHAPE): P[k] = float(v)
    return P


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'json', path],
                         capture_output=True, text=True).stdout
    s = json.loads(out)['streams'][0]; return s['width'], s['height']


def has_audio(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout
    return bool(out.strip())


def curve_points(P):
    """Master: crushed toe -> S around the middle -> soft shoulder. Red/blue: warm highlights (and optional shadow tint)."""
    import math
    toe, fl, c, sh = P['toe'], P['floor'], P['contrast'], P['shoulder']
    def f(x):
        if x <= toe: return fl * (x / toe) ** 2 if toe > 0 else fl
        if x >= sh: return 1.0 if sh >= 1 else 0.985 + 0.015 * (x - sh) / (1 - sh)
        u = (x - toe) / (sh - toe)
        u = u + P.get('mid', 0) * math.sin(math.pi * u)            # mid-tone lift (+) / drop (-), ends fixed
        return fl + (0.985 - fl) * (u - c * math.sin(2 * math.pi * u) / (2 * math.pi) * 2)
    xs = sorted({0.0, round(toe, 4), 0.12, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, round(sh, 4), 1.0})
    master = ' '.join(f'{x:.4f}/{min(1, max(0, f(x))):.4f}' for x in xs)
    w, st = P['warm'], P['shadow_tint']
    r = f"0/0 0.25/{0.25 + st:.4f} 0.6/{0.6 + w * 0.6:.4f} 0.85/{min(1, 0.85 + w):.4f} 1/1"
    b = f"0/0 0.25/{0.25 - st:.4f} 0.6/{0.6 - w * 0.6:.4f} 0.85/{0.85 - w:.4f} 1/{1 - w * 0.4:.4f}"
    return master, r, b


def make_mask(w, h, P, path):
    """Oval vignette multiply mask (grey PNG, white centre)."""
    inner, outer, rnd, k = P['vig_inner'], P['vig_outer'], P['vig_round'], P['vignette']
    try:
        import numpy as np
        from PIL import Image
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        ax, ay = w / 2, h / 2; m = (ax * ay) ** 0.5            # blend the half-axes toward a circle by vig_round
        ax, ay = ax + (m - ax) * rnd, ay + (m - ay) * rnd
        d = np.sqrt(((xx - w / 2) / ax) ** 2 + ((yy - h / 2) / ay) ** 2)
        u = np.clip((d - inner) / (outer - inner), 0, 1); u = u * u * (3 - 2 * u)
        v = 1 - k * u
        Image.fromarray(np.clip(v * 255 + 0.5, 0, 255).astype(np.uint8), 'L').convert('RGB').save(path)
    except ImportError:   # plain ffmpeg fallback
        m = (w * h / 4) ** 0.5; ax = w / 2 + (m - w / 2) * rnd; ay = h / 2 + (m - h / 2) * rnd
        e = (f"st(0,clip((hypot((X-{w/2})/{ax},(Y-{h/2})/{ay})-{inner})/{outer - inner},0,1));255*(1-{k}*ld(0)*ld(0)*(3-2*ld(0)))")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black:s={w}x{h}:d=0.04', '-frames:v', '1',
                        '-vf', f"format=gray,geq=lum='{e}',format=rgb24", path], check=True)
    return path


def graph(w, h, P):
    master, r, b = curve_points(P)
    sig = max(1.0, P['bloom_sigma'] * w); knee = P['bloom_knee']
    g = [f"[0:v]format=yuv444p,eq=saturation={P['sat']:.3f},"
         f"scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int,format=gbrp,"
         f"curves=master='{master}':red='{r}':blue='{b}'"]
    last = 'c'
    g[-1] += f'[{last}]'
    if P['bloom'] > 0.001:
        g.append(f"[{last}]split[a][bsrc]")
        g.append(f"[bsrc]curves=all='0/0 {knee:.3f}/0 {min(0.99, knee + (1 - knee) * 0.6):.3f}/0.55 1/1',gblur=sigma={sig:.1f}:steps=3,"
                 f"colorchannelmixer=rr=1:gg=0.9:bb=0.72[bl]")
        g.append(f"[a][bl]blend=all_mode=screen:all_opacity={P['bloom']:.3f}[bm]"); last = 'bm'
    if P['vignette'] > 0.001:
        g.append(f"[1:v]format=gbrp[mk]")
        g.append(f"[{last}][mk]blend=all_mode=multiply:shortest=1[vg]"); last = 'vg'
    if P.get('lift', 0) > 0.0005:   # black floor after the vignette (the ref's blacks sit at ~7/255, never 0)
        g.append(f"[{last}]curves=all='0/{P['lift']:.4f} 0.5/{0.5 + P['lift'] * 0.5:.4f} 1/1'[lf]"); last = 'lf'
    tail = f"[{last}]scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p"
    if P['grain'] > 0: tail += f",noise=c0s={P['grain']:.1f}:c0f=t+u"
    g.append(tail + '[out]')
    return ';'.join(g)


TAGS = ['-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']


def grade(src, dst, P=None, crf=18, x264='faster', still=False, log=print):
    P = P or preset()
    w, h = probe(src)
    tmpd = tempfile.mkdtemp(prefix='grade_'); mask = make_mask(w, h, P, os.path.join(tmpd, f'mask_{w}x{h}.png'))
    fg = graph(w, h, P)
    if still:   # PNG/JPG in -> graded PNG out (input taken as full-range RGB, so go through BT.709 tv the same way a frame would)
        # the still path converts RGB -> BT.709 tv yuv first (as the renderer does), then grades exactly like the video path
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-loop', '1', '-i', mask, '-filter_complex',
               '[0:v]scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd,format=yuv420p[y0];' + fg.replace('[0:v]', '[y0]')
               + ';[out]scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd,format=rgb24[o2]', '-map', '[o2]', '-frames:v', '1', dst]
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-loop', '1', '-i', mask, '-filter_complex', fg, '-map', '[out]']
        if has_audio(src): cmd += ['-map', '0:a', '-c:a', 'copy']
        cmd += ['-c:v', 'libx264', '-preset', x264, '-crf', str(crf), '-profile:v', 'high', '-pix_fmt', 'yuv420p'] + TAGS + ['-movflags', '+faststart', dst]
    p = subprocess.run(cmd, capture_output=True, text=True)
    try: os.remove(mask); os.rmdir(tmpd)
    except OSError: pass
    if p.returncode: raise SystemExit('grade failed: ' + p.stderr[-800:])
    return dst


def key(src, P):   # cache key for the build: input file identity + preset values
    st = os.stat(src); return hashlib.sha1(json.dumps([st.st_size, st.st_mtime, P], sort_keys=True).encode()).hexdigest()[:12]


def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); sys.exit(0)
    if a[0] == '--list': print(json.dumps(PRESETS, indent=1)); sys.exit(0)
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    still = '--still' in a
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or a[i - 1] not in ('--preset', '--strength', '--crf', '--x264', '--set'))]
    src, dst = pos[0], pos[1]
    over = {}
    for kv in [a[i + 1] for i, x in enumerate(a) if x == '--set']:   # --set vignette=0.5 (repeatable)
        k, v = kv.split('='); over[k] = float(v)
    if '--no-grain' in a: over['grain'] = False
    P = preset(opt('--preset', 'attention-doc'), float(opt('--strength', 1.0)), **over)
    grade(src, dst, P, crf=int(opt('--crf', 18)), x264=opt('--x264', 'faster'), still=still)
    print(dst)


if __name__ == '__main__': main()

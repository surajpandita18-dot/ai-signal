# painting-decode picture renderer: one high-res painting -> 1080x1920 30 fps camera moves (eased Ken Burns between crop
# boxes), the ref's short centred white captions, cover (frame 0) and end card. Audio is made by pd_audio.py.
# Runs in tools/remake-venv (numpy + cv2 + PIL):
#   ~/Projects/ai-signal/tools/remake-venv/bin/python pd_render.py <reel-dir> [--draft] [--stills 0,3.2,10] [--cover]
# Reads <reel>/episode.json (painting, shots, look) + <reel>/build/timing.json (pd_audio.py: chunk/line times, duration).
# Writes build/picture[_draft].mp4 (no audio), out/cover.png, build/stills/*.jpg, timeline.json (for preflight).
#
# Camera model: a box = [cx, cy, w] in % of the painting (centre x, centre y, frame width as % of the painting width);
# its height follows the 9:16 frame. Boxes may exceed the painting only with "fit" (letterbox on the dark background).
# Shot i runs from its anchor (a caption chunk id like "l03.1", or seconds) to the next shot's anchor.
#   "box": start box, "to": end box (optional: slow push/pan/pull inside the shot, eased in-out-sine)
#   "glide": seconds the camera travels from where it was to "box" (eased smoothstep, zoom in log space); 0 = hard cut
#   "dissolve": seconds of cross-dissolve from the previous picture instead (cover -> first shot, end card)
#   "fit": true lets the box leave the painting (dark border), for full views; "card": "end" draws the end-card text
#   "inset": {"src", "zoom", "push", "focus", "y"} shows a second real image full-frame instead (see inset_img; hard cuts)
import argparse, json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = {k: os.path.join(HERE, 'fonts', v) for k, v in {
    'bold': 'Montserrat-Bold.woff2', 'reg': 'Montserrat-Regular.woff2',
    'serif_i': 'PlayfairDisplay-Italic-wght.ttf', 'serif': 'PlayfairDisplay-wght.ttf'}.items()}

ap = argparse.ArgumentParser()
ap.add_argument('reel'); ap.add_argument('--draft', action='store_true')
ap.add_argument('--stills', default=''); ap.add_argument('--cover', action='store_true')
ap.add_argument('--out', default='')
A = ap.parse_args()
R = os.path.abspath(A.reel)
E = json.load(open(f'{R}/episode.json'))
_mj = f'{R}/build/voice/manifest.json'
if os.path.exists(_mj) and os.path.getmtime(f'{R}/build/timing.json') < os.path.getmtime(_mj):
    sys.exit('timing.json is older than the voice manifest: run `build.py <reel> timing` first (r37 v2 stale-timing bug)')
TM = json.load(open(f'{R}/build/timing.json'))
LOOK = {'bg': [24, 23, 22], 'cap_size': 62, 'cap_y': 1440, 'cap_width': 920, 'cap_shadow': 0.75, 'vignette': 0.10,
        'grain': 0.0, 'chip_y': 318, 'chip_size': 42, 'amber': [242, 178, 64], 'cover_hold': 1.0, **E.get('look', {})}
FPS = 30
OW, OH = (540, 960) if A.draft else (1080, 1920)
S = OW / 1080.0                      # layout scale (all layout numbers are written for 1080x1920)
DUR = TM['duration']
NF = int(round(DUR * FPS))

# ---------- painting pyramid ----------
src = cv2.imread(os.path.join(R, E['painting']), cv2.IMREAD_COLOR)
if src is None: sys.exit(f'cannot read {E["painting"]}')
if E.get('trim'):   # [left, top, right, bottom] px to cut off (scan edges, added strips)
    l_, t_, r_, b_ = E['trim']; src = src[t_:src.shape[0] - b_, l_:src.shape[1] - r_].copy()
PH, PW = src.shape[:2]
PYR = [src]
while PYR[-1].shape[1] > 1200: PYR.append(cv2.pyrDown(PYR[-1]))
if A.draft: PYR[0] = None            # never sample full res for drafts
BG = tuple(int(c) for c in LOOK['bg'][::-1])   # BGR

def box_px(b, fit=False):
    """[cx, cy, w] % -> (cx, cy, w, h) in painting pixels, clamped inside the painting unless fit."""
    cx, cy, w = b[0] / 100 * PW, b[1] / 100 * PH, b[2] / 100 * PW
    h = w * 16 / 9
    if not fit:
        if h > PH: h = PH; w = h * 9 / 16
        if w > PW: w = PW; h = w * 16 / 9
        cx = min(max(cx, w / 2), PW - w / 2); cy = min(max(cy, h / 2), PH - h / 2)
    return np.array([cx, cy, w, h], float)

_FILL = {}
def fill_bg():
    """look.fit_fill = "blur": the letterbox bars of full views show the same painting, blurred (fit_fill_blur px at 1080) and
    darkened (x fit_fill_dark), instead of flat dark (r39 QC nit 12: full views read small on a phone)"""
    if 'bg' not in _FILL:
        sm = PYR[-1]; h, w = sm.shape[:2]; k = max(OW / w, OH / h)
        im = cv2.resize(sm, (int(math.ceil(w * k)), int(math.ceil(h * k))), interpolation=cv2.INTER_LINEAR)
        y0 = (im.shape[0] - OH) // 2; x0 = (im.shape[1] - OW) // 2; im = im[y0:y0 + OH, x0:x0 + OW]
        sig = float(LOOK.get('fit_fill_blur', 40)) * S
        im = cv2.GaussianBlur(cv2.resize(im, (OW // 4, OH // 4)), (0, 0), sig / 4); im = cv2.resize(im, (OW, OH))
        _FILL['bg'] = (im.astype(np.float32) * float(LOOK.get('fit_fill_dark', 0.4))).astype(np.uint8)
    return _FILL['bg']

def warp(b, an=None, fill=False):
    """render camera box b=(cx,cy,w,h) px to an OWxOH BGR frame. an = (C, A): anamorphic view, source = C + A (p - C)"""
    cx, cy, w, h = b; s = w / OW
    L = int(np.clip(round(math.log2(max(s, 1e-6))), 0, len(PYR) - 1))
    if PYR[L] is None: L = 1
    k = 2 ** L; img = PYR[L]
    sx = s / k; x0 = (cx - w / 2) / k; y0 = (cy - h / 2) / k
    M = np.array([[sx, 0, x0 + 0.5 * sx - 0.5], [0, sx, y0 + 0.5 * sx - 0.5]], np.float32)
    if an is not None:
        C, A = an[0], an[1]; rd = an[2] if len(an) > 2 else 0.0; o = np.array([cx - w / 2, cy - h / 2])
        th = math.radians(rd); Ro = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]); Cc = np.array([cx, cy])
        Mf = np.zeros((2, 3)); Mf[:, :2] = A @ Ro * s; Mf[:, 2] = A @ (Cc + Ro @ (o - Cc) - C) + C + (A @ Ro * s) @ np.array([0.5, 0.5])
        M0 = M; M = (Mf / k).astype(np.float32); M[:, 2] -= 0.5
        interp = cv2.INTER_CUBIC if sx < 1 else cv2.INTER_LINEAR
        out = cv2.warpAffine(img, M, (OW, OH), flags=interp | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=BG)
        # the squeeze leaves the frame outside the painting empty: fill it with a soft, dark, unsqueezed copy (r37 QA)
        gx, gy = np.meshgrid(np.arange(OW, dtype=np.float32), np.arange(OH, dtype=np.float32))
        u = M[0, 0] * gx + M[0, 1] * gy + M[0, 2]; v = M[1, 0] * gx + M[1, 1] * gy + M[1, 2]
        hh, ww = img.shape[:2]; m = ((u < 0) | (v < 0) | (u > ww - 1) | (v > hh - 1)).astype(np.float32)
        if m.max() == 0: return out
        bd = cv2.warpAffine(img, M0, (OW, OH), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        bd = cv2.GaussianBlur(cv2.resize(bd, (OW // 8, OH // 8)), (0, 0), 6); bd = cv2.resize(bd, (OW, OH)) * 0.4
        m = cv2.GaussianBlur(m, (0, 0), 3 * OW / 1080)[..., None]
        return (out * (1 - m) + bd * m).astype(np.uint8)
    interp = cv2.INTER_CUBIC if sx < 1 else cv2.INTER_LINEAR
    out = cv2.warpAffine(img, M, (OW, OH), flags=interp | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=BG)
    if fill and LOOK.get('fit_fill') == 'blur':
        x0, y0, x1, y1 = painting_rect(b)
        if x0 > 0.5 or y0 > 0.5 or x1 < OW - 0.5 or y1 < OH - 0.5:
            m = np.ones((OH, OW), np.uint8)
            m[max(0, int(round(y0))):max(0, int(round(y1))), max(0, int(round(x0))):max(0, int(round(x1)))] = 0
            bg = fill_bg(); out = np.where(m[..., None] > 0, bg, out)
    return out

def painting_rect(b):
    """where the painting's edges land on screen for camera box b (for frame lines on fit shots)"""
    cx, cy, w, h = b; s = w / OW
    x0 = (0 - (cx - w / 2)) / s; y0 = (0 - (cy - h / 2)) / s
    return x0, y0, x0 + PW / s, y0 + PH / s

# ---------- timing ----------
CH = {c['id']: c for c in TM['chunks']}
def word_time(spec):
    """'l10.1:this' -> onset (s) of that word in that caption chunk; 'l10.1' -> the chunk's first word"""
    cid, _, w = spec.partition(':')
    if cid not in CH: sys.exit(f'unknown chunk {cid}')
    ws = CH[cid].get('words') or [{'w': '', 't': CH[cid]['t0']}]
    if not w: return ws[0]['t']
    nw = lambda x: ''.join(ch for ch in x.lower() if ch.isalnum())
    for x in ws:
        if nw(x['w']) == nw(w): return x['t']
    sys.exit(f'word {w!r} not in chunk {cid}: {[x["w"] for x in ws]}')
def anchor(a):
    if isinstance(a, (int, float)): return float(a)
    if a in CH: return CH[a]['t0'] - 0.12
    if a.endswith('.end') and a[:-4] in {l['id'] for l in TM['lines']}:
        return next(l for l in TM['lines'] if l['id'] == a[:-4])['t1']
    sys.exit(f'unknown shot anchor {a}')
SH = []
for i, s in enumerate(E['shots']):
    if i == 0: t0 = 0.0
    elif 'on' in s:   # sync rule (LEARNINGS 14): the camera ARRIVES on the key word: glide/dissolve ends at its onset
        land = word_time(s['on']) + float(s.get('offset', 0)); t0 = land - float(s.get('glide', s.get('dissolve', 0)))
    else: t0 = anchor(s['at'])
    SH.append({**s, 't0': max(0.0, t0), 'land': round(t0 + float(s.get('glide', s.get('dissolve', 0))), 3)})
for i, s in enumerate(SH): s['t1'] = SH[i + 1]['t0'] if i + 1 < len(SH) else DUR + 1
def ease_sine(u): return 0.5 - 0.5 * math.cos(math.pi * min(max(u, 0), 1))
def smooth(u): u = min(max(u, 0), 1); return u * u * u * (u * (6 * u - 15) + 10)   # smootherstep
def lerp_box(a, b, u):
    out = a + (b - a) * u
    out[2] = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u); out[3] = out[2] * 16 / 9
    return out

def cam(i, t, depth=0):
    """camera box of shot i at time t (t inside the shot)"""
    s = SH[i]; fit = bool(s.get('fit'))
    A0 = box_px(s['box'], fit); A1 = box_px(s.get('to', s['box']), fit or bool(s.get('fit_to')))
    g = float(s.get('glide', 0)) if i > 0 and not s.get('dissolve') else 0.0
    dur = max(0.05, s['t1'] - s['t0'])
    # the in-shot move runs over the whole shot so motion never stops dead at the glide end
    drift = lerp_box(A0, A1, ease_sine((t - s['t0']) / dur)) if 'to' in s else A0
    if g > 0 and t < s['t0'] + g and depth < 1:
        prev = cam(i - 1, s['t0'] - 1e-3, depth + 1)
        return lerp_box(prev, drift, smooth((t - s['t0']) / g))
    return drift

def anam_at(i, t):
    """shot key "anam": {"c": [x%, y%], "angle": deg, "k": 0.2, "from": 1.0, "morph": 2.0, "delay": 0}: the view squeezes along
    the axis at angle (deg, image y down) by a factor going from `from` to k, starting delay s after the shot lands
    (anamorphosis: the stretched skull in Holbein's Ambassadors snaps into shape)."""
    a = SH[i].get('anam'); ro = SH[i].get('roll')
    rd = 0.0
    if ro:   # "roll": {"from": deg, "to": deg, "dur": s, "delay": s}: the frame tilts like a viewer's head (r37 "tilt your head")
        ur = smooth((t - SH[i].get('land', SH[i]['t0']) - float(ro.get('delay', 0))) / max(0.05, float(ro.get('dur', 0.6))))
        rd = float(ro.get('from', 0)) + (float(ro['to']) - float(ro.get('from', 0))) * ur
    if not a:
        return None if not rd else (np.array([PW / 2, PH / 2]), np.eye(2), rd)
    u = smooth((t - SH[i].get('land', SH[i]['t0']) - float(a.get('delay', 0))) / max(0.05, float(a.get('morph', 2.0))))
    f = float(a.get('from', 1.0)) + (float(a['k']) - float(a.get('from', 1.0))) * u
    th = math.radians(float(a['angle'])); Rm = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    return np.array([a['c'][0] / 100 * PW, a['c'][1] / 100 * PH]), Rm @ np.diag([1 / f, 1.0]) @ Rm.T, rd

def shot_at(t):
    for i, s in enumerate(SH):
        if s['t0'] <= t < s['t1']: return i
    return len(SH) - 1

# ---------- text layers (RGBA, layout at 1080 scale then resized) ----------
def font(k, px): return ImageFont.truetype(FONT[k], max(8, int(round(px * S))))
def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= maxw * S or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    if len(lines) == 2 and len(lines[1].split()) == 1 and len(lines[0].split()) > 2:   # no orphan last word
        a = lines[0].split(); lines = [' '.join(a[:-1]), a[-1] + ' ' + lines[1]]
    return lines

def shadowed(layer_fn, blur=7, alpha=0.75, dy=3):
    """draw text twice: blurred dark shadow then white text"""
    sh = Image.new('RGBA', (OW, OH), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(sh), (0, 0, 0, int(255 * alpha)), dy * S)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * S))
    fg = Image.new('RGBA', (OW, OH), (0, 0, 0, 0)); layer_fn(ImageDraw.Draw(fg), None, 0)
    return Image.alpha_composite(sh, fg)

def caption_layer(text):
    f = font('bold', LOOK['cap_size']); lines = wrap(text, f, LOOK['cap_width'])
    lh = LOOK['cap_size'] * 1.18 * S; base = LOOK['cap_y'] * S
    def draw(d, col, dy):
        for k, ln in enumerate(lines):
            y = base - (len(lines) - 1 - k) * lh + dy
            d.text((OW / 2, y), ln, font=f, fill=col or (255, 255, 255, 255), anchor='ms')
    return shadowed(draw, 7, LOOK['cap_shadow'], 3)

def chip_layer(cy=None):
    """series chip, top band, left anchored: 'PAINTING DECODED · 01' with the number in amber"""
    f = font('bold', LOOK['chip_size']); x = 70 * S; y = (cy if cy is not None else LOOK['chip_y']) * S + LOOK['chip_size'] * S
    a, b = f"{E['series']} · ", E['ep']
    def draw(d, col, dy):
        d.text((x, y + dy), a, font=f, fill=col or (255, 255, 255, 240), anchor='ls')
        d.text((x + f.getlength(a), y + dy), b, font=f, fill=col or tuple(LOOK['amber']) + (255,), anchor='ls')
    return shadowed(draw, 6, 0.7, 2)

def cover_text_layer():
    """hook text above the painting + credit line under it"""
    cv = E['cover']; f = font('bold', cv.get('size', 74)); out = Image.new('RGBA', (OW, OH), (0, 0, 0, 0))
    lines = cv['hook'] if isinstance(cv['hook'], list) else wrap(cv['hook'], f, 960)
    amber = set(w.lower().strip('.,?!') for w in cv.get('amber', []))
    lh = cv.get('size', 74) * 1.16 * S; y0 = cv.get('hook_y', 560) * S - (len(lines) - 1) * lh
    def draw(d, col, dy):
        for k, ln in enumerate(lines):
            words = ln.split(); tw = f.getlength(ln); x = OW / 2 - tw / 2; y = y0 + k * lh + dy
            for w in words:
                c = col or ((tuple(LOOK['amber']) + (255,)) if w.lower().strip('.,?!') in amber else (255, 255, 255, 255))
                d.text((x, y), w, font=f, fill=c, anchor='ls'); x += f.getlength(w + ' ')
        if cv.get('credit'):
            fc = font('reg', 34); d.text((OW / 2, cv.get('credit_y', 1500) * S + dy), cv['credit'], font=fc,
                                         fill=col or (225, 220, 210, 235), anchor='ms')
    return Image.alpha_composite(out, shadowed(draw, 8, 0.8, 3))

def end_text_layer():
    ec = E['end_card']; out = Image.new('RGBA', (OW, OH), (0, 0, 0, 0))
    ft = font('serif_i', ec.get('title_size', 64)); fb = font('reg', 38); fm = font(ec.get('where_font', 'reg'), ec.get('where_size', 32))
    ftz = font(ec.get('tease_font', 'bold'), ec.get('tease_size', 38))
    def draw(d, col, dy):
        y = ec.get('title_y', 1130) * S + dy
        d.text((OW / 2, y), ec['title'], font=ft, fill=col or (255, 255, 255, 255), anchor='ms')
        d.text((OW / 2, y + ec.get('by_dy', 66) * S), ec['by'], font=fb, fill=col or (235, 230, 220, 255), anchor='ms')
        if ec.get('where'): d.text((OW / 2, y + ec.get('where_dy', 116) * S), ec['where'], font=fm,
                                   fill=col or tuple(ec.get('where_rgb', [200, 195, 185])) + (255,), anchor='ms')
        if ec.get('tease'): d.text((OW / 2, y + ec.get('tease_dy', 170) * S), ec['tease'], font=ftz,
                                   fill=col or tuple(LOOK['amber']) + (255,), anchor='ms')   # follow driver (r39 QC fix 7)
    return Image.alpha_composite(out, shadowed(draw, 6, 0.6, 2))

def to_np(im):
    a = np.asarray(im, np.float32) / 255.0
    return a[..., [2, 1, 0]], a[..., 3:4]   # BGR, alpha

CAPS = []
for c in TM['chunks']:
    if c.get('hide'): continue
    CAPS.append({'t0': c['t0'] - 0.05, 't1': c['t1'], 'text': c['caption'], 'L': None})
for c, nx in zip(CAPS, CAPS[1:]): c['t1'] = min(c['t1'], nx['t0'])   # never two captions on screen at once (QM4, r37 QA)

def plate_layer(text):
    """soft dark plate behind a caption, for bright paint (white pages, pale wood): blurred rounded box, alpha via frame luma"""
    f = font('bold', LOOK['cap_size']); lines = wrap(text, f, LOOK['cap_width'])
    lh = LOOK['cap_size'] * 1.18 * S; base = LOOK['cap_y'] * S; tw = max(f.getlength(l) for l in lines)
    y0 = base - (len(lines) - 1) * lh - LOOK['cap_size'] * 0.85 * S; y1 = base + LOOK['cap_size'] * 0.22 * S
    im = Image.new('RGBA', (OW, OH), (0, 0, 0, 0)); d = ImageDraw.Draw(im); px = 34 * S
    # kept tight under the baseline: preflight's caption scan reads a tall soft plate as text below y 1536 (r37 v3)
    d.rounded_rectangle((OW / 2 - tw / 2 - px, y0 - 14 * S, OW / 2 + tw / 2 + px, y1 + 8 * S), radius=int(22 * S), fill=(0, 0, 0, 255))
    im = im.filter(ImageFilter.GaussianBlur(11 * S))
    return to_np(im), (int(max(0, y0)), int(min(OH, y1)), int(max(0, OW / 2 - tw / 2)), int(min(OW, OW / 2 + tw / 2)))
CHIP = to_np(chip_layer()); CHIP_END = to_np(chip_layer(LOOK.get('end_chip_y', LOOK['chip_y'])))
COVER_T = to_np(cover_text_layer()) if E.get('cover') else None
END_T = to_np(end_text_layer()) if E.get('end_card') else None
yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32)
r = np.sqrt(((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2)
VIG = (1 - LOOK['vignette'] * np.clip((r - 0.55) / 0.85, 0, 1) ** 1.6)[..., None].astype(np.float32)
rng = np.random.default_rng(7)
GRAIN = [rng.normal(0, 1, (OH, OW, 1)).astype(np.float32) for _ in range(6)] if LOOK['grain'] > 0 else None

def over(f, layer, a=1.0):
    rgb, al = layer; al = al * a
    return f * (1 - al) + rgb * al

_by = np.arange(OH, dtype=np.float32) / S; _f = 24.0
CAP_BAND = np.clip(np.minimum((_by - (LOOK['cap_y'] - 80)) / _f, ((LOOK['cap_y'] + 50) - _by) / _f) + 0.5, 0, 1)[:, None, None].astype(np.float32)
COVER_END = LOOK['cover_hold']
END_T0 = next((s['t0'] for s in SH if s.get('card') == 'end'), None)
END_TXT0 = END_T0
if END_T0 is not None and LOOK.get('end_text_after_caption'):
    # the caption still on screen when the end card starts ends 0.15 s after its last spoken word, then the title fades in
    for c in CAPS:
        if c['t0'] < END_T0 < c['t1']:
            # last spoken word of THIS caption (a later uncaptioned line, e.g. a spoken tease, does not count)
            lastw = max((w['t1'] for w in TM.get('words', []) if w['t0'] < c['t1'] and w['t1'] >= c['t0']), default=None)
            if lastw is not None and lastw < c['t1']: c['t1'] = max(END_T0, lastw + 0.15)
            END_TXT0 = max(END_TXT0, c['t1'])

_INSETS = {}
def inset_img(sp, u):
    """a second real image (e.g. a public-domain photo of the painting's damage) full-frame instead of the painting:
    shot key "inset": {"src": "assets/x.png", "zoom": 1, "push": 0.03, "focus": [fx, fy], "y": 0.5}; fit to frame width x zoom,
    the focus point (fractions of the image) sits at (centre, y x height), slow push over the shot; dark bg fills the rest (r39)"""
    if sp['src'] not in _INSETS:
        im = cv2.imread(os.path.join(R, sp['src']), cv2.IMREAD_COLOR)
        if im is None: sys.exit(f'cannot read inset {sp["src"]}')
        _INSETS[sp['src']] = im
    im = _INSETS[sp['src']]; ih, iw = im.shape[:2]
    sc = OW / iw * float(sp.get('zoom', 1)) * (1 + float(sp.get('push', 0.03)) * smooth(u))
    fx, fy = sp.get('focus', [0.5, 0.5])
    M = np.float32([[sc, 0, OW / 2 - fx * iw * sc], [0, sc, OH * float(sp.get('y', 0.5)) - fy * ih * sc]])
    bg = tuple(int(c) for c in LOOK['bg'][::-1])
    return cv2.warpAffine(im, M, (OW, OH), flags=cv2.INTER_AREA if sc < 1 else cv2.INTER_CUBIC,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=bg).astype(np.float32) / 255.0

def wants_fill(s): return bool(s.get('fit')) and s.get('card') != 'end' and not s.get('no_fill')

_GR = {}
def inset_grain(n, amt):
    if 'g' not in _GR:
        rg = np.random.default_rng(11); _GR['g'] = [rg.normal(0, 1, (OH, OW, 1)).astype(np.float32) for _ in range(4)]
    return _GR['g'][n % 4] * float(amt)

def frame(n):
    t = n / FPS; i = shot_at(t); s = SH[i]
    if s.get('inset'):   # no camera/dissolve/ring on an inset shot: hard cut in and out
        img = inset_img(s['inset'], (t - s['t0']) / max(1e-3, s['t1'] - s['t0']))
        if s['inset'].get('grain'): img = img + inset_grain(n, s['inset']['grain'])
        b = cam(i, t)
    else:
        b = cam(i, t); img = warp(b, anam_at(i, t), fill=wants_fill(s)).astype(np.float32) / 255.0
    dis = float(s.get('dissolve', 0))
    if dis > 0 and i > 0 and t < s['t0'] + dis:
        pb = cam(i - 1, s['t0'] - 1e-3) if 'to' not in SH[i - 1] else cam(i - 1, min(t, SH[i - 1]['t1'] + dis))
        prev = warp(pb, anam_at(i - 1, min(t, SH[i - 1]['t1'])), fill=wants_fill(SH[i - 1])).astype(np.float32) / 255.0
        u = smooth((t - s['t0']) / dis)
        if i == 1 and COVER_T is not None: prev = over(prev, COVER_T)
        img = prev * (1 - u) + img * u
        if SH[i - 1].get('card') == 'end' or s.get('card') == 'end': pass
    if s.get('frame_line') or s.get('card') == 'end':
        x0, y0, x1, y1 = painting_rect(b)
        g = np.array(LOOK['amber'][::-1], np.float32) / 255 * 0.85
        t_ = max(1, int(round(4 * S)))
        cv2.rectangle(img, (int(x0) - t_, int(y0) - t_), (int(x1) + t_, int(y1) + t_), g.tolist(), t_)
    if s.get('ring'):   # amber ring around a small detail: [x%, y%, r%] of the painting (r as % of its width); fades in on landing
        px, py, pr = s['ring'][0] / 100 * PW, s['ring'][1] / 100 * PH, s['ring'][2] / 100 * PW
        cx, cy, w, h = b; sc = w / OW
        a = smooth((t - s.get('land', s['t0'])) / 0.3)
        if a > 0:
            ov = img.copy(); col = (np.array(LOOK['amber'][::-1], np.float32) / 255).tolist()
            cv2.circle(ov, (int((px - (cx - w / 2)) / sc), int((py - (cy - h / 2)) / sc)), max(6, int(pr / sc)), col,
                       max(2, int(round(5 * S))), cv2.LINE_AA)
            img = img * (1 - a) + ov * a
    img = img * VIG
    if GRAIN is not None: img = img + GRAIN[n % len(GRAIN)] * LOOK['grain']
    if i == 0 and COVER_T is not None:
        img = over(img, COVER_T)
    if END_T is not None and END_TXT0 is not None and t >= END_TXT0:
        img = over(img, END_T, smooth((t - END_TXT0) / 0.35))
    # series chip: frame 0 -> cover end (fade out), and the end card (chip loop)
    if t < COVER_END + 0.25: img = over(img, CHIP, 1 - smooth((t - COVER_END) / 0.25) if t > COVER_END else 1)
    elif END_T0 is not None and t >= END_T0: img = over(img, CHIP_END, smooth((t - END_T0) / 0.35))
    if s.get('cap_band') and any(c['t0'] <= t < c['t1'] for c in CAPS):
        img = img * (1 - CAP_BAND * float(s['cap_band']))   # shot key "cap_band": a soft black band behind the caption line (bright inset photos, r39)
    for c in CAPS:
        if c['t0'] <= t < c['t1']:
            if c['L'] is None: c['L'] = to_np(caption_layer(c['text'])); c['P'] = plate_layer(c['text'])
            a = min(1, (t - c['t0']) / 0.08, (c['t1'] - t) / 0.08)
            (prgb, pal), (y0, y1, x0, x1) = c['P']
            lum = float((img[y0:y1, x0:x1] @ np.array([0.114, 0.587, 0.299], np.float32)).mean()) if y1 > y0 and x1 > x0 else 0
            tgt = float(np.clip((lum - LOOK.get('plate_from', 0.42)) / 0.18, 0, 1)) * LOOK.get('plate_alpha', 0.55)
            c['pa'] = tgt if 'pa' not in c else 0.8 * c['pa'] + 0.2 * tgt
            if c['pa'] > 0.01: img = over(img, (prgb, pal), max(0, a) * c['pa'])
            img = over(img, c['L'], max(0, a))
        elif c['L'] is not None and t > c['t1'] + 1: c['L'] = None
    return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)

def write_timeline():
    tl = {'note': 'painting-decode timeline (for preflight): captions + shots',
          'captions': {'type': 'captions', 'y': LOOK['cap_y'], 'size': LOOK['cap_size'], 'font': 'Montserrat Bold'},
          'cues': [{'t0': round(c['t0'], 3), 't1': round(c['t1'], 3), 'caption': c['text']} for c in CAPS],
          'shots': [{k: v for k, v in s.items()} for s in SH]}
    json.dump(tl, open(f'{R}/timeline.json', 'w'), indent=1)

if A.stills:
    write_timeline()
    os.makedirs(f'{R}/build/stills', exist_ok=True)
    for x in A.stills.split(','):
        t = float(x); cv2.imwrite(f'{R}/build/stills/t{t:06.2f}.jpg', frame(int(round(t * FPS))), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print('stills ->', f'{R}/build/stills'); sys.exit(0)
if A.cover:
    os.makedirs(f'{R}/out', exist_ok=True)
    cv2.imwrite(f'{R}/out/cover.png', frame(0)); print('cover ->', f'{R}/out/cover.png'); sys.exit(0)

write_timeline()
out = A.out or f'{R}/build/picture{"_draft" if A.draft else ""}.mp4'
enc = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-preset', 'veryfast' if A.draft else 'medium', '-crf', '23' if A.draft else str(E.get('look', {}).get('master_crf', 18)),
       '-pix_fmt', 'yuv420p', '-threads', '4', out]
p = subprocess.Popen(enc, stdin=subprocess.PIPE)
import time; t0 = time.time()
for n in range(NF):
    p.stdin.write(frame(n).tobytes())
    if n % 300 == 0: print(f'  frame {n}/{NF}  {time.time() - t0:.0f}s', flush=True)
p.stdin.close(); p.wait()
print(f'picture -> {out}  ({NF} frames, {time.time() - t0:.0f}s)')

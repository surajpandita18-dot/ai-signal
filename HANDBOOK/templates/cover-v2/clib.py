"""Small cover toolkit (PIL) for @thinksafari covers-v2. 1080x1920."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
Image.MAX_IMAGE_PIXELS = None
W, H = 1080, 1920
RK = '/Users/surajpandita/Projects/ai-signal/tools/reelkit/fonts/'
SUP = '/System/Library/Fonts/Supplemental/'


def F(name, size):
    m = {
        'cond': SUP + 'DIN Condensed Bold.ttf',
        'impact': SUP + 'Impact.ttf',
        'i900': RK + 'inter-latin-900-normal.woff2',
        'i800': RK + 'inter-latin-800-normal.woff2',
        'i700': RK + 'inter-latin-700-normal.woff2',
        'i600': RK + 'inter-latin-600-normal.woff2',
        'i500': RK + 'inter-latin-500-normal.woff2',
        'serif': RK + 'instrument-serif-latin-400-italic.woff2',
        'mono': RK + 'JetBrainsMono-Bold.ttf',
        'monor': RK + 'JetBrainsMono-Regular.ttf',
    }
    if name in ('didot', 'bodoni'):
        return ImageFont.truetype(SUP + ('Didot.ttc' if name == 'didot' else 'Bodoni 72.ttc'), size, index=0)
    if name == 'didoti':
        return ImageFont.truetype(SUP + 'Didot.ttc', size, index=1)
    return ImageFont.truetype(m[name], size)


def load(p):
    return Image.open(p).convert('RGB')


def fill(im, cx=0.5, cy=0.5, zoom=1.0, w=W, h=H):
    """Scale to cover w x h (times zoom) and crop around fractional centre (cx, cy) of the source."""
    s = max(w / im.width, h / im.height) * zoom
    nw, nh = int(im.width * s + 0.5), int(im.height * s + 0.5)
    r = im.resize((nw, nh), Image.LANCZOS)
    x = int(min(max(cx * nw - w / 2, 0), nw - w))
    y = int(min(max(cy * nh - h / 2, 0), nh - h))
    return r.crop((x, y, x + w, y + h))


def crop_frac(im, x0, y0, x1, y1):
    return im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))


def blurfill(im, w=W, h=H, blur=40, dark=0.45):
    b = fill(im, w=w, h=h).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(b).enhance(dark)


def grade(im, bright=1.0, contrast=1.0, sat=1.0, tint=None, tint_a=0.0):
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Color(im).enhance(sat)
    if tint:
        im = Image.blend(im, Image.new('RGB', im.size, tint), tint_a)
    return im


def vgrad(im, y0, y1, a0, a1, color=(0, 0, 0)):
    """Linear vertical overlay from alpha a0 at y0 to a1 at y1 (0..255)."""
    ov = Image.new('RGBA', im.size, color + (0,))
    a = np.zeros((im.height, 1), np.float32)
    ys = np.arange(im.height)
    t = np.clip((ys - y0) / max(1, (y1 - y0)), 0, 1)
    a[:, 0] = np.where((ys >= min(y0, y1)) & (ys <= max(y0, y1)), a0 + (a1 - a0) * t, 0)
    alpha = Image.fromarray(np.repeat(a, im.width, 1).astype(np.uint8), 'L')
    ov.putalpha(alpha)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def band(im, y0, y1, alpha, color=(0, 0, 0)):
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle([0, y0, im.width, y1], fill=color + (alpha,))
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def vignette(im, strength=0.55, power=2.2):
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / np.sqrt(2)
    m = 1 - strength * np.clip(d, 0, 1) ** power
    a = np.asarray(im).astype(np.float32) * m[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def grain(im, amt=0.035, seed=7):
    rng = np.random.default_rng(seed)
    a = np.asarray(im).astype(np.float32)
    n = rng.normal(0, 255 * amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def tw(font, txt, track=0):
    if not track:
        b = font.getbbox(txt)
        return b[2] - b[0]
    return sum(font.getbbox(c)[2] - font.getbbox(c)[0] if c != ' ' else font.getlength(' ') for c in txt) + track * (len(txt) - 1)


def fit(name, txt, max_w, start, track=0, min_size=20):
    s = start
    while s > min_size and tw(F(name, s), txt, track) > max_w:
        s -= 2
    return F(name, s)


def _draw_run(d, x, y, txt, font, fill, track):
    if not track:
        b = font.getbbox(txt)
        d.text((x - b[0], y), txt, font=font, fill=fill)
        return
    for c in txt:
        b = font.getbbox(c)
        d.text((x - b[0], y), c, font=font, fill=fill)
        x += (b[2] - b[0] if c != ' ' else font.getlength(' ')) + track


def line(im, y, runs, align='center', x=None, shadow=(0, 0, 0, 200), sh_blur=14, sh_off=(0, 4), track=0, glow=None):
    """runs: list of (text, font, fill). Draws one line at top y (font top). Returns (x0, x1)."""
    widths = [tw(f, t, track) for t, f, _ in runs]
    sp = 0
    total = sum(widths) + sp * (len(runs) - 1)
    if align == 'center':
        x0 = (im.width - total) // 2 if x is None else x - total // 2
    elif align == 'left':
        x0 = x
    else:
        x0 = x - total
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0))
    if shadow or glow:
        sl = Image.new('RGBA', im.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(sl)
        cx = x0
        for (t, f, fl), wd in zip(runs, widths):
            _draw_run(sd, cx + sh_off[0], y + sh_off[1], t, f, glow or shadow, track)
            cx += wd + sp
        sl = sl.filter(ImageFilter.GaussianBlur(sh_blur))
        layer = Image.alpha_composite(layer, sl)
        if glow is None and shadow:
            layer = Image.alpha_composite(layer, sl)  # double for density
    d = ImageDraw.Draw(layer)
    cx = x0
    for (t, f, fl), wd in zip(runs, widths):
        _draw_run(d, cx, y, t, f, fl, track)
        cx += wd + sp
    out = Image.alpha_composite(im.convert('RGBA'), layer).convert('RGB')
    im.paste(out)
    return x0, x0 + total


def text(im, y, txt, font, fill=(255, 255, 255), **kw):
    return line(im, y, [(txt, font, fill)], **kw)


def rect(im, box, fill=None, outline=None, width=2, radius=0):
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    im.paste(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'))


def finish(im, path, g=0.03):
    im = grain(im, g)
    im.save(path, optimize=True)
    return path

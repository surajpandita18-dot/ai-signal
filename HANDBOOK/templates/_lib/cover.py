#!/usr/bin/env python3
"""cover.py <reel-dir>: build out/cover.png (1080x1920, frame 0 of the reel, held ~1 s) from script.json "cover".
Helpers copied from reels/covers_v2.py + the r15/r16/r18 cover.py files (rules C1-C6 in LEARNINGS.md: one face or one
money image, max 2 typefaces = Helvetica Neue Condensed Black + Didot italic, amber twist, all text inside the 3:4 crop
y 240-1680, THINKSAFARI brand on top). Run with the lemo venv python (tk.make_cover does this).

recipes
  split        r15 winner: one background photo split red-loss | green-win, two big numbers + sub-labels, a person
               cut-out in the middle, kicker + headline + Didot italic question.
               keys: bg, bg_left_x, bg_right_x, left{big, sub}, right{big, sub}, cutout, kicker, headline, italic
  face_number  r16/r18: one cinematic face (B&W or colour), optional logo discs, kicker, giant amber number line,
               optional white second line, Didot italic twist.
               keys: photo, centering [x, y], bw, bright, discs [names in assets/props/disc_<name>.png], kicker, big, big2, italic
Any other recipe: copy one from reels/covers_v2.py (text_behind, dossier, chart) into RECIPES below."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter, ImageChops
F = '/System/Library/Fonts/'; HN = F + 'HelveticaNeue.ttc'; DIDOT = F + 'Supplemental/Didot.ttc'
def hn(s, i=9): return ImageFont.truetype(HN, s, index=i)          # 1 Bold, 9 Condensed Black, 10 Medium
def didot(s): return ImageFont.truetype(DIDOT, s, index=1)
W, H = 1080, 1920
AMBER, WHITE = (246, 190, 40), (255, 255, 255)

def fit(text, maxw, start, idx=9):
    f = hn(start, idx)
    while f.getlength(text) > maxw: f = hn(f.size - 4, idx)
    return f
def ctext(d, y, text, font, fill, cx=W / 2): d.text((cx - font.getlength(text) / 2, y), text, font=font, fill=fill)
def spaced(d, y, text, font, fill, track=8, cx=W / 2, left=None):
    ws = [font.getlength(c) for c in text]; x = left if left is not None else cx - (sum(ws) + track * (len(text) - 1)) / 2
    for c, w in zip(text, ws): d.text((x, y), c, font=font, fill=fill); x += w + track
def grain(im, a=0.06):
    n = Image.effect_noise(im.size, 48).convert('L'); return Image.blend(im.convert('RGB'), Image.merge('RGB', (n, n, n)), a)
def vgrad(y0, y1, a0, a1, col=(0, 0, 0)):
    g = Image.new('L', (1, H))
    for y in range(H):
        t = 0 if y <= y0 else 1 if y >= y1 else (y - y0) / (y1 - y0); g.putpixel((0, y), int(a0 + (a1 - a0) * t * t * (3 - 2 * t)))
    return Image.merge('RGBA', [Image.new('L', (W, H), c) for c in col] + [g.resize((W, H))])
def vignette(cv, k=1.5):
    v = Image.radial_gradient('L').resize((W, H)).point(lambda p: int(min(255, max(0, (p - 100) * k))))
    cv.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [v]))
def bgphoto(src, centering=(0.5, 0.5), tint=None, bright=0.5, sat=0.6, blur=0):
    im = ImageOps.fit(Image.open(src).convert('RGB'), (W, H), centering=centering)
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Brightness(im).enhance(bright)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if tint: im = Image.blend(im, Image.new('RGB', (W, H), tint), 0.35)
    return im.convert('RGBA')
def cutout(path, h, cx, bottom, rim=(255, 255, 255), rim_a=150, shadow=170, fade=0.0):
    im = Image.open(path).convert('RGBA'); im = im.crop(im.getbbox())
    if fade:
        g = Image.new('L', (1, im.height))
        for yy in range(im.height):
            t = (yy / im.height - (1 - fade)) / fade; g.putpixel((0, yy), int(255 * (1 - max(0, min(1, t)))))
        im.putalpha(ImageChops.multiply(im.getchannel('A'), g.resize(im.size)))
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS); im = ImageEnhance.Contrast(im).enhance(1.08)
    x, y = int(cx - im.width / 2), int(bottom - h); a = im.getchannel('A')
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda p: p * shadow // 255).filter(ImageFilter.GaussianBlur(28)))
    lay.paste(sh, (x + 10, y + 18), sh)
    edge = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(9)), a).filter(ImageFilter.GaussianBlur(6))
    rl = Image.new('RGBA', im.size, rim + (0,)); rl.putalpha(edge.point(lambda p: p * rim_a // 255))
    lay.paste(rl, (x, y), rl); lay.paste(im, (x, y), im)
    return lay
def brand(d, y=300): spaced(d, y, 'THINKSAFARI', hn(30, 10), (255, 255, 255, 225), track=9)

def split(C):
    left = bgphoto(C['bg'], (C.get('bg_left_x', 0.3), 0.5), tint=(150, 0, 0), bright=0.45, sat=0.4)
    right = bgphoto(C['bg'], (C.get('bg_right_x', 0.7), 0.5), tint=(0, 120, 60), bright=0.45, sat=0.4)
    cv = left.copy(); cv.paste(right.crop((W // 2, 0, W, H)), (W // 2, 0))
    cv.alpha_composite(vgrad(1150, 1480, 0, 240)); vignette(cv); d = ImageDraw.Draw(cv); brand(d)
    d.line([(W // 2, 360), (W // 2, 1180)], fill=(255, 255, 255, 200), width=4)
    L, R = C['left'], C['right']
    fl = fit(L['big'], W // 2 - 50, 200); ctext(d, 380, L['big'], fl, (255, 90, 80), cx=W / 4)
    fr = fit(R['big'], W // 2 - 50, 200); ctext(d, 380, R['big'], fr, (90, 255, 150), cx=3 * W / 4)
    spaced(d, 380 + fl.size + 10, L.get('sub', ''), hn(50, 9), WHITE, track=5, cx=W / 4); spaced(d, 380 + fr.size + 10, R.get('sub', ''), hn(50, 9), WHITE, track=3, cx=3 * W / 4)
    if C.get('cutout'): cv.alpha_composite(cutout(C['cutout'], 740, 540, 1400, rim_a=110, fade=0.12)); d = ImageDraw.Draw(cv)
    if C.get('kicker'): spaced(d, 1300, C['kicker'], hn(44, 1), AMBER, track=7)
    f = fit(C['headline'], W - 140, 170); ctext(d, 1360, C['headline'], f, WHITE)
    if C.get('italic'): ctext(d, 1360 + f.size + 12, C['italic'], didot(92), AMBER)
    return cv

def face_number(C):
    im = ImageOps.fit(Image.open(C['photo']).convert('RGB'), (W, H), centering=tuple(C.get('centering', (0.5, 0.3))))
    if C.get('bw', True): im = ImageOps.grayscale(im).convert('RGB')
    im = ImageEnhance.Brightness(im).enhance(C.get('bright', 0.8)); im = ImageEnhance.Contrast(im).enhance(1.2)
    cv = im.convert('RGBA'); cv.alpha_composite(vgrad(760, 1240, 0, 248)); cv.alpha_composite(vgrad(0, 360, 160, 0)); vignette(cv, 1.4)
    x = 72; y = 1010
    if C.get('discs'):
        xx = x
        for n in C['discs']:
            dk = Image.open(f'assets/props/disc_{n}.png').resize((150, 150), Image.LANCZOS); cv.alpha_composite(dk, (xx, 820)); xx += 174
    d = ImageDraw.Draw(cv); brand(d, 310)
    if C.get('kicker'): spaced(d, y, C['kicker'], hn(58, 1), WHITE, track=8, left=x)
    f = fit(C['big'], W - 2 * x - 40, 230); d.text((x - 4, y + 58), C['big'], font=f, fill=AMBER); y2 = y + 58 + f.size + 6
    if C.get('big2'): f2 = fit(C['big2'], W - 2 * x - 40, min(f.size, 200)); d.text((x - 4, y2), C['big2'], font=f2, fill=WHITE); y2 += f2.size + 6
    if C.get('italic'): d.text((x, y2 + 24), C['italic'], font=didot(84), fill=WHITE, spacing=14)
    return cv

RECIPES = {'split': split, 'face_number': face_number}

if __name__ == '__main__':
    rd = os.path.abspath(sys.argv[1]); os.chdir(rd)
    C = json.load(open('script.json')).get('cover') or {}
    if C.get('recipe') not in RECIPES: raise SystemExit(f"cover recipe {C.get('recipe')!r}: use one of {list(RECIPES)}")
    os.makedirs('out', exist_ok=True); out = C.get('png', 'out/cover.png')
    grain(RECIPES[C['recipe']](C)).save(out)
    cv = Image.open(out); sh = Image.new('RGB', (1100, 960), (28, 28, 28))   # full frame + the 3:4 grid crop, for the QC look
    sh.paste(cv.resize((540, 960)), (0, 0)); sh.paste(cv.crop((0, 240, W, 1680)).resize((540, 720)), (560, 120)); sh.save('out/cover_check.jpg', quality=88)
    print('wrote', out)

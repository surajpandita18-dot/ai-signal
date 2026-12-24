"""PIL helpers for tastegate.py (this ffmpeg has no drawtext). Run with the lemo venv python (has PIL).

    cards.py sheet <out.jpg> <img> <label> [<img> <label> ...]     3 style frames side by side, label under each
    cards.py card <out.jpg> <w> <h> <line id> <text> <note>         a storyboard card (dark, the line big, the shot note small)
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

FONTS = [os.path.expanduser('~/Projects/ai-signal/tools/reelkit/fonts/JetBrainsMono-Bold.ttf'),
         '/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/System/Library/Fonts/Helvetica.ttc']


def font(px):
    for f in FONTS:
        if os.path.exists(f):
            try:
                return ImageFont.truetype(f, px)
            except Exception:
                pass
    return ImageFont.load_default()


def wrap(d, s, f, maxw):
    out, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            out.append(cur); cur = w
        else:
            cur = t
    if cur:
        out.append(cur)
    return out


def sheet(out, pairs):
    ims = [Image.open(p).convert('RGB') for p, _ in pairs]
    tw = 420; th = int(tw * 16 / 9)
    W = len(ims) * (tw + 20) + 20; H = th + 110
    S = Image.new('RGB', (W, H), (17, 19, 24)); d = ImageDraw.Draw(S); f = font(17)
    for k, (im, (_, lab)) in enumerate(zip(ims, pairs)):
        im = im.resize((tw, th), Image.LANCZOS); x = 20 + k * (tw + 20)
        S.paste(im, (x, 20))
        for i, ln in enumerate(wrap(d, lab, f, tw)[:3]):
            d.text((x, th + 32 + i * 22), ln, font=f, fill=(235, 235, 235))
    S.save(out, quality=90)


def card(out, w, h, lid, text, note):
    S = Image.new('RGB', (w, h), (17, 19, 24)); d = ImageDraw.Draw(S)
    s = w / 1080
    d.text((int(60 * s), int(300 * s)), lid, font=font(int(30 * s)), fill=(255, 201, 64))
    f = font(int(58 * s)); y = int(h * 0.38)
    for ln in wrap(d, text, f, w - int(140 * s))[:7]:
        d.text(((w - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=(255, 255, 255)); y += int(74 * s)
    f2 = font(int(30 * s)); y = max(y + int(40 * s), int(h * 0.66))
    for ln in wrap(d, note, f2, w - int(160 * s))[:5]:
        d.text(((w - d.textlength(ln, font=f2)) / 2, y), ln, font=f2, fill=(154, 164, 178)); y += int(40 * s)
    S.save(out, quality=88)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sheet':
        sheet(a[1], list(zip(a[2::2], a[3::2])))
    elif a[0] == 'card':
        card(a[1], int(a[2]), int(a[3]), a[4], a[5], a[6] if len(a) > 6 else '')

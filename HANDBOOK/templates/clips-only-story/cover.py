"""clips-only-story covers: 3 genuinely different options from the reel's own source frames (LEARNINGS C1-C7).

cover.json: {"options": {"A": {"src": "assets/src/x.mp4", "t": 12.3, "box": [x0, y0, x1, y1] (fractions of the source frame),
             "layout": "full" | "panel", "kicker": "U.S. SENATE · 2018", "title": "HOW DOES FACEBOOK MAKE *MONEY*?",
             "serif": "A senator really asked.", "title_px": 150}}, "winner": "A"}
Writes out/covers/<K>.png, out/covers/<K>_grid.jpg (3:4 profile-grid crop) and out/covers/board.jpg (all options in feed +
grid size, for the blind panel). The winner is copied to out/cover.png (frame 0 of the reel, held ~1 s, C4).
Text sits inside the grid crop (y 240-1680) and above y 1500 (C5). Two typefaces: condensed heavy + serif italic (C3).
"""
import json, re, subprocess, sys
from pathlib import Path

W, H = 1080, 1920
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "tools/docclips"))
import stitch as ST  # noqa: E402  (fonts, wrap, draw_marked)


def frame(src, t):
    import numpy as np
    from PIL import Image
    info = ST.probe(src)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True)
    return Image.fromarray(np.frombuffer(r.stdout, np.uint8).reshape(info["h"], info["w"], 3))


def grade(im, dark=0.78):
    import numpy as np
    from PIL import Image
    x = np.asarray(im).astype(np.float32) / 255
    lum = (x @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    x = lum + (x - lum) * 0.8
    x = (x - 0.5) * 1.12 + 0.5
    x *= dark
    return Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))


def make(R, key, o, accent="#F5B437"):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    A = ST.hexrgb(accent)
    src = R / o["src"]
    im = frame(src, float(o["t"]))
    sw, sh = im.size
    x0, y0, x1, y1 = o.get("box", [0, 0, 1, 1])
    im = im.crop((int(x0 * sw), int(y0 * sh), int(x1 * sw), int(y1 * sh)))
    canvas = Image.new("RGB", (W, H), (11, 11, 13))
    if o.get("layout", "full") == "full":
        r = max(W / im.width, H / im.height)
        im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
        im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
        if o.get("sharpen"):   # an upscaled SD archive frame: a gentle unsharp mask so the face reads at feed size
            im = im.filter(ImageFilter.UnsharpMask(radius=float(o["sharpen"]), percent=120, threshold=2))
        canvas.paste(grade(im, o.get("dark", 0.72)), (0, 0))
    else:
        py, ph = o.get("panel", [700, 900])
        r = W / im.width
        im = im.resize((W, int(im.height * r)), Image.LANCZOS)
        im = im.crop((0, max(0, (im.height - ph) // 2), W, max(0, (im.height - ph) // 2) + ph))
        canvas.paste(grade(im, o.get("dark", 0.85)), (0, py))
    # vignette + bottom/top scrims so the type reads (C3)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.5 * np.clip(((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H * 0.5) / (H * 0.7)) ** 2, 0, 1)
    top = np.clip(1 - (yy - 200) / 700, 0, 1) * 0.55 * o.get("top_scrim", 1)
    bot = np.clip((yy - 1000) / 700, 0, 1) * 0.7 * o.get("bot_scrim", 1)
    a = np.asarray(canvas).astype(np.float32) * (v * (1 - top) * (1 - bot))[..., None]
    rng = np.random.default_rng(7)
    a += rng.normal(0, 6, a.shape[:2])[..., None]
    canvas = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(canvas)
    y = int(o.get("text_y", 300))
    if o.get("kicker"):
        f = ST.font("mono", 38)
        d.text((70, y), o["kicker"], font=f, fill=A)
        y += 70
    f = ST.font("display", int(o.get("title_px", 150)))
    lh = int(o.get("title_px", 150) * 0.98)
    for ln in o["title"].split("\n"):
        for sub in ST.wrap(d, ln, f, W - 140):
            for dx, dy in ((3, 3), (0, 4)):
                d.text((70 + dx, y + dy), sub.replace("*", ""), font=f, fill=(0, 0, 0, 140))
            ST.draw_marked(d, (70, y), sub, f, (248, 245, 238, 255), A)
            y += lh
    if o.get("serif"):
        y += 26
        fs = ST.font("serif", int(o.get("serif_px", 66)))
        for ln in o["serif"].split("\n"):
            for sub in ST.wrap(d, ln, fs, W - 140):
                ST.draw_marked(d, (72, y), sub, fs, (236, 232, 222, 255), A)
                y += int(o.get("serif_px", 66) * 1.2)
    if o.get("answer"):   # the payoff line under the picture (display font, one amber word), e.g. the famous reply
        ya = int(o.get("answer_y", 1330))
        fa = ST.font("display", int(o.get("answer_px", 96)))
        for ln in o["answer"].split("\n"):
            for sub in ST.wrap(d, ln, fa, W - 140):
                for dx, dy in ((3, 3), (0, 4)):
                    d.text((70 + dx, ya + dy), sub.replace("*", ""), font=fa, fill=(0, 0, 0, 150))
                ST.draw_marked(d, (70, ya), sub, fa, (248, 245, 238, 255), A)
                ya += int(o.get("answer_px", 96) * 1.0)
            fa = ST.font("display", int(o.get("answer_px2", o.get("answer_px", 96)))); ya += 14
        y = max(y, ya)
    if o.get("foot"):
        fm = ST.font("mono", int(o.get("foot_px", 32)))
        fy = int(o.get("foot_y", 1440))
        if o.get("foot_box"):
            bw = d.textlength(o["foot"], font=fm)
            d.rectangle((58, fy - 12, 82 + bw, fy + int(o.get("foot_px", 32)) + 14), fill=(11, 11, 13, 215))
        d.text((70, fy), o["foot"], font=fm, fill=A if o.get("foot_accent") else (225, 225, 225, 255))
        y = max(y, fy + int(o.get("foot_px", 32)))
    if y > 1500:
        print(f"cover {key}: text runs to y {y} (> 1500)")
    out = R / "out" / "covers"
    out.mkdir(parents=True, exist_ok=True)
    rgb = canvas.convert("RGB")
    rgb.save(out / f"{key}.png")
    rgb.crop((0, 240, W, 1680)).resize((360, 480), Image.LANCZOS).save(out / f"{key}_grid.jpg", quality=90)
    return rgb


def build(R):
    from PIL import Image, ImageDraw
    R = Path(R)
    C = json.loads((R / "cover.json").read_text())
    ims = {k: make(R, k, o) for k, o in C["options"].items()}
    # board: each option at feed size (360x640) + its grid crop (240x320)
    n = len(ims)
    board = Image.new("RGB", (n * 400 + 40, 1080), (30, 30, 30))
    d = ImageDraw.Draw(board)
    for i, (k, im) in enumerate(ims.items()):
        board.paste(im.resize((360, 640), Image.LANCZOS), (40 + i * 400, 60))
        board.paste(im.crop((0, 240, W, 1680)).resize((240, 320), Image.LANCZOS), (100 + i * 400, 730))
        d.text((40 + i * 400, 15), f"option {k}", font=ST.font("mono", 30), fill=(255, 255, 255))
    board.save(R / "out" / "covers" / "board.jpg", quality=90)
    win = C.get("winner")
    if win:
        ims[win].save(R / "out" / "cover.png")
        print(f"winner {win} -> out/cover.png")
    print(f"covers: {', '.join(ims)} -> {R / 'out/covers'}")

#!/usr/bin/env python3
"""preflight.py: one command that catches the mistakes QC keeps finding, before the final render.

    python3 tools/preflight/preflight.py <reel-folder | video.mp4> [--lines lines.json] [--srt subs.srt]
                                         [--voice stem_voice.wav] [--music stem_music.wav] [--draft]

Writes PREFLIGHT.md next to the video (one PASS / FAIL / WARN line per check, with timestamps and
evidence), preflight_contact.jpg (one labelled frame per second) and preflight_thumbs/ (zone crops).
Exit code 1 on any FAIL, 0 otherwise, 2 on a usage error.

Stdlib + ffmpeg/ffprobe only. The word check runs faster-whisper large-v3 through uv (offline, from
the uv cache: the same way reelkit's words.py runs it), in parallel with the picture checks.
--draft (a 540p render) skips whisper and the spec checks that only make sense on the final.
Rules come from series/ig-studio/QC-MISTAKES.md (QM ids) and FAST-LANE.md (preflight #1-11).
See README.md in this folder for the thresholds and how they were calibrated (r23 v1 vs v3).
"""
import argparse, array, difflib, glob, json, math, os, re, shutil, statistics, subprocess, sys, tempfile, time, wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rules as RULES                 # series/ig-studio/rules.json: the one rules file (22 Dec 2026)
RL = RULES.load(None)                 # re-loaded with the reel's rules.local.json in main()


def apply_rules(R):
    """Set the module thresholds from rules.json (+ the reel's rules.local.json)."""
    global RL, W, H, TOP_Y, BOTTOM_Y, RAIL_X, RAIL_Y, CAP_LO, CAP_HI
    RL = R
    W, H = R["frame"]["w"], R["frame"]["h"]           # every coordinate below is in 1080x1920 space
    S = R["safe"]
    TOP_Y, BOTTOM_Y, RAIL_X, RAIL_Y = S["top_y"], S["bottom_y"], S["rail_x"], S["rail_y"]
    CAP_LO, CAP_HI = S["caption_baseline_y"]          # wanted caption baseline


apply_rules(RL)
FPS = 10                              # analysis frame rate
GW, GH = 36, 64                       # luma blocks, 30 px each
EW, EH = 108, 192                     # edge cells, 10 px each

# ---------------------------------------------------------------- small helpers

def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def fmt_t(t):
    return f"{t:.1f}s"


def fmt_span(a, b):
    return f"{a:.1f}–{b:.1f}s"


def db(x):
    return 10 * math.log10(x) if x > 1e-12 else -120.0


def runs(flags, t_of, merge_gap=0, min_len=1):
    """[(i0, i1)] index runs of truthy flags (i1 exclusive); gaps of <= merge_gap falsy items are bridged."""
    out, i, n = [], 0, len(flags)
    while i < n:
        if not flags[i]:
            i += 1
            continue
        j = i
        while j < n and flags[j]:
            j += 1
        if out and i - out[-1][1] <= merge_gap:
            out[-1] = (out[-1][0], j)
        else:
            out.append((i, j))
        i = j
    return [r for r in out if r[1] - r[0] >= min_len]


# ---------------------------------------------------------------- result collection

class Report:
    def __init__(self):
        self.items = []

    def add(self, status, cid, title, summary, evidence=(), qm=""):
        why = RULES.waived(RL, cid) if status == "FAIL" else None
        if why:                       # a waiver in rules.local.json / script.json turns this FAIL into a visible WARN
            status, summary = "WARN", f"WAIVED ({why}): {summary}"
        self.items.append(dict(status=status, id=cid, title=title, summary=summary, evidence=list(evidence), qm=qm,
                               waived=why))

    def count(self, s):
        return sum(1 for i in self.items if i["status"] == s)


# ---------------------------------------------------------------- inputs

def newest_video(folder, draft=False):
    """the newest IG render in out/: skips masters (*full*), YT cuts, intermediates (video.mp4, old-*) and,
    unless --draft, drafts"""
    vids = glob.glob(os.path.join(folder, "out", "*.mp4")) + glob.glob(os.path.join(folder, "*.mp4"))
    def ok(p):
        b = os.path.basename(p).lower()
        if "full" in b or b.startswith(("old", "preflight")) or b in ("video.mp4",) or "-yt" in b:
            return False
        return ("draft" in b) == draft
    good = [p for p in vids if ok(p)] or [p for p in vids if "full" not in os.path.basename(p)]
    return max(good, key=os.path.getmtime) if good else None


def find_reel_dir(video):
    d = os.path.dirname(os.path.abspath(video))
    for cand in (d, os.path.dirname(d)):
        if os.path.exists(os.path.join(cand, "lines.json")) or os.path.exists(os.path.join(cand, "timeline.json")):
            return cand
    return os.path.dirname(d) if os.path.basename(d) == "out" else d


def probe(video):
    o = run(["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt:format=duration,size", "-of", "json", video])
    j = json.loads(o.stdout or "{}")
    v = next((s for s in j.get("streams", []) if s.get("codec_type") == "video"), {})
    a = next((s for s in j.get("streams", []) if s.get("codec_type") == "audio"), None)
    num, den = (v.get("r_frame_rate") or "0/1").split("/")
    return dict(w=v.get("width", 0), h=v.get("height", 0), codec=v.get("codec_name"), pix=v.get("pix_fmt"),
                fps=float(num) / float(den or 1), dur=float(j.get("format", {}).get("duration", 0)),
                size=int(j.get("format", {}).get("size", 0)), audio=a is not None)


def load_lines(path):
    L = json.load(open(path))
    L = L.get("lines", L) if isinstance(L, dict) else L
    out = []
    for i, l in enumerate(L):
        if isinstance(l, str):
            l = {"text": l}
        said = l.get("say") or l.get("text") or ""
        out.append(dict(id=l.get("id", f"l{i+1}"), text=l.get("text") or said, say=said, gap=l.get("gap"),
                        names_ok=l.get("names_ok", [])))
    return out


def clean_markup(s):
    s = re.sub(r"\[\[[^\]]*\]\]", " ", s)          # [[s3]] marks
    s = re.sub(r"\[[a-z ]+\]", " ", s)              # [whispers] audio tags
    return s.replace("**", "").replace("*", "")


def norm_tokens(s):
    s = clean_markup(s).lower().replace("&", " and ").replace("%", " percent ")
    s = re.sub(r"(?<=\d),(?=\d)", "", s)
    s = re.sub(r"[‘’`]", "'", s)
    s = re.sub(r"[^a-z0-9'$. ]+", " ", s)
    s = re.sub(r"(?<![0-9])\.|\.(?![0-9])", " ", s)   # keep decimals, drop full stops
    return [t.strip("'") for t in s.replace("$", " $ ").split() if t.strip("'")]


def parse_srt(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    cues = []
    for m in re.finditer(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)\s*\n(.*?)(?:\n\s*\n|\Z)", txt, re.S):
        g = m.groups()
        s = int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
        e = int(g[4]) * 3600 + int(g[5]) * 60 + int(g[6]) + int(g[7]) / 1000
        cues.append((s, e, re.sub(r"<[^>]+>", "", g[8]).strip()))
    return cues


def read_wav16(path):
    w = wave.open(path)
    a = array.array("h", w.readframes(w.getnframes()))
    if sys.byteorder == "big":
        a.byteswap()
    return a, w.getframerate()


def to_wav16(src, dst, sr=16000):
    r = run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ac", "1", "-ar", str(sr), "-c:a", "pcm_s16le", dst])
    return r.returncode == 0 and os.path.exists(dst)


def envelope(samples, sr, win=0.01):
    """power (0..1) per window"""
    n = int(sr * win)
    sp = getattr(math, "sumprod", None)
    out = []
    for i in range(0, len(samples) - n + 1, n):
        seg = samples[i:i + n]
        s = sp(seg, seg) if sp else sum(x * x for x in seg)
        out.append(s / n / (32768.0 ** 2))
    return out


def corr(a, b):
    n = min(len(a), len(b))
    if n < 10:
        return 0.0
    a, b = a[:n], b[:n]
    ma, mb = sum(a) / n, sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    if va <= 0 or vb <= 0:
        return 0.0
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(va * vb)


# ---------------------------------------------------------------- 5x7 bitmap font for the contact sheet labels

FONT = {
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00010 00100 01000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00010 01100",
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110", "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110", "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 10001 11001 10101 10011 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010", "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
    ".": "00000 00000 00000 00000 00000 01100 01100", ",": "00000 00000 00000 00000 01100 00100 01000",
    ":": "00000 01100 01100 00000 01100 01100 00000", "-": "00000 00000 00000 11111 00000 00000 00000",
    "'": "00100 00100 01000 00000 00000 00000 00000", "?": "01110 10001 00001 00010 00100 00000 00100",
    "$": "00100 01111 10100 01110 00101 11110 00100", "%": "11000 11001 00010 00100 01000 10011 00011",
    "/": "00000 00001 00010 00100 01000 10000 00000", "!": "00100 00100 00100 00100 00100 00000 00100",
    "+": "00000 00100 00100 11111 00100 00100 00000", "&": "01100 10010 10100 01000 10101 10010 01101",
    " ": "00000 00000 00000 00000 00000 00000 00000", "=": "00000 00000 11111 00000 11111 00000 00000",
    "(": "00010 00100 01000 01000 01000 00100 00010", ")": "01000 00100 00010 00010 00010 00100 01000",
}


class Canvas:
    def __init__(self, w, h, bg=(24, 24, 24)):
        self.w, self.h = w, h
        self.px = bytearray(bytes(bg) * (w * h))

    def blit_rgb(self, x0, y0, w, h, data):
        for y in range(h):
            o = ((y0 + y) * self.w + x0) * 3
            self.px[o:o + w * 3] = data[y * w * 3:(y + 1) * w * 3]

    def rect(self, x0, y0, x1, y1, c):
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(self.w, x1), min(self.h, y1)
        if x1 <= x0:
            return
        row = bytes(c) * (x1 - x0)
        for y in range(y0, y1):
            o = (y * self.w + x0) * 3
            self.px[o:o + len(row)] = row

    def frame(self, x0, y0, x1, y1, c, t=3):
        self.rect(x0, y0, x1, y0 + t, c); self.rect(x0, y1 - t, x1, y1, c)
        self.rect(x0, y0, x0 + t, y1, c); self.rect(x1 - t, y0, x1, y1, c)

    def text(self, x, y, s, c=(255, 255, 255), scale=1, maxw=None):
        for ch in s.upper():
            g = FONT.get(ch, FONT["?"])
            if maxw is not None and x + 6 * scale > maxw:
                break
            for r, bits in enumerate(g.split()):
                for k, b in enumerate(bits):
                    if b == "1":
                        self.rect(x + k * scale, y + r * scale, x + (k + 1) * scale, y + (r + 1) * scale, c)
            x += 6 * scale
        return x

    def save_jpg(self, path):
        ppm = path + ".ppm"
        with open(ppm, "wb") as f:
            f.write(b"P6 %d %d 255\n" % (self.w, self.h))
            f.write(self.px)
        run(["ffmpeg", "-v", "error", "-y", "-i", ppm, "-q:v", "4", path])
        os.remove(ppm)


# ---------------------------------------------------------------- picture analysis

def decode_video(video, tmp, contact=True):
    """One ffmpeg pass: 10 fps luma blocks + edge cells, and 1 fps RGB frames for the contact sheet."""
    g, e, c, l, v = (os.path.join(tmp, n) for n in ("g.raw", "e.raw", "c.raw", "l.raw", "v.raw"))
    fc = (f"[0:v]fps={FPS},split=2[x][cc];"
          f"[x]scale={W}:{H}:flags=area,format=gray,split=4[a][b][ll][vv];"
          # vertical strokes only (horizontal derivative): text has them, ruled lines, sheet edges and axes do not
          f"[vv]scale=540:960:flags=area,convolution=0m='0 0 0 -1 0 1 0 0 0':0rdiv=1:0bias=128,"
          f"lut=c0='if(gt(abs(val-128)\\,18)\\,255\\,0)',scale={EW}:{EH}:flags=area[v];"
          f"[a]scale={GW}:{GH}:flags=area[g];"
          f"[ll]scale={EW}:{EH}:flags=area[l];"
          f"[b]scale=540:960:flags=area,edgedetect=low=0.1:high=0.25,scale={EW}:{EH}:flags=area[e];"
          f"[cc]fps=1,scale=180:320:flags=area,format=rgb24[c]")
    base = ["ffmpeg", "-v", "error", "-y"]
    tail = ["-i", video, "-filter_complex", fc, "-map", "[g]", "-f", "rawvideo", g,
            "-map", "[e]", "-f", "rawvideo", e, "-map", "[c]", "-f", "rawvideo", c, "-map", "[l]", "-f", "rawvideo", l,
            "-map", "[v]", "-f", "rawvideo", v]
    r = run(base + ["-hwaccel", "videotoolbox"] + tail)
    if r.returncode != 0:
        r = run(base + tail)
    if r.returncode != 0:
        raise SystemExit("ffmpeg decode failed: " + r.stderr[-400:])
    G, E, C, LL, VV = (open(x, "rb").read() for x in (g, e, c, l, v))
    n = min(len(G) // (GW * GH), len(E) // (EW * EH), len(LL) // (EW * EH), len(VV) // (EW * EH))
    gf = [G[i * GW * GH:(i + 1) * GW * GH] for i in range(n)]
    ef = [E[i * EW * EH:(i + 1) * EW * EH] for i in range(n)]
    lf = [LL[i * EW * EH:(i + 1) * EW * EH] for i in range(n)]
    vf = [VV[i * EW * EH:(i + 1) * EW * EH] for i in range(n)]
    fs = 180 * 320 * 3
    cf = [C[i * fs:(i + 1) * fs] for i in range(len(C) // fs)]
    return gf, ef, cf, lf, vf


def caption_band(ef, t0=1.0):
    """Rows (10 px) that hold text in most frames = the burned-in caption line. Returns (y0, y1, share) or None."""
    frames = ef[int(t0 * FPS)::2]
    if not frames:
        return None
    rows = range(90, EH)                       # y >= 900
    hits = {r: 0 for r in rows}
    for f in frames:
        for r in rows:
            row = f[r * EW + 6:r * EW + EW - 6]
            if sum(1 for v in row if v >= 40) >= 6:
                hits[r] += 1
    p = {r: hits[r] / len(frames) for r in rows}
    sm = {r: (p.get(r - 1, 0) + p[r] + p.get(r + 1, 0)) / 3 for r in rows}
    best = max(rows, key=lambda r: sm[r])
    if p[best] < 0.30 and sm[best] < 0.25:
        return None
    lo = hi = best
    while lo - 1 in p and p[lo - 1] >= 0.5 * p[best]:
        lo -= 1
    while hi + 1 in p and p[hi + 1] >= 0.5 * p[best]:
        hi += 1
    return lo * 10, (hi + 1) * 10, max(p[r] for r in range(lo, hi + 1))


def frame_stats(gf, ef, cap):
    """per-frame: luma mean, content coverage, luma spread, change vs previous frame, cut flag"""
    cap_rows_g = set()
    cap_rows_e = set()
    if cap:
        y0, y1 = cap[0] - 20, cap[1] + 20
        cap_rows_g = {r for r in range(GH) if r * 30 + 30 > y0 and r * 30 < y1}
        cap_rows_e = {r for r in range(EH) if r * 10 + 10 > y0 and r * 10 < y1}
    g_idx = [r * GW + c for r in range(GH) if r not in cap_rows_g for c in range(GW)]
    g_content = [r * GW + c for r in range(9, 52) if r not in cap_rows_g for c in range(GW)]
    e_rows = [r for r in range(27, 154) if r not in cap_rows_e]
    out, prev = [], None
    for i, (g, e) in enumerate(zip(gf, ef)):
        vals = [g[k] for k in g_content]
        m = sum(vals) / len(vals)
        sd = math.sqrt(sum((v - m) ** 2 for v in vals) / len(vals))
        cov = sum(1 for r in e_rows for v in e[r * EW:(r + 1) * EW] if v >= 25) / (len(e_rows) * EW)
        if prev is None:
            dmean, dbig, d6 = 0.0, 0.0, 0
        else:
            d = [abs(g[k] - prev[k]) for k in g_idx]
            dmean = sum(d) / len(d)
            dbig = sum(1 for x in d if x > 15) / len(d)
            d6 = sum(1 for x in d if x >= 6)
        out.append(dict(t=i / FPS, luma=sum(g) / len(g), m=m, sd=sd, cov=cov * 100, dmean=dmean, dbig=dbig, d6=d6))
        prev = g
    for s in out:
        s["cut"] = s["dmean"] > 25                    # ~ ffmpeg scene > 0.25 (QC's "hard cut")
        s["reveal"] = s["cut"] or s["dbig"] >= 0.05   # a cut, or a new element over >=5% of the frame
        s["change"] = s["dbig"] >= 0.01               # a card swap, pop, punch-in or cut
        s["any"] = s["d6"] >= 3                       # anything at all (a typed word, a cursor)
    return out


def text_bands(f, r0, r1, c0, c1, k, lum=None):
    """Text-like score inside rows r0..r1, cols c0..c1: cells with strong edges that have an edge neighbour, counted only
    in horizontal bands of 1-7 rows (10-70 px) with near-empty rows above and below. Text lines have air around them;
    photo texture (bookshelves, keyboards, fabric) is dense from row to row and scores ~0."""
    c0, c1 = max(c0, 1), min(c1, EW - 1)
    cnt = {}
    for r in range(max(0, r0 - 2), min(EH, r1 + 2)):
        row = f[r * EW:(r + 1) * EW]
        cnt[r] = sum(1 for c in range(c0, c1) if row[c] >= 40 and (row[c - 1] >= 40 or row[c + 1] >= 40))
    score, r = 0, r0
    while r < r1:
        if cnt[r] < k:
            r += 1
            continue
        b = r
        while b < r1 and cnt[b] >= k:
            b += 1
        h, mean = b - r, sum(cnt[x] for x in range(r, b)) / (b - r)
        above = cnt.get(r - 1, 0)
        below = cnt.get(b, 0)
        if h <= 7 and above <= 0.35 * mean and below <= 0.35 * mean and (lum is None or plain_air(f, lum, r, b, c0, c1)):
            score += sum(cnt[x] for x in range(r, b))
        r = b
    return score


def plain_air(f, lum, r, b, c0, c1):
    """the rows just above and below a text band are a plain backing (card, paper, tape, sky), not more photo"""
    cols = [c for c in range(c0, c1) if any(f[x * EW + c] >= 40 for x in range(r, b))]
    if not cols:
        return False
    lo, hi = min(cols), max(cols) + 1
    for rr in (r - 2, r - 1, b, b + 1):
        if 0 <= rr < EH:
            v = lum[rr * EW + lo:rr * EW + hi]
            m = sum(v) / len(v)
            if math.sqrt(sum((x - m) ** 2 for x in v) / len(v)) > 22:
                return False
    return True


def zone_hits(ef, lf, cap, every=2):
    """per sampled frame: text-like scores in the top, bottom and rail zones (the caption line itself is left out)"""
    out = []
    cap_rows = set()
    if cap:
        cap_rows = {r for r in range(EH) if r * 10 + 10 > cap[0] - 10 and r * 10 < cap[1] + 10}
    br0 = BOTTOM_Y // 10 + 1
    for i in range(0, len(ef), every):
        f = ef[i]
        if cap_rows:
            f = bytearray(f)
            for r in cap_rows:
                f[r * EW:(r + 1) * EW] = bytes(EW)
        lum = lf[i]
        top = text_bands(f, 0, (TOP_Y - 10) // 10, 0, EW, 4, lum)
        bot = text_bands(f, br0, EH, 0, EW, 4, lum)
        rail = text_bands(f, RAIL_Y // 10, EH, RAIL_X // 10 + 1, EW, 2, lum)
        out.append(dict(t=i / FPS, top=top, bottom=bot, rail=rail))
    return out


# ---------------------------------------------------------------- the checks

def check_spec(rep, info, video, draft, max_dur):
    ev = [f"{info['w']}x{info['h']} {info['codec']} {info['pix']} {info['fps']:.2f} fps · "
          f"{info['size'] / 1e6:.1f} MB · {info['dur']:.2f} s"]
    if draft:
        ok = info["w"] * 16 == info["h"] * 9
        rep.add("PASS" if ok else "FAIL", "K1-spec", "Spec (draft)", "9:16 frame" if ok else "not 9:16", ev, "QM34")
        return
    probs, warns = [], []
    if (info["w"], info["h"]) != (W, H):
        probs.append(f"frame is {info['w']}x{info['h']}, want 1080x1920")
    SP = RL["spec"]
    if info["size"] > SP["max_mb"] * 1e6:
        probs.append(f"file is {info['size'] / 1e6:.1f} MB, want ≤{SP['max_mb']} MB")
    if info["codec"] != "h264" or info["pix"] != "yuv420p":
        warns.append(f"codec {info['codec']}/{info['pix']}, want h264/yuv420p")
    if abs(info["fps"] - SP["fps"]) > 0.5:
        warns.append(f"{info['fps']:.2f} fps, want {SP['fps']}")
    if info["dur"] > SP["max_dur_s"]:
        probs.append(f"duration {info['dur']:.1f} s is over IG's {SP['max_dur_s']} s")
    elif info["dur"] > max_dur:
        warns.append(f"duration {info['dur']:.1f} s is over the {max_dur:.0f} s cap (FAST-LANE; --max-dur to change)")
    if not info["audio"]:
        probs.append("no audio stream")
    st = "FAIL" if probs else "WARN" if warns else "PASS"
    rep.add(st, "K1-spec", "Spec: frame, size, codec, duration", "; ".join(probs + warns) or "1080x1920, ≤90 MB, h264, 30 fps", ev, "QM34")


def check_loudness(rep, out_text, draft):
    m_i = re.findall(r"I:\s+(-?[\d.]+) LUFS", out_text)
    m_tp = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", out_text)
    m_lra = re.findall(r"LRA:\s+(-?[\d.]+) LU", out_text)
    if not m_i:
        rep.add("WARN", "K1-loud", "Loudness", "could not measure (no audio?)", [], "QM34")
        return
    I = float(m_i[-1]); TP = float(m_tp[-1]) if m_tp and m_tp[-1] != "-inf" else -99.0
    ev = [f"integrated {I:.1f} LUFS · true peak {TP:.1f} dBTP · LRA {m_lra[-1] if m_lra else '?'} LU"]
    probs, warns = [], []
    LD = RL["loudness"]; tgt, tpm = LD["lufs"], LD["true_peak_max_dbtp"]
    if abs(I - tgt) > LD["fail_lu"]:
        probs.append(f"{I:.1f} LUFS, want {tgt} ±{LD['warn_lu']}")
    elif abs(I - tgt) > LD["warn_lu"]:
        warns.append(f"{I:.1f} LUFS, want {tgt} ±{LD['warn_lu']}")
    if TP > LD["true_peak_fail_dbtp"]:
        probs.append(f"true peak {TP:.1f} dBTP, want ≤ {tpm}")
    elif TP > tpm:
        warns.append(f"true peak {TP:.1f} dBTP, want ≤ {tpm} (set the limiter to {tpm})")
    st = "FAIL" if probs else "WARN" if warns else "PASS"
    if draft and st == "FAIL":
        st = "WARN"
    rep.add(st, "K1-loud", "Loudness and true peak", "; ".join(probs + warns) or f"{I:.1f} LUFS, {TP:.1f} dBTP", ev, "QM34")


def check_cover(rep, stats, ef):
    if len(stats) < 10:
        return
    f0, f9 = stats[0], stats[9]
    e0 = sum(1 for v in ef[0] if v >= 40) / len(ef[0]) * 100
    probs = []
    if f0["luma"] < 15 or e0 < 0.5:
        probs.append("frame 0 is dark or has no text (want the finished cover)")
    d = sum(s["dmean"] for s in stats[1:10]) / 9
    cuts = [s["t"] for s in stats[1:10] if s["cut"]]
    if cuts:
        probs.append(f"cut at {fmt_t(cuts[0])}: the cover is not held ~1 s")
    ev = [f"frame 0: mean luma {f0['luma']:.0f}, text-like cells {e0:.1f}% · mean change 0–0.9 s {d:.1f}"]
    rep.add("FAIL" if probs else "PASS", "K2-cover", "Frame 0 is the cover, held ~1 s",
            "; ".join(probs) or "frame 0 has text and holds to 0.9 s", ev, "QM15")


def check_black_blank(rep, stats, dur):
    black = [s["luma"] < 12 and s["cov"] < 0.3 for s in stats]
    br = runs(black, None, merge_gap=1, min_len=2)
    ev = [f"black {fmt_span(stats[a]['t'], stats[b - 1]['t'] + 0.1)}" for a, b in br]
    rep.add("FAIL" if br else "PASS", "K4-black", "Black frames", f"{len(br)} black run(s)" if br else "none",
            ev, "QM3")
    # mostly empty: low edge coverage on a near-uniform field (dark cards with centred text are allowed)
    empty = [(s["cov"] < 2.5 and s["sd"] < 22 and not (s["m"] < 60 and s["cov"] >= 0.8) and not black[i])
             for i, s in enumerate(stats)]
    rr = runs(empty, None, merge_gap=3, min_len=5)
    fails, warns = [], []
    for a, b in rr:
        t0, t1 = stats[a]["t"], stats[b - 1]["t"] + 0.1
        if t0 > dur - 0.3:
            continue
        seg = stats[a:b]
        # longest stretch inside with no visual change at all (a typewriter beat keeps changing)
        still = runs([not s["any"] for s in seg], None, merge_gap=0, min_len=1)
        still_len = max(((y - x) / FPS for x, y in still), default=0)
        cov = sum(s["cov"] for s in seg) / len(seg)
        line = (f"{fmt_span(t0, t1)} ({t1 - t0:.1f} s) near-empty frame: edge cover {cov:.1f}% of the stage, "
                f"still for {still_len:.1f} s")
        if (t1 - t0 >= 2.0 and still_len >= 1.0) or t1 - t0 >= 3.0:
            fails.append((t0, line))
        else:
            warns.append((t0, line + " (typing or short: check it is planned)"))
    st = "FAIL" if fails else "WARN" if warns else "PASS"
    summ = (f"{len(fails)} empty stretch(es): ≥3 s, or ≥2 s with a still ≥1 s" if fails else
            f"{len(warns)} short near-empty moment(s)" if warns else "no blank or half-empty stage")
    rep.add(st, "K4-blank", "Blank or mostly-empty frames", summ, [l for _, l in fails + warns], "QM3")
    return [(a, b) for a, b in rr]


def check_holds(rep, stats, dur, ref_cuts=None):
    # holds: no card swap, pop, punch-in or cut (caption line masked) for > 2.5 s; slow drift does not count
    ev_t = [s["t"] for s in stats if s["change"]] + [dur]
    HW, HF, RG, NC = (RL["pace"][k] for k in ("hold_warn_s", "hold_fail_s", "reveal_gap_fail_s", "no_cut_warn_s"))
    holds, last = [], 0.0
    for t in ev_t:
        if t - last > HW:
            holds.append((last, t))
        last = t
    end_hold = holds.pop() if holds and holds[-1][1] >= dur - 0.15 else None
    long_ = [(a, b) for a, b in holds if b - a > HF]
    ev = [f"static {fmt_span(a, b)} ({b - a:.1f} s): no cut, punch-in or card change" +
          (" · over 4 s" if b - a > 4.0 else "") for a, b in sorted(holds, key=lambda h: -(h[1] - h[0]))]
    if end_hold:
        ev.append(f"end card {fmt_span(*end_hold)} ({end_hold[1] - end_hold[0]:.1f} s) not counted: the CTA should hold ≥2.5 s (QM11)")
    st = "FAIL" if long_ else "WARN" if holds else "PASS"
    rep.add(st, "K5-holds", "Static holds > 2.5 s (FAIL > 4 s)",
            f"{len(holds)} hold(s) over 2.5 s, {len(long_)} over 4 s, longest {max((b - a for a, b in holds), default=0):.1f} s"
            if holds else "every shot changes within 2.5 s", ev, "QM6")
    # reveals: a cut or a big new element (>=5% of the frame changes hard)
    rv_t = [s["t"] for s in stats if s["reveal"]]
    cuts = [s["t"] for s in stats if s["cut"]]
    gaps, last = [], 0.0
    for t in rv_t + [dur]:
        if t - last > RG:
            gaps.append((last, t))
        last = t
    nocut, last = [], 0.0
    for t in cuts + [dur]:
        if t - last > NC:
            nocut.append((last, t))
        last = t
    ev = [f"no reveal {fmt_span(a, b)} ({b - a:.1f} s)" for a, b in gaps]
    ev += [f"no hard cut {fmt_span(a, b)} ({b - a:.1f} s): add a cut or whip (r23 v1 QC)" for a, b in nocut]
    ev.append(f"{len(cuts)} hard cuts (≈ ffmpeg scene > 0.25)" + (f" vs the ref's {ref_cuts}" if ref_cuts else ""))
    probs = []
    if ref_cuts and abs(len(cuts) - ref_cuts) > 0.2 * ref_cuts:
        probs.append(f"{len(cuts)} hard cuts vs the ref's {ref_cuts} (want within 20%)")
    if nocut:
        probs.append(f"{len(nocut)} run(s) over 12 s with no hard cut")
    st = "FAIL" if gaps else "WARN" if probs else "PASS"
    rep.add(st, "K5-reveal", "Gaps > 6 s with no new reveal",
            f"{len(gaps)} gap(s), longest {max((b - a for a, b in gaps), default=0):.1f} s" if gaps else
            "; ".join(probs) if probs else f"a cut or new element at least every 6 s ({len(cuts)} hard cuts)", ev, "QM6/QM19")
    return holds, gaps, cuts


def check_brightness(rep, stats):
    m = sum(s["luma"] for s in stats) / len(stats)
    dark = runs([s["luma"] < 45 for s in stats], None, merge_gap=2, min_len=31)
    ev = [f"mean luma {m:.0f} (want ≥55)"] + [f"dark {fmt_span(stats[a]['t'], stats[b - 1]['t'])}" for a, b in dark]
    st = "WARN" if m < 55 or dark else "PASS"
    rep.add(st, "K10-luma", "Brightness", f"mean {m:.0f}" + (f", {len(dark)} dark run(s) >3 s" if dark else ""), ev, "QM29")


def thumb_jobs(video, tmpl, items):
    procs = []
    for t, crop, path in items:
        x, y, w, h = crop
        vf = (f"scale={W}:{H},drawbox=x=0:y={TOP_Y}:w={W}:h=3:color=red:t=fill,"
              f"drawbox=x=0:y={BOTTOM_Y}:w={W}:h=3:color=red:t=fill,"
              f"drawbox=x={RAIL_X}:y={RAIL_Y}:w=3:h={H - RAIL_Y}:color=red:t=fill,"
              f"crop={w}:{h}:{x}:{y},scale='min(540,iw)':-2")
        procs.append(subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1",
                                       "-vf", vf, path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    for p in procs:
        p.wait()


def check_captions_and_zones(rep, cap, zh, tl_caps, video, thumbs_dir, draft, srt_cues):
    thumbs = []
    # --- burned-in caption line
    ev = []
    tl_y = None
    if tl_caps:
        tl_y = tl_caps[0].get("y")
        ev.append(f"timeline captions: y {tl_y}, size {tl_caps[0].get('size')} ({tl_caps[0].get('_file')})")
    if cap:
        y0, y1, share = cap
        ev.append(f"rendered caption line found at y {y0}–{y1} in {share * 100:.0f}% of frames (pixel scan)")
        if tl_y is not None and not (y0 - 60 <= tl_y <= y1 + 60):
            ev.append(f"the timeline says y {tl_y} but the pixels say {y0}–{y1}: this video is not from the current timeline")
        if y1 - y0 > 320 and tl_y is not None and y0 <= tl_y <= y1:   # taller than any caption line: busy art (ink, crosshatch) lit every row (r29)
            sz = tl_caps[0].get("size") or 70
            ev.append(f"band {y0}–{y1} is {y1 - y0} px tall, too tall for one caption line (edge-dense art); using the timeline box")
            y0, y1 = int(tl_y - sz), int(tl_y + 0.45 * sz)
            cap = (y0, y1, share)
        mid = (y0 + y1) / 2
        t_mid = srt_cues[len(srt_cues) // 2][0] + 0.3 if srt_cues else 10.0
        if y1 > BOTTOM_Y + 10:
            path = os.path.join(thumbs_dir, f"caption_bottom_{t_mid:.1f}s.jpg")
            thumbs.append((t_mid, (0, 1100, W, 820), path))
            ev.append(f"thumbnail: {os.path.relpath(path, os.path.dirname(thumbs_dir))}")
            rep.add("FAIL", "K3-captions", "Caption line inside the safe zone",
                    f"captions sit at y {y0}–{y1}, inside the bottom 20% (below y {BOTTOM_Y}) all reel long "
                    f"(t=1.0–end); move the baseline to y {CAP_LO}–{CAP_HI}", ev, "QM13")
        elif not (CAP_LO - 60 <= y1 - 8 <= CAP_HI + 40):
            rep.add("WARN", "K3-captions", "Caption line inside the safe zone",
                    f"captions at y {y0}–{y1}: above the zone but off the {CAP_LO}–{CAP_HI} baseline", ev, "QM13")
        else:
            rep.add("PASS", "K3-captions", "Caption line inside the safe zone", f"caption line at y {y0}–{y1}", ev, "QM13")
    else:
        st = "WARN" if (tl_y is None or tl_y > BOTTOM_Y - 40) else "PASS"
        rep.add(st, "K3-captions", "Caption line inside the safe zone",
                "no burned-in caption line found in the pixels" + (f"; timeline y {tl_y}" if tl_y else ""), ev, "QM13")
    # --- text-like content in the top 270 px, bottom 20 % and right rail
    cap_in_bottom = bool(cap and cap[1] > BOTTOM_Y + 10)
    zones = [("top", "top 270 px", 10, (0, 0, W, 480), "QM12"),
             ("rail", "right 15% button rail", 5, (700, RAIL_Y - 100, 380, H - RAIL_Y + 100), "QM13"),
             ("bottom", "bottom 20%", 12, (0, 1300, W, 620), "QM13")]
    for key, label, thr, crop, qm in zones:
        if key == "bottom" and cap_in_bottom:
            continue
        flags = [z[key] >= thr for z in zh]
        rr = runs(flags, None, merge_gap=2, min_len=3)        # >= 0.6 s at 5 fps samples
        if not rr:
            rep.add("PASS", f"K3-{key}", f"Nothing text-like in the {label}", "clear", [], qm)
            continue
        ranked = sorted(rr, key=lambda r: -(r[1] - r[0]) * max(z[key] for z in zh[r[0]:r[1]]))
        ev = []
        for a, b in ranked[:4]:
            t0, t1 = zh[a]["t"], zh[b - 1]["t"] + 0.2
            tm = zh[(a + b) // 2]["t"]
            path = os.path.join(thumbs_dir, f"{key}_{tm:.1f}s.jpg")
            thumbs.append((tm, crop, path))
            ev.append(f"{fmt_span(t0, t1)} text-like edges in the {label} (peak {max(z[key] for z in zh[a:b])} cells) · "
                      f"thumbnail {os.path.relpath(path, os.path.dirname(thumbs_dir))}")
        if len(rr) > 4:
            ev.append(f"+{len(rr) - 4} shorter run(s): " + ", ".join(fmt_t(zh[a]['t']) for a, _ in ranked[4:12]))
        rep.add("WARN", f"K3-{key}", f"Nothing text-like in the {label}",
                f"{len(rr)} run(s) with text-like edges; look at the thumbnails (heuristic, may be photo detail)", ev, qm)
    if thumbs and not draft or thumbs:
        thumb_jobs(video, None, thumbs)


# ---------------------------------------------------------------- voice

NUMWORDS = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
               "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand "
               "million billion trillion percent dollar dollars point and a $ half k m b".split())
NUMWORDS |= {w + "s" for w in list(NUMWORDS)} | {w[:-1] + "ies" for w in list(NUMWORDS) if w.endswith("y")} | \
    set("first second third fourth fifth sixth seventh eighth ninth tenth".split())
SMALL = set("a an the and so to of in on at it is was for or but then by as with that this".split())


def is_num_noise(a_toks, b_toks):
    toks = a_toks + b_toks
    has_num = any(re.search(r"\d", t) or t in NUMWORDS - {"and", "a"} for t in toks)
    return has_num and all(re.search(r"\d", t) or t in NUMWORDS for t in toks)


def align_words(lines, words):
    """script tokens (with line index, position) vs heard words; returns ops and per-line onset times"""
    st, sl, sp, scap = [], [], [], []
    for li, l in enumerate(lines):
        raw = clean_markup(l["say"])
        toks = norm_tokens(raw)
        rw = raw.split()      # a name = capitalised, not first in the line and not starting a sentence inside it
        caps = set(w.strip(".,!?;:\"'“”").lower() for k, w in enumerate(rw)
                   if k > 0 and w[:1].isupper() and not rw[k - 1].rstrip("\"'”)").endswith((".", "!", "?", ":")))
        for k, t in enumerate(toks):
            st.append(t); sl.append(li); sp.append(k); scap.append(t in caps)
    ht, hw = [], []
    for wi, w in enumerate(words):
        for t in norm_tokens(w[2]):
            ht.append(t); hw.append(wi)
    sm = difflib.SequenceMatcher(None, st, ht, autojunk=False)
    ops = sm.get_opcodes()
    onset = {}
    for op, i1, i2, j1, j2 in ops:
        if op == "equal":
            for q in range(i2 - i1):
                li = sl[i1 + q]
                if sp[i1 + q] == 0 or li not in onset:
                    onset.setdefault(li, words[hw[j1 + q]][0])
    return st, sl, sp, scap, ht, hw, ops, sm.ratio(), onset


NUMSTRIP = NUMWORDS - {"and", "a", "k", "m", "b", "point", "half"}


def strip_num(toks, idx, wide=False):
    """drop number tokens from both ends; returns the kept (token, index) pairs. wide: the op holds a real number,
    so "a", "and", "half", "point" next to it are part of the number ("eight and a half million")"""
    pairs = list(zip(toks, idx))
    words = NUMWORDS if wide else NUMSTRIP
    isnum = lambda t: bool(re.search(r"\d", t)) or t in words
    while pairs and isnum(pairs[0][0]):
        pairs.pop(0)
    while pairs and isnum(pairs[-1][0]):
        pairs.pop()
    return pairs


def check_words(rep, lines, words, lines_path, dur):
    st, sl, sp, scap, ht, hw, ops, ratio, onset = align_words(lines, words)
    fails, warns, noise = [], [], []
    for op, i1, i2, j1, j2 in ops:
        if op == "equal":
            continue
        a, b = st[i1:i2], ht[j1:j2]
        if "".join(a) == "".join(b) or "".join(a).replace("and", "") == "".join(b).replace("and", ""):
            continue                                          # "open evidence" vs "openevidence", "s and p" vs "s&p"
        wide = any(re.search(r"\d", x) or x in NUMSTRIP for x in a + b)
        ac = strip_num(a, list(range(i1, i2)), wide)
        bc = strip_num(b, list(range(j1, j2)), wide)
        if j2 > j1:
            t = words[hw[j1]][0]
        else:
            t = words[hw[j1]][0] if j1 < len(hw) else (words[-1][1] if words else 0.0)
        if bc:
            t = words[hw[bc[0][1]]][0]
        k0 = ac[0][1] if ac else i1
        li = sl[k0] if k0 < len(sl) else sl[-1]
        sa = " ".join(x for x, _ in ac) if ac else " ".join(a)
        sb = " ".join(x for x, _ in bc) if bc else " ".join(b)
        desc = f"{fmt_t(t)} [{lines[li]['id']}] script {sa or '—'!r} → heard {sb or '—'!r}"
        if not ac and not bc or is_num_noise(a, b):
            noise.append(desc)
            continue
        # a `say` respelling ("Atray-dees" for "Atreides") that whisper heard as the written name in `text`: the respelling worked (r29)
        if ac and bc and lines[li].get("text") and lines[li].get("say") and lines[li]["say"] != lines[li]["text"]:
            tt = norm_tokens(clean_markup(lines[li]["text"])); hb = [x for x, _ in bc]
            near = lambda x, y: x == y or (len(y) >= 3 and x[:1] == y[:1] and difflib.SequenceMatcher(None, x, y).ratio() >= 0.8)
            if any(all(near(tt[q + m], hb[m]) for m in range(len(hb))) for q in range(len(tt) - len(hb) + 1)) \
                    and not any(tt[q:q + len(ac)] == [x for x, _ in ac] for q in range(len(tt))):
                noise.append(desc + " (respelled in say, heard as written)")
                continue
        if not ac and bc:                                     # an extra word was heard
            probs = [words[hw[k]][3] for _, k in bc]
            k0b = bc[0][1]; pw = words[hw[k0b] - 1] if hw[k0b] > 0 else None; cw = words[hw[k0b]]
            if len(bc) == 1 and pw and norm_tokens(pw[2]) == [bc[0][0]] and cw[0] - pw[0] < 0.6 and cw[1] - pw[0] < 0.9 and probs[0] < 0.85:
                warns.append(desc + f" · whisper doubled the word just heard (both inside {cw[1] - pw[0]:.2f} s, p={probs[0]:.2f}): listen once")
                continue
            if max(probs) < 0.4:
                warns.append(desc + f" · extra low-confidence word (p={max(probs):.2f}): an SFX hit heard as speech?")
            else:
                fails.append(desc + " · extra word heard")
            continue
        if len(ac) == 1 and len(bc) == 1:
            x, y = ac[0][0], bc[0][0]
            if x.replace("'", "") == y.replace("'", "") or re.sub(r"'(s|re|ll|ve|d|m)$", "", x) == re.sub(r"'(s|re|ll|ve|d|m)$", "", y):
                warns.append(desc + " · contraction slip")
                continue
            if len(x) >= 4 and difflib.SequenceMatcher(None, x, y).ratio() >= 0.8 and x[0] == y[0]:
                noise.append(desc + " (spelling variant)")
                continue
        # names a listener has cleared (lines.json "names_ok": whisper can't spell them, e.g. French "Polisy" -> "poly z", r37)
        nok = {t for ln in lines for w in ln.get("names_ok", []) for t in norm_tokens(w)}   # reel-wide: a slip can span two lines
        if ac and nok and all(x in nok for x, _ in ac):
            warns.append(desc + " · name cleared by ear (names_ok)")
            continue
        pos0 = sp[k0] if k0 < len(sp) else 99
        name = any(scap[k] for _, k in ac)
        small = len(ac) + len(bc) <= 2 and {x for x, _ in ac + bc} <= SMALL
        pmax = max((words[hw[k]][3] for _, k in bc), default=1.0)
        if bc and pmax < 0.5:
            warns.append(desc + f" · unclear (heard with p={pmax:.2f}): listen; if it is soft, add pre-roll or re-voice")
        elif pos0 == 0 or (pos0 <= 1 and small and not bc):
            fails.append(desc + " · LINE START: clipped onset? add 60–80 ms pre-roll or re-voice")
        elif name:
            fails.append(desc + " · NAME mis-heard: respell it in `say` or re-voice")
        elif small:
            warns.append(desc + " · small word")
        else:
            fails.append(desc)
    low = [f"{fmt_t(w[0])} {w[2].strip()!r} p={w[3]:.2f}" for w in words
           if w[3] < 0.5 and not re.search(r"\d", w[2])]
    ev = [f"lines: {os.path.basename(lines_path)} · match {ratio * 100:.1f}% · {len(words)} words heard"]
    ev += fails + warns
    if noise:
        sv = [n for n in noise if n.endswith("(spelling variant)")]
        nn = [n for n in noise if not n.endswith("(spelling variant)")]
        if nn:
            ev.append(f"{len(nn)} number/digit difference(s) ignored, e.g. " + nn[0])
        if sv:
            ev.append(f"{len(sv)} spelling variant(s) ignored (same sound, whisper's spelling): " + "; ".join(sv[:4]))
    if low:
        ev.append(f"{len(low)} low-confidence word(s) (p<0.5): " + "; ".join(low[:6]))
    st_ = "FAIL" if fails else "WARN" if warns or ratio < 0.85 else "PASS"
    rep.add(st_, "K6-words", "Every word heard as written (whisper large-v3 vs lines.json)",
            f"{len(fails)} changed/missing word(s), {len(warns)} unclear or small slip(s)" if fails or warns else
            f"all words match ({ratio * 100:.1f}%)", ev, "QM7/QM35")
    return onset, ratio


def pick_lines(cands, words):
    best = None
    for p in cands:
        try:
            L = load_lines(p)
        except Exception:
            continue
        a = [t for l in L for t in norm_tokens(l["say"])]
        b = [t for w in words for t in norm_tokens(w[2])]
        r = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
        if best is None or r > best[0]:
            best = (r, p, L)
    return best


def check_question_air(rep, lines, onset, words):
    ends = [w[1] for w in words]
    ev = []
    for li, l in enumerate(lines):
        if li == 0 or li not in onset or not l["say"].strip().endswith("?"):
            continue
        t = onset[li]
        prev_end = max((e for e in ends if e <= t - 0.01), default=None)
        if prev_end is not None and t - prev_end < 0.3:
            ev.append(f"{fmt_t(t)} [{l['id']}] only {t - prev_end:.2f} s of air before the question (want ≥0.3 s)")
    rep.add("WARN" if ev else "PASS", "K7-air", "Air before question lines", f"{len(ev)} rushed question(s)" if ev else
            "≥0.3 s before every question", ev, "QM35 / FAST-LANE #7")


def speech_segments(env, thr_db, win=0.01, merge=0.3, min_len=0.15):
    act = [db(p) > thr_db for p in env]
    rr = runs(act, None, merge_gap=int(merge / win), min_len=int(min_len / win))
    return [(a * win, b * win) for a, b in rr]


def check_dead_air(rep, words, mix_env, dur, lines, onset, stem_env, stem_ok):
    ev, fails, warns = [], [], []
    # 1. true silence in the mix (no bed, no room tone)
    sil = runs([db(p) < -45 for p in mix_env], None, merge_gap=0, min_len=40)
    for a, b in sil:
        t0, t1 = a * 0.01, b * 0.01
        if t0 < 0.05 or t1 > dur - 0.05 and t0 > dur - 1.0:
            continue
        fails.append(f"{fmt_span(t0, t1)} the mix drops below -45 dB for {t1 - t0:.1f} s (digital silence: put bed or room tone under it)")
    # 2. gaps in speech
    if words:
        segs = [(w[0], w[1]) for w in words]
        src = "whisper words"
    elif stem_ok and stem_env:
        segs = speech_segments(stem_env, -42)
        src = "voice stem"
    else:
        segs = []
        src = None
    if segs:
        for (a0, a1), (b0, b1) in zip(segs, segs[1:]):
            gap = b0 - a1
            if gap > 0.8:
                warns.append(f"{fmt_span(a1, b0)} {gap:.1f} s with no speech: planned beat (black card, guess pause)? if not, tighten")
        tail = dur - segs[-1][1]
        tl = f"tail: {tail:.2f} s after the last word at {fmt_t(segs[-1][1])} ({src})"
        if tail > 1.5:
            fails.append(tl + " · want ≤1.2 s, end ≤1 s after the payoff and loop")
        elif tail > 1.2:
            warns.append(tl)
        else:
            ev.append(tl)
    st = "FAIL" if fails else "WARN" if warns else "PASS"
    rep.add(st, "K8-air", "Dead air (>0.8 s inside speech) and tail (≤1.5 s)",
            f"{len(fails)} problem(s), {len(warns)} long pause(s) to confirm as planned" if fails or warns else "tight",
            fails + warns + ev + ([f"speech timing from {src}"] if src else ["no speech timing (no whisper, no matching stem)"]),
            "QM27")


def check_onsets(rep, stem_samples, sr, onset, lines, words):
    """K7: a line that starts straight out of digital silence, with no low-level pre-roll, has a clipped first word.
    Kokoro takes with pre-roll go zero -> ~-80 dB for 20-80 ms -> speech; a trimmed take goes zero -> speech level
    in the first 10 ms (r23 v1: -180 dB to -16 dB within 40 ms at 23.97 / 51.79 / 78.72 s)."""
    env = envelope(stem_samples, sr, 0.005)
    hits = []
    i, n = 0, len(env)
    while i < n:
        if db(env[i]) < -90:
            j = i
            while j < n and db(env[j]) < -90:
                j += 1
            if j - i >= 20 and j < n - 8:                       # >= 100 ms of digital zero
                f10 = db((env[j] + env[j + 1]) / 2)
                f40 = db(sum(env[j:j + 8]) / 8)
                if f10 > -45:
                    hits.append((j * 0.005, f10, f40))
            i = j
        else:
            i += 1
    ev = []
    inv = sorted((t, li) for li, t in onset.items())
    for t, f10, f40 in hits:
        lab = ""
        near = [li for tt, li in inv if abs(tt - t) < 0.5]
        if near:
            lab = f" [{lines[near[0]]['id']}] “{' '.join(lines[near[0]]['say'].split()[:4])}…”"
        ev.append(f"{fmt_t(t)}{lab} digital silence straight into speech ({f10:.0f} dB in the first 10 ms, {f40:.0f} dB by 40 ms): "
                  "add 60–80 ms pre-roll + 10 ms fade-in, or re-voice")
    rep.add("FAIL" if hits else "PASS", "K7-onset", "No clipped line starts (voice stem)",
            f"{len(hits)} line(s) start with no pre-roll" if hits else "every line starts with pre-roll", ev, "QM35")


def bed_band():
    """(lo, hi) wanted dB under the voice: rules.json bed.under_db, or the reference's level ± tolerance for a remake."""
    B = RL["bed"]
    if B.get("mode") == "remake" and B.get("ref_under_db") is not None:
        t = B["remake"]["tolerance_db"]
        return B["ref_under_db"] - t, B["ref_under_db"] + t
    return tuple(B["under_db"])


def check_bed(rep, voice_env, music_env):
    B = RL["bed"]; lo, hi = bed_band()
    title = f"Music bed {lo:g}–{hi:g} dB under the voice, never missing"
    mask_db, quiet_db, win_s, med_fail = B["mask_fail_db"], B["too_quiet_db"], B["too_quiet_window_s"], B["median_fail_db"]
    fail_s, drops = B.get("too_quiet_fail_s", win_s), B.get("drops") or []
    if B.get("mode") == "remake":
        quiet_db, med_fail = max(quiet_db, hi + 4), max(med_fail, hi + 4)
    if not music_env or max(music_env) < 1e-9:
        rep.add("FAIL", "K9-bed", title, "the music stem is silent: no bed under the voice", [], "QM25")
        return
    segs = speech_segments(voice_env, -40, merge=0.3, min_len=0.5)
    rows, diffs = [], []
    for a, b in segs:
        ia, ib = int(a * 100), int(b * 100)
        vv = [voice_env[k] for k in range(ia, min(ib, len(voice_env))) if db(voice_env[k]) > -40]
        mm = [music_env[k] for k in range(ia, min(ib, len(music_env))) if db(voice_env[k]) > -40]
        if not vv or not mm:
            continue
        v, m = db(sum(vv) / len(vv)), db(sum(mm) / len(mm))
        d = v - m
        diffs.append(d)
        rows.append((a, b, d))
    if not diffs:
        rep.add("WARN", "K9-bed", title, "no speech found in the voice stem", [], "QM25")
        return
    # too-quiet stretches: every window_s window (0.5 s steps) with >= 1 s of voice, voice-over-bed > too_quiet_db
    n, step, wn = min(len(voice_env), len(music_env)), 50, int(win_s * 100)
    flags = []
    for i in range(0, max(1, n - wn + 1), step):
        idx = [k for k in range(i, min(n, i + wn)) if db(voice_env[k]) > -40]
        if len(idx) < 100:
            continue
        v = db(sum(voice_env[k] for k in idx) / len(idx)); m = db(sum(music_env[k] for k in idx) / len(idx))
        if v - m > quiet_db:
            flags.append((i / 100, (i + wn) / 100, v - m))
    flags = [f for f in flags if not any(x0 <= f[0] and f[1] <= x1 for x0, x1 in drops)]   # declared planned drops
    quiet_runs = []
    for a, b, d in flags:
        if quiet_runs and a <= quiet_runs[-1][1]:
            quiet_runs[-1] = (quiet_runs[-1][0], b, max(quiet_runs[-1][2], d))
        else:
            quiet_runs.append((a, b, d))
    med = statistics.median(min(d, 60) for d in diffs)
    mask = [(a, b, d) for a, b, d in rows if d < mask_db]
    low = [(a, b, d) for a, b, d in rows if mask_db <= d < lo]
    quiet = [(a, b, d) for a, b, d in rows if hi < d]
    ev = [f"median voice-over-bed {med:.1f} dB over {len(rows)} phrases (want {lo:g}–{hi:g}; rules.json bed)"]
    ev += [f"{fmt_span(a, b)} bed only {d:.1f} dB under the voice: masking risk" for a, b, d in mask]
    long_q = [r for r in quiet_runs if r[1] - r[0] >= fail_s - 1e-6]
    ev += [f"{fmt_span(a, b)} bed too quiet: up to {d:.0f} dB under the voice for {b - a:.1f} s "
           f"(a {win_s:g} s window over {quiet_db:g} dB = no audible bed; FAIL from {fail_s:g} s"
           + ("" if b - a >= fail_s - 1e-6 else "; shorter = a drop: confirm it is planned, or declare it in bed.drops") + ")"
           for a, b, d in quiet_runs]
    if drops:
        ev.append(f"declared planned drops (rules.local.json bed.drops): {drops}")
    if low:
        ev.append(f"{len(low)} phrase(s) {mask_db:g}–{lo:g} dB: " + ", ".join(f"{fmt_t(a)} {d:.0f} dB" for a, b, d in sorted(low, key=lambda r: r[2])[:6]))
    if quiet:
        ev.append(f"{len(quiet)} phrase(s) >{hi:g} dB (bed low; fine only in planned drops under {win_s:g} s): " +
                  ", ".join(f"{fmt_t(a)} {d:.0f} dB" for a, b, d in sorted(quiet, key=lambda r: -r[2])[:6]))
    probs = []
    if mask:
        probs.append(f"{len(mask)} phrase(s) under {mask_db:g} dB")
    if long_q:
        probs.append(f"{len(long_q)} stretch(es) of {fail_s:g} s+ with no audible bed (longest {max(b - a for a, b, _ in long_q):.1f} s)")
    if med > med_fail:
        probs.append(f"median {med:.1f} dB is over {med_fail:g}: the bed is too quiet overall")
    ok = lo <= med <= hi and len(low) + len(quiet) <= max(2, len(rows) // 10) and not quiet_runs
    st = "FAIL" if probs else "PASS" if ok else "WARN"
    rep.add(st, "K9-bed", title, f"median {med:.1f} dB" + (": " + "; ".join(probs) if probs else ""), ev, "QM25")


# ---------------------------------------------------------------- text checks

ABSOLUTE = re.compile(r"\b(always|never|every(?:one|body|thing)?|first[- ]ever|only|nobody|no one|all-time|guaranteed|"
                      r"biggest|largest)\b", re.I)
HEDGE = re.compile(r"\b(reported(ly)?|says|said|estimate[sd]?|about|around|nearly|almost|roughly|my read|claims?|"
                   r"according|the company says|one estimate)\b", re.I)
CTA = {
    "send/share": re.compile(r"\b(send (this|it)|share (this|it)|tag (a|someone|your))\b", re.I),
    "comment": re.compile(r"\b(comment|tell me in|drop (a|your)|in the comments|let me know)\b", re.I),
    "follow": re.compile(r"\bfollow\b", re.I),
    "save": re.compile(r"\bsave (this|it)\b", re.I),
    "link/DM": re.compile(r"\b(link in (the )?bio|dm me|type \w+ below)\b", re.I),
}


def caption_section(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"^##\s*Instagram\s*$(.*?)(?=^##\s|\Z)", txt, re.S | re.M)
    body = m.group(1) if m else txt
    body = re.split(r"^\s*(?:Notes?|---)\s*:?\s*$", body, flags=re.M)[0]
    return body.strip()


def timeline_texts(tl_path):
    out = []
    caps = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("type") == "captions":
                caps.append(dict(o))
            for k, v in o.items():
                if k in ("text", "sub", "caption", "label", "title") and isinstance(v, str) and re.search(r"[A-Za-z]", v):
                    out.append(v)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    try:
        walk(json.load(open(tl_path)))
    except Exception:
        pass
    return out, caps


def check_text(rep, lines, cap_path, reel_dir, tl_texts):
    fc = ""
    for n in ("FACTCHECK.md", "SOURCES.md"):
        p = os.path.join(reel_dir, n)
        if os.path.exists(p):
            fc += open(p, encoding="utf-8", errors="replace").read().lower() + "\n"
    fcn = re.sub(r"\s+", " ", fc)
    # absolutes
    ev, hedged = [], []
    for l in lines:
        s = clean_markup(l["text"])
        for m in ABSOLUTE.finditer(s):
            ctx = " ".join(s[max(0, m.start() - 40):m.end() + 40].split())
            words = re.findall(r"[a-z']+", s[m.start():m.end() + 30].lower())[:4]
            covered = len(words) >= 2 and " ".join(words[:3]) in fcn
            item = f"[{l['id']}] “{m.group(0)}”: …{ctx}…"
            if covered or HEDGE.search(s):
                hedged.append(item + (" (in FACTCHECK)" if covered else " (hedged)"))
            else:
                ev.append(item + " · needs a FACTCHECK row or a hedge")
    for s in set(tl_texts):
        for m in ABSOLUTE.finditer(s):
            ev.append(f"[on screen] “{m.group(0)}”: {' '.join(s.split())[:80]}")
    if hedged:
        ev.append(f"{len(hedged)} hedged or fact-checked: " + "; ".join(hedged[:4]))
    rep.add("WARN" if any("needs" in e or "on screen" in e for e in ev) else "PASS", "K13-abs",
            "Absolutes (always / never / every / first ever / only)",
            f"{sum(1 for e in ev if 'needs' in e or 'on screen' in e)} unhedged absolute(s)" if ev else "none unhedged",
            ev, "QM1")
    # quotes
    qev = []
    srcs = [("lines", clean_markup(l["text"])) for l in lines] + [("on screen", t) for t in tl_texts]
    if cap_path:
        srcs.append(("caption", caption_section(cap_path)))
    for where, s in srcs:
        for m in re.finditer(r"[“\"]([^”\"]{6,})[”\"]", s):
            q = re.sub(r"\s+", " ", m.group(1).strip().lower())
            own = [clean_markup(l["say"]).lower() for l in lines]
            if where != "lines" and any(difflib.SequenceMatcher(None, q, o).ratio() >= 0.8 or q in o for o in own):
                continue                                  # the reel quoting its own voice line
            if not fc:
                qev.append(f"[{where}] “{m.group(1)[:70]}”: no FACTCHECK.md / SOURCES.md in the reel folder")
            elif q not in fcn:
                qev.append(f"[{where}] “{m.group(1)[:70]}”: not verbatim in FACTCHECK.md / SOURCES.md")
    rep.add("FAIL" if qev else "PASS", "K13-quotes", "Quotes are verbatim and sourced",
            f"{len(qev)} unsourced quote(s)" if qev else "no unsourced quotes", qev, "QM8")
    # caption + CTA
    if not cap_path:
        rep.add("WARN", "K14-caption", "Caption length, hashtags, single CTA", "no CAPTION.md found", [], "QM18/QM23")
        return
    body = caption_section(cap_path)
    n = len(body)
    tags = sorted(set(re.findall(r"#\w+", body)))
    voice_cta = {k for k, rx in CTA.items() for l in lines[-6:] if rx.search(l["say"])}
    cap_cta = {k for k, rx in CTA.items() if rx.search(body)}
    if "?" in body.split("\n\n")[-3 if body.count("\n\n") >= 3 else -1] or re.search(r"\?\s*👇", body):
        cap_cta.add("comment")
    ev = [f"caption (## Instagram part): {n} chars · {len(tags)} hashtags · CTA in voice/screen: "
          f"{', '.join(sorted(voice_cta)) or 'none'} · CTA in caption: {', '.join(sorted(cap_cta)) or 'none'}"]
    probs, warns = [], []
    if n > 2200:
        probs.append(f"caption is {n} chars, IG cuts at 2,200")
    if len(tags) > 5:
        warns.append(f"{len(tags)} hashtags, want ≤5 ({' '.join(tags)})")
    if len(voice_cta) > 1:
        probs.append(f"{len(voice_cta)} different CTAs in the voice: {', '.join(sorted(voice_cta))}")
    allc = voice_cta | cap_cta
    if len(allc) > 1 and len(voice_cta) <= 1:
        warns.append(f"{len(allc)} CTA types across voice + caption ({', '.join(sorted(allc))}); keep one primary ask")
    if not allc:
        warns.append("no CTA found")
    st = "FAIL" if probs else "WARN" if warns else "PASS"
    rep.add(st, "K14-caption", "Caption ≤2,200 chars, ≤5 hashtags, one CTA", "; ".join(probs + warns) or
            f"{n} chars, {len(tags)} hashtags, one CTA ({', '.join(sorted(allc))})", ev, "QM18/QM23")


def check_srt(rep, cues, lines, words, dur):
    if not cues:
        return
    ev = []
    probs = []
    a = [t for l in lines for t in norm_tokens(l["text"])]
    b = [t for c in cues for t in norm_tokens(c[2])]
    r = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a and b else 1.0
    ev.append(f"{len(cues)} cues · text match with lines.json {r * 100:.0f}%")
    if r < 0.9:
        probs.append(f"captions only {r * 100:.0f}% match lines.json (stale SRT?)")
    if cues[-1][1] > dur + 0.2:
        probs.append(f"last cue ends at {fmt_t(cues[-1][1])}, after the video ({fmt_t(dur)})")
    if words:
        # cue starts vs the heard time of their first word
        heard = [(t, w[0]) for w in words for t in norm_tokens(w[2])]
        ht = [h[0] for h in heard]
        offs = []
        pos = 0
        for s, e, txt in cues:
            tk = norm_tokens(txt)
            if len(tk) < 2:
                continue
            for k in range(pos, min(len(ht) - 1, pos + 60)):
                if ht[k] == tk[0] and ht[k + 1] == tk[1]:
                    offs.append(s - heard[k][1])
                    pos = k + 1
                    break
        if offs:
            med = statistics.median(abs(o) for o in offs)
            ev.append(f"cue start vs heard word: median offset {med:.2f} s over {len(offs)} cues")
            if med > 0.4:
                probs.append(f"SRT timing is {med:.1f} s off the voice: it belongs to another render")
    rep.add("WARN" if probs else "PASS", "K6-srt", "Subtitles match the take", "; ".join(probs) or "in step", ev, "QM32")


# ---------------------------------------------------------------- contact sheet

def contact_sheet(path, cf, dur, words, marks):
    cols, tw, th, lh = 10, 180, 320, 30
    n = len(cf)
    if not n:
        return
    rows = (n + cols - 1) // cols
    cv = Canvas(cols * tw, rows * (th + lh) + 24, (18, 18, 18))
    cv.text(6, 6, f"PREFLIGHT CONTACT  1 FRAME/S  RED=FAIL AMBER=WARN  LINES: Y270 Y1536 X918", (200, 200, 200), 2)
    for i, fr in enumerate(cf):
        x, y = (i % cols) * tw, 24 + (i // cols) * (th + lh)
        cv.blit_rgb(x, y, tw, th, fr)
        # safe-zone guides (1080x1920 -> 180x320 is /6)
        cv.rect(x, y + TOP_Y // 6, x + tw, y + TOP_Y // 6 + 1, (255, 60, 60))
        cv.rect(x, y + BOTTOM_Y // 6, x + tw, y + BOTTOM_Y // 6 + 1, (255, 60, 60))
        cv.rect(x + RAIL_X // 6, y + RAIL_Y // 6, x + RAIL_X // 6 + 1, y + th, (255, 60, 60))
        st = marks.get(i)
        if st:
            cv.frame(x, y, x + tw, y + th, (230, 40, 40) if st == "FAIL" else (240, 170, 0), 4)
        said = " ".join(w[2].strip() for w in words if i <= w[0] < i + 1)
        said = re.sub(r"[^A-Za-z0-9.,:'?$%!&+/ -]", "", said)
        cv.rect(x, y + th, x + tw, y + th + lh, (34, 34, 34))
        cv.text(x + 3, y + th + 3, f"{i}S", (255, 210, 0), 1)
        cv.text(x + 3, y + th + 13, said[:29], (235, 235, 235), 1, maxw=x + tw - 2)
        if len(said) > 29:
            cv.text(x + 3 + 6 * 4, y + th + 3, said[29:54], (235, 235, 235), 1, maxw=x + tw - 2)
    cv.save_jpg(path)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Preflight checks for an IG reel render (see README.md).")
    ap.add_argument("target", help="reel folder or video .mp4")
    ap.add_argument("--lines", help="lines.json (default: the reel's lines.json / lines.v*.json that best matches the audio)")
    ap.add_argument("--srt", help="subtitles (default: subtitles_en.srt next to the video)")
    ap.add_argument("--voice", help="voice stem wav (default: stem_voice.wav next to the video)")
    ap.add_argument("--music", help="music stem wav (default: stem_music.wav next to the video)")
    ap.add_argument("--caption", help="CAPTION.md (default: the reel folder's)")
    ap.add_argument("--timeline", help="timeline.json (default: the reel folder's)")
    ap.add_argument("--draft", action="store_true", help="540p draft: skip whisper and final-only spec checks")
    ap.add_argument("--whisper-model", default="large-v3")
    ap.add_argument("--no-whisper", action="store_true")
    ap.add_argument("--words", help="reuse a preflight_words.json from an earlier run of the SAME audio (skips whisper)")
    ap.add_argument("--max-dur", type=float, default=75.0, help="WARN above this many seconds (default 75, FAST-LANE)")
    ap.add_argument("--ref-cuts", type=int, help="hard-cut count of the reference reel (QM6: within 20%%)")
    ap.add_argument("--outdir", help="write PREFLIGHT.md etc. here instead of next to the video")
    ap.add_argument("--name", help="suffix for the output names (PREFLIGHT-<name>.md), to keep several runs")
    ap.add_argument("--debug", action="store_true", help="also write preflight_frames.tsv (per-frame metrics)")
    a = ap.parse_args()
    t_start = time.time()

    tgt = os.path.abspath(a.target)
    if os.path.isdir(tgt):
        video = newest_video(tgt, a.draft)
        if not video:
            sys.exit("no .mp4 in " + tgt + "/out")
        reel = tgt
    elif os.path.isfile(tgt):
        video, reel = tgt, find_reel_dir(tgt)
    else:
        print("not found: " + tgt, file=sys.stderr)
        sys.exit(2)
    apply_rules(RULES.load(reel))
    vdir = os.path.dirname(video)
    outdir = os.path.abspath(a.outdir) if a.outdir else vdir
    os.makedirs(outdir, exist_ok=True)
    sfx = f"-{a.name}" if a.name else ""
    md_path = os.path.join(outdir, f"PREFLIGHT{sfx}.md")
    contact_path = os.path.join(outdir, f"preflight_contact{sfx}.jpg")
    thumbs_dir = os.path.join(outdir, f"preflight_thumbs{sfx}")
    shutil.rmtree(thumbs_dir, ignore_errors=True)
    os.makedirs(thumbs_dir)

    def first(*cands):
        for c in cands:
            if c and os.path.exists(c):
                return c
        return None
    srt = first(a.srt, os.path.join(vdir, "subtitles_en.srt"), *sorted(glob.glob(os.path.join(vdir, "*.srt"))),
                os.path.join(reel, "out", "subtitles_en.srt"))
    voice = first(a.voice, os.path.join(vdir, "stem_voice.wav"), os.path.join(reel, "out", "stem_voice.wav"))
    music = first(a.music, os.path.join(vdir, "stem_music.wav"), os.path.join(reel, "out", "stem_music.wav"))
    cap_path = first(a.caption, os.path.join(reel, "CAPTION.md"))
    tl_path = first(a.timeline, os.path.join(reel, "timeline.json"))
    line_cands = [a.lines] if a.lines else [p for p in [os.path.join(reel, "lines.json")] +
                                            sorted(glob.glob(os.path.join(reel, "lines.v*.json"))) if os.path.exists(p)]

    info = probe(video)
    dur = info["dur"]
    rep = Report()
    tmp = tempfile.mkdtemp(prefix="preflight_")
    notes = []

    # --- start the slow things in the background: whisper, loudness
    mix_wav = os.path.join(tmp, "mix16k.wav")
    have_audio = info["audio"] and to_wav16(video, mix_wav)
    wproc = None
    words_json = os.path.join(tmp, "words.json")
    use_whisper = have_audio and not a.draft and not a.no_whisper and line_cands and not a.words
    if use_whisper:
        if shutil.which("uv"):
            wproc = subprocess.Popen(["uv", "run", "--offline", "--with", "faster-whisper", "python",
                                      os.path.join(HERE, "whisper_words.py"), mix_wav, words_json, a.whisper_model,
                                      os.environ.get("PREFLIGHT_WHISPER_THREADS", "6")],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        else:
            notes.append("uv not found: whisper check skipped")
    lproc = subprocess.Popen(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-vn", "-af", "ebur128=peak=true",
                              "-f", "null", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) if info["audio"] else None

    # --- picture
    t_pic = time.time()
    gf, ef, cf, lf, vf = decode_video(video, tmp)
    cap = caption_band(ef)
    stats = frame_stats(gf, ef, cap)
    zh = zone_hits(vf, lf, cap)
    t_pic = time.time() - t_pic
    if a.debug:
        with open(os.path.join(outdir, f"preflight_frames{sfx}.tsv"), "w") as f:
            f.write("t\tluma\tm\tsd\tcov\tdmean\tdbig\td6\tcut\treveal\tchange\n")
            for s in stats:
                f.write("\t".join(str(round(s[k], 3)) if isinstance(s[k], float) else str(s[k]) for k in
                                  ("t", "luma", "m", "sd", "cov", "dmean", "dbig", "d6", "cut", "reveal", "change")) + "\n")
            f.write("\n# zones t top bottom rail\n")
            for z in zh:
                f.write(f"#Z\t{z['t']:.1f}\t{z['top']}\t{z['bottom']}\t{z['rail']}\n")

    tl_texts, tl_caps = timeline_texts(tl_path) if tl_path else ([], [])
    for c in tl_caps:
        c["_file"] = os.path.basename(tl_path)
    cues = parse_srt(srt) if srt else []

    check_spec(rep, info, video, a.draft, a.max_dur)
    check_cover(rep, stats, ef)
    check_black_blank(rep, stats, dur)
    holds, gaps, cuts = check_holds(rep, stats, dur, a.ref_cuts)
    check_brightness(rep, stats)
    check_captions_and_zones(rep, cap, zh, tl_caps, video, thumbs_dir, a.draft, cues)

    # --- audio: envelopes, stems
    mix_env, stem_env, stem_ok, music_env, stem_samples, sr = [], [], False, [], None, 16000
    if have_audio:
        ms, sr = read_wav16(mix_wav)
        mix_env = envelope(ms, sr, 0.01)
    if voice and have_audio:
        vw = os.path.join(tmp, "voice16k.wav")
        if to_wav16(voice, vw):
            stem_samples, _ = read_wav16(vw)
            stem_env = envelope(stem_samples, sr, 0.01)
            a10 = [sum(mix_env[k:k + 10]) for k in range(0, len(mix_env) - 9, 10)]
            b10 = [sum(stem_env[k:k + 10]) for k in range(0, len(stem_env) - 9, 10)]
            c = corr([math.sqrt(x) for x in a10], [math.sqrt(x) for x in b10])
            stem_dur = len(stem_samples) / sr
            stem_ok = c > 0.6 and abs(stem_dur - dur) < 1.0
            notes.append(f"voice stem {os.path.relpath(voice, reel)}: envelope correlation with this render {c:.2f}, "
                         f"{stem_dur:.1f} s → {'matches' if stem_ok else 'DOES NOT match (another render): stem checks skipped'}")
    if music and stem_ok:
        mw = os.path.join(tmp, "music16k.wav")
        if to_wav16(music, mw):
            mus, _ = read_wav16(mw)
            music_env = envelope(mus, sr, 0.01)

    # --- whisper
    words, lines, lines_path, onset = [], [], line_cands[0] if line_cands else None, {}
    if wproc:
        try:
            _, err = wproc.communicate(timeout=900)
        except subprocess.TimeoutExpired:
            wproc.kill(); err = "timeout"
        if os.path.exists(words_json):
            wj = json.load(open(words_json))
            words = wj["words"]
            notes.append(f"whisper {wj['model']} on {wj.get('device', 'cpu')}: {wj['seconds']} s")
        else:
            notes.append("whisper failed: " + (err or "")[-300:].replace("\n", " "))
    if a.words:
        wj = json.load(open(a.words))
        words = wj["words"]
        notes.append(f"words reused from {a.words} (whisper {wj.get('model')}), not re-transcribed")
    if words:
        json.dump({"model": a.whisper_model, "words": words}, open(os.path.join(outdir, f"preflight_words{sfx}.json"), "w"))
    if words and len(line_cands) > 1:
        best = pick_lines(line_cands, words)
        if best:
            lines_path, lines = best[1], best[2]
            notes.append(f"lines file picked by best match with the audio: {os.path.basename(lines_path)} ({best[0] * 100:.0f}%)")
    if not lines and lines_path:
        lines = load_lines(lines_path)

    if words and lines:
        onset, ratio = check_words(rep, lines, words, lines_path, dur)
        check_question_air(rep, lines, onset, words)
    elif lines and not a.draft:
        rep.add("WARN", "K6-words", "Every word heard as written", "whisper did not run: " + "; ".join(notes[-1:]), [], "QM7")
    check_dead_air(rep, words, mix_env, dur, lines, onset, stem_env, stem_ok)
    if stem_samples is not None and stem_ok:
        check_onsets(rep, stem_samples, sr, onset, lines, words)
    elif voice:
        rep.add("WARN", "K7-onset", "No clipped line starts (voice stem)",
                "voice stem is from another render; first-word changes in K6 stand in for this check", [], "QM35")
    bed_title = "Music bed {:g}–{:g} dB under the voice, never missing".format(*bed_band())
    if not RL["bed"].get("required", True) and not music:
        rep.add("PASS", "K9-bed", bed_title, "no bed on purpose (rules.local.json bed.required = false)", [], "QM25")
    elif stem_ok and music_env:
        check_bed(rep, stem_env, music_env)
    elif music and stem_ok:
        rep.add("FAIL", "K9-bed", bed_title, f"music stem {os.path.basename(music)} could not be read", [], "QM25")
    elif music:
        rep.add("WARN", "K9-bed", bed_title, "stems are from another render: not measured", [], "QM25")
    elif have_audio:
        rep.add("FAIL", "K9-bed", bed_title, "no music stem (out/stem_music.wav): the bed is missing or can't be checked. "
                "Mix a bed, write the stem, or set bed.required false in rules.local.json with the reason", [], "QM25")
    if lines:
        check_srt(rep, cues, lines, words, dur)
        check_text(rep, lines, cap_path, reel, tl_texts)

    if lproc:
        _, lerr = lproc.communicate()
        check_loudness(rep, lerr, a.draft)

    # --- contact sheet, with FAIL / WARN seconds framed
    marks = {}
    for it in rep.items:
        if it["status"] not in ("FAIL", "WARN") or it["id"] in ("K3-captions", "K13-abs", "K14-caption", "K1-spec", "K1-loud"):
            continue
        for e in it["evidence"]:
            st_e = it["status"]
            if any(k in e for k in ("typing or short", "unclear", "contraction", "small word", "SFX hit")) or \
                    (it["id"] == "K5-holds" and "over 4 s" not in e):
                st_e = "WARN"
            m = re.match(r"(?:static |no reveal |black |no hard cut )?(\d+\.\d)(?:–(\d+\.\d))?s", e)
            if m:
                t0 = float(m.group(1)); t1 = float(m.group(2) or t0)
                for s in range(int(t0), int(t1) + 1):
                    if marks.get(s) != "FAIL":
                        marks[s] = st_e
    contact_sheet(contact_path, cf, dur, words, marks)

    # --- write PREFLIGHT.md
    order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    nf, nw, np_ = rep.count("FAIL"), rep.count("WARN"), rep.count("PASS")
    verdict = "FAIL" if nf else "PASS with warnings" if nw else "PASS"
    elapsed = time.time() - t_start
    L = [f"# PREFLIGHT · {os.path.basename(video)}", "",
         f"**{verdict}** · {nf} FAIL · {nw} WARN · {np_} PASS · {time.strftime('%d %b %Y %H:%M')} · "
         f"{'draft' if a.draft else 'final'} mode · ran in {elapsed:.0f} s (picture {t_pic:.0f} s)", "",
         f"- Video: `{os.path.relpath(video, reel)}` ({dur:.2f} s)",
         f"- Lines: `{os.path.relpath(lines_path, reel) if lines_path else 'none'}` · SRT: `{os.path.relpath(srt, reel) if srt else 'none'}`"
         f" · voice stem: `{os.path.relpath(voice, reel) if voice else 'none'}` · caption: `{os.path.relpath(cap_path, reel) if cap_path else 'none'}`",
         f"- Contact sheet: `{os.path.basename(contact_path)}` (1 frame/s, red frame = FAIL second, amber = WARN, red guides at y 270 / y 1536 / x 918)"]
    L += [f"- Note: {n}" for n in notes]
    L += ["", "| Result | Check | Summary |", "|---|---|---|"]
    for it in sorted(rep.items, key=lambda i: order[i["status"]]):
        L.append(f"| **{it['status']}** | {it['id']} {it['title']} ({it['qm']}) | {it['summary']} |")
    L += ["", "## Evidence", ""]
    for it in sorted(rep.items, key=lambda i: order[i["status"]]):
        L.append(f"- **{it['status']}** · {it['id']} · {it['title']}: {it['summary']}")
        for e in it["evidence"][:14]:
            L.append(f"  - {e}")
        if len(it["evidence"]) > 14:
            L.append(f"  - … {len(it['evidence']) - 14} more")
    L += ["", "Not automated (still by eye on the contact sheet or by QC): picture matches the word (QM5), "
          "repeated assets (QM26), text size (QM2), text over text (QM4), contrast (QM14), numbers on screen = voice (QM24), "
          "cover spoilers (QM17), SFX masking (QM37).", ""]
    W_ = [it for it in rep.items if it.get("waived")]
    if W_:
        L += ["## Waivers (rules.local.json / script.json)", ""] + [f"- {it['id']}: {it['waived']}" for it in W_] + [""]
    open(md_path, "w").write("\n".join(L))
    json.dump({"video": video, "mode": "draft" if a.draft else "final", "verdict": verdict, "fail": nf, "warn": nw,
               "rules": RULES.RULES, "rules_local": RL.get("_local"), "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
               "items": rep.items}, open(os.path.join(outdir, f"preflight{sfx}.json"), "w"), indent=1)
    shutil.rmtree(tmp, ignore_errors=True)

    print(f"{verdict}: {nf} FAIL, {nw} WARN, {np_} PASS · {elapsed:.0f} s")
    for it in sorted(rep.items, key=lambda i: order[i["status"]]):
        if it["status"] != "PASS":
            print(f"  {it['status']:4} {it['id']:12} {it['summary']}")
    print(f"→ {md_path}\n→ {contact_path}")
    sys.exit(1 if nf else 0)


if __name__ == "__main__":
    main()

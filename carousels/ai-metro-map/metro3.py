# The AI Metro Map v3 round 3 (photo-first) — one 10800x1350 panorama, cut into 10 slides.
# v2 = attention-loop rebuild: real photos, one hero station per slide, a different composition on every slide,
# verbatim sourced cover quote, scale visual, big-number slide, screenshot mini-map closer.
# Render: python3 metro2.py && NODE_PATH=../diffusion/node_modules node renderpan.cjs metro2 metro 10
import os, glob
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules/@fontsource'
PH = os.environ.get('METRO_PHOTOS', D + '/photos')
OUT = D + '/metro3'; os.makedirs(OUT, exist_ok=True)

PAPER, INK, GRID, MUTE = '#F4F2EC', '#1C1C1C', '#E2DED3', '#5E5A52'
BLUE, GREY, GREEN, RED, GOLD = '#1F5FBF', '#8C8C86', '#1E8A4C', '#D0202E', '#F2B33D'
W, H, N = 1080, 1350, 10

def ff(name, path, wt):
    return f"@font-face{{font-family:'{name}';src:url('file://{NM}/{path}');font-weight:{wt}}}"
FONTS = '\n'.join([ff('OV', f'overpass/files/overpass-latin-{w}-normal.woff2', w) for w in (400, 600, 700, 900)] +
                  [ff('PM', f'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', w) for w in (400, 600)])

def ff(name, path, wt):
    return f"@font-face{{font-family:'{name}';src:url('file://{NM}/{path}');font-weight:{wt}}}"
FONTS = '\n'.join([ff('OV', f'overpass/files/overpass-latin-{w}-normal.woff2', w) for w in (400, 600, 700, 900)] +
                  [ff('PM', f'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', w) for w in (400, 600)])


def photo(key):
    fs = sorted(glob.glob(f'{PH}/{key}*.jp*g') + glob.glob(f'{PH}/{key}*.png'))
    return 'file://' + fs[0] if fs else ''

CREDITS = []
def panel(key, x, y, w, h, credit, pos='center', zoom=1, grad=.5):
    CREDITS.append(credit.split('<br>')[-1].replace('Photo: ', '').replace('Pictured: ', ''))
    """Bleed photo panel; credit sits inside on a dark gradient (data-cap: not counted as art)."""
    pl, pr = max(16, 72 - x), max(16, x + w - 1008)
    for lic in ('CC BY-SA 4.0', 'CC BY 2.0', 'public domain'):
        credit = credit.replace(lic, f'<span style="white-space:nowrap">{lic}</span>')
    return (f'<div class="pan" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="{photo(key)}" style="object-position:{pos};transform:scale({zoom});transform-origin:{pos}">'
            f'<div class="grad" data-cap style="height:{grad*100:.0f}%"></div>'
            f'<div class="pcr" data-cap style="padding-left:{pl}px;padding-right:{pr}px">{credit}</div></div>')

def ml(x, y, t, c=None, pk=None):
    tag = f'<span class="pk" style="background:{c}">{pk}</span>' if pk else ''
    return f'<div class="ml" style="left:{x}px;top:{y}px;color:{c or INK}">{t}{tag}</div>'

def mb(x, y, t):
    return f'<div class="mb" style="left:{x}px;top:{y}px">{t}</div>'

def sign(x, y, yr, name, c, body='', w=400, tag=''):
    tg = f'<div class="tag" style="background:{c}">{tag}</div>' if tag else ''
    bd = f'<div class="sb">{body}</div>' if body else ''
    return f'<div class="sign" style="left:{x}px;top:{y}px;width:{w}px;border-left-color:{c}">{tg}<div class="sy" style="color:{c}">{yr}</div><div class="sn">{name}</div>{bd}</div>'

def A(s, x):
    return s * W + x

def pill(x, y, t, c):
    return f'<div class="pkr" style="left:{x}px;top:{y}px;background:{c}">{t}</div>'

# ---------------- route: lives in the 120–310 strip above the photos (y = hype, higher = more); dives into the photo only on the winters slide.
# Hype heights (lower y = more hype): 1958 160 · ELIZA 240 · boom 200 · backprop/AlexNet 295 · Deep Blue 215 · Go 230 · 2017 205 · GPT 170 · 2022 130 (top) · 2024–26 140–145
R = [  # (abs x, y, colour of the segment arriving here, station key, interchange?)
 (A(1, 60), 285, BLUE, 'TURING', False), (A(1, 330), 255, BLUE, 'DART', False),
 (A(1, 640), 160, BLUE, 'PERC', False), (A(1, 1000), 160, BLUE, None, False), (A(2, 300), 240, BLUE, 'ELIZA', True),
 (A(3, 0), 240, GREY, None, False), (A(3, 180), 760, GREY, 'LIGHT', False), (A(3, 300), 760, GREY, None, False),
 (A(3, 480), 200, GREY, 'BOOM', False), (A(3, 580), 200, GREY, None, False), (A(3, 760), 760, GREY, 'LISP', False),
 (A(4, 130), 295, GREEN, 'BACK', 'new'), (A(4, 600), 295, GREEN, None, False),
 (A(5, 160), 295, GREEN, 'ALEX', False), (A(5, 760), 230, GREEN, 'GO', False),
 (A(6, 160), 205, GREEN, 'TRANS', True), (A(6, 900), 170, RED, 'GPT', False), (A(7, 300), 152, RED, 'CHAT', False),
 (A(8, 120), 147, RED, None, False), (A(8, 300), 145, RED, 'NOBEL', True), (A(8, 900), 140, RED, 'SEEK', False),
 (A(9, 300), 136, RED, 'HERE', False),
]
# side lines: (points, colour, dashed?)  Deep Blue = grey "brute force" spur; green research line meets red at the Nobels; the 2026 fork
SIDE = [([(A(4, 600), 295), (A(4, 860), 215)], '#7A4FB5', False),
        ([(A(8, 40), 300), (A(8, 300), 145)], GREEN, False)]
FORK = [((A(9, 520), 84), RED, 'SLOPE?', 'still climbing'), ((A(9, 520), 136), GOLD, 'PEAK?', 'turning'),
        ((A(9, 520), 236), GREY, 'WINTER?', 'the fall')]

def split(pts, c):
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        p = [(x0, y0)] + [(b, y0 + (y1 - y0) * (b - x0) / (x1 - x0)) for b in range(W, W * N, W) if x0 < b < x1] + [(x1, y1)]
        out += [(a, b2, c) for a, b2 in zip(p, p[1:])]
    return out
SEG = []
for (x0, y0, *_), (x1, y1, c, _k, new) in zip(R, R[1:]):
    if new == 'new':
        continue
    SEG += split([(x0, y0), (x1, y1)], c)
for pts, c, _d in SIDE:
    SEG += split(pts, c)
route = ''.join(f'<path d="M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}" stroke="{c}" stroke-width="22" stroke-linecap="round" fill="none"'
                + (' stroke-dasharray="40 24"' if c == GREY else '') + '/>' for (x0, y0), (x1, y1), c in SEG)
hx, hy = A(9, 300), 136
for (fx, fy), c, *_ in FORK:
    route += (f'<path d="M{hx},{hy} C{hx+160},{hy} {fx-160},{fy} {fx},{fy}" stroke="{c}" stroke-width="16" '
              f'stroke-linecap="round" stroke-dasharray="26 20" fill="none"/><circle cx="{fx}" cy="{fy}" r="14" fill="#fff" stroke="{c}" stroke-width="7"/>')
dots = ''
for x, y, c, k, inter in R + [(A(4, 860), 215, '#7A4FB5', 'DEEP', False)]:
    if not k:
        continue
    if k == 'HERE':
        dots += f'<circle cx="{x}" cy="{y}" r="28" fill="{RED}" stroke="{INK}" stroke-width="8"/><circle cx="{x}" cy="{y}" r="10" fill="#fff"/>'
    elif inter is True:
        dots += (f'<rect x="{x-40}" y="{y-24}" width="80" height="48" rx="24" fill="#fff" stroke="{INK}" stroke-width="8"/>'
                 f'<circle cx="{x-16}" cy="{y}" r="8" fill="{INK}"/><circle cx="{x+16}" cy="{y}" r="8" fill="{INK}"/>')
    else:
        dots += f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" stroke="{INK}" stroke-width="8"/>'

# ---------------- chrome
BAN = {1: (BLUE, 'BLUE LINE', 'The Dreamers'), 2: (BLUE, 'BLUE LINE', 'The Dreamers'), 3: (GREY, 'GREY LINE', 'Boom and bust'),
       4: (GREEN, 'GREEN LINE', 'Learning Machines'), 5: (GREEN, 'GREEN LINE', 'Learning Machines'),
       6: (RED, 'RED LINE', 'Language Models'), 7: (RED, 'RED LINE', 'Language Models'), 8: (GREEN, 'INTERCHANGE', 'Green meets Red'),
       9: (INK, 'TERMINAL', '')}
NEXT = {0: '1958: What it really did', 1: '1966: The first chatbot', 2: '1973: The money leaves', 3: 'Meanwhile, one idea kept learning',
        4: '2016: The “mistake” that won', 5: '2017: The T in ChatGPT', 6: '2022: ChatGPT', 7: '2024: Two Nobel Prizes', 8: '2026: Your stop', 9: None}
chrome = ''
for i in range(N):
    x0 = i * W
    dark = i == 3
    chrome += f'<div class="ctr" style="left:{x0+W-232}px;color:{"#BDB8AC" if dark else MUTE}">{i+1:02d} / 10</div>'
    if i in BAN:
        c, ln, sub = BAN[i]
        chrome += (f'<div class="ban" style="left:{x0+72}px"><span class="pill" style="background:{c}">{ln}</span>'
                   f'<span class="bsub" style="color:{"#F4F2EC;text-shadow:0 1px 10px #000,0 0 4px #000" if dark else INK}">{sub}</span></div>')
    if NEXT[i]:
        chrome += (f'<div class="next" style="left:{x0+72}px;width:{W-144}px"><span class="nl">NEXT</span>'
                   f'<span class="nv">{NEXT[i]}</span><span class="na">→</span></div>')

LB, LG, LR = '#9DBBFF', '#5FD08F', '#FF7A7A'   # light accents for text on photos
NW = lambda t: f'<span style="white-space:nowrap">{t}</span>'
S = []
# 1 · COVER (no route: the line starts on slide 2)
S.append(f"""
<div class="kick" style="left:72px;top:64px">THE AI METRO · 1950 → 2026</div>
<div class="h1" style="left:72px;top:112px;width:936px;font-size:68px">NYT, 1958: the Navy says this machine will be <span style="color:{RED}">“conscious of its&nbsp;existence.”</span><div class="you">You’re riding the same hype line.</div></div>
{panel('00-ibm704', 0, 470, 1080, 772, 'Quote: The New York Times, 8 July 1958, reporting the Navy’s claim for its Perceptron.<br>Photo: an IBM 704, the model the demo ran on (NACA Langley, 1957) · NASA · public domain', 'center 42%', grad=.22)}
""")
# 2 · PERCEPTRON PAYOFF (works as a cover too)
S.append(f"""
<div class="ovs" style="left:72px;top:118px;color:{MUTE}">↑ Line = AI hype (our sketch)</div>
{ml(72, 214, '1950 · TURING', BLUE)}{ml(180, 292, '1956 · DARTMOUTH', BLUE)}
{ml(580, 192, '1958 · ROSENBLATT’S PERCEPTRON', BLUE)}{pill(580, 222, 'PEAK HYPE #1', BLUE)}{mb(580, 258, 'a neural net: brain-inspired maths')}
{panel('03-mark-i', 0, 320, 1080, 922, 'Pictured: the Mark I, its 1960 hardware · US Navy · public domain', 'center 30%', grad=.45)}
<div class="lr" data-art style="left:72px;top:600px"><div class="card"><i style="left:16px"></i></div><div class="vs">or</div><div class="card"><i style="left:106px"></i></div></div>
<div class="ovh" style="left:72px;top:944px;width:936px;font-size:54px">What it actually learned:</div>
<div class="ovb" style="left:72px;top:1020px;width:936px">Mark on the <b>left</b>, or the <b>right</b>? Learned in 50 tries, on an IBM&nbsp;704.</div>
<div class="ovs" style="left:72px;top:1110px;width:936px">Cornell Chronicle, 2019 · cards: illustration</div>
""")
# 3 · ELIZA
S.append(f"""
{ml(340, 166, '1966 · ELIZA', BLUE)}
{panel('04-weizenbaum', 0, 320, 1080, 922, 'Joseph Weizenbaum, ELIZA’s creator, 1982 · RIT · public domain', 'center 18%', grad=.5)}
<div class="ovh" style="left:72px;top:930px;width:936px">1966. <span style="color:{LB}">ELIZA</span>, the first chatbot.</div>
<div class="ovb" style="left:72px;top:1008px;width:936px">It turned your words into questions. People still confided in it; Weizenbaum’s secretary asked him to leave the&nbsp;room.</div>
<div class="ovs" style="left:72px;top:1140px;width:936px">Weizenbaum, Computer Power and Human Reason, 1976</div>
""")
# 4 · WINTERS (the line falls into the photo)
NIGHT_CREDIT = 'Photo: MIT CADR Lisp machine, late 1970s · Daderot · CC0'
CREDITS.append(NIGHT_CREDIT.replace('Photo: ', ''))
S.append(f"""
<div class="cred" style="left:72px;top:1212px;width:936px;color:#A9A496">{NIGHT_CREDIT}</div>
<div class="h1 lt" style="left:72px;top:1000px;width:936px;font-size:86px">Then the money left. <span style="color:{GOLD}">Twice.</span></div>
""" + sign(72, 120, '1980s', 'Expert systems', GREY, 'Hand-typed rules.', 320, 'PEAK HYPE #2')
    + sign(72, 800, '1973', 'Lighthill Report', GREY, 'UK review: AI hasn’t delivered.', 440)
    + sign(560, 800, '1987', 'AI-computer market&nbsp;crash', GREY, '', 448))
# 5 · BACKPROP + DEEP BLUE (grey spur: brute force, not learning)
S.append(f"""
{ml(170, 166, 'MEANWHILE, 1986 · BACKPROP', GREEN)}{mb(170, 198, 'Rumelhart, Hinton & Williams:')}{mb(170, 228, 'nets learn from their mistakes.')}
{ml(680, 136, '1997 · DEEP BLUE', '#7A4FB5')}{mb(680, 166, 'side line: no learning')}
{panel('08d-kasparov', 0, 320, 650, 922, 'Garry Kasparov, 1988 · Rob Bogaerts / Anefo · CC0', '46% center', grad=.5)}
{panel('08b-deep-blue', 650, 320, 430, 922, 'Deep Blue · Christina Xu · CC BY 2.0', 'center 30%', grad=.5)}
<div class="ovh" style="left:72px;top:888px;width:936px">1997. A computer beats the world chess champion.</div>
<div class="ovb" style="left:72px;top:1030px;width:936px"><b>3½–2½.</b> It searched 200M positions {NW('a second.')} <span class="ovs">IBM, 1997</span></div>
""")
# 6 · ALEXNET + MOVE 37
S.append(f"""
{ml(190, 116, '2012 · ALEXNET', GREEN)}{mb(190, 148, 'Krizhevsky, Sutskever & Hinton’s neural net')}{mb(190, 178, 'wins a photo contest: 15% errors vs 26%.')}{ml(790, 260, '2016 · ALPHAGO', GREEN)}
{panel('10-lee-sedol', 0, 320, 1080, 922, 'Lee Sedol, May 2016 · LG Electronics · CC BY 2.0', '92% 40%', zoom=1.95, grad=.45)}
<div class="ovh" style="left:72px;top:944px;width:936px">2016. <span style="color:{LG}">Move 37.</span></div>
<div class="ovb" style="left:72px;top:1022px;width:936px">The move looked like a mistake. AlphaGo beats {NW('Lee Sedol 4–1.')}</div>
<div class="ovs" style="left:72px;top:1124px;width:936px">DeepMind, 2016 · AlexNet: Krizhevsky et al., 2012</div>
""")
# 7 · TRANSFORMER + SCALE (squares drawn to scale: 860 : 22.2 = √1496)
S.append(f"""
{ml(330, 214, '2017 · TRANSFORMER', RED)}{mb(330, 244, 'Reads every word at once, picks which ones matter.')}{ml(620, 116, '2018–2020 · GPT', RED)}
<div class="inart" data-art style="left:72px;top:330px;width:936px;height:870px">
  <div class="sq" style="left:38px;top:6px;width:22.2px;height:22.2px"></div>
  <div class="ovs" style="left:0;top:40px;color:{INK}">GPT-1<br>2018<br>117M</div>
  <div class="sq" style="left:76px;top:6px;width:860px;height:860px"></div>
  <div class="ovh" style="left:116px;top:46px;font-size:72px">Two years.<br>1,500× bigger.</div>
  <div class="ovb" style="left:116px;top:720px;width:780px;color:#fff;font-family:PM;font-size:28px;font-weight:600">GPT-3 · 2020 · 175 billion parameters {NW('(the numbers it learns)')}</div>
  <div class="ovs" style="left:116px;top:810px;color:#FFD9D9">Squares drawn to scale (area) · OpenAI papers, 2018 & 2020</div>
</div>
""")
# 8 · CHATGPT
S.append(f"""
{ml(330, 182, '30 NOV 2022 · CHATGPT', RED)}{mb(330, 214, 'Hype goes mainstream.')}
{panel('13-sam-altman', 0, 320, 1080, 922, 'Sam Altman, OpenAI CEO, Nov 2022 · Village Global · CC BY 2.0', '82% 35%', zoom=1.7, grad=.45)}
<div class="big" style="left:72px;top:800px">100M</div>
<div class="ovh" style="left:72px;top:1060px;width:936px;font-size:46px">monthly users, about two months in.</div>
<div class="ovs" style="left:72px;top:1122px;width:936px">Estimate: UBS, via Reuters, Feb 2023</div>
""")
# 9 · NOBELS (interchange) + DeepSeek
S.append(f"""
{ml(350, 178, '2024 · NOBEL PRIZES', RED)}{ml(124, 284, 'GREEN LINE RETURNS', GREEN)}{ml(680, 178, 'JAN 2025 · DEEPSEEK', RED)}
{mb(680, 208, 'A cheap Chinese AI wipes')}{mb(680, 236, '~$589B off Nvidia’s market')}{mb(680, 264, 'value in a day.')}
{panel('14-hinton-hopfield', 0, 320, 1080, 922, 'Geoffrey Hinton (left) and John Hopfield, Dec 2024 · Jay Dixit · CC BY-SA 4.0', '62% 28%', zoom=1.12, grad=.48)}
<div class="ovh" style="left:72px;top:900px;width:936px">2024. AI work wins <span style="color:{LG}">two Nobels.</span></div>
<div class="ovb" style="left:72px;top:980px;width:936px">Physics: Hopfield & Hinton. Chemistry: {NW('Baker, Hassabis & Jumper.')}</div>
<div class="ovs" style="left:72px;top:1074px;width:936px">nobelprize.org, 2024 · DeepSeek: Bloomberg, 27 Jan 2025</div>
""")
# 10 · TERMINAL: fork in the strip + station board (the screenshot slide)
fork = ''.join(ml(552, fy - 14, f'{t} <span style="color:{MUTE};font-weight:400">{d}</span>', {GREY: MUTE, GOLD: '#A86A12'}.get(c, c))
               for (fx, fy), c, t, d in FORK)
STOPS = [('1950', BLUE, 'Turing asks “Can machines think?”', ''), ('1956', BLUE, 'Dartmouth: AI becomes a field', ''),
         ('1958', BLUE, 'Rosenblatt’s Perceptron: “conscious”, says Navy', 'up'), ('1966', BLUE, 'ELIZA, the first chatbot', ''),
         ('1973', GREY, 'Lighthill Report; UK cuts funding', 'down'), ('1980s', GREY, 'Expert-systems boom', 'up'),
         ('1986', GREEN, 'Backprop: nets learn from mistakes', ''), ('1987', GREY, 'AI-computer market crashes', 'down'),
         ('1997', '#7A4FB5', 'Deep Blue beats Kasparov (no learning)', ''), ('2012', GREEN, 'AlexNet wins ImageNet', ''),
         ('2016', GREEN, 'AlphaGo’s Move 37', ''), ('2017', RED, 'Transformer', ''),
         ('2022', RED, 'ChatGPT: ~100M monthly users (est.)', ''), ('2024', GREEN, 'Two Nobel Prizes for AI work', ''),
         ('2025', RED, 'DeepSeek: ~$589B off Nvidia’s market value', ''), ('2026', INK, 'YOU ARE HERE: slope, peak or winter?', 'q')]
MK = {'up': f'<span class="mk" style="color:#FF6B6B">▲ PEAK</span>', 'down': '<span class="mk" style="color:#A9A496">▼ CRASH</span>', 'q': '', '': ''}
rows = ''.join(f'<div class="row{" last" if k == len(STOPS) - 1 else ""}{" first" if k == 0 else ""}"><span class="yr">{y}</span>'
               f'<span class="dt" style="--c:{c if c != INK else RED}"></span><span class="tx"{" style=\"color:#FF6B6B;font-weight:800\"" if m == "q" else ""}>{t}</span>{MK[m]}</div>'
               for k, (y, c, t, m) in enumerate(STOPS)) + '<div class="bf">No stops after Jan 2025 yet: added only once verified.</div>'
S.append(f'''
{ml(72, 186, 'YOU ARE HERE · 2026', RED)}{fork}
<div class="board" data-art style="left:72px;top:290px;width:936px;height:716px"><div class="bh"><span>ALL STOPS · 1950 → 2026</span><span>▲ peak · ▼ crash · <b style="color:#B48FE8;font-weight:600">●</b> no learning</span></div>{rows}</div>
<div class="cta" style="left:72px;top:1020px;width:936px;font-size:29px;padding:22px 30px"><b>Comment one word: slope, peak or winter?</b><br><b>Send this</b> to the friend who thinks AI started in 2022. <b>Save it</b> for the next “AI is over” headline.<span>Follow <b>@thinksafari</b>: next ride, inside ChatGPT, station by station.</span></div>
<div class="srcl" style="left:72px;top:1268px;width:936px">@thinksafari · sources and photo credits in the caption</div>
''')

slides = ''.join(f'<div class="sl" style="left:{i*W}px">{s}</div>' for i, s in enumerate(S))
CSS = f'''
{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W*N}px;height:{H}px;background:{PAPER};position:relative;overflow:hidden;font-family:OV;color:{INK}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({GRID} 1.5px,transparent 1.5px),linear-gradient(90deg,{GRID} 1.5px,transparent 1.5px);background-size:54px 54px;opacity:.55}}
.night{{position:absolute;top:0;left:{3*W}px;width:{W}px;height:{H}px;background:#26251F}}
.nightpic{{position:absolute;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.nightpic img{{width:100%;height:100%;object-fit:cover;object-position:center 40%;filter:grayscale(1) brightness(.62) contrast(1.15)}}
.night::after{{content:'';position:absolute;inset:0;background-image:linear-gradient(#34322B 1.5px,transparent 1.5px),linear-gradient(90deg,#34322B 1.5px,transparent 1.5px);background-size:54px 54px}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.12;pointer-events:none}}
svg.map{{position:absolute;left:0;top:0}}
.sl{{position:absolute;top:0;width:{W}px;height:{H}px}}
.sl>div,.sl>svg{{position:absolute}}
.ph{{width:100%;height:100%;background:#D9D4C7;display:flex;align-items:center;justify-content:center;font-family:PM;font-size:26px;color:#6B6860}}
.cred{{font-family:PM;font-size:22px;line-height:1.3;color:{MUTE}}}
.srcl{{font-family:PM;font-size:22px;line-height:1.35;color:{MUTE}}}
.kick{{font-family:PM;font-size:24px;letter-spacing:3px;color:{MUTE}}}
.h1{{font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-1.5px;text-wrap:balance}}
.h1.lt{{color:#F4F2EC;font-size:92px}}
.h2{{font-weight:900;font-size:60px;line-height:1.04;letter-spacing:-1px;text-wrap:balance}}
.h3{{font-weight:800;font-size:46px;line-height:1.12;text-wrap:balance}}
.b2{{font-size:34px;line-height:1.3;color:#3A3832;text-wrap:pretty}}
.b3{{font-size:38px;line-height:1.28;text-wrap:pretty}}
.ctr{{position:absolute;top:64px;width:160px;text-align:right;font-family:PM;font-size:24px}}
.ban{{position:absolute;top:54px;display:flex;align-items:center;gap:16px;z-index:3}}
.pill{{color:#fff;font-weight:900;font-size:26px;letter-spacing:2px;padding:9px 18px 5px;border-radius:40px}}
.bsub{{font-weight:700;font-size:28px}}
.next{{position:absolute;top:1258px;height:62px;background:{INK};color:#fff;border-radius:8px;display:flex;align-items:center;padding:4px 24px 0;gap:20px}}
.nl{{font-family:PM;font-size:22px;letter-spacing:2px;color:{GOLD}}}
.nv{{font-weight:700;font-size:30px;flex:1}}
.na{{font-weight:900;font-size:34px}}
.big{{font-weight:900;font-size:300px;line-height:.9;letter-spacing:-10px;color:{RED}}}
.ml{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px;white-space:nowrap}}
.board{{background:#1F1E1B;border-radius:12px;padding:20px 30px;color:#F4F2EC;box-shadow:10px 10px 0 rgba(28,28,28,.14)}}
.bh{{display:flex;justify-content:space-between;font-family:PM;font-size:22px;color:#BDB8AC;letter-spacing:1px;margin-bottom:10px}}
.row{{display:flex;align-items:center;height:37px}}
.bf{{font-family:PM;font-size:22px;color:#BDB8AC;margin-top:8px}}
.row .yr{{width:92px;font-family:PM;font-weight:600;font-size:24px;color:#E9E5DA}}
.row .dt{{position:relative;width:48px;align-self:stretch}}
.row .dt::before{{content:'';position:absolute;left:19px;top:0;bottom:0;width:8px;background:var(--c)}}
.row.first .dt::before{{top:50%}}
.row.last .dt::before{{bottom:50%}}
.row .dt::after{{content:'';position:absolute;left:11px;top:calc(50% - 12px);width:14px;height:14px;border-radius:50%;background:#fff;border:5px solid var(--c)}}
.row .tx{{flex:1;font-size:26px;white-space:nowrap}}
.mk{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px}}
.cta{{background:{INK};color:#fff;border-radius:8px;padding:26px 30px;font-size:34px;line-height:1.36}}
.cta b{{color:{GOLD}}}
.cta span{{display:block;margin-top:14px;font-size:30px;color:#E9E5DA}}
.sign{{background:#FFFDF8;border:3px solid {INK};border-left-width:14px;border-radius:6px;padding:16px 22px 18px;box-shadow:8px 8px 0 rgba(28,28,28,.12)}}
.sy{{font-weight:900;font-size:48px;line-height:1;letter-spacing:-.5px}}
.sn{{font-weight:700;font-size:30px;text-transform:uppercase;letter-spacing:1px;margin-top:6px}}
.sb{{font-size:28px;line-height:1.28;margin-top:8px;color:#3A3832}}
.tag{{display:inline-block;color:#fff;font-family:PM;font-weight:600;font-size:22px;letter-spacing:1.5px;padding:5px 12px;border-radius:4px;margin-bottom:10px}}
.pan{{overflow:hidden;background:#222}}
.pan img{{display:block;width:100%;height:100%;object-fit:cover}}
.grad{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(rgba(14,14,12,0),rgba(14,14,12,.86) 62%,rgba(14,14,12,.94))}}
.pcr{{position:absolute;left:0;right:0;bottom:12px;font-family:PM;font-size:22px;line-height:1.3;color:#D2CCBF}}
.ovh{{font-weight:900;font-size:60px;line-height:1.04;letter-spacing:-1px;color:#fff;text-wrap:balance;text-shadow:0 2px 14px rgba(0,0,0,.6)}}
.ovb{{font-size:34px;line-height:1.3;color:#EEE9DD;text-wrap:pretty}}
.ovb b{{color:#fff}}
.ovs{{font-family:PM;font-size:22px;line-height:1.35;color:#CFC9BC}}
.ml{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px;white-space:nowrap}}
.mb{{font-size:24px;line-height:1.25;color:#3A3832;white-space:nowrap}}
.pk{{display:inline-block;color:#fff;font-size:22px;padding:3px 9px 1px;border-radius:4px;margin-left:10px;vertical-align:2px}}
.pkr{{position:absolute;color:#fff;font-family:PM;font-weight:600;font-size:22px;letter-spacing:1.5px;padding:4px 10px 2px;border-radius:4px}}
.you{{font-size:56px;color:{INK};margin-top:14px;letter-spacing:-1px}}
.lr{{display:flex;align-items:center;gap:16px}}
.lr .card{{position:relative;width:176px;height:300px;background:#fff;border:4px solid {INK};border-radius:8px;box-shadow:8px 8px 0 rgba(0,0,0,.35)}}
.lr .card i{{position:absolute;top:110px;width:46px;height:74px;background:{INK}}}
.lr .vs{{font-weight:900;font-size:40px;color:#fff}}
.sq{{position:absolute;background:{RED}}}
.inart>div{{position:absolute}}
.big{{font-weight:900;font-size:300px;line-height:.9;letter-spacing:-10px;color:#fff}}

'''
GRAIN = ('<svg class="grain" width="10800" height="1350"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .4 0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#n)"/></svg>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="grid"></div><div class="night"></div><div class="nightpic" data-art style="left:{3*W}px"><img src="{photo('06c-mit-cadr')}"></div>
<svg class="map" width="{W*N}" height="{H}">{route}{dots}</svg>
{slides}{chrome}{GRAIN}
</body></html>'''
open(OUT + '/metro.html', 'w').write(html)
open(OUT + '/credits.txt', 'w').write(' · '.join(CREDITS) + '\n')
print('ok', OUT)

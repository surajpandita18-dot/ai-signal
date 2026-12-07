# The AI Metro Map v2 — one 10800x1350 panorama, cut into 10 slides.
# v2 = attention-loop rebuild: real photos, one hero station per slide, a different composition on every slide,
# verbatim sourced cover quote, scale visual, big-number slide, screenshot mini-map closer.
# Render: python3 metro2.py && NODE_PATH=../diffusion/node_modules node renderpan.cjs metro2 metro 10
import os, glob
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules/@fontsource'
PH = os.environ.get('METRO_PHOTOS', D + '/photos')
OUT = D + '/metro2'; os.makedirs(OUT, exist_ok=True)

PAPER, INK, GRID, MUTE = '#F4F2EC', '#1C1C1C', '#E2DED3', '#5E5A52'
BLUE, GREY, GREEN, RED, GOLD = '#1F5FBF', '#8C8C86', '#1E8A4C', '#D0202E', '#F2B33D'
W, H, N = 1080, 1350, 10

def ff(name, path, wt):
    return f"@font-face{{font-family:'{name}';src:url('file://{NM}/{path}');font-weight:{wt}}}"
FONTS = '\n'.join([ff('OV', f'overpass/files/overpass-latin-{w}-normal.woff2', w) for w in (400, 600, 700, 900)] +
                  [ff('PM', f'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', w) for w in (400, 600)])

def photo(key):
    fs = sorted(glob.glob(f'{PH}/*{key}*.jp*g') + glob.glob(f'{PH}/*{key}*.png'))
    return 'file://' + fs[0] if fs else ''

def pic(key, x, y, w, h, credit, pos='center', extra='', zoom=1, band=False):
    src = photo(key)
    inner = (f'<img src="{src}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};transform:scale({zoom});transform-origin:{pos}">' if src
             else f'<div class="ph">PHOTO · {key}</div>')
    if band:  # bleed photo, credit on a dark band inside the frame
        return (f'<div class="photo bleed" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px{extra}">{inner}'
                f'<div class="band" data-cap style="padding-left:{max(16, 72 - x)}px;padding-right:{max(16, x + w - 1008)}px">{credit}</div></div>')
    return (f'<div class="photo" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px{extra}">{inner}</div>'
            f'<div class="cred" style="left:{x}px;top:{y+h+10}px;width:{w}px">{credit}</div>')

def A(s, x):  # absolute x on the panorama
    return s * W + x

# ---------------- route (y = hype; higher on the map = more hype) ----------------
R = [  # (abs x, y, colour of the segment arriving here)
 (A(0, 150), 1196, BLUE), (A(1, 0), 1196, BLUE),
 (A(1, 300), 1196, BLUE), (A(1, 300), 1196, BLUE),
 (A(1, 420), 1110, BLUE),                       # 1950 Turing
 (A(1, 600), 1000, BLUE),                       # 1956 Dartmouth
 (A(2, 120), 270, BLUE), (A(2, 330), 270, BLUE),   # 1958 Perceptron (peak #1)
 (A(2, 640), 270, BLUE), (A(2, 900), 470, BLUE),   # 1966 ELIZA
 (A(3, 0), 470, GREY), (A(3, 230), 980, GREY),     # 1973 Lighthill
 (A(3, 420), 980, GREY), (A(3, 560), 760, GREY),   # '80s boom (peak #2)
 (A(3, 700), 760, GREY), (A(3, 860), 1040, GREY),  # 1987 Lisp crash
 (A(4, 0), 880, GREEN), (A(4, 200), 800, GREEN),   # 1986 backprop
 (A(4, 640), 800, GREEN), (A(4, 860), 590, GREEN), # 1997 Deep Blue
 (A(5, 160), 520, GREEN),                          # 2012 AlexNet
 (A(5, 760), 380, GREEN),                          # 2016 AlphaGo
 (A(6, 160), 330, GREEN),                          # 2017 Transformer (green → red interchange)
 (A(6, 900), 250, RED),                            # 2018-20 GPT
 (A(7, 300), 190, RED),                            # 2022 ChatGPT (peak #3)
 (A(8, 120), 210, RED), (A(8, 300), 230, RED),     # 2024 Nobel
 (A(8, 900), 300, RED),                            # 2025 DeepSeek (no dot; on the s10 board)
 (A(9, 0) - 14, 300, RED),                         # into the terminal (cap ends at the seam)
]
STN = {  # station dots: index into R; interchange = the line changes colour here (and only there)
 'TURING': (4, False), 'DART': (5, False), 'PERC': (7, False), 'ELIZA': (9, True), 'LIGHT': (11, False), 'BOOM': (13, False),
 'LISP': (15, True), 'BACK': (17, False), 'DEEP': (19, False), 'ALEX': (20, False), 'GO': (21, False), 'TRANS': (22, True),
 'GPT': (23, False), 'CHAT': (24, False), 'NOBEL': (26, False),
}
route = ''
SEG = []  # split every segment at slide seams so each slide's art box is only what it shows
for (x0, y0, _), (x1, y1, c) in zip(R, R[1:]):
    pts = [(x0, y0)] + [(b, y0 + (y1 - y0) * (b - x0) / (x1 - x0)) for b in range(W, W * N, W) if x0 < b < x1] + [(x1, y1)]
    SEG += [(a, b2, c) for a, b2 in zip(pts, pts[1:])]
for (x0, y0), (x1, y1), c in SEG:
    dash = ' stroke-dasharray="44 26"' if c == GREY else ''
    route += f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{c}" stroke-width="26" stroke-linecap="round" fill="none"{dash}/>'
HX, HY = R[-1][0], R[-1][1]
def dot(i, inter):
    x, y = R[i][0], R[i][1]
    if inter:
        return (f'<rect x="{x-46}" y="{y-28}" width="92" height="56" rx="28" fill="#fff" stroke="{INK}" stroke-width="10"/>'
                f'<circle cx="{x-18}" cy="{y}" r="9" fill="{INK}"/><circle cx="{x+18}" cy="{y}" r="9" fill="{INK}"/>')
    return f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="{INK}" stroke-width="10"/>'
dots = ''.join(dot(*v) for v in STN.values())
dots += f'<circle cx="{R[0][0]}" cy="{R[0][1]}" r="30" fill="{BLUE}" stroke="{INK}" stroke-width="10"/><circle cx="{R[0][0]}" cy="{R[0][1]}" r="10" fill="#fff"/>'

def ml(x, y, t, c=None):  # small map label beside a station dot
    return f'<div class="ml" style="left:{x}px;top:{y}px;color:{c or INK}">{t}</div>'

def sign(x, y, yr, name, c, body='', w=400, tag=''):
    tg = f'<div class="tag" style="background:{c}">{tag}</div>' if tag else ''
    bd = f'<div class="sb">{body}</div>' if body else ''
    return f'<div class="sign" data-art style="left:{x}px;top:{y}px;width:{w}px;border-left-color:{c}">{tg}<div class="sy" style="color:{c}">{yr}</div><div class="sn">{name}</div>{bd}</div>'

# ---------------- chrome: banner, counter, hype axis, next bar ----------------
BAN = {1: (BLUE, 'BLUE LINE', 'The Dreamers'), 2: (BLUE, 'BLUE LINE', 'The Dreamers'), 3: (GREY, 'GREY LINE', 'The Winters'),
       4: (GREEN, 'GREEN LINE', 'Learning Machines'), 5: (GREEN, 'GREEN LINE', 'Learning Machines'),
       6: (RED, 'RED LINE', 'Language Models'), 7: (RED, 'RED LINE', 'Language Models'), 8: (RED, 'RED LINE', 'Language Models'),
       9: (INK, 'TERMINAL', '2026')}
NEXT = {0: '1950: A question', 1: '1958: What it really did', 2: '1973: The money leaves', 3: 'Meanwhile, in the cold',
        4: '2012: Neural nets wake up', 5: '2017: The T in ChatGPT', 6: '2022: The peak', 7: '2024: Hinton, again', 8: '2026: Your stop', 9: None}
chrome = ''
for i in range(N):
    x0 = i * W
    dark = i == 3
    chrome += f'<div class="ctr" style="left:{x0+W-232}px;color:{"#BDB8AC" if dark else MUTE}">{i+1:02d} / 10</div>'
    if i in BAN:
        c, ln, sub = BAN[i]
        chrome += (f'<div class="ban" style="left:{x0+72}px"><span class="pill" style="background:{c}">{ln}</span>'
                   f'<span class="bsub" style="color:{"#F4F2EC" if dark else INK}">{sub}</span></div>')
    if NEXT[i]:
        chrome += (f'<div class="next" style="left:{x0+72}px;width:{W-144}px"><span class="nl">NEXT</span>'
                   f'<span class="nv">{NEXT[i]}</span><span class="na">→</span></div>')

# ---------------- slides ----------------
S = []
# 1 · COVER
S.append(f'''
<div class="kick" style="left:72px;top:64px">THE AI METRO · 1950 → 2026</div>
<div class="h1" style="left:72px;top:124px;width:936px">1958 news: a machine will be <span style="color:{RED}">“conscious of its existence.”</span><div class="you">You’re still on its line.</div></div>
{pic('00-ibm704', 0, 446, 1080, 694, 'Quote: The New York Times, 8 July 1958, on the Navy’s Perceptron demo.<br>Photo: an IBM 704, the model the demo ran on (NACA Langley, 1957) · NASA · public domain', 'center 40%', band=True)}
''')
# 2 · TURING
S.append(f'''
<div class="h2" style="left:72px;top:150px;width:936px">1950. Turing asks: <span style="color:{BLUE};white-space:nowrap">“Can machines think?”</span></div>
{pic('01-turing', 72, 310, 430, 500, 'Alan Turing, 1951 · Elliott & Fry · public domain', 'center 30%')}
<div class="b2" style="left:540px;top:318px;width:468px"><b>His bet:</b> by 2000, machines fool 3 in 10 judges in a 5-minute chat.</div>
<div class="srcl" style="left:540px;top:500px;width:300px">Turing, Mind, 1950</div>
<div class="legend" style="left:72px;top:884px;width:430px"><i></i>The line = AI hype. Higher = more. Our sketch, not data.</div>
''' + ml(214, 1040, '1950 · TURING', BLUE) + sign(650, 990, '1956', 'Dartmouth', BLUE, 'Its 1955 proposal coins “artificial intelligence.”', 358))
# 3 · PERCEPTRON PAYOFF + ELIZA
S.append(f'''
''' + sign(150, 316, '1958', 'Perceptron', BLUE, '', 320, 'PEAK HYPE #1') + f'''
<div class="h3" style="left:72px;top:520px;width:560px">What it actually learned that day:</div>
<div class="lr" data-art style="left:72px;top:650px">
  <div class="card"><i style="left:22px"></i></div><div class="vs">or</div><div class="card"><i style="left:156px"></i></div>
</div>
<div class="b3" style="left:72px;top:1010px;width:560px">Mark on the <b>left</b> of a card, or the <b>right</b>. After 50 tries.</div>
<div class="srcl" style="left:72px;top:1130px;width:560px">Cornell Chronicle, 2019; NYT, 1958 · cards: illustration</div>
{pic('04-weizenbaum', 644, 600, 436, 642, 'Joseph Weizenbaum, who wrote ELIZA, 1982 · RIT · public domain', 'center 22%', band=True)}
''' + sign(660, 524, '1966', 'ELIZA', BLUE, 'First chatbot. People confided in it.', 348))
# 4 · WINTERS (plot twist, dark)
S.append(f'''
<div class="cred" style="left:72px;top:1214px;width:470px;color:#A9A496">Lisp machine photo: Daderot, CC0</div>
<div class="h1 lt" style="left:72px;top:150px;width:936px">Then the money left. <span style="color:{GOLD}">Twice.</span></div>
''' + sign(72, 1030, '1973', 'Lighthill Report', GREY, 'UK review: AI hasn’t delivered.', 440) +
      sign(470, 470, '1980s', 'Expert-systems boom', GREY, '', 380, 'PEAK HYPE #2') +
      sign(560, 1080, '1987', 'AI-computer market crash', GREY, '', 448))
# 5 · BACKPROP + DEEP BLUE
S.append(f'''
''' + sign(72, 470, '1986', 'Backprop', GREEN, 'Mid-winter, Hinton & co.: networks learn from mistakes.', 470, 'MEANWHILE') + f'''
<div class="h2" style="left:72px;top:150px;width:936px">1997. A computer beats the world chess champion.</div>
{pic('08d-kasparov', 0, 906, 650, 336, 'Garry Kasparov, 1988 · Rob Bogaerts / Anefo · CC0', 'center 28%', band=True)}
{pic('08b-deep-blue', 662, 906, 418, 336, 'Deep Blue · Christina Xu · CC BY 2.0', 'center 22%', band=True)}
<div class="b2" style="left:600px;top:300px;width:408px"><b>3½–2½.</b> No learning: it searched 200M positions a second.</div>
<div class="srcl" style="left:600px;top:470px;width:408px">IBM, 1997</div>
''' + ml(620, 540, '1997 · DEEP BLUE', GREEN) + f'''
''')
# 6 · ALEXNET + MOVE 37
S.append(f'''
''' + sign(72, 150, '2012', 'AlexNet', GREEN, 'A neural net wins a 1.2M-photo contest: 15% errors vs 26%.', 470) + ml(72, 404, 'Krizhevsky et al., 2012', MUTE) + ml(690, 420, '2016 · ALPHAGO', GREEN) + f'''
{pic('10-lee-sedol', 0, 830, 1080, 412, 'Lee Sedol (right), May 2016 · LG Electronics · CC BY 2.0', 'center 20%', band=True)}
<div class="h2" style="left:72px;top:612px;width:936px">2016. <span style="color:{GREEN}">Move 37.</span></div>
<div class="b2" style="left:72px;top:690px;width:936px">AlphaGo makes a move experts first took for a mistake. It beats Lee Sedol 4–1.</div>
''')
# 7 · TRANSFORMER + SCALE
S.append(f'''
''' + sign(72, 380, '2017', 'Transformer', RED, 'Reads every word at once, then picks which ones matter. <span style="white-space:nowrap">The T in ChatGPT.</span>', 936) + ml(780, 186, 'GPT-1 → GPT-3', RED) + f'''
<div class="h2" style="left:72px;top:760px;width:290px">Two years. 1,500× bigger.</div>
<div class="scale" data-art style="left:72px;top:604px">
  <div class="l1">GPT-1 · 2018<br>117 million</div><div class="sq1"></div>
  <div class="sq3"><div class="l3">GPT-3 · 2020<br>175 billion parameters<br>(the numbers it learns)</div></div>
</div>
<div class="srcl" style="left:72px;top:1090px;width:280px">Squares drawn to scale (area). OpenAI papers, 2018 & 2020</div>
''')
# 8 · CHATGPT BIG NUMBER
S.append(f'''
''' + sign(420, 262, '30 NOV 2022', 'ChatGPT', RED, '', 440, 'PEAK HYPE #3') + f'''
<div class="big" data-art style="left:72px;top:486px;font-size:340px">100M</div>
<div class="h3" style="left:72px;top:776px;width:936px">monthly users, about two months in.</div>
<div class="srcl" style="left:72px;top:842px;width:936px">Estimate: UBS, via Reuters, Feb 2023 · bars: illustration</div>
<div class="bars" data-art style="left:72px;top:906px;height:334px">{"".join(f'<i style="height:{h}px;width:66px"></i>' for h in (12, 28, 56, 96, 150, 230, 334))}</div>
{pic('13-sam-altman', 644, 900, 436, 342, 'Sam Altman, Nov 2022 · Village Global · CC BY 2.0', '60% 22%', zoom=1.35, band=True)}
''')
# 9 · NOBEL
S.append(f'''
<div class="h2" style="left:72px;top:330px;width:936px">2024. Hinton, <span style="color:{GREEN}">again</span>: a Nobel Prize.</div>
<div class="b2" style="left:72px;top:470px;width:936px">Physics: Hopfield & Hinton, for work that “enable[s] machine learning” with neural networks. Chemistry: Baker, Hassabis & Jumper.</div>
<div class="srcl" style="left:72px;top:600px;width:936px">nobelprize.org, 2024</div>
{pic('14-hinton-hopfield', 0, 648, 1080, 594, 'Geoffrey Hinton (left) and John Hopfield, 2024 Nobel Lectures · Jay Dixit · CC BY-SA 4.0', 'center 30%', band=True)}
''')
# 10 · TERMINAL: the whole line as a station board (the screenshot slide)
STOPS = [('1950', BLUE, 'Turing asks “Can machines think?”', ''), ('1956', BLUE, 'Dartmouth workshop', ''),
         ('1958', BLUE, 'Perceptron: “conscious”, says the NYT', 'up'), ('1966', BLUE, 'ELIZA, the first chatbot', ''),
         ('1973', GREY, 'Lighthill Report; UK cuts funding', 'down'), ('1980s', GREY, 'Expert-systems boom', 'up'),
         ('1986', GREEN, 'Backprop: nets learn from mistakes', ''), ('1987', GREY, 'AI-computer market crashes', 'down'),
         ('1997', GREEN, 'Deep Blue beats Kasparov', ''), ('2012', GREEN, 'AlexNet wins ImageNet', ''),
         ('2016', GREEN, 'AlphaGo’s Move 37', ''), ('2017', RED, 'Transformer', ''),
         ('2022', RED, 'ChatGPT: ~100M users in 2 months', 'up'), ('2024', RED, 'Nobel Prizes for AI work', ''),
         ('2025', RED, 'DeepSeek: Nvidia −$589B in a day', ''), ('2026', INK, 'YOU ARE HERE: slope, peak or winter?', 'q')]
MK = {'up': f'<span class="mk" style="color:#FF6B6B">▲ PEAK</span>', 'down': '<span class="mk" style="color:#A9A496">▼ CRASH</span>', 'q': '', '': ''}
rows = ''.join(f'<div class="row{" last" if k == len(STOPS) - 1 else ""}{" first" if k == 0 else ""}"><span class="yr">{y}</span>'
               f'<span class="dt" style="--c:{c if c != INK else RED}"></span><span class="tx"{" style=\"color:#FF6B6B;font-weight:800\"" if m == "q" else ""}>{t}</span>{MK[m]}</div>'
               for k, (y, c, t, m) in enumerate(STOPS))
S.append(f'''
<div class="board" data-art style="left:72px;top:116px;width:936px;height:800px"><div class="bh"><span>ALL STOPS · 1950 → 2026</span><span>▲ hype peak · ▼ crash</span></div>{rows}</div>
<div class="cta" style="left:72px;top:944px;width:936px;font-size:30px"><b>Comment one word: slope, peak or winter?</b><br><b>Send this</b> to the friend who thinks AI started in 2022. <b>Save it</b> for the next “AI is over” headline.<br><span>Follow <b>@thinksafari</b>: next ride, inside ChatGPT, station by station.</span></div>
<div class="srcl" style="left:72px;top:1262px;width:936px">@thinksafari · sources and photo credits in the caption</div>
''')
slides = ''.join(f'<div class="sl" style="left:{i*W}px">{s}</div>' for i, s in enumerate(S))

CSS = f'''
{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W*N}px;height:{H}px;background:{PAPER};position:relative;overflow:hidden;font-family:OV;color:{INK}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({GRID} 1.5px,transparent 1.5px),linear-gradient(90deg,{GRID} 1.5px,transparent 1.5px);background-size:54px 54px;opacity:.55}}
.night{{position:absolute;top:0;left:{3*W}px;width:{W}px;height:{H}px;background:#26251F}}
.nightpic{{position:absolute;top:0;width:{W}px;height:{H}px;overflow:hidden}}
.nightpic img{{width:100%;height:100%;object-fit:cover;object-position:center 40%;filter:grayscale(1) brightness(.32) contrast(1.15)}}
.night::after{{content:'';position:absolute;inset:0;background-image:linear-gradient(#34322B 1.5px,transparent 1.5px),linear-gradient(90deg,#34322B 1.5px,transparent 1.5px);background-size:54px 54px}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.12;pointer-events:none}}
svg.map{{position:absolute;left:0;top:0}}
.sl{{position:absolute;top:0;width:{W}px;height:{H}px}}
.sl>div,.sl>svg{{position:absolute}}
.photo{{background:#fff;border:3px solid {INK};padding:10px;box-shadow:10px 10px 0 rgba(28,28,28,.14);overflow:hidden}}
.photo img{{display:block;filter:grayscale(.15) contrast(1.05)}}
.ph{{width:100%;height:100%;background:#D9D4C7;display:flex;align-items:center;justify-content:center;font-family:PM;font-size:26px;color:#6B6860}}
.photo.bleed{{border:0;padding:0;box-shadow:none;background:#222}}
.band{{position:absolute;left:0;right:0;bottom:0;padding-top:10px;padding-bottom:10px;background:rgba(22,22,20,.78);color:#F4F2EC;font-family:PM;font-size:22px;line-height:1.3}}
.cred{{font-family:PM;font-size:22px;line-height:1.3;color:{MUTE}}}
.srcl{{font-family:PM;font-size:22px;line-height:1.35;color:{MUTE}}}
.kick{{font-family:PM;font-size:24px;letter-spacing:3px;color:{MUTE}}}
.h1{{font-weight:900;font-size:76px;line-height:1.02;letter-spacing:-1.5px;text-wrap:balance}}
.h1.lt{{color:#F4F2EC;font-size:92px}}
.h2{{font-weight:900;font-size:60px;line-height:1.04;letter-spacing:-1px;text-wrap:balance}}
.h3{{font-weight:800;font-size:46px;line-height:1.12;text-wrap:balance}}
.b2{{font-size:34px;line-height:1.3;color:#3A3832;text-wrap:pretty}}
.b3{{font-size:38px;line-height:1.28;text-wrap:pretty}}
.sub1{{font-size:40px;line-height:1.25}}
.stamp{{font-family:PM;font-weight:600;font-size:30px;letter-spacing:2px;color:{RED};border:5px solid {RED};padding:10px 18px 6px;transform:rotate(-6deg);background:rgba(244,242,236,.92)}}
.sign{{background:#FFFDF8;border:3px solid {INK};border-left-width:14px;border-radius:6px;padding:16px 22px 18px;box-shadow:8px 8px 0 rgba(28,28,28,.12)}}
.sy{{font-weight:900;font-size:48px;line-height:1;letter-spacing:-.5px}}
.sn{{font-weight:700;font-size:30px;text-transform:uppercase;letter-spacing:1px;margin-top:6px}}
.sb{{font-size:28px;line-height:1.28;margin-top:8px;color:#3A3832}}
.tag{{display:inline-block;color:#fff;font-family:PM;font-weight:600;font-size:22px;letter-spacing:1.5px;padding:5px 12px;border-radius:4px;margin-bottom:10px}}
.ctr{{position:absolute;top:64px;width:160px;text-align:right;font-family:PM;font-size:24px}}
.ban{{position:absolute;top:54px;display:flex;align-items:center;gap:16px;z-index:3}}
.pill{{color:#fff;font-weight:900;font-size:26px;letter-spacing:2px;padding:9px 18px 5px;border-radius:40px}}
.bsub{{font-weight:700;font-size:28px}}
.next{{position:absolute;top:1258px;height:62px;background:{INK};color:#fff;border-radius:8px;display:flex;align-items:center;padding:4px 24px 0;gap:20px}}
.nl{{font-family:PM;font-size:22px;letter-spacing:2px;color:{GOLD}}}
.nv{{font-weight:700;font-size:30px;flex:1}}
.na{{font-weight:900;font-size:34px}}
.lr{{display:flex;align-items:center;gap:26px}}
.lr .card{{position:relative;width:236px;height:340px;background:#fff;border:4px solid {INK};border-radius:8px;box-shadow:8px 8px 0 rgba(28,28,28,.12)}}
.lr .card i{{position:absolute;top:128px;width:58px;height:84px;background:{INK}}}
.lr .vs{{font-weight:900;font-size:40px;color:{MUTE}}}
.scale{{width:936px;height:636px}}
.scale .sq1{{position:absolute;left:274px;top:0;width:16.4px;height:16.4px;background:{RED}}}
.scale .l1{{position:absolute;left:0;top:-6px;width:260px;text-align:right;font-family:PM;font-size:22px;line-height:1.3}}
.scale .sq3{{position:absolute;left:300px;top:0;width:636px;height:636px;background:{RED}}}
.scale .l3{{position:absolute;left:28px;bottom:26px;color:#fff;font-family:PM;font-weight:600;font-size:28px;line-height:1.3}}
.big{{font-weight:900;font-size:300px;line-height:.9;letter-spacing:-10px;color:{RED}}}
.bars{{display:flex;align-items:flex-end;gap:16px;height:200px}}
.bars i{{display:block;width:110px;background:{RED};opacity:.85;border-radius:4px 4px 0 0}}
.here{{font-weight:900;font-size:44px;letter-spacing:2px;color:{RED};white-space:nowrap}}
.you{{font-size:56px;color:{INK};margin-top:14px;letter-spacing:-1px}}
.ml{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px;white-space:nowrap}}
.legend{{font-family:PM;font-size:22px;line-height:1.35;color:{MUTE}}}
.legend i{{display:inline-block;width:46px;height:12px;background:{BLUE};border-radius:6px;margin-right:12px;vertical-align:middle}}
.board{{background:#1F1E1B;border-radius:12px;padding:20px 30px;color:#F4F2EC;box-shadow:10px 10px 0 rgba(28,28,28,.14)}}
.bh{{display:flex;justify-content:space-between;font-family:PM;font-size:22px;color:#BDB8AC;letter-spacing:1px;margin-bottom:10px}}
.row{{display:flex;align-items:center;height:44.5px}}
.row .yr{{width:92px;font-family:PM;font-weight:600;font-size:24px;color:#E9E5DA}}
.row .dt{{position:relative;width:48px;align-self:stretch}}
.row .dt::before{{content:'';position:absolute;left:19px;top:0;bottom:0;width:8px;background:var(--c)}}
.row.first .dt::before{{top:50%}}
.row.last .dt::before{{bottom:50%}}
.row .dt::after{{content:'';position:absolute;left:11px;top:calc(50% - 12px);width:14px;height:14px;border-radius:50%;background:#fff;border:5px solid var(--c)}}
.row .tx{{flex:1;font-size:27px;white-space:nowrap}}
.mk{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px}}
.tick{{font-size:34px;font-weight:700;display:flex;gap:22px;align-items:center;white-space:nowrap}}
.tick span{{background:#fff;border:3px solid {INK};border-radius:30px;padding:6px 16px 2px;font-weight:600}}
.cta{{background:{INK};color:#fff;border-radius:8px;padding:26px 30px;font-size:34px;line-height:1.36}}
.cta b{{color:{GOLD}}}
.cta span{{display:block;margin-top:14px;font-size:30px;color:#E9E5DA}}
'''
GRAIN = ('<svg class="grain" width="10800" height="1350"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .4 0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#n)"/></svg>')
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="grid"></div><div class="night"></div><div class="nightpic" data-art style="left:{3*W}px"><img src="{photo('06c-mit-cadr')}"></div>
<svg class="map" data-art width="{W*N}" height="{H}">{route}{dots}</svg>
{slides}{chrome}{GRAIN}
</body></html>'''
open(OUT + '/metro.html', 'w').write(html)
print('ok', OUT)

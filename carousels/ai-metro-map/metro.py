import os
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules/@fontsource'
OUT = D + '/metro'; os.makedirs(OUT, exist_ok=True)

PAPER, INK, GRID = '#F4F2EC', '#1C1C1C', '#E2DED3'
BLUE, GREY, GREEN, RED = '#1F5FBF', '#8C8C86', '#1E8A4C', '#D0202E'
W, H, N = 1080, 1350, 10

def ff(name, path, wt, style='normal'):
    return f"@font-face{{font-family:'{name}';src:url('file://{NM}/{path}');font-weight:{wt};font-style:{style}}}"

FONTS = '\n'.join([
    ff('OV', 'overpass/files/overpass-latin-400-normal.woff2', 400),
    ff('OV', 'overpass/files/overpass-latin-700-normal.woff2', 700),
    ff('OV', 'overpass/files/overpass-latin-900-normal.woff2', 900),
    ff('PM', 'ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2', 400),
    ff('PM', 'ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2', 600),
])

# (slide, x-offset, y, line colour, year, name, body, tag, interchange)
S = [
 (1, 250, 820, BLUE, '1950', 'Turing asks',
  "“Can machines think?” Alan Turing opens his paper with it, and proposes a test.", '', False),
 (1, 760, 680, BLUE, '1956', 'Dartmouth',
  "A summer workshop of scientists. Their proposal coined the name “artificial intelligence”.", '', False),
 (2, 250, 420, BLUE, '1958', 'Perceptron',
  "Frank Rosenblatt’s machine learns from examples. Press reports: one day it will “walk, talk, see, write”.", 'PEAK HYPE #1', False),
 (2, 760, 560, BLUE, '1966', 'ELIZA',
  "Joseph Weizenbaum’s chatbot plays therapist with simple tricks. People still pour their hearts out to it.", '', True),
 (3, 450, 1000, GREY, '1973', 'Lighthill Report',
  "A UK government report says AI hasn’t delivered. Funding dries up. The first AI winter.", '', False),
 (3, 900, 1060, GREY, '1987', 'Lisp crash',
  "After an ’80s boom in “expert systems”, the market for AI computers collapses. Winter #2.", '', True),
 (4, 250, 900, GREEN, '1986', 'Backprop',
  "Rumelhart, Hinton & Williams show how a network learns from its own mistakes. Built quietly, in the cold.", 'MEANWHILE · HINTON BOARDS', False),
 (4, 760, 700, GREEN, '1997', 'Deep Blue',
  "IBM’s computer beats world chess champion Garry Kasparov in a six-game match.", '', False),
 (5, 250, 620, GREEN, '2012', 'AlexNet',
  "A neural net wins the ImageNet contest: 15.3% error vs 26.2% for the runner-up. Deep learning wakes up.", '', False),
 (5, 760, 500, GREEN, '2016', 'AlphaGo',
  "DeepMind’s AlphaGo beats Go legend Lee Sedol 4–1 in Seoul. Move 37 stuns the experts.", '', True),
 (6, 250, 520, RED, '2017', 'Transformer',
  "Google paper: “Attention Is All You Need”. It’s the T in ChatGPT.", '', False),
 (6, 760, 460, RED, '2018', 'GPT-1',
  "OpenAI’s first GPT: 117 million parameters (the model’s adjustable knobs).", '', False),
 (7, 250, 400, RED, '2020', 'GPT-3',
  "175 billion parameters. About 1,500× bigger than GPT-1, two years later.", '', False),
 (7, 760, 240, RED, '2022', 'ChatGPT',
  "Launched 30 Nov. An estimated 100M monthly users in about two months (UBS, via Reuters).", 'PEAK HYPE #2', False),
 (8, 250, 300, RED, '2024', 'Nobel prizes',
  "Hinton & Hopfield win Physics. Hassabis & Jumper share Chemistry for AlphaFold.", 'HINTON, AGAIN', False),
 (8, 760, 480, RED, 'JAN 2025', 'DeepSeek',
  "A Chinese lab’s low-cost model spooks markets. Nvidia loses ~$589B in one day, a record (Bloomberg).", '', False),
]

BANNERS = {
 1: (BLUE, 'BLUE LINE', 'The Dreamers · 1950–56'),
 2: (BLUE, 'BLUE LINE', 'The Dreamers · 1958–66'),
 3: (GREY, 'GREY LINE', 'The Winters · 1973–87'),
 4: (GREEN, 'GREEN LINE', 'Learning Machines · 1986–97'),
 5: (GREEN, 'GREEN LINE', 'Learning Machines · 2012–16'),
 6: (RED, 'RED LINE', 'Language Models · 2017–18'),
 7: (RED, 'RED LINE', 'Language Models · 2020–22'),
 8: (RED, 'RED LINE', 'Language Models · 2024–25'),
 9: (INK, 'TERMINAL', 'You are here · 2026'),
}
NEXT = {0: '1950 · Turing asks', 1: '1958 · Perceptron', 2: '1973 · Lighthill Report',
        3: 'Meanwhile, 1986 · Backprop', 4: '2012 · AlexNet', 5: '2017 · Transformer',
        6: '2020 · GPT-3', 7: '2024 · Nobel prizes', 8: '2026 · You are here', 9: '?'}

def P(st):
    return (st[0] * W + st[1], st[2])

# route: start terminus on cover, stations, end at "you are here", then dashed "?"
START = (700, 1180)
HERE = (9 * W + 250, 380)

def octi(p, q):
    (px, py), (qx, qy) = p, q
    h = (qx - px - abs(qy - py)) / 2
    assert h >= 0, (p, q)
    return [p, (px + h, py), (qx - h, qy), q]

def path(pts):
    return 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in pts)

segs = []
pts = [START] + [P(s) for s in S] + [HERE]
cols = [BLUE] + [s[3] for s in S] + [INK]
for i in range(len(pts) - 1):
    p, q, c = pts[i], pts[i + 1], cols[i + 1]
    if i == 5:  # Lighthill -> Lisp crash: '80s expert-systems bump
        mx = p[0] + 200
        poly = [p, (mx - 40, p[1] - 160), (mx + 20, p[1] - 160), q]
    elif i in (3, 4, 15):  # Perceptron->ELIZA, Nobel->DeepSeek: dip late, clear the card
        poly = [p, (q[0] - abs(q[1] - p[1]), p[1]), q]
    else:
        poly = octi(p, q)
    segs.append((poly, c))

route = ''
for poly, c in segs:
    dash = ' stroke-dasharray="44 26"' if c == GREY else ''
    route += f'<path d="{path(poly)}" fill="none" stroke="{c}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"{dash}/>'
# future: dashed to the edge
fx = HERE[0] + 110
route += f'<path d="M{HERE[0]},{HERE[1]} L{10800 + 40},{HERE[1]}" fill="none" stroke="{INK}" stroke-width="26" stroke-dasharray="2 46" stroke-linecap="round"/>'

def station(x, y, inter, c):
    if inter:
        return (f'<rect x="{x-46}" y="{y-28}" width="92" height="56" rx="28" fill="#fff" stroke="{INK}" stroke-width="10"/>'
                f'<circle cx="{x-18}" cy="{y}" r="9" fill="{INK}"/><circle cx="{x+18}" cy="{y}" r="9" fill="{INK}"/>')
    return f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="{INK}" stroke-width="10"/>'

stations = ''.join(station(*P(s), s[8], s[3]) for s in S)
stations += f'<circle cx="{START[0]}" cy="{START[1]}" r="30" fill="{BLUE}" stroke="{INK}" stroke-width="10"/><circle cx="{START[0]}" cy="{START[1]}" r="10" fill="#fff"/>'
# '80s bump label
bx = 3 * W + 640
label80 = f'<text x="{bx}" y="{1000-195}" font-family="PM" font-size="24" fill="#6B6860" text-anchor="middle">’80s expert-systems boom</text>'

cards = ''
for s in S:
    sl, xo, y, c, yr, name, body, tag, inter = s
    left = sl * W + (70 if xo < 500 else 570)
    x = sl * W + xo
    below = y < 650
    tick_y1, tick_y2 = (y + 34, y + 70) if below else (y - 70, y - 34)
    pos = f'top:{y+70}px' if below else f'bottom:{H-y+70}px'
    if sl == 3:
        tick_y1, tick_y2, pos = 400, y - 34, 'top:200px'
    cards += f'<div class="tick" style="left:{x-2}px;top:{tick_y1}px;height:{tick_y2-tick_y1}px"></div>'
    tg = f'<div class="tag" style="background:{c}">{tag}</div>' if tag else ''
    cards += (f'<div class="card" style="left:{left}px;{pos};border-top-color:{c}">{tg}'
              f'<div class="yr" style="color:{c}">{yr}</div><div class="nm">{name}</div>'
              f'<div class="bd">{body}</div></div>')

chrome = ''
for i in range(N):
    x0 = i * W
    chrome += f'<div class="ctr" style="left:{x0+W-200}px">{i+1:02d} / 10</div>'
    if i in BANNERS:
        c, ln, sub = BANNERS[i]
        chrome += (f'<div class="ban" style="left:{x0+70}px"><span class="pill" style="background:{c}">{ln}</span>'
                   f'<span class="bsub">{sub}</span></div>')
    chrome += (f'<div class="next" style="left:{x0+70}px;width:{W-140}px"><span class="nl">NEXT STATION</span>'
               f'<span class="nv">{NEXT[i]}</span><span class="na">{"→" if i < 9 else ""}</span></div>')

def lg(c, name, yrs, dash=False):
    bar = (f'<svg width="90" height="22"><line x1="11" y1="11" x2="79" y2="11" stroke="{c}" stroke-width="18" '
           f'stroke-linecap="round"{" stroke-dasharray=\"20 14\"" if dash else ""}/></svg>')
    return f'<div class="lg">{bar}<b>{name}</b><span>{yrs}</span></div>'

cover = f'''
<div class="kick" style="left:70px;top:72px">@thinksafari · ROUTE MAP</div>
<div class="title" style="left:66px;top:170px">THE AI<br>METRO</div>
<div class="hook" style="left:70px;top:560px">AI was “about to change<br>everything” in 1958 too.</div>
<div class="sub" style="left:70px;top:710px">75 years. 16 stations. 2 crashes.<br>Swipe to ride →</div>
<div class="legend" style="left:70px;top:880px">
  {lg(BLUE,'Blue','The Dreamers')}{lg(GREY,'Grey','The Winters',True)}
  {lg(GREEN,'Green','Learning Machines')}{lg(RED,'Red','Language Models')}
  <div class="lnote">Higher on the map = more hype (our sketch, not data)</div>
</div>
<div class="depart" style="left:{START[0]-90}px;top:{START[1]+44}px">BOARDING · 1950</div>
'''

X9 = 9 * W
final = f'''
<div class="here" style="left:{HERE[0]-60}px;top:{HERE[1]-170}px">YOU ARE HERE</div>
<svg class="pin" style="left:{HERE[0]-34}px;top:{HERE[1]-112}px" width="68" height="84" viewBox="0 0 68 84">
 <path d="M34 82 C34 82 4 48 4 32 A30 30 0 0 1 64 32 C64 48 34 82 34 82Z" fill="{RED}" stroke="{INK}" stroke-width="5"/>
 <circle cx="34" cy="31" r="11" fill="#fff"/></svg>
<div class="qm" style="left:{X9+860}px;top:{HERE[1]-62}px">?</div>
<div class="pat" style="left:{X9+70}px;top:540px">
  <div class="pl">THE PATTERN, EVERY TIME</div>
  <div class="pr"><span>Hype</span><i>→</i><span>Crash</span><i>→</i><span>Quiet work</span><i>→</i><span>Breakthrough</span></div>
  <div class="pq">The people who kept building through the winters were the ones holding the prizes later.</div>
</div>
<div class="cta" style="left:{X9+70}px;top:860px">
  <b>Send this</b> to the friend who thinks AI started in 2022.<br>
  <b>Save it</b> for the next “AI is over” headline.
</div>
<div class="src" style="left:{X9+70}px;top:1080px">Sources: Turing, <i>Mind</i> 1950 · Dartmouth proposal 1955 · Lighthill Report 1973 ·
Rumelhart, Hinton & Williams, <i>Nature</i> 1986 · ImageNet 2012 results · Vaswani et al. 2017 ·
OpenAI GPT-1/GPT-3 papers · UBS via Reuters, Feb 2023 · Nobel Prize 2024 · Bloomberg, 27 Jan 2025.
Hype heights are illustrative.</div>
'''

CSS = f'''
{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W*N}px;height:{H}px;background:{PAPER};position:relative;overflow:hidden;font-family:OV;color:{INK}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({GRID} 1.5px,transparent 1.5px),linear-gradient(90deg,{GRID} 1.5px,transparent 1.5px);background-size:54px 54px;opacity:.55}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.14;pointer-events:none}}
svg.map{{position:absolute;left:0;top:0}}
.card{{position:absolute;width:440px;background:#FFFDF8;border:3px solid {INK};border-top-width:14px;border-radius:6px;padding:22px 26px 26px;box-shadow:8px 8px 0 rgba(28,28,28,.12)}}
.tick{{position:absolute;width:4px;background:{INK}}}
.yr{{font-weight:900;font-size:72px;line-height:.95;letter-spacing:-1px}}
.nm{{font-weight:700;font-size:34px;text-transform:uppercase;letter-spacing:1px;margin:6px 0 12px}}
.bd{{font-size:31px;line-height:1.28}}
.tag{{display:inline-block;color:#fff;font-family:PM;font-weight:600;font-size:20px;letter-spacing:1.5px;padding:5px 12px;border-radius:4px;margin-bottom:12px}}
.ctr{{position:absolute;top:66px;width:130px;text-align:right;font-family:PM;font-size:26px;color:#6B6860}}
.ban{{position:absolute;top:56px;display:flex;align-items:center;gap:18px}}
.pill{{color:#fff;font-weight:900;font-size:30px;letter-spacing:2px;padding:10px 20px 6px;border-radius:40px}}
.bsub{{font-weight:700;font-size:30px}}
.next{{position:absolute;top:1226px;height:72px;background:{INK};color:#fff;border-radius:8px;display:flex;align-items:center;padding:6px 26px 0;gap:22px}}
.nl{{font-family:PM;font-size:20px;letter-spacing:2px;color:#F2B33D}}
.nv{{font-weight:700;font-size:30px;flex:1}}
.na{{font-weight:900;font-size:36px}}
.gauge{{position:absolute;top:250px;height:900px;width:20px;border-left:3px dotted #B9B4A8}}
.gauge span{{position:absolute;top:-4px;left:-14px;font-family:PM;font-size:16px;letter-spacing:2px;color:#8A857A;writing-mode:vertical-rl;transform:rotate(180deg);background:{PAPER};padding:6px 0;display:none}}
.kick{{position:absolute;font-family:PM;font-size:26px;letter-spacing:3px;color:#6B6860}}
.title{{position:absolute;font-weight:900;font-size:200px;line-height:.86;letter-spacing:-4px}}
.hook{{position:absolute;font-weight:700;font-size:54px;line-height:1.12}}
.sub{{position:absolute;font-size:36px;line-height:1.35;color:#4A4741}}
.legend{{position:absolute;width:560px;background:#FFFDF8;border:3px solid {INK};border-radius:6px;padding:20px 24px}}
.lg{{display:flex;align-items:center;gap:14px;font-size:28px;margin:4px 0}}
.lg b{{width:92px}} .lg span{{color:#4A4741}}
.lnote{{font-family:PM;font-size:19px;color:#6B6860;margin-top:10px;line-height:1.35}}
.depart{{position:absolute;font-family:PM;font-weight:600;font-size:22px;letter-spacing:2px}}
.here{{position:absolute;font-weight:900;font-size:40px;letter-spacing:2px;color:{RED};white-space:nowrap}}
.pin{{position:absolute}}
.qm{{position:absolute;width:110px;height:110px;border-radius:50%;background:#fff;border:10px dashed {INK};font-weight:900;font-size:70px;display:flex;align-items:center;justify-content:center;padding-top:10px}}
.pat{{position:absolute;width:940px}}
.pl{{font-family:PM;font-size:22px;letter-spacing:3px;color:#6B6860}}
.pr{{display:flex;align-items:center;gap:10px;margin:16px 0 22px;font-weight:900;font-size:35px;white-space:nowrap}}
.pr span{{background:#fff;border:3px solid {INK};border-radius:40px;padding:10px 18px 4px}}
.pr i{{font-style:normal;color:{RED}}}
.pq{{font-size:38px;line-height:1.28}}
.cta{{position:absolute;width:940px;background:{INK};color:#fff;border-radius:8px;padding:28px 32px;font-size:36px;line-height:1.4}}
.cta b{{color:#F2B33D}}
.src{{position:absolute;width:940px;font-family:PM;font-size:17px;line-height:1.45;color:#6B6860}}
'''

GRAIN = ('<svg class="grain" width="10800" height="1350"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .4 0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#n)"/></svg>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="grid"></div>
<svg class="map" width="{W*N}" height="{H}">{route}{label80}{stations}</svg>
{cards}{chrome}{cover}{final}{GRAIN}
</body></html>'''
open(OUT + '/metro.html', 'w').write(html)
print('ok')

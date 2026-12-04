import os, base64, math, random
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules'
OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
N = 10
PAPER, INK, PEN, RED, GREY = '#F7F4EC', '#1B1A17', '#1F3A8A', '#C8322B', '#6B665C'
RULE, GRAPH, HL, KRAFT, NAVY = '#C9D8E8', '#D8E3EE', '#F6E05E', '#B98A5A', '#13203D'

def b64(p, mime='image/jpeg'):
    return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
HINTON = b64(D + '/assets/hinton.jpg')
CHAI = b64(D + '/assets/chai.jpg')
HC = 'Photo: Eviatar Bach · CC BY-SA 3.0 · Wikimedia Commons'
CC = 'Photo: h0lydevil · CC BY 2.0 · Flickr'

FONTS = f'''
@font-face{{font-family:S;src:url('file://{NM}/@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2');font-weight:200 800}}
@font-face{{font-family:SI;src:url('file://{NM}/@fontsource-variable/newsreader/files/newsreader-latin-wght-italic.woff2');font-weight:200 800;font-style:italic}}
@font-face{{font-family:I;src:url('file://{NM}/@fontsource/inter/files/inter-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:I;src:url('file://{NM}/@fontsource/inter/files/inter-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:M;src:url('file://{NM}/@fontsource/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:M;src:url('file://{NM}/@fontsource/jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:K;src:url('file://{NM}/@fontsource/kalam/files/kalam-latin-700-normal.woff2');font-weight:700}}
'''
CSS = FONTS + f'''
*{{margin:0;padding:0;box-sizing:border-box;font-variant-ligatures:none}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{PAPER};color:{INK};font-family:I}}
h1,.bal{{text-wrap:balance}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.14;pointer-events:none}}
.top{{position:absolute;left:72px;right:72px;top:52px;display:flex;justify-content:space-between;font-family:M;font-size:22px;letter-spacing:1.5px}}
h1{{font-family:S;font-weight:600;font-size:76px;line-height:1;letter-spacing:-2px}}
.ch{{display:inline-block;font-family:K;font-weight:700;font-size:28px;color:{RED};border:3px solid {RED};border-radius:10px;padding:2px 14px;transform:rotate(-2deg)}}
.rows{{display:grid;grid-template-columns:150px 1fr;row-gap:14px;column-gap:18px;align-items:baseline}}
.rows .l{{font-family:M;font-weight:700;font-size:22px;letter-spacing:2px;color:{RED}}}
.rows .t{{font-size:30px;line-height:1.22;font-weight:500;text-wrap:balance}}
.next{{font-family:M;font-size:23px;color:{RED};font-weight:700}}
.cred{{position:absolute;left:72px;right:72px;bottom:20px;font-family:M;font-size:22px;color:{GREY}}}
.stamp{{position:absolute;border-radius:50%;border:6px solid {RED};color:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:M;font-weight:700;transform:rotate(-12deg)}}
.stamp:before{{content:'';position:absolute;inset:8px;border-radius:50%;border:2px dashed currentColor}}
'''
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .22 0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')
WORDS = {}

def page(n, inner, bg=PAPER, fg=GREY, grain=True, words=()):
    WORDS[n] = sum(sum(1 for t in w.split() if any(ch.isalnum() for ch in t)) for w in words)
    h = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:{bg}">'
         f'<div class="top" style="color:{fg}"><span>CLASS 12 · THE MATHS BEHIND AI</span><span>{n:02d} / {N}</span></div>'
         f'{inner}{GRAIN if grain else ""}</body></html>')
    open(f'{OUT}/slide-{n}.html', 'w').write(h)

def T(x, y, s, size=30, col=INK, fam='I', w=700, anchor='start', extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:{fam};font-weight:{w};font-size:{size}px" fill="{col}" {extra}>{s}</text>'

def rows(means, ai, life, col=INK, lab=RED):
    r = ''.join(f'<div class="l" style="color:{lab}">{l}</div><div class="t" style="color:{col}">{t}</div>'
                for l, t in (('MEANS', means), ('IN AI', ai), ('IN LIFE', life)) if t)
    return f'<div class="rows">{r}</div>'

def ruled(top=0, margin=True):
    lines = ''.join(f'<div style="position:absolute;left:0;right:0;top:{y}px;border-top:2px solid {RULE}"></div>' for y in range(top, 1350, 52))
    m = f'<div style="position:absolute;top:0;bottom:0;left:52px;border-left:3px solid #E8A3A0"></div>' if margin else ''
    return lines + m

NB = '‑'  # non-breaking hyphen


# ===================== v2: two acts, payoff headlines, own layout per slide =====================
def chip(t, col=RED):
    return f'<span class="ch" style="color:{col};border-color:{col}">{t}</span>'

# ---------------- 1 cover: a textbook contents page, chapters circled ----------------
toc_rows = ''
CIRC = {1, 3, 5, 6, 10, 13}
random.seed(7)
for i in range(1, 14):
    y = 96 + (i - 1) * 50
    w = random.randint(260, 430)
    scrib = ' '.join(f'L{80 + 150 + k*16} {y - 12 + (6 if k % 2 else -6)}' for k in range(w // 16))
    toc_rows += (T(70, y, f'Chapter {i}', 26, INK, 'S', 600)
                 + f'<path d="M230 {y-12} {scrib}" stroke="{INK}" stroke-width="13" stroke-linecap="round" fill="none" opacity=".88"/>'
                 + f'<line x1="{250 + w}" y1="{y-6}" x2="860" y2="{y-6}" stroke="{GREY}" stroke-width="3" stroke-dasharray="2 8"/>'
                 + T(910, y, str(1 + (i - 1) * 24), 26, INK, 'S', 600, 'end'))
    if i in CIRC:
        toc_rows += f'<ellipse cx="128" cy="{y-9}" rx="78" ry="26" fill="none" stroke="{RED}" stroke-width="4.5" transform="rotate(-3 128 {y-9})"/>'
toc = (f'<rect x="0" y="0" width="980" height="770" rx="6" fill="#FFFDF7"/>'
       + T(70, 52, 'CONTENTS', 30, GREY, 'M', 700) + toc_rows
       + T(930, 54, 'circled = inside ChatGPT', 34, RED, 'K', 700, 'end'))
page(1, f'''
<div style="position:absolute;left:72px;right:72px;top:118px">
 <div style="font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">NCERT · HINTON · NATURE 1986</div>
 <h1 style="font-size:100px;line-height:.95;letter-spacing:-3px;margin-top:20px">ChatGPT runs on <span style="font-family:SI;font-style:italic;color:{RED}">Class 12 maths.</span></h1>
 <div class="bal" style="font-size:34px;margin-top:22px;font-weight:500;max-width:880px">6 chapters of your old NCERT book. Nobody said what they were for.</div>
</div>
<svg data-art style="position:absolute;left:50px;top:560px;transform:rotate(-1.2deg);filter:drop-shadow(0 18px 24px rgba(0,0,0,.25))" width="980" height="770">{toc}</svg>''',
     words=['NCERT · HINTON · NATURE 1986', 'ChatGPT runs on Class 12 maths.', '6 chapters of your old NCERT book. Nobody said what they were for.', 'inside ChatGPT'])

# ---------------- 2 ACT 1 · functions: rows on top, machine below ----------------
def lane(y, inp, out, sub_in, sub_out, hl, fs=40):
    return (f'<rect x="0" y="{y}" width="404" height="210" rx="0" fill="#FFFDF6" stroke="{INK}" stroke-width="4"/>'
            + T(230, y + 100, inp, fs, PEN, 'K', 700, 'middle') + T(230, y + 156, sub_in, 24, GREY, 'M', 500, 'middle')
            + f'<path d="M410 {y+105} H452" stroke="{INK}" stroke-width="6"/><path d="M440 {y+90} L460 {y+105} L440 {y+120}" fill="none" stroke="{INK}" stroke-width="6"/>'
            + f'<path d="M622 {y+105} H666" stroke="{INK}" stroke-width="6"/><path d="M654 {y+90} L674 {y+105} L654 {y+120}" fill="none" stroke="{INK}" stroke-width="6"/>'
            + f'<rect x="680" y="{y}" width="400" height="210" fill="{hl}" stroke="{INK}" stroke-width="4"/>'
            + T(850, y + 100, out, 40, INK, 'K', 700, 'middle') + T(850, y + 156, sub_out, 24, INK, 'M', 500, 'middle'))
mach = (f'<rect data-bg x="0" y="0" width="1080" height="680" fill="#E9EFF7"/>'
        + f'<rect x="466" y="20" width="148" height="560" rx="24" fill="{PEN}"/>'
        + T(540, 360, 'f', 150, '#fff', 'SI', 500, 'middle').replace('font-weight:500', 'font-weight:500;font-style:italic')
        + ''.join(f'<circle cx="540" cy="{y}" r="10" fill="{HL}"/>' for y in (66, 534))
        + lane(40, '110001', 'New Delhi', 'a pincode', 'one city', HL)
        + lane(340, '“The cat sat on the”', '“mat” 62%', 'your words', 'next‑word chances', '#BFE3C6', 30)
        + T(540, 648, 'ILLUSTRATION · NOT REAL OUTPUT', 22, GREY, 'M', 700, 'middle').replace('<text ', '<text data-cap '))
page(2, f'''
<div style="position:absolute;left:72px;right:72px;top:112px">{chip('Act 1 · how AI learns · Ch 1 Functions')}
 <h1 style="margin-top:16px;font-size:72px">ChatGPT’s core is a function.</h1>
 <div style="margin-top:26px">{rows('Same input, same output. Every time.', 'Words in, next‑word chances out. Dice come later.', 'Type a pincode, get one city.')}</div></div>
<svg data-art style="position:absolute;left:0;top:590px" width="1080" height="680">{mach}</svg>
<div class="next" style="position:absolute;left:72px;bottom:40px">next: nudge a number →</div>''',
     words=['ChatGPT’s core is a function.', 'Same input, same output. Every time.', 'Words in, next-word chances out. Dice come later.', 'Type a pincode, get one city.', 'next: nudge a number'])

# ---------------- 3 derivatives: distance-time curve with a tangent + speedometer, dashboard ----------------
gx0, gy0, gw, gh = 90, 620, 560, 520     # graph origin (bottom-left) inside svg
def dist(t): return 0.0016 * t * t + 0.25 * t     # t in px of time-axis
curve = ' '.join(f'{"M" if i == 0 else "L"}{gx0 + t} {gy0 - dist(t) * 0.9:.1f}' for i, t in enumerate(range(0, gw + 1, 8)))
t0 = 380; y0v = gy0 - dist(t0) * .9; slope = (0.0032 * t0 + 0.25) * .9
tan = f'M{gx0 + t0 - 200} {y0v + slope*200:.1f} L{gx0 + t0 + 170} {y0v - slope*170:.1f}'
CX, CY, R = 870, 330, 170
ticks = ''
for k in range(0, 7):
    a = math.radians(210 - k * 40)
    ticks += f'<line x1="{CX + (R-8)*math.cos(a):.1f}" y1="{CY - (R-8)*math.sin(a):.1f}" x2="{CX + (R-34)*math.cos(a):.1f}" y2="{CY - (R-34)*math.sin(a):.1f}" stroke="#E6E9F0" stroke-width="6"/>'
    ticks += T(CX + (R-66)*math.cos(a), CY - (R-66)*math.sin(a) + 9, str(k * 20), 24, '#AEB6C8', 'M', 700, 'middle')
na = math.radians(210 - 3 * 40)
dash = (f'<rect data-bg x="0" y="0" width="1080" height="700" fill="#0A1120"/>'
        + f'<line x1="{gx0}" y1="{gy0}" x2="{gx0 + gw}" y2="{gy0}" stroke="#55627E" stroke-width="3"/><line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="70" stroke="#55627E" stroke-width="3"/>'
        + T(gx0 + gw, gy0 + 44, 'time →', 26, '#8D98B3', 'M', 500, 'end') + T(gx0 + 14, 92, 'distance', 26, '#8D98B3', 'M', 500)
        + f'<path d="{curve}" fill="none" stroke="#7FA7FF" stroke-width="7"/>'
        + f'<path d="{tan}" stroke="#FF5A4E" stroke-width="5" stroke-dasharray="14 8"/>'
        + f'<circle cx="{gx0 + t0}" cy="{y0v:.1f}" r="14" fill="#FF5A4E"/>'
        + T(gx0 + 40, 190, 'slope here = speed', 30, '#FFB4A8', 'K', 700) + T(gx0 + 40, 228, 'right now', 30, '#FFB4A8', 'K', 700)
        + f'<path d="M{gx0 + 200} 246 L{gx0 + t0 - 22} {y0v - 14:.1f}" stroke="#FFB4A8" stroke-width="3" stroke-dasharray="6 8"/>'
        + f'<circle cx="{CX}" cy="{CY}" r="{R+12}" fill="#121C30" stroke="#3B4A6B" stroke-width="10"/>' + ticks
        + f'<line x1="{CX}" y1="{CY}" x2="{CX + (R-80)*math.cos(na):.1f}" y2="{CY - (R-80)*math.sin(na):.1f}" stroke="#FF5A4E" stroke-width="9" stroke-linecap="round"/><circle cx="{CX}" cy="{CY}" r="16" fill="#FF5A4E"/>'
        + T(CX, CY + 110, '60 km/h', 40, '#fff', 'M', 700, 'middle')
        + f'<path d="M{gx0 + t0 + 40} {y0v - 40:.1f} Q 680 220 {CX - R - 20} {CY + 20}" fill="none" stroke="#FFB4A8" stroke-width="3" stroke-dasharray="6 8"/>')
page(3, f'''
<div style="position:absolute;left:72px;right:72px;top:112px;color:#fff">{chip('Act 1 · Ch 5 Continuity &amp; Differentiability', '#FFB4A8')}
 <h1 style="margin-top:16px">Nudge it. Watch the change.</h1></div>
<svg data-art style="position:absolute;left:0;top:262px" width="1080" height="700">{dash}</svg>
<div style="position:absolute;left:40px;right:40px;top:990px;background:#0F2A22;border:3px solid #2F6B55;border-radius:18px;padding:22px 32px;color:#C9F2DE">
 {rows('How fast something changes, right now.', 'Nudge a number: does the error rise or fall?', 'Speedometer: distance changing, right now.', '#D8F7E7', '#7FE0B5')}</div>
<div class="next" style="position:absolute;left:72px;bottom:40px;color:#FFB4A8">next: the 1986 twist →</div>''', bg=NAVY, fg='#7F8BA6', grain=False,
     words=['Nudge it. Watch the change.', 'How fast something changes, right now.', 'Nudge a number: does the error rise or fall?', 'Speedometer: distance changing, right now.', 'next: the 1986 twist'])

# ---------------- 4 PLOT TWIST · chain rule ----------------
def pump(x, y):
    return (f'<rect x="{x}" y="{y}" width="120" height="190" rx="14" fill="#F1ECE0"/><rect x="{x+18}" y="{y+22}" width="84" height="52" rx="6" fill="{RED}"/>'
            f'<path d="M{x+120} {y+60} q50 0 50 50 v70" fill="none" stroke="#F1ECE0" stroke-width="10"/><rect x="{x+152}" y="{y+170}" width="34" height="28" rx="5" fill="#F1ECE0"/>'
            f'<rect x="{x-10}" y="{y+188}" width="140" height="16" rx="4" fill="#F1ECE0"/>')
def truck(x, y):
    return (f'<rect x="{x}" y="{y+30}" width="170" height="110" rx="10" fill="#F1ECE0"/><path d="M{x+170} {y+60} h60 l40 40 v40 h-100z" fill="#F1ECE0"/>'
            f'<rect x="{x+184}" y="{y+70}" width="44" height="30" rx="4" fill="#1A0F10"/><circle cx="{x+50}" cy="{y+150}" r="24" fill="#1A0F10" stroke="#F1ECE0" stroke-width="8"/><circle cx="{x+220}" cy="{y+150}" r="24" fill="#1A0F10" stroke="#F1ECE0" stroke-width="8"/>')
def sabzi(x, y):
    return (f'<path d="M{x} {y+90} h200 l-24 110 h-152z" fill="#C9935B"/><circle cx="{x+60}" cy="{y+80}" r="44" fill="#E0412F"/><circle cx="{x+140}" cy="{y+78}" r="40" fill="#E0412F"/>'
            f'<ellipse cx="{x+100}" cy="{y+56}" rx="38" ry="30" fill="#9E5BA8"/><path d="M{x+56} {y+38} q6 -20 18 -8 M{x+140} {y+40} q-4 -20 10 -10" stroke="#3F8A4A" stroke-width="7" fill="none"/>')
chain = (f'<rect data-bg x="0" y="0" width="1080" height="680" fill="#3F0E0B"/>'
         + pump(90, 30) + truck(400, 40) + sabzi(810, 30)
         + T(170, 300, '+₹1.00', 40, HL, 'M', 700, 'middle') + T(170, 342, 'petrol', 28, '#F1ECE0', 'K', 700, 'middle')
         + T(535, 300, '+₹0.50', 40, HL, 'M', 700, 'middle') + T(535, 342, 'truck fare', 28, '#F1ECE0', 'K', 700, 'middle')
         + T(910, 300, '+₹0.10', 40, HL, 'M', 700, 'middle') + T(910, 342, 'sabzi', 28, '#F1ECE0', 'K', 700, 'middle')
         + f'<path d="M262 120 H372" stroke="{HL}" stroke-width="5"/><path d="M360 108 L374 120 L360 132" fill="none" stroke="{HL}" stroke-width="5"/>' + T(317, 100, '×0.5', 32, HL, 'M', 700, 'middle')
         + f'<path d="M688 120 H790" stroke="{HL}" stroke-width="5"/><path d="M778 108 L792 120 L778 132" fill="none" stroke="{HL}" stroke-width="5"/>' + T(739, 100, '×0.2', 32, HL, 'M', 700, 'middle')
         + f'<rect x="72" y="388" width="936" height="96" rx="14" fill="#5A1712"/>'
         + T(540, 448, '0.5 × 0.2 = 0.1  →  ₹1 on petrol = 10 paise on sabzi', 30, '#fff', 'M', 700, 'middle')
         + f'<path d="M910 540 C 760 600, 330 600, 170 545" fill="none" stroke="#FF8A7A" stroke-width="6" stroke-dasharray="14 10"/>'
         + f'<path d="M190 532 L166 544 L186 562" fill="none" stroke="#FF8A7A" stroke-width="6"/>'
         + T(540, 645, 'BACKPROP: SAME CHAIN, RUN BACKWARDS · ILLUSTRATION, MADE‑UP PRICES', 22, '#FFB4A8', 'M', 700, 'middle').replace('<text ', '<text data-cap '))
page(4, f'''
<div style="position:absolute;left:72px;right:72px;top:108px;color:#fff">{chip('Plot twist · Ch 5 the chain rule', HL)}
 <h1 style="font-size:70px;margin-top:16px">1986: AI learns via <span style="font-family:SI;font-style:italic;color:{HL}">your chain rule.</span></h1></div>
<svg data-art style="position:absolute;left:0;top:322px" width="1080" height="680">{chain}</svg>
<div style="position:absolute;left:72px;right:72px;top:1024px;display:flex;gap:28px;align-items:flex-start;color:#fff">
 <div style="flex:none;text-align:center"><img data-art src="{HINTON}" style="width:184px;height:184px;border-radius:50%;object-fit:cover;object-position:40% 25%;border:4px solid {HL}">
  <div style="font-family:M;font-size:22px;color:{HL};margin-top:6px">Hinton · Nobel 2024</div></div>
 <div style="flex:1">{rows('Changes in a chain multiply.', 'Backprop runs it backwards to blame each number.', '', '#F7EDEA', HL)}
 <div style="font-size:24px;color:#E6C9C3;margin-top:10px">Nature: <b style="color:#fff">Rumelhart, Hinton, Williams</b></div>
 <div class="next" style="margin-top:8px;color:{HL}">next: walking downhill →</div></div></div>
<div class="cred" style="color:#B98D86">{HC}</div>''', bg='#5A1712', fg='#C9958C', grain=False,
     words=['1986: AI learns via your chain rule.', 'Changes in a chain multiply.', 'Backprop runs it backwards to blame each number.', 'Nature: Rumelhart, Hinton, Williams', 'Hinton · Nobel 2024', 'next: walking downhill'])

# ---------------- 5 maxima & minima: full-bleed valley, title in the sky ----------------
def E(x): return 0.26 * ((x - 700) / 380) ** 2 + 0.1 + (0.05 * math.sin((x - 700) / 38) if x > 790 else 0)
def f(x): return 830 - 675 * E(x)
pts = [(x, f(x)) for x in range(0, 1081, 10)]
land = 'M0 880 ' + ' '.join(f'L{x} {y:.1f}' for x, y in pts) + ' L1080 880 Z'
lowx = max(range(560, 840), key=f)
steps = [150, 260, 360, 450, 530, 595, 650, lowx]
balls = ''.join(f'<circle cx="{x}" cy="{f(x) - (12 if i < len(steps)-1 else 24):.1f}" r="{12 if i < len(steps)-1 else 24}" fill="{"#fff" if i < len(steps)-1 else HL}" opacity="{.4 + .08*i if i < len(steps)-1 else 1}"/>' for i, x in enumerate(steps))
mm = (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6B26B"/><stop offset="1" stop-color="#E86A5B"/></linearGradient></defs>'
      f'<rect data-bg width="1080" height="880" fill="url(#sky)"/><circle cx="900" cy="330" r="64" fill="#FFE3A3"/>'
      f'<path d="{land}" fill="#3B2A4A"/>' + balls
      + f'<line x1="{lowx}" y1="{f(lowx) - 50:.0f}" x2="{lowx}" y2="{f(lowx) - 140:.0f}" stroke="#3B2A4A" stroke-width="4"/><path d="M{lowx} {f(lowx) - 140:.0f} h56 l-14 18 l14 18 h-56z" fill="{HL}"/>'
      + T(lowx + 70, f(lowx) - 110, 'low error', 36, '#3B2A4A', 'K', 700)
      + T(950, 540, 'height = error', 30, '#3B2A4A', 'K', 700, 'end')
      + T(540, 855, 'each dot: one small step downhill', 26, '#E9DDEB', 'M', 500, 'middle'))
page(5, f'''
<svg data-art style="position:absolute;left:0;top:100px" width="1080" height="880">{mm}</svg>
<div style="position:absolute;left:72px;right:72px;top:132px">{chip('Act 1 · Ch 6 Application of Derivatives', '#5A1712')}
 <h1 style="margin-top:16px;color:#2A1D33">Training is walking downhill.</h1></div>
<div style="position:absolute;left:72px;right:72px;top:1008px">{rows('Finding the lowest point.', 'Too big for paper, so AI steps downhill.', 'Chai pricing: too cheap, no profit; too costly, no buyers.')}
<div class="next" style="margin-top:18px">next: words as arrows →</div></div>''',
     words=['Training is walking downhill.', 'Finding the lowest point.', 'Too big for paper, so AI steps downhill.', 'Chai pricing: too cheap, no profit; too costly, no buyers.', 'next: words as arrows'])

# ---------------- 6 ACT 2 · vectors: full graph paper, sticky note ----------------
ox, oy = 330, 600   # local to the 730px graph panel
def arrow(ang, ln, word, col, w=7, lx=0, ly=0):
    a = math.radians(ang); x, y = ox + ln * math.cos(a), oy - ln * math.sin(a)
    hx, hy = math.cos(a), -math.sin(a)
    head = f'<path d="M{x} {y} L{x - 26*hx + 13*hy} {y - 26*hy - 13*hx} L{x - 26*hx - 13*hy} {y - 26*hy + 13*hx}z" fill="{col}"/>'
    return f'<line x1="{ox}" y1="{oy}" x2="{x - 12*hx}" y2="{y - 12*hy}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + head + T(x + lx, y + ly, word, 38, col, 'K', 700)
gridl = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="730" stroke="{GRAPH}" stroke-width="{3 if x % 200 == 0 else 1.5}"/>' for x in range(0, 1081, 40)) \
      + ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="{GRAPH}" stroke-width="{3 if y % 200 == 0 else 1.5}"/>' for y in range(0, 731, 40))
# wagon wheel inset
WX, WY, WR = 900, 170, 120
wheel = (f'<circle cx="{WX}" cy="{WY}" r="{WR}" fill="#CFE8C6" stroke="#4C8A3F" stroke-width="4"/><rect x="{WX-8}" y="{WY-30}" width="16" height="60" fill="#E9DDB5"/>'
         + ''.join(f'<line x1="{WX}" y1="{WY}" x2="{WX + l*math.cos(math.radians(a)):.0f}" y2="{WY - l*math.sin(math.radians(a)):.0f}" stroke="{c}" stroke-width="4"/>'
                   for a, l, c in ((20, 140, RED), (70, 120, PEN), (140, 135, RED), (200, 90, PEN), (300, 110, PEN), (340, 145, RED)))
         + T(WX, WY + WR + 40, 'wagon wheel', 30, '#2E5E26', 'K', 700, 'middle'))
vec = (f'<rect data-bg width="1080" height="730" fill="#FBFCFE"/>' + gridl + wheel
       + arrow(54, 420, 'happy', PEN, 8, -60, -16) + arrow(43, 470, 'joyful', PEN, 8, 14, 10)
       + arrow(76, 300, 'sad', GREY, 6, -30, -14) + arrow(-10, 500, 'pizza', '#2E7D4F', 6, 16, 12)
       + f'<path d="M{ox + 230*math.cos(math.radians(43))} {oy - 230*math.sin(math.radians(43))} A230 230 0 0 0 {ox + 230*math.cos(math.radians(52))} {oy - 230*math.sin(math.radians(52))}" fill="none" stroke="{RED}" stroke-width="4"/>'
       + T(500, 520, 'tiny angle = similar', 30, RED, 'K')
       + f'<circle cx="{ox}" cy="{oy}" r="9" fill="{INK}"/>'
       + f'<rect x="72" y="680" width="560" height="40" rx="8" fill="#EEF2F7"/>' + T(86, 708, 'ILLUSTRATION · 2D (REAL ONES: 12,288‑D)', 22, GREY, 'M', 700).replace('<text ', '<text data-cap '))
page(6, f'''
<svg data-art style="position:absolute;left:0;top:258px" width="1080" height="730">{vec}</svg>
<div style="position:absolute;left:72px;right:72px;top:112px">{chip('Act 2 · how AI talks · Ch 10 Vector Algebra')}
 <h1 style="margin-top:16px">Words are arrows.</h1></div>
<div style="position:absolute;left:52px;right:52px;top:1010px;background:{HL};padding:26px 30px;transform:rotate(-.8deg);box-shadow:0 14px 24px -14px rgba(0,0,0,.4)">
 {rows('An arrow made of numbers: direction + length.', 'Similar words point alike. GPT‑3: 12,288 numbers each (2020).', 'Wagon wheel: each shot is an arrow.')}</div>
<div class="next" style="position:absolute;left:72px;bottom:40px">next: photos as numbers →</div>''', grain=True,
     words=['Words are arrows.', 'An arrow made of numbers: direction + length.', 'Similar words point alike. GPT-3: 12,288 numbers each (2020).', 'Wagon wheel: each shot is an arrow.', 'next: photos as numbers'])

# ---------------- 7 matrices: photo → pixel grid, and list × grid = new list ----------------
im = Image.open(D + '/assets/chai.jpg').convert('L')
cx0, cy0, cw, chh = 560, 150, 160, 120
crop = im.crop((cx0, cy0, cx0 + cw, cy0 + chh)).resize((6, 4), Image.BILINEAR)
vals = list(crop.get_flattened_data()) if hasattr(crop, 'get_flattened_data') else list(crop.getdata())
cells = ''
for i, v in enumerate(vals):
    r, c = divmod(i, 6)
    x, y = 448 + c * 92, 20 + r * 92
    cells += f'<rect x="{x}" y="{y}" width="88" height="88" rx="6" fill="rgb({v},{v},{v})"/>' + T(x + 44, y + 56, str(v), 30, '#fff' if v < 128 else INK, 'M', 700, 'middle')
sx, sy, sc = 0, 20, 420 / 1024
bx, by, bw, bh = sx + cx0 * sc, sy + cy0 * sc, cw * sc, chh * sc
def box(x, y, nums, col):
    w = 74 * len(nums[0]); h = 74 * len(nums)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#26262B" stroke="{col}" stroke-width="4"/>'
    for r, row in enumerate(nums):
        for c, v in enumerate(row):
            out += T(x + 37 + c * 74, y + 50 + r * 74, str(v), 36, col, 'M', 700, 'middle')
    return out
mult = (f'<rect data-bg x="0" y="410" width="1080" height="330" fill="#222226"/>'
        + T(72, 462, 'MULTIPLY A LIST BY A GRID → A NEW LIST', 22, '#B9B4A8', 'M', 700)
        + box(110, 520, [[2, 3]], '#E9E4D8') + T(290, 575, '×', 60, HL, 'I', 700, 'middle')
        + box(340, 490, [[1, 0], [0, 2]], HL) + T(540, 575, '=', 60, HL, 'I', 700, 'middle')
        + box(600, 520, [[2, 6]], '#7FE0B5')
        + T(800, 580, '→ new list', 32, '#7FE0B5', 'K', 700)
        + T(72, 712, '2×1 + 3×0 = 2 · 2×0 + 3×2 = 6', 24, '#8E8A80', 'M', 500))
mat = (f'<image href="{CHAI}" x="{sx}" y="{sy}" width="420" height="{683*sc}" preserveAspectRatio="none"/>'
       f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="{HL}" stroke-width="5"/>'
       f'<line x1="{bx+bw}" y1="{by}" x2="448" y2="20" stroke="{HL}" stroke-width="3"/><line x1="{bx+bw}" y1="{by+bh}" x2="448" y2="384" stroke="{HL}" stroke-width="3"/>'
       + cells + T(84, 345, 'every pixel = a number', 28, '#E9E4D8', 'K') + mult)
page(7, f'''
<div style="position:absolute;left:72px;right:72px;top:112px;color:#fff">{chip('Act 2 · Ch 3 Matrices', HL)}<h1 style="margin-top:16px">Your photo is a matrix.</h1></div>
<svg data-art style="position:absolute;left:0;top:262px" width="1080" height="740">{mat}</svg>
<div style="position:absolute;left:72px;right:72px;top:1026px">{rows('Grid × list = new list.', 'GPT‑3: 175 billion numbers in grids (2020).', 'Filters: grid maths on pixels.', '#F1ECE0', HL)}
<div class="next" style="margin-top:16px;color:{HL}">next: why answers change →</div></div>
<div class="cred" style="color:#8E8A80">{CC}</div>''', bg='#17171A', fg='#8E8A80', grain=False,
     words=['Your photo is a matrix.', 'Grid × list = new list.', 'GPT-3: 175 billion numbers in grids (2020).', 'Filters: grid maths on pixels.', 'next: why answers change', 'every pixel = a number'])

# ---------------- 8 probability: one big index card, rows written on it ----------------
opts = [('hot', 38), ('life', 24), ('love', 17), ('ready', 11), ('cold', 6), ('others', 4)]
bars = ''
for i, (w_, p) in enumerate(opts):
    y = 170 + i * 70
    bars += T(70, y + 42, w_, 40, PEN, 'K', 700) + f'<path d="M250 {y+8} h{p*16} l6 46 h-{p*16} z" fill="{HL if i else "#F5A524"}" opacity=".9"/>' + T(266 + p * 16, y + 44, f'{p}%', 30, INK, 'M', 700)
pips = ''.join(f'<circle cx="{880+x}" cy="{110+y}" r="12" fill="{RED}"/>' for x, y in ((-36, -36), (36, 36), (0, 0), (36, -36), (-36, 36)))
dice = f'<g transform="rotate(-8 880 110)"><rect x="810" y="40" width="140" height="140" rx="22" fill="#fff" stroke="{INK}" stroke-width="5"/>{pips}</g>'
card = (f'<rect x="0" y="0" width="1000" height="940" rx="10" fill="#FFFEF9" stroke="#E2DACB" stroke-width="2"/>'
        + ''.join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="{RULE}" stroke-width="2"/>' for y in range(150, 940, 70))
        + f'<line x1="0" y1="118" x2="1000" y2="118" stroke="#E8A3A0" stroke-width="3"/>'
        + T(70, 90, 'Chai is ____', 56, INK, 'K', 700) + dice + bars
        + T(70, 612, 'ILLUSTRATION · NOT REAL OUTPUT', 22, GREY, 'M', 700).replace('<text ', '<text data-cap '))
page(8, f'''
<div style="position:absolute;left:72px;right:72px;top:112px">{chip('Act 2 · Ch 13 Probability')}<h1 style="margin-top:16px">Why answers change every time</h1></div>
<svg data-art style="position:absolute;left:40px;top:330px;transform:rotate(-.8deg)" width="1000" height="940">{card}</svg>
<div style="position:absolute;left:110px;right:100px;top:1000px;transform:rotate(-.8deg)">{rows('How likely: 0 to 1, or 0–100%.', 'It rolls weighted dice for every next word.', 'Weather app: “70% chance of rain.”', PEN, RED)}</div>
<div class="next" style="position:absolute;left:72px;bottom:30px">next: your cheat sheet →</div>''',
     words=['Why answers change every time', 'How likely: 0 to 1, or 0–100%.', 'It rolls weighted dice for every next word.', 'Weather app: “70% chance of rain.”', 'next: your cheat sheet'])

# ---------------- 9 cheat sheet (screenshot slide) ----------------
acts = [('ACT 1 · HOW AI LEARNS', [('1', 'Functions', 'words in, chances out', 'pincode → city'),
                                   ('5', 'Derivatives', 'which way to nudge', 'speedometer'),
                                   ('5', 'Chain rule', 'backpropagation', 'petrol → sabzi'),
                                   ('6', 'Maxima & minima', 'training downhill', 'chai pricing')]),
        ('ACT 2 · HOW AI TALKS', [('10', 'Vectors', 'words as arrows', 'wagon wheel'),
                                  ('3', 'Matrices', 'the model’s numbers', 'photo filters'),
                                  ('13', 'Probability', 'picking the next word', 'rain forecast')])]
tbl = ''
for act, rs in acts:
    tbl += f'<tr><td colspan="4" style="font-family:M;font-weight:700;font-size:22px;letter-spacing:2px;color:{RED};padding:22px 0 6px">{act}</td></tr>'
    tbl += ''.join(f'<tr style="border-bottom:2px solid {RULE}"><td style="font-family:M;font-weight:700;color:{RED};font-size:23px;padding:19px 0;width:84px">Ch {c}</td>'
                   f'<td style="font-family:S;font-weight:600;font-size:32px;width:290px">{n}</td><td style="font-size:25px;color:{PEN};font-weight:500">{a}</td><td style="font-size:25px;color:{GREY};font-weight:500;text-align:right">{l}</td></tr>' for c, n, a, l in rs)
page(9, f'''
<div style="position:absolute;left:72px;right:72px;top:112px">
 <div style="font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">SCREENSHOT THIS</div>
 <h1 style="font-size:70px;margin-top:10px">Your AI maths map</h1>
 <div data-art>
 <table style="width:100%;border-collapse:collapse;margin-top:14px"><tr style="border-bottom:3px solid {INK}"><th></th><th style="text-align:left;font-family:M;font-size:22px;color:{GREY};padding-bottom:10px">CONCEPT</th><th style="text-align:left;font-family:M;font-size:22px;color:{GREY}">IN AI</th><th style="text-align:right;font-family:M;font-size:22px;color:{GREY}">IN LIFE</th></tr>{tbl}</table>
 <div style="margin-top:28px;background:{HL};border-radius:16px;padding:22px 28px;transform:rotate(-.6deg)">
  <div style="font-family:K;font-weight:700;font-size:38px;line-height:1.15">Enough to understand AI. Building it needs more: linear algebra, statistics, code.</div></div>
 </div>
</div>
<div style="position:absolute;left:72px;right:72px;bottom:40px;display:flex;justify-content:space-between;font-family:M;font-weight:700;font-size:24px"><span style="color:{INK}">@thinksafari</span><span style="color:{RED}">next: your report card →</span></div>''',
     words=['SCREENSHOT THIS', 'Your AI maths map'] + [' '.join(r[1:]) for _, rs in acts for r in rs] + ['Enough to understand AI. Building it needs more: linear algebra, statistics, code.', '@thinksafari', 'next: your report card'])

# ---------------- 10 closer: report card ----------------
page(10, f'''
<div data-art style="position:absolute;left:60px;right:60px;top:120px;height:830px;background:#FFFDF6;border:3px solid {INK};border-radius:6px;padding:46px 56px 56px;box-shadow:0 20px 40px -26px rgba(0,0,0,.5);display:flex;flex-direction:column">
 <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px double {INK};padding-bottom:14px">
  <div style="font-family:S;font-weight:600;font-size:56px">Report Card</div><div style="font-family:M;font-size:24px;color:{GREY}">CLASS XII</div></div>
 <div style="display:flex;justify-content:space-between;font-family:M;font-size:26px;margin-top:30px;color:{GREY}"><span>SUBJECT</span><span>GRADE</span></div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px"><span style="font-family:S;font-weight:600;font-size:50px">Mathematics</span><span style="font-family:K;font-weight:700;font-size:96px;color:{RED};line-height:1">A+</span></div>
 <div style="font-family:M;font-size:26px;margin-top:54px;color:{GREY}">TEACHER’S REMARK</div>
 <div class="bal" style="font-family:K;font-weight:700;font-size:64px;line-height:1.15;color:{PEN};margin-top:8px">“You will use this one day.”</div>
 <div style="font-family:SI;font-style:italic;font-size:46px;line-height:1.22;margin-top:auto;max-width:640px">Your maths teacher was right.<br>It just took ChatGPT to prove it.</div>
</div>
<div data-stamp class="stamp" style="left:800px;top:740px;width:150px;height:150px"><span style="font-size:15px;letter-spacing:1px">CHECKED</span><span style="font-size:40px;line-height:1">7/7</span><span style="font-size:14px;letter-spacing:1px">CONCEPTS</span></div>
<div style="position:absolute;left:60px;right:60px;top:1000px;display:flex;gap:18px">
 <div style="flex:1;background:{INK};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">SAVE</div><div style="font-size:25px;margin-top:6px;color:#CFC8B8">your AI maths map</div></div>
 <div style="flex:1;background:{RED};color:#fff;border-radius:20px;padding:22px 14px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">SHARE</div><div style="font-size:25px;margin-top:6px;color:#FFD9D4">to your friend who asked <span style="white-space:nowrap">“maths kab kaam aayega?”</span></div></div>
 <div style="flex:1;background:{PEN};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">FOLLOW</div><div style="font-size:25px;margin-top:6px;color:#C9D4F5">next:<br><span style="white-space:nowrap">king − man + woman = ?</span></div></div>
</div>''', words=['Report Card', 'Mathematics', 'TEACHER’S REMARK', '“You will use this one day.”', 'Your maths teacher was right. It just took ChatGPT to prove it.',
                   'SAVE your AI maths map', 'SHARE to your friend who asked “maths kab kaam aayega?”', 'FOLLOW next: king man woman ?'])

print('words:', WORDS)

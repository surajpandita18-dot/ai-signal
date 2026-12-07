# Class 12 maths v2 (system v2, 4 Dec 2026): the v5 deck rebuilt on the kit, photo-first where real things are in the story.
#   uv run --with pillow python ai-class12-maths/cl12v2.py      (from carousels/; --no-render writes HTML only)
# Old files (cl12.py, render.cjs, slides/) are untouched. Output: ai-class12-maths/v2/.
# Photos + CREDITS.md live outside the repo in ~/Projects/ai-signal/series/carousels/photos/ai-class12-maths/.
import os, sys, math, random
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(D, '..', 'kit'))
import deck as K
from PIL import Image

SLUG, PREFIX, N = 'ai-class12-maths', 'cl12', 10
OUT = os.path.join(D, 'v2')
PAPER, INK, PEN, RED, GREY = '#F7F4EC', '#1B1A17', '#1F3A8A', '#C8322B', '#6B665C'
RULE, GRAPH, HL, NAVY = '#C9D8E8', '#D8E3EE', '#F6E05E', '#13203D'
NM = K.NODE_MODULES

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
*{{font-variant-ligatures:none}}
.grid{{display:none}}
body{{font-family:I;color:{INK}}}
.bgf{{left:0;top:0;width:1080px;height:1350px}}
h1,.bal{{text-wrap:balance}}
.top{{left:72px;right:72px;top:52px;display:flex;justify-content:space-between;font-family:M;font-size:22px;letter-spacing:1.5px}}
h1{{font-family:S;font-weight:600;font-size:76px;line-height:1;letter-spacing:-2px}}
.ch{{display:inline-block;font-family:K;font-weight:700;font-size:28px;color:{RED};border:3px solid {RED};border-radius:10px;padding:2px 14px;transform:rotate(-2deg)}}
.rows{{display:grid;grid-template-columns:150px 1fr;row-gap:14px;column-gap:18px;align-items:baseline}}
.rows .l{{font-family:M;font-weight:700;font-size:22px;letter-spacing:2px;color:{RED}}}
.rows .t{{font-size:30px;line-height:1.22;font-weight:500;text-wrap:balance}}
.nx{{font-family:M;font-size:23px;color:{RED};font-weight:700}}
.pan{{position:absolute}}
.pcr{{font-size:22px}}
.stamp{{position:absolute;border-radius:50%;border:6px solid {RED};color:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:M;font-weight:700;transform:rotate(-12deg)}}
.stamp:before{{content:'';position:absolute;inset:8px;border-radius:50%;border:2px dashed currentColor}}
'''
GRAIN = ('<svg class="grain" style="left:0;top:0" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .22 0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')
S = []


def page(n, inner, bg=PAPER, fg=GREY, grain=True):
    S.append(K.slide(n, f'<div class="bgf" style="background:{bg}"></div>'
                        f'<div class="top" data-role="chrome" style="color:{fg}"><span>CLASS 12 · THE MATHS BEHIND AI</span><span>{n:02d} / {N}</span></div>'
                        f'{inner}{GRAIN if grain else ""}'))


def T(x, y, s, size=30, col=INK, fam='I', w=700, anchor='start', role='art-label', extra=''):
    return (f'<text data-role="{role}" x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:{fam};font-weight:{w};font-size:{size}px" '
            f'fill="{col}" {extra}>{s}</text>')


def TAG(x, y, s, col=GREY, anchor='start'):
    """'ILLUSTRATION · …' tag inside art: a credit-type line (not counted, excluded from visual %)."""
    return T(x, y, s, 22, col, 'M', 700, anchor, 'credit', 'data-cap')


def rows(means, ai, life, col=INK, lab=RED):
    r = ''.join(f'<div class="l" data-role="art-label" style="color:{lab}">{l}</div><div class="t" data-role="body" style="color:{col}">{t}</div>'
                for l, t in (('MEANS', means), ('IN AI', ai), ('IN LIFE', life)) if t)
    return f'<div class="rows">{r}</div>'


def chip(t, col=RED):
    return f'<span class="ch" data-role="chrome" style="color:{col};border-color:{col}">{t}</span>'


def nxt(t, style='', col=RED):
    return f'<div class="nx" data-role="chrome" style="{style};color:{col}">next: {t} →</div>'


def H1(t, style=''):
    return f'<h1 data-role="headline" style="{style}">{t}</h1>'


# ---------------- 1 cover: a textbook contents page, chapters circled (unchanged from v5) ----------------
toc_rows = ''
CIRC = {1, 3, 5, 6, 10, 13}
random.seed(7)
for i in range(1, 14):
    y = 96 + (i - 1) * 50
    w = random.randint(260, 430)
    scrib = ' '.join(f'L{80 + 150 + k*16} {y - 12 + (6 if k % 2 else -6)}' for k in range(w // 16))
    toc_rows += (T(70, y, f'Chapter {i}', 26, INK, 'S', 600)
                 + f'<path d="M230 {y-12} {scrib}" stroke="{INK}" stroke-width="13" stroke-linecap="round" fill="none" opacity=".88"/>'
                 + f'<line x1="{250 + w}" y1="{y-6}" x2="910" y2="{y-6}" stroke="{GREY}" stroke-width="3" stroke-dasharray="2 8"/>')
    if i in CIRC:
        toc_rows += f'<ellipse cx="138" cy="{y-9}" rx="90" ry="28" fill="none" stroke="{RED}" stroke-width="4.5" transform="rotate(-3 138 {y-9})"/>'
toc = (f'<rect x="0" y="0" width="980" height="770" rx="6" fill="#FFFDF7"/>'
       + T(70, 52, 'CONTENTS', 30, GREY, 'M', 700) + toc_rows
       + T(930, 54, 'circled = inside ChatGPT', 34, RED, 'K', 700, 'end', role='label'))
page(1, f'''
<div style="left:72px;right:72px;top:118px">
 <div data-role="label" style="font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">NCERT · NATURE 1986 · OPENAI 2020</div>
 {H1(f'You can understand ChatGPT with <span style="font-family:SI;font-style:italic;color:{RED}">Class 12 maths.</span>', 'font-size:92px;line-height:.98;letter-spacing:-3px;margin-top:20px')}
 <div class="bal" data-role="body" style="font-size:34px;margin-top:22px;font-weight:500;max-width:900px">7 ideas from 6 NCERT chapters. Pictures first, formulas later.</div>
</div>
<svg data-art style="left:50px;top:560px;transform:rotate(-1.2deg);filter:drop-shadow(0 18px 24px rgba(0,0,0,.25))" width="980" height="770">{toc}</svg>''')


# ---------------- 2 ACT 1 · functions (v5 layout) ----------------
def lane(y, inp, out, hl, fs=40, sub=''):
    return (f'<rect x="0" y="{y}" width="404" height="210" fill="#FFFDF6" stroke="{INK}" stroke-width="4"/>'
            + T(230, y + 120, inp, fs, PEN, 'K', 700, 'middle')
            + f'<path d="M410 {y+105} H452" stroke="{INK}" stroke-width="6"/><path d="M440 {y+90} L460 {y+105} L440 {y+120}" fill="none" stroke="{INK}" stroke-width="6"/>'
            + f'<path d="M622 {y+105} H666" stroke="{INK}" stroke-width="6"/><path d="M654 {y+90} L674 {y+105} L654 {y+120}" fill="none" stroke="{INK}" stroke-width="6"/>'
            + f'<rect x="680" y="{y}" width="400" height="210" fill="{hl}" stroke="{INK}" stroke-width="4"/>'
            + T(850, y + (106 if sub else 122), out, fs + 8, INK, 'K', 700, 'middle')
            + (T(850, y + 160, sub, 24, INK, 'M', 500, 'middle') if sub else '')
            + T(90, y + 34, 'x', 22, GREY, 'M', 700) + T(698, y + 32, 'f(x)', 22, INK, 'M', 700))
mach = (f'<rect data-bg x="0" y="0" width="1080" height="680" fill="#E9EFF7"/>'
        + f'<rect x="466" y="20" width="148" height="560" rx="24" fill="{PEN}"/>'
        + T(540, 360, 'f', 150, '#fff', 'SI', 500, 'middle').replace('font-weight:500', 'font-weight:500;font-style:italic')
        + ''.join(f'<circle cx="540" cy="{y}" r="10" fill="{HL}"/>' for y in (66, 534))
        + lane(40, '110001', 'New Delhi', HL, 52)
        + lane(340, '“The cat sat on the”', '“mat” 62%', '#BFE3C6', 31, 'rug 9% · floor 6% · …')
        + TAG(540, 648, 'ILLUSTRATION · NOT REAL OUTPUT', GREY, 'middle'))
page(2, f'''
<div style="left:72px;right:72px;top:112px">{chip('Act 1 · how AI learns · Ch 1 Functions')}
 {H1(f'ChatGPT is one giant <span style="font-family:SI;font-style:italic;color:{PEN}">f(x).</span>', 'margin-top:16px')}</div>
<svg data-art style="left:0;top:262px" width="1080" height="680">{mach}</svg>
<div style="left:72px;right:72px;top:976px">{rows('One input, one output.', 'Words in, chances out.', 'Delivery form: PIN → city.')}</div>
{nxt('nudge it', 'left:72px;bottom:40px')}''')

# ---------------- 3 derivatives: distance-time curve + a REAL speedometer (Royal Enfield) ----------------
gx0, gy0, gw = 80, 620, 470
def dist(t): return 0.0021 * t * t + 0.25 * t
curve = ' '.join(f'{"M" if i == 0 else "L"}{gx0 + t} {gy0 - dist(t) * 0.9:.1f}' for i, t in enumerate(range(0, gw + 1, 8)))
t0, t1 = 320, 380
y0v, y1v = gy0 - dist(t0) * .9, gy0 - dist(t1) * .9
slope = (0.0042 * t0 + 0.25) * .9
tan = f'M{gx0 + t0 - 170} {y0v + slope*170:.1f} L{gx0 + t0 + 130} {y0v - slope*130:.1f}'
PX, PY, PW, PH = 600, 292, 480, 640      # photo panel (slide px); svg top = 262
dash = (f'<rect data-bg x="0" y="0" width="1080" height="700" fill="#0A1120"/>'
        + f'<line x1="{gx0}" y1="{gy0}" x2="{gx0 + gw}" y2="{gy0}" stroke="#55627E" stroke-width="3"/><line x1="{gx0}" y1="{gy0}" x2="{gx0}" y2="70" stroke="#55627E" stroke-width="3"/>'
        + T(gx0 + gw, gy0 + 44, 'time →', 26, '#8D98B3', 'M', 500, 'end') + T(gx0 + 14, 92, 'distance', 26, '#8D98B3', 'M', 500)
        + f'<path d="{curve}" fill="none" stroke="#7FA7FF" stroke-width="7"/>'
        + f'<path d="{tan}" stroke="#FF5A4E" stroke-width="5" stroke-dasharray="14 8"/>'
        + f'<path d="M{gx0 + t0} {y0v:.1f} H{gx0 + t1} V{y1v:.1f}" fill="none" stroke="#FFD166" stroke-width="5"/>'
        + f'<circle cx="{gx0 + t1}" cy="{y1v:.1f}" r="11" fill="none" stroke="#FFD166" stroke-width="4"/>'
        + T(gx0 + (t0 + t1) / 2 + 14, y0v + 44, 'nudge', 28, '#FFD166', 'K', 700, 'middle')
        + T(gx0 + t1 + 18, (y0v + y1v) / 2 + 12, 'change', 28, '#FFD166', 'K', 700)
        + f'<circle cx="{gx0 + t0}" cy="{y0v:.1f}" r="14" fill="#FF5A4E"/>'
        + T(gx0 + 40, 190, 'slope here = speed', 30, '#FFB4A8', 'K', 700) + T(gx0 + 40, 228, 'right now', 30, '#FFB4A8', 'K', 700)
        + f'<path d="M{gx0 + 170} 246 L{gx0 + t0 - 20} {y0v - 14:.1f}" stroke="#FFB4A8" stroke-width="3" stroke-dasharray="6 8"/>'
        )
page(3, f'''
<div style="left:72px;right:72px;top:112px;color:#fff">{chip('Act 1 · Ch 5 derivatives', '#FFB4A8')}
 {H1('Nudge it. Watch the change.', 'margin-top:16px')}</div>
<svg data-art style="left:0;top:262px" width="1080" height="700">{dash}</svg>
{K.photo_panel(SLUG, 's3-speedometer', PX, PY, PW, PH, pos='center bottom', grad=.16, caption='Royal Enfield Classic 350')}
<div style="left:40px;right:40px;top:990px;background:#0F2A22;border:3px solid #2F6B55;border-radius:18px;padding:22px 32px;color:#C9F2DE">
 {rows('How fast something changes.', 'An AI model is billions of number‑knobs. Nudge one: better or worse?', 'Speedometer: speed right now.', '#D8F7E7', '#7FE0B5')}</div>
{nxt('the twist', 'left:72px;bottom:40px', '#FFB4A8')}''', bg=NAVY, fg='#7F8BA6', grain=False)

# ---------------- 4 PLOT TWIST · chain rule, with real photos of petrol pump → lorry → sabzi ----------------
TY, TW, TH = 362, 260, 300                     # photo tiles (slide px); svg top = 290
TX = (72, 410, 748)
SY = 332
def arr(x1, x2, y, lab):
    return (f'<path d="M{x1 + 8} {y} H{x2 - 10}" stroke="{HL}" stroke-width="5"/><path d="M{x2 - 22} {y-12} L{x2 - 8} {y} L{x2 - 22} {y+12}" fill="none" stroke="{HL}" stroke-width="5"/>'
            + T((x1 + x2) / 2, y - 22, lab, 28, HL, 'M', 700, 'middle'))
ay = TY - SY + TH / 2
chain = (f'<rect data-bg x="0" y="0" width="1080" height="660" fill="#3F0E0B"/>'
         + arr(TX[0] + TW, TX[1], ay, '×0.5') + arr(TX[1] + TW, TX[2], ay, '×0.2')
         + ''.join(T(x + TW / 2, TY - SY + TH + 50, p, 40, HL, 'M', 700, 'middle') + T(x + TW / 2, TY - SY + TH + 88, nm, 28, '#F1ECE0', 'K', 700, 'middle')
                   for x, p, nm in zip(TX, ('+₹1.00', '+₹0.50', '+₹0.10'), ('petrol', 'lorry fare', 'sabzi')))
         + f'<rect x="300" y="{TY - SY + TH + 112}" width="480" height="84" rx="14" fill="#5A1712"/>'
         + T(540, TY - SY + TH + 168, '0.5 × 0.2 = 0.1', 40, '#fff', 'M', 700, 'middle')
         + T(540, TY - SY + TH + 238, 'backprop: chain run backwards', 30, '#FF8A7A', 'K', 700, 'middle')
         + f'<path d="M878 {TY - SY + TH + 246} C 760 {TY - SY + TH + 290}, 320 {TY - SY + TH + 290}, 202 {TY - SY + TH + 250}" fill="none" stroke="#FF8A7A" stroke-width="6" stroke-dasharray="14 10"/>'
         + f'<path d="M224 {TY - SY + TH + 236} L198 {TY - SY + TH + 249} L218 {TY - SY + TH + 268}" fill="none" stroke="#FF8A7A" stroke-width="6"/>'
         + TAG(540, 648, 'ILLUSTRATION · MADE‑UP PRICES · REAL PHOTOS', '#FFB4A8', 'middle'))
tiles = ''.join(K.photo_panel(SLUG, nm, x, TY, TW, TH, pos=pos, grad=.34) for x, nm, pos in zip(TX, ('s4-petrol', 's4-lorry', 's4-sabzi'), ('center', 'center 40%', 'center')))
HX, HYp, HW, HH = 72, 996, 360, 280
page(4, f'''
<div style="left:72px;right:72px;top:108px;color:#fff">{chip('Plot twist · Ch 5 the chain rule', HL)}
 {H1(f'How ChatGPT learns: <span style="font-family:SI;font-style:italic;color:{HL}">your chain rule.</span>', 'font-size:70px;margin-top:20px')}</div>
<svg data-art style="left:0;top:{SY}px" width="1080" height="660">{chain}</svg>
{tiles}
{K.photo_panel(SLUG, 's4-hinton', HX, HYp, HW, HH, pos='center 0%', grad=.46, caption='Geoffrey Hinton')}
<div style="left:{HX + HW + 36}px;right:72px;top:{HYp + 6}px;color:#fff">
 <div data-role="label" style="font-family:M;font-weight:700;font-size:24px;line-height:1.4;color:{HL}">Rumelhart, Hinton<br>&amp; Williams:<br>Nature, 1986</div>
 <div style="margin-top:26px">{rows(K.nw('Linked changes multiply.'), '', '', '#F7EDEA', HL)}</div>
 {nxt('walking downhill', 'margin-top:34px', HL)}</div>''', bg='#5A1712', fg='#C9958C', grain=False)

# ---------------- 5 maxima & minima (v5 layout) ----------------
def E(x): return 0.26 * ((x - 700) / 380) ** 2 + 0.1 + 0.05 * (1 + math.sin((x - 700) / 38)) / 2 * min(1, max(0, (x - 760) / 120)) ** 2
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
      + T(lowx + 70, f(lowx) - 110, 'lowest', 36, '#3B2A4A', 'K', 700)
      + T(950, 540, 'height = error', 30, '#3B2A4A', 'K', 700, 'end')
      + T(540, 855, 'one dot = one step', 26, '#E9DDEB', 'M', 500, 'middle'))
page(5, f'''
<svg data-art style="left:0;top:100px" width="1080" height="880">{mm}</svg>
<div style="left:72px;right:72px;top:132px">{chip('Act 1 · Ch 6 Application of Derivatives', '#5A1712')}
 {H1('Training is walking downhill.', 'margin-top:16px;color:#2A1D33')}</div>
<div style="left:72px;right:72px;top:1008px">{rows('Find the lowest point.', 'Derivative shows downhill; step, repeat.', 'Shower knob: nudge till just right.')}</div>
{nxt('words as arrows', 'left:72px;bottom:40px')}''')

# ---------------- 6 ACT 2 · vectors (v5 layout) ----------------
ox, oy = 330, 600
def arrow(ang, ln, word, col, w=7, lx=0, ly=0):
    a = math.radians(ang); x, y = ox + ln * math.cos(a), oy - ln * math.sin(a)
    hx, hy = math.cos(a), -math.sin(a)
    head = f'<path d="M{x} {y} L{x - 26*hx + 13*hy} {y - 26*hy - 13*hx} L{x - 26*hx - 13*hy} {y - 26*hy + 13*hx}z" fill="{col}"/>'
    return f'<line x1="{ox}" y1="{oy}" x2="{x - 12*hx}" y2="{y - 12*hy}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + head + T(x + lx, y + ly, word, 38, col, 'K', 700)
gridl = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="730" stroke="{GRAPH}" stroke-width="{3 if x % 200 == 0 else 1.5}"/>' for x in range(0, 1081, 40)) \
      + ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="{GRAPH}" stroke-width="{3 if y % 200 == 0 else 1.5}"/>' for y in range(0, 731, 40))
WX, WY, WR = 900, 170, 120
wheel = (f'<circle cx="{WX}" cy="{WY}" r="{WR}" fill="#CFE8C6" stroke="#4C8A3F" stroke-width="4"/><rect x="{WX-8}" y="{WY-30}" width="16" height="60" fill="#E9DDB5"/>'
         + ''.join(f'<line x1="{WX}" y1="{WY}" x2="{WX + l*math.cos(math.radians(a)):.0f}" y2="{WY - l*math.sin(math.radians(a)):.0f}" stroke="{c}" stroke-width="4"/>'
                   for a, l, c in ((20, 112, RED), (70, 96, PEN), (140, 110, RED), (200, 70, PEN), (300, 88, PEN), (340, 114, RED)))
         + T(WX, WY + WR + 40, 'wagon wheel', 30, '#2E5E26', 'K', 700, 'middle'))
vec = (f'<rect data-bg width="1080" height="730" fill="#FBFCFE"/>' + gridl + wheel
       + arrow(54, 420, 'happy', PEN, 8, -60, -16) + arrow(43, 470, 'joyful', PEN, 8, 14, 10)
       + arrow(108, 330, 'car', GREY, 6, -40, -14) + arrow(-10, 500, 'pizza', '#2E7D4F', 6, 16, 12)
       + f'<path d="M{ox + 230*math.cos(math.radians(43))} {oy - 230*math.sin(math.radians(43))} A230 230 0 0 0 {ox + 230*math.cos(math.radians(52))} {oy - 230*math.sin(math.radians(52))}" fill="none" stroke="{RED}" stroke-width="4"/>'
       + T(500, 520, 'tiny angle = similar', 30, RED, 'K')
       + f'<circle cx="{ox}" cy="{oy}" r="9" fill="{INK}"/>'
       + f'<rect x="72" y="680" width="300" height="40" rx="8" fill="#EEF2F7"/>' + TAG(86, 708, 'ILLUSTRATION · 2D'))
page(6, f'''
<svg data-art style="left:0;top:258px" width="1080" height="730">{vec}</svg>
<div style="left:72px;right:72px;top:112px">{chip('Act 2 · inside the model · Ch 10 Vector Algebra')}
 {H1('Words are arrows.', 'margin-top:20px')}</div>
<div style="left:52px;right:52px;top:1010px;background:{HL};padding:26px 30px;transform:rotate(-.8deg);box-shadow:0 14px 24px -14px rgba(0,0,0,.4)">
 {rows('Arrow of numbers: direction + length.', 'GPT‑3: 12,288 numbers per word (2020).', 'Wagon wheel: each shot, an arrow.')}</div>
{nxt('your photo', 'left:72px;bottom:40px')}''')

# ---------------- 7 matrices: real chai photo → its real pixel grid → list × grid ----------------
im = Image.open(K.photo_path(SLUG, 's7-chai')).convert('L')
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
def box(x, y, nums, col, cw=74):
    w = cw * len(nums[0]); h = 74 * len(nums)
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#26262B" stroke="{col}" stroke-width="4"/>'
    for r, row in enumerate(nums):
        for c, v in enumerate(row):
            out += T(x + cw / 2 + c * cw, y + 50 + r * 74, str(v), 36, col, 'M', 700, 'middle')
    return out
P0, P1 = vals[0], vals[1]
mult = (f'<rect data-bg x="0" y="466" width="1080" height="260" fill="#222226"/>'
        + box(72, 520, [[P0, P1]], '#E9E4D8') + T(340, 575, '×', 60, HL, 'I', 700, 'middle')
        + box(370, 490, [[2, 0], [0, 2]], HL) + T(610, 575, '=', 60, HL, 'I', 700, 'middle')
        + box(670, 520, [[2 * P0, 2 * P1]], '#7FE0B5', 88)
        + T(370, 692, 'filter', 30, HL, 'K', 700) + T(866, 582, 'brighter', 30, '#7FE0B5', 'K', 700))
mat = (f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="{HL}" stroke-width="5"/>'
       f'<line x1="{bx+bw}" y1="{by}" x2="448" y2="20" stroke="{HL}" stroke-width="3"/><line x1="{bx+bw}" y1="{by+bh}" x2="448" y2="384" stroke="{HL}" stroke-width="3"/>'
       + cells + f'<rect x="445" y="17" width="186" height="94" rx="8" fill="none" stroke="#7FE0B5" stroke-width="5"/>' + T(72, 342, 'each square =', 28, '#E9E4D8', 'K') + T(72, 378, 'a patch’s brightness', 28, '#E9E4D8', 'K') + mult)
page(7, f'''
<div style="left:72px;right:72px;top:112px;color:#fff">{chip('Act 2 · inside the model · Ch 3 Matrices', HL)}{H1('Your photo is a matrix.', 'margin-top:16px')}</div>
{K.photo_panel(SLUG, 's7-chai', 0, 262 + sy, 420, round(683 * sc), pos='center', grad=.3)}
<svg data-art style="left:0;top:262px" width="1080" height="740">{mat}</svg>
<div style="left:72px;right:72px;top:1026px">{rows('List × grid = new list.', 'Every word passes through grids (GPT‑3: 175 billion numbers, 2020).', 'Filters: grids on pixels.', '#F1ECE0', HL)}</div>
{nxt('why answers vary', 'left:72px;bottom:40px', HL)}''', bg='#17171A', fg='#8E8A80', grain=False)

# ---------------- 8 probability (v5 layout) ----------------
opts = [('hard', 36), ('here', 24), ('back', 16), ('busy', 12), ('long', 8), ('others', 4)]
bars = ''
for i, (w_, p) in enumerate(opts):
    y = 180 + i * 86
    bars += T(70, y + 42, w_, 40, PEN, 'K', 700) + f'<path d="M250 {y+8} h{p*16} l6 46 h-{p*16} z" fill="{HL if i else "#F5A524"}" opacity=".9"/>' + T(266 + p * 16, y + 44, f'{p}%', 30, INK, 'M', 700)
pips = ''.join(f'<circle cx="{880+x}" cy="{86+y}" r="12" fill="{RED}"/>' for x, y in ((-36, -36), (36, 36), (0, 0), (36, -36), (-36, 36)))
dice = f'<g transform="rotate(-8 880 86)"><rect x="810" y="16" width="140" height="140" rx="22" fill="#fff" stroke="{INK}" stroke-width="5"/>{pips}</g>'
card = (f'<rect x="0" y="0" width="1000" height="740" rx="10" fill="#FFFEF9" stroke="#E2DACB" stroke-width="2"/>'
        + ''.join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}" stroke="{RULE}" stroke-width="2"/>' for y in range(160, 740, 86))
        + f'<line x1="0" y1="118" x2="1000" y2="118" stroke="#E8A3A0" stroke-width="3"/>'
        + T(70, 90, 'Monday is ____', 56, INK, 'K', 700) + dice + bars
        + TAG(70, 712, 'ILLUSTRATION · NOT REAL OUTPUT'))
page(8, f'''
<div style="left:72px;right:72px;top:112px">{chip('Act 2 · inside the model · Ch 13 Probability')}{H1('Same question, new answer. Here’s why.', 'margin-top:22px;font-size:68px')}</div>
<svg data-art style="left:40px;top:330px;transform:rotate(-.8deg)" width="1000" height="740">{card}</svg>
<div style="left:72px;right:72px;top:1096px">{rows('Chance, from 0 to 100%.', 'f gives the chances; weighted dice picks the word.', 'Weather app: “70% rain.”')}</div>
{nxt('your AI maths map', 'left:72px;bottom:30px')}''')

# ---------------- 9 cheat sheet (the one screenshot slide) ----------------
acts = [('ACT 1 · HOW AI LEARNS', [('1', 'Functions', 'words in, chances out', 'pincode → city'),
                                   ('5', 'Derivatives', 'which way to nudge', 'speedometer'),
                                   ('5', 'Chain rule', 'backpropagation', 'petrol → sabzi'),
                                   ('6', 'Maxima & minima', 'training downhill', 'shower knob')]),
        ('ACT 2 · INSIDE THE MODEL', [('10', 'Vectors', 'words as arrows', 'wagon wheel'),
                                  ('3', 'Matrices', 'the model’s numbers', 'photo filters'),
                                  ('13', 'Probability', 'picking the next word', 'rain forecast')])]
tbl = ''
for act, rs in acts:
    tbl += f'<tr><td colspan="4" style="font-family:M;font-weight:700;font-size:22px;letter-spacing:2px;color:{RED};padding:22px 0 6px">{act}</td></tr>'
    tbl += ''.join(f'<tr style="border-bottom:2px solid {RULE}"><td style="font-family:M;font-weight:700;color:{RED};font-size:23px;padding:19px 0;width:84px">Ch {c}</td>'
                   f'<td style="font-family:S;font-weight:600;font-size:32px;width:290px">{n}</td><td style="font-size:25px;color:{PEN};font-weight:500">{a}</td><td style="font-size:25px;color:{GREY};font-weight:500;text-align:right">{l}</td></tr>' for c, n, a, l in rs)
page(9, f'''
<div style="left:72px;right:72px;top:112px">
 <div data-role="chrome" style="font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">SCREENSHOT THIS</div>
 {H1('Your AI maths map', 'font-size:70px;margin-top:10px')}
 <div data-art data-role="screenshot">
 <table style="width:100%;border-collapse:collapse;margin-top:14px"><tr style="border-bottom:3px solid {INK}"><th></th><th style="text-align:left;font-family:M;font-size:22px;color:{GREY};padding-bottom:10px">CONCEPT</th><th style="text-align:left;font-family:M;font-size:22px;color:{GREY}">IN AI</th><th style="text-align:right;font-family:M;font-size:22px;color:{GREY}">IN LIFE</th></tr>{tbl}</table>
 <div style="margin-top:28px;background:{HL};border-radius:16px;padding:22px 28px;transform:rotate(-.6deg)">
  <div style="font-family:K;font-weight:700;font-size:38px;line-height:1.15">Enough to understand AI. Building it needs more: linear algebra, statistics, code.</div></div>
 </div>
</div>
<div data-role="body" style="left:72px;right:72px;top:1110px;font-family:K;font-weight:700;font-size:36px;color:{RED}">Which chapter did you hate? Comment its number 👇</div>
<div style="left:72px;right:72px;bottom:40px;display:flex;justify-content:space-between;font-family:M;font-weight:700;font-size:24px"><span data-role="chrome" style="color:{INK}">@thinksafari</span><span data-role="chrome" style="color:{RED}">next: your report card →</span></div>''')

# ---------------- 10 closer: report card; FOLLOW promises part 2 only (no dated or specific topic) ----------------
page(10, f'''
<div data-art style="left:60px;right:60px;top:136px;height:850px;background:#FFFDF6;border:3px solid {INK};border-radius:6px;padding:46px 56px 56px;box-shadow:0 20px 40px -26px rgba(0,0,0,.5);display:flex;flex-direction:column">
 <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px double {INK};padding-bottom:14px">
  <div data-role="art-label" style="font-family:S;font-weight:600;font-size:56px">Report Card</div><div data-role="art-label" style="font-family:M;font-size:24px;color:{GREY}">CLASS XII <span data-role="credit">· ILLUSTRATION</span></div></div>
 <div style="display:flex;justify-content:space-between;font-family:M;font-size:26px;margin-top:30px;color:{GREY}"><span data-role="art-label">SUBJECT</span><span data-role="art-label">GRADE</span></div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px"><span data-role="art-label" style="font-family:S;font-weight:600;font-size:50px">Mathematics</span><span data-role="art-label" style="font-family:K;font-weight:700;font-size:96px;color:{RED};line-height:1">A+</span></div>
 <div data-role="art-label" style="font-family:M;font-size:26px;margin-top:54px;color:{GREY}">TEACHER’S REMARK</div>
 <div class="bal" data-role="body" style="font-family:K;font-weight:700;font-size:64px;line-height:1.15;color:{PEN};margin-top:8px">“You will use this one day.”</div>
 <div data-role="closer" style="font-family:SI;font-style:italic;font-size:46px;line-height:1.22;margin-top:auto;max-width:640px">Your maths teacher was right.<br>It just took ChatGPT to prove it.</div>
</div>
<div data-stamp data-role="art-label" class="stamp" style="left:786px;top:758px;width:184px;height:184px"><span style="font-size:22px;letter-spacing:1px">CHECKED</span><span style="font-size:44px;line-height:1.05">7/7</span><span style="font-size:22px;letter-spacing:1px">IDEAS</span></div>
<div style="left:60px;right:60px;top:1046px;display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:18px">
 <div style="background:{INK};color:#fff;border-radius:20px;padding:22px 16px;text-align:center"><div data-role="closer" style="font-family:M;font-weight:700;font-size:34px">SAVE</div><div data-role="closer" style="font-size:25px;margin-top:6px;color:#CFC8B8">your AI <span style="white-space:nowrap">maths map</span></div></div>
 <div style="background:{RED};color:#fff;border-radius:20px;padding:22px 14px;text-align:center"><div data-role="closer" style="font-family:M;font-weight:700;font-size:34px">SHARE</div><div data-role="closer" style="font-size:25px;margin-top:6px;color:#FFD9D4">to your friend who asked <span style="white-space:nowrap">“maths kab kaam aayega?”</span></div></div>
 <div style="background:{PEN};color:#fff;border-radius:20px;padding:22px 16px;text-align:center"><div data-role="closer" style="font-family:M;font-weight:700;font-size:34px">FOLLOW</div><div data-role="closer" style="font-size:25px;margin-top:6px;color:#C9D4F5">for <span style="white-space:nowrap">part 2 of</span><br><span style="white-space:nowrap">The maths</span> <span style="white-space:nowrap">behind AI</span></div></div>
</div>''')

# ---------------- write, render, gates ----------------
html_dir = K.write(OUT, S, css=CSS, panorama=False)
open(os.path.join(OUT, 'credits.txt'), 'w').write(K.credits_text() + '\n')
print('pixels s7:', vals[:2], '→', [2 * P0, 2 * P1])
K.alt_text([
    'A school maths textbook contents page with chapters 1 to 13; the chapter titles are scribbled out and chapters 1, 3, 5, 6, 10 and 13 are circled in red, under the headline "You can understand ChatGPT with Class 12 maths."',
    'A function machine labelled f: the PIN code 110001 goes in and New Delhi comes out; "The cat sat on the" goes in and "mat" 62% comes out (illustration).',
    'A distance-time curve with a dashed tangent line and a small nudge triangle, next to a photo of a Royal Enfield Classic speedometer with the road ahead.',
    'Plot twist on a red slide: photos of a petrol pump, a lorry and baskets of vegetables linked by arrows ×0.5 and ×0.2, the sum 0.5 × 0.2 = 0.1, a dashed arrow marked "backprop: chain run backwards", and a photo of Geoffrey Hinton.',
    'A sunset valley drawn as an error landscape: dots step downhill to a yellow flag marked "lowest".',
    'Graph paper with word arrows: happy and joyful point almost the same way, car and pizza point elsewhere; a cricket wagon wheel sits in the corner.',
    'A photo of a brass chai pot, a small square of it zoomed into a grid of real pixel brightness numbers, and those numbers multiplied by a 2×2 filter to get brighter numbers.',
    'An index card reading "Monday is ____" with bars for possible next words (hard 36%, here 24%, back 16% and more; illustration) and a red die.',
    'A table titled "Your AI maths map": seven NCERT chapters, where each sits inside AI, and an everyday example for each.',
    'A Class XII report card with grade A+ and the teacher\'s remark "You will use this one day.", above Save, Share and Follow buttons.'], OUT)
if '--no-render' not in sys.argv:
    K.render(html_dir, OUT, PREFIX, N, panorama=False)
    sys.exit(0 if K.gates(OUT, N) else 1)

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
    WORDS[n] = sum(len(w.split()) for w in words)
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

# ---------------- 1 cover: brown-paper school notebook ----------------
label = (f'<div style="position:absolute;left:150px;top:150px;width:520px;background:#FFFDF6;border-radius:14px;padding:26px 34px;box-shadow:0 8px 20px -10px rgba(0,0,0,.4);transform:rotate(-2deg)">'
         f'<div style="font-family:M;font-size:22px;color:{GREY};letter-spacing:2px">NAME</div><div style="border-bottom:3px solid {INK};height:46px;font-family:K;font-weight:700;font-size:40px;color:{PEN}">you</div>'
         f'<div style="font-family:M;font-size:22px;color:{GREY};letter-spacing:2px;margin-top:18px">SUBJECT</div><div style="border-bottom:3px solid {INK};height:46px;font-family:K;font-weight:700;font-size:40px;color:{PEN}">Maths, Class XII</div></div>')
doodles = (f'<svg style="position:absolute;left:0;top:0" width="1080" height="640">'
           f'<g font-family="K" font-weight="700" fill="none" stroke="#FFFDF6" stroke-width="4" opacity=".9">'
           f'<path d="M760 150 h220 a24 24 0 0 1 24 24 v90 a24 24 0 0 1 -24 24 h-160 l-40 34 v-34 h-20 a24 24 0 0 1 -24 -24 v-90 a24 24 0 0 1 24 -24z"/>'
           f'<path d="M120 470 Q 260 380 400 470 T 680 470" /><circle cx="400" cy="470" r="10" fill="#FFFDF6"/>'
           f'<path d="M760 420 l90 -70 M760 420 l110 10" /><path d="M836 352 l14 -2 -6 14 M858 424 l12 6 -12 6"/></g>'
           + T(870, 225, 'f(x)', 40, '#FFFDF6', 'K') + T(800, 262, 'next word?', 26, '#FFFDF6', 'K', 700) + T(110, 560, 'y = min(error)', 34, '#FFFDF6', 'K') + '</svg>')
page(1, f'''
<div style="position:absolute;left:72px;right:72px;top:118px">
 <div style="font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">7 NCERT CHAPTERS · 1 NOBEL WINNER</div>
 <h1 style="font-size:98px;line-height:.96;letter-spacing:-3px;margin-top:22px">You studied ChatGPT’s maths <span style="font-family:SI;font-style:italic;color:{RED}">in Class 12.</span></h1>
 <div style="font-size:36px;margin-top:22px;font-weight:500">Nobody told you what it was for.</div>
</div>
<div data-art style="position:absolute;left:0;right:0;top:620px;bottom:0;background:{KRAFT};background-image:repeating-linear-gradient(45deg,rgba(0,0,0,.03) 0 6px,transparent 6px 12px)">
 {doodles}{label}
 <div style="position:absolute;left:72px;bottom:56px;font-family:M;font-weight:700;font-size:26px;color:#FFFDF6;letter-spacing:1px">SWIPE: CHAPTER 1 →</div>
</div>''', words=['7 NCERT CHAPTERS · 1 NOBEL WINNER', 'You studied ChatGPT’s maths in Class 12.', 'Nobody told you what it was for.', 'SWIPE: CHAPTER 1'])

# ---------------- 2 functions: ruled page, a machine ----------------
def lane(y, inp, out, sub_in, sub_out, hl):
    return (f'<rect x="60" y="{y}" width="330" height="190" rx="18" fill="#FFFDF6" stroke="{INK}" stroke-width="4"/>'
            + T(225, y + 92, inp, 40, PEN, 'K', 700, 'middle') + T(225, y + 146, sub_in, 24, GREY, 'M', 500, 'middle')
            + f'<path d="M396 {y+95} H446" stroke="{INK}" stroke-width="6"/><path d="M434 {y+80} L454 {y+95} L434 {y+110}" fill="none" stroke="{INK}" stroke-width="6"/>'
            + f'<path d="M628 {y+95} H680" stroke="{INK}" stroke-width="6"/><path d="M668 {y+80} L688 {y+95} L668 {y+110}" fill="none" stroke="{INK}" stroke-width="6"/>'
            + f'<rect x="694" y="{y}" width="326" height="190" rx="18" fill="{hl}" stroke="{INK}" stroke-width="4"/>'
            + T(857, y + 92, out, 40, INK, 'K', 700, 'middle') + T(857, y + 146, sub_out, 24, INK, 'M', 500, 'middle'))
mach = (f'<rect x="0" y="0" width="1080" height="700" fill="#E9EFF7"/>' + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="700" stroke="#D6E0EC" stroke-width="1.5"/>' for x in range(0, 1081, 36)) + ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#D6E0EC" stroke-width="1.5"/>' for y in range(0, 701, 36))
        + f'<rect x="462" y="50" width="156" height="600" rx="26" fill="{PEN}"/>'
        + T(540, 400, 'f', 150, '#fff', 'SI', 500, 'middle').replace('font-weight:500', 'font-weight:500;font-style:italic')
        + ''.join(f'<circle cx="540" cy="{y}" r="10" fill="{HL}"/>' for y in (100, 600))
        + lane(80, '110001', 'New Delhi', 'a pincode', 'one city', HL)
        + T(540, 684, 'ILLUSTRATION · NOT REAL OUTPUT', 21, GREY, 'M', 700, 'middle').replace('<text ', '<text data-cap ') + lane(430, '“The cat sat on the”', '“mat” 62%', 'your words', 'next‑word chances', '#BFE3C6').replace('font-size:40px" fill="#1F3A8A" >“The', 'font-size:30px" fill="#1F3A8A" >“The'))
page(2, f'''
{ruled(130)}
<div style="position:absolute;left:96px;right:72px;top:118px"><span class="ch">Ch 1 · Relations &amp; Functions</span><h1 style="margin-top:16px">Functions</h1></div>
<svg data-art style="position:absolute;left:0;top:290px" width="1080" height="700">{mach}</svg>
<div style="position:absolute;left:96px;right:72px;top:1012px">{rows('Something goes in, exactly one answer comes out.', 'ChatGPT is one giant function: your words in, next‑word chances out.', 'Type a pincode, get one city.')}
<div class="next" style="margin-top:18px">next: words as arrows →</div></div>''',
     words=['Functions', 'Something goes in, exactly one answer comes out.', 'ChatGPT is one giant function: your words in, next-word chances out.', 'Type a pincode, get one city.', 'next: words as arrows'])

# ---------------- 3 vectors: graph paper, arrows ----------------
ox, oy = 330, 520
def arrow(ang, ln, word, col, w=7, lx=0, ly=0):
    a = math.radians(ang); x, y = ox + ln * math.cos(a), oy - ln * math.sin(a)
    hx, hy = math.cos(a), -math.sin(a)
    head = f'<path d="M{x} {y} L{x - 26*hx + 13*hy} {y - 26*hy - 13*hx} L{x - 26*hx - 13*hy} {y - 26*hy + 13*hx}z" fill="{col}"/>'
    return f'<line x1="{ox}" y1="{oy}" x2="{x - 12*hx}" y2="{y - 12*hy}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' + head + T(x + lx, y + ly, word, 38, col, 'K', 700)
grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="720" stroke="{GRAPH}" stroke-width="{3 if x % 200 == 0 else 1.5}"/>' for x in range(0, 1081, 40)) \
     + ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="{GRAPH}" stroke-width="{3 if y % 200 == 0 else 1.5}"/>' for y in range(0, 721, 40))
vec = (f'<rect width="1080" height="720" fill="#FBFCFE"/>' + grid
       + f'<path d="M{ox+170} {oy - 170*math.tan(math.radians(0))} A170 170 0 0 0 {ox + 170*math.cos(math.radians(38))} {oy - 170*math.sin(math.radians(38))}" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 6" opacity="0"/>'
       + f'<path d="M{ox + 230*math.cos(math.radians(42))} {oy - 230*math.sin(math.radians(42))} A230 230 0 0 0 {ox + 230*math.cos(math.radians(52))} {oy - 230*math.sin(math.radians(52))}" fill="none" stroke="{RED}" stroke-width="4"/>'
       + T(560, 440, 'tiny angle = similar', 30, RED, 'K') + f'<path d="M600 410 Q 560 370 {ox + 236*math.cos(math.radians(47)) + 6} {oy - 236*math.sin(math.radians(47)) + 8}" fill="none" stroke="{RED}" stroke-width="3"/>'
       + arrow(52, 470, 'happy', PEN, 8, 10, -6) + arrow(42, 500, 'joyful', PEN, 8, 14, 10)
       + arrow(200, 220, 'sad', GREY, 6, -30, 56) + arrow(-18, 500, 'pizza', '#2E7D4F', 6, -90, -44)
       + f'<circle cx="{ox}" cy="{oy}" r="9" fill="{INK}"/>'
       + f'<rect x="72" y="660" width="660" height="40" rx="8" fill="#EEF2F7"/>' + T(86, 688, 'ILLUSTRATION · 2D. GPT‑3 USED 12,288 DIRECTIONS', 21, GREY, 'M', 700))
page(3, f'''
<div style="position:absolute;left:72px;right:72px;top:112px"><span class="ch">Ch 10 · Vector Algebra</span><h1 style="margin-top:16px">Vectors</h1></div>
<svg data-art style="position:absolute;left:0;top:262px" width="1080" height="720">{vec}</svg>
<div style="position:absolute;left:72px;right:72px;top:1004px">{rows('Numbers that point in a direction.', 'Each word becomes one. Similar meanings point the same way.', 'Apps recommend songs that point where your taste points.')}
<div class="next" style="margin-top:16px">next: grids of numbers →</div></div>''',
     words=['Vectors', 'Numbers that point in a direction.', 'Each word becomes one. Similar meanings point the same way.', 'Apps recommend songs that point where your taste points.', 'next: grids of numbers'])

# ---------------- 4 matrices: a real photo is a grid ----------------
im = Image.open(D + '/assets/chai.jpg').convert('L')
cx0, cy0, cw, chh = 560, 150, 160, 120   # crop on the steel teapot
crop = im.crop((cx0, cy0, cx0 + cw, cy0 + chh)).resize((6, 5), Image.BILINEAR)
vals = list(crop.getdata())
cells = ''
for i, v in enumerate(vals):
    r, c = divmod(i, 6)
    x, y = 448 + c * 92, 20 + r * 92
    cells += f'<rect x="{x}" y="{y}" width="88" height="88" rx="6" fill="rgb({v},{v},{v})"/>' + T(x + 44, y + 56, str(v), 30, '#fff' if v < 128 else INK, 'M', 700, 'middle')
# photo is 1024x683; shown at 430x287 at (40, 60) inside svg -> crop box mapped
sx, sy, sc = 0, 60, 420 / 1024
bx, by, bw, bh = sx + cx0 * sc, sy + cy0 * sc, cw * sc, chh * sc
mat = (f'<image href="{CHAI}" x="{sx}" y="{sy}" width="420" height="{683*sc}" preserveAspectRatio="none"/>'
       f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="{HL}" stroke-width="5"/>'
       f'<line x1="{bx+bw}" y1="{by}" x2="448" y2="20" stroke="{HL}" stroke-width="3"/><line x1="{bx+bw}" y1="{by+bh}" x2="448" y2="480" stroke="{HL}" stroke-width="3"/>'
       + cells
       + T(84, 400, 'zoom in: every pixel', 30, '#E9E4D8', 'K') + T(84, 440, 'is a number (0–255)', 30, '#E9E4D8', 'K')
       + f'<rect x="0" y="540" width="1080" height="180" fill="#2A2A2E"/>'
       + T(540, 615, '[ words ] × [ grid ] × [ grid ] …', 40, HL, 'M', 700, 'middle') + T(540, 670, 'thousands of times → the next word', 28, '#B9B4A8', 'M', 500, 'middle'))
page(4, f'''
<div style="position:absolute;left:72px;right:72px;top:112px;color:#fff"><span class="ch" style="color:{HL};border-color:{HL}">Ch 3 · Matrices</span><h1 style="margin-top:16px">Matrices</h1></div>
<svg data-art style="position:absolute;left:0;top:262px" width="1080" height="720">{mat}</svg>
<div style="position:absolute;left:72px;right:72px;top:1004px">{rows('A grid of numbers that transforms lists.', 'Llama 2 70B is 70 billion numbers in grids.', 'Photos are grids; filters are grid maths.', '#F1ECE0', HL)}
<div class="next" style="margin-top:16px;color:{HL}">next: why answers change →</div></div>
<div class="cred" style="color:#8E8A80">{CC}</div>''', bg='#17171A', fg='#8E8A80', grain=False,
     words=['Matrices', 'A grid of numbers that transforms lists.', 'Llama 2 70B is 70 billion numbers in grids.', 'Photos are grids; filters are grid maths.', 'next: why answers change'])

# ---------------- 5 probability: index card, highlighter bars ----------------
opts = [('hot', 38), ('life', 24), ('love', 17), ('ready', 11), ('cold', 6)]
bars = ''
for i, (w_, p) in enumerate(opts):
    y = 190 + i * 84
    bars += T(92, y + 46, w_, 44, PEN, 'K', 700) + f'<path d="M260 {y+10} h{p*17} l6 52 h-{p*17} z" fill="{HL if i else "#F5A524"}" opacity=".9"/>' + T(276 + p * 17, y + 48, f'{p}%', 34, INK, 'M', 700)
dice = ''.join(f'<rect x="{800+dx}" y="{120+dy}" width="150" height="150" rx="24" fill="#fff" stroke="{INK}" stroke-width="5" transform="rotate({r} {875+dx} {195+dy})"/>' for dx, dy, r in ((60, -90, -8),))
pips = ''.join(f'<circle cx="{935+x}" cy="{105+y}" r="13" fill="{RED}" transform="rotate(-8 935 105)"/>' for x, y in ((-40, -40), (40, 40), (0, 0), (40, -40), (-40, 40)))
prob = (f'<rect x="20" y="20" width="1040" height="680" rx="10" fill="#FFFEF9" stroke="#E2DACB" stroke-width="2"/>'
        + ''.join(f'<line x1="20" y1="{y}" x2="1060" y2="{y}" stroke="{RULE}" stroke-width="2"/>' for y in range(160, 700, 84))
        + f'<line x1="20" y1="118" x2="1060" y2="118" stroke="#E8A3A0" stroke-width="3"/>'
        + T(92, 92, 'Chai is ____', 56, INK, 'K', 700) + dice + pips + bars
        + T(92, 670, 'ILLUSTRATION · NOT REAL OUTPUT', 22, GREY, 'M', 700))
page(5, f'''
<div style="position:absolute;left:72px;right:72px;top:112px"><span class="ch">Ch 13 · Probability</span><h1 style="margin-top:16px">Probability</h1></div>
<svg data-art style="position:absolute;left:0;top:262px;transform:rotate(-1deg)" width="1080" height="720">{prob}</svg>
<div style="position:absolute;left:72px;right:72px;top:1004px">{rows('How likely something is, from 0 to 1.', 'ChatGPT samples the next word from chances, so answers vary.', 'Rain forecasts. Spam filters (Bayes’ theorem).')}
<div class="next" style="margin-top:16px">next: your speedometer →</div></div>''',
     words=['Probability', 'How likely something is, from 0 to 1.', 'ChatGPT samples the next word from chances, so answers vary.', 'Rain forecasts. Spam filters (Bayes’ theorem).', 'next: your speedometer'])

# ---------------- 6 derivatives: night dashboard speedometer ----------------
CX, CY, R = 540, 400, 330
ticks = ''
for k in range(0, 13):
    a = math.radians(210 - k * 20)
    x1, y1 = CX + (R - 10) * math.cos(a), CY - (R - 10) * math.sin(a)
    x2, y2 = CX + (R - 52) * math.cos(a), CY - (R - 52) * math.sin(a)
    ticks += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#E6E9F0" stroke-width="7" stroke-linecap="round"/>'
    tx, ty = CX + (R - 100) * math.cos(a), CY - (R - 100) * math.sin(a) + 14
    ticks += T(tx, ty, str(k * 20), 30, '#AEB6C8', 'M', 700, 'middle')
na = math.radians(210 - 60 / 20 * 20)
nx, ny = CX + (R - 150) * math.cos(na), CY - (R - 150) * math.sin(na)
arc = f'<path d="M{CX + R*math.cos(math.radians(210))} {CY - R*math.sin(math.radians(210))} A{R} {R} 0 1 1 {CX + R*math.cos(math.radians(-30))} {CY - R*math.sin(math.radians(-30))}" fill="none" stroke="#3B4A6B" stroke-width="18" stroke-linecap="round"/>'
speedo = (f'<rect x="0" y="0" width="1080" height="760" fill="#0A1120"/><circle cx="{CX}" cy="{CY}" r="{R+26}" fill="#121C30"/>' + arc + ticks
          + f'<line x1="{CX}" y1="{CY}" x2="{nx}" y2="{ny}" stroke="#FF5A4E" stroke-width="12" stroke-linecap="round"/><circle cx="{CX}" cy="{CY}" r="30" fill="#FF5A4E"/>'
          + T(CX, CY + 140, '60 km/h', 64, '#fff', 'M', 700, 'middle')
          + T(CX, 728, 'change in distance ÷ change in time', 26, '#AEB6C8', 'M', 500, 'middle'))
page(6, f'''
<div style="position:absolute;left:72px;right:72px;top:112px;color:#fff"><span class="ch" style="color:#FFB4A8;border-color:#FFB4A8">Ch 5 · Continuity &amp; Differentiability</span><h1 style="margin-top:16px">Derivatives</h1></div>
<svg data-art style="position:absolute;left:0;top:262px" width="1080" height="760">{speedo}</svg>
<div style="position:absolute;left:72px;right:72px;top:1046px;color:#fff">{rows('How much the output changes when you nudge the input.', 'Nudge one number: does the error rise or fall?', 'Your speedometer.', '#EEF1F7', '#FFB4A8')}
<div class="next" style="margin-top:16px;color:#FFB4A8">next: rolling downhill →</div></div>''', bg=NAVY, fg='#7F8BA6', grain=False,
     words=['Derivatives', 'How much the output changes when you nudge the input.', 'Nudge one number: does the error rise or fall?', 'Your speedometer.', 'next: rolling downhill'])

# ---------------- 7 maxima & minima: dusk landscape, a ball rolling down ----------------
def E(x): return 0.24 * ((x - 720) / 360) ** 2 + 0.07 * math.sin(x / 55) + 0.1
def f(x): return 650 - 470 * E(x)
pts = [(x, f(x)) for x in range(0, 1081, 10)]
land = 'M0 720 ' + ' '.join(f'L{x} {y:.1f}' for x, y in pts) + ' L1080 720 Z'
steps = [150, 250, 340, 420, 500, 570, 630, 680]
balls = ''.join(f'<circle cx="{x}" cy="{f(x) - 26:.1f}" r="{12 if i < len(steps)-1 else 24}" fill="{"#fff" if i < len(steps)-1 else HL}" opacity="{.35 + .08*i if i < len(steps)-1 else 1}"/>' for i, x in enumerate(steps))
lowx = max(range(500, 1000), key=f)
mm = (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F2A65A"/><stop offset="1" stop-color="#E86A5B"/></linearGradient></defs>'
      f'<rect width="1080" height="720" fill="url(#sky)"/><circle cx="880" cy="140" r="70" fill="#FFE3A3"/>'
      f'<path d="{land}" fill="#3B2A4A"/>' + balls
      + f'<line x1="{lowx}" y1="{f(lowx) - 60:.0f}" x2="{lowx}" y2="{f(lowx) - 150:.0f}" stroke="#3B2A4A" stroke-width="4"/><path d="M{lowx} {f(lowx) - 150:.0f} h56 l-14 18 l14 18 h-56z" fill="{HL}"/>'
      + T(lowx, f(lowx) - 172, 'low error', 38, '#3B2A4A', 'K', 700, 'middle')
      + T(100, 120, 'height = error', 34, '#3B2A4A', 'K', 700)
      + T(540, 700, 'each dot: one small step downhill', 26, '#E9DDEB', 'M', 500, 'middle'))
page(7, f'''
<div style="position:absolute;left:72px;right:72px;top:112px"><span class="ch">Ch 6 · Application of Derivatives</span><h1 style="margin-top:16px">Maxima &amp; minima</h1></div>
<svg data-art style="position:absolute;left:0;top:264px" width="1080" height="720">{mm}</svg>
<div style="position:absolute;left:72px;right:72px;top:1006px">{rows('Finding the lowest (or highest) point.', 'Training = stepping downhill to a low error.', 'NCERT asks: which price gives maximum profit? Same maths.')}
<div class="next" style="margin-top:16px">next: the plot twist →</div></div>''',
     words=['Maxima & minima', 'Finding the lowest (or highest) point.', 'Training = stepping downhill to a low error.', 'NCERT asks: which price gives maximum profit? Same maths.', 'next: the plot twist'])

# ---------------- 8 PLOT TWIST: chain rule ----------------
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
up = lambda x, y: f'<path d="M{x} {y+40} V{y} M{x-16} {y+16} L{x} {y} L{x+16} {y+16}" stroke="{HL}" stroke-width="7" fill="none" stroke-linecap="round"/>'
chain = (f'<rect x="0" y="0" width="1080" height="700" fill="#3F0E0B"/>'
         + pump(110, 40) + up(170, 262) + T(170, 345, 'petrol', 32, '#F1ECE0', 'K', 700, 'middle')
         + T(340, 170, '×', 90, HL, 'I', 700, 'middle')
         + truck(400, 50) + up(530, 262) + T(530, 345, 'truck fare', 32, '#F1ECE0', 'K', 700, 'middle')
         + T(740, 170, '×', 90, HL, 'I', 700, 'middle')
         + sabzi(800, 40) + up(900, 262) + T(900, 345, 'sabzi', 32, '#F1ECE0', 'K', 700, 'middle')
         + f'<path d="M900 380 C 900 450, 170 400, 170 468" fill="none" stroke="#FF8A7A" stroke-width="6" stroke-dasharray="14 10"/>'
         + f'<path d="M154 452 L170 476 L186 452" fill="none" stroke="#FF8A7A" stroke-width="6"/>'
         + T(540, 530, 'AI runs it backwards:', 30, '#FFB4A8', 'M', 700, 'middle')
         + T(540, 572, 'blame flows to every layer.', 30, '#FFB4A8', 'M', 700, 'middle')
         + T(540, 650, 'IN AI · BACKPROPAGATION', 22, '#C9958C', 'M', 700, 'middle'))
page(8, f'''
<div style="position:absolute;left:72px;right:72px;top:108px;color:#fff"><span class="ch" style="color:{HL};border-color:{HL}">Ch 5 · Continuity &amp; Differentiability</span>
 <h1 style="font-size:72px;margin-top:16px">AI’s 1986 breakthrough? <span style="font-family:SI;font-style:italic;color:{HL}">The chain rule.</span></h1></div>
<svg data-art style="position:absolute;left:0;top:330px" width="1080" height="700">{chain}</svg>
<div style="position:absolute;left:72px;right:72px;top:1048px;display:flex;gap:28px;align-items:center;color:#fff">
 <img data-art src="{HINTON}" style="width:190px;height:190px;border-radius:50%;object-fit:cover;object-position:40% 25%;border:4px solid {HL};flex:none">
 <div style="flex:1">{rows('Effects pass along a chain: multiply them.', '', '', '#F7EDEA', HL)}
 <div style="font-size:25px;color:#E6C9C3;margin-top:12px"><b style="color:#fff">Rumelhart, Hinton, Williams</b> · Nature · 1986</div>
 <div class="next" style="margin-top:8px;color:{HL}">next: cheat sheet →</div></div></div>
<div class="cred" style="color:#B98D86">{HC}</div>''', bg='#5A1712', fg='#C9958C', grain=False,
     words=['AI’s 1986 breakthrough? The chain rule.', 'Effects pass along a chain: multiply them.', 'AI runs it backwards: blame flows to every layer.', 'Rumelhart, Hinton, Williams Nature 1986', 'next: cheat sheet'])

# ---------------- 9 cheat sheet (screenshot slide) ----------------
sheet = [('1', 'Functions', 'words in, chances out', 'pincode → city'),
         ('10', 'Vectors', 'words as arrows', 'song recommendations'),
         ('3', 'Matrices', 'the model’s numbers', 'photo filters'),
         ('13', 'Probability', 'picking the next word', 'rain forecast, spam'),
         ('5', 'Derivatives', 'which way is better?', 'speedometer'),
         ('6', 'Maxima & minima', 'training to low error', 'max‑profit price'),
         ('5', 'Chain rule', 'backpropagation', 'petrol → sabzi')]
tbl = ''.join(f'<tr style="border-bottom:2px solid {RULE}"><td style="font-family:M;font-weight:700;color:{RED};font-size:23px;padding:26px 0;width:84px">Ch {c}</td>'
              f'<td style="font-family:S;font-weight:600;font-size:32px;width:300px">{n}</td><td style="font-size:25px;color:{PEN};font-weight:500">{a}</td><td style="font-size:25px;color:{GREY};font-weight:500;text-align:right">{l}</td></tr>' for c, n, a, l in sheet)
page(9, f'''
<div style="position:absolute;left:72px;right:72px;top:112px">
 <div style="font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}">SCREENSHOT THIS</div>
 <h1 style="font-size:70px;margin-top:10px">Your AI maths map</h1>
 <div data-art>
 <table style="width:100%;border-collapse:collapse;margin-top:22px"><tr style="border-bottom:3px solid {INK}"><th></th><th style="text-align:left;font-family:M;font-size:22px;color:{GREY};padding-bottom:10px">CONCEPT</th><th style="text-align:left;font-family:M;font-size:22px;color:{GREY}">IN AI</th><th style="text-align:right;font-family:M;font-size:22px;color:{GREY}">IN LIFE</th></tr>{tbl}</table>
 <div style="margin-top:30px;background:{HL};border-radius:16px;padding:22px 28px;transform:rotate(-.6deg)">
  <div style="font-family:K;font-weight:700;font-size:38px;line-height:1.15">Enough to understand AI. Building it needs more: linear algebra, statistics, code.</div></div>
 </div>
</div>''', words=['SCREENSHOT THIS', 'Your AI maths map'] + [' '.join(r[1:]) for r in sheet] + ['Enough to understand AI. Building it needs more: linear algebra, statistics, code.'])

# ---------------- 10 closer: report card ----------------
page(10, f'''
<div data-art style="position:absolute;left:60px;right:60px;top:120px;height:830px;background:#FFFDF6;border:3px solid {INK};border-radius:6px;padding:46px 56px 60px;display:flex;flex-direction:column;box-shadow:0 20px 40px -26px rgba(0,0,0,.5)">
 <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px double {INK};padding-bottom:14px">
  <div style="font-family:S;font-weight:600;font-size:56px">Report Card</div><div style="font-family:M;font-size:24px;color:{GREY}">CLASS XII</div></div>
 <div style="display:flex;justify-content:space-between;font-family:M;font-size:26px;margin-top:30px;color:{GREY}"><span>SUBJECT</span><span>GRADE</span></div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px"><span style="font-family:S;font-weight:600;font-size:46px">Mathematics</span><span style="font-family:K;font-weight:700;font-size:90px;color:{RED};line-height:1">A+</span></div>
 <div style="font-family:M;font-size:26px;margin-top:auto;color:{GREY}">TEACHER’S REMARK</div>
 <div class="bal" style="font-family:K;font-weight:700;font-size:62px;line-height:1.15;color:{PEN};margin-top:8px">“You will use this one day.”</div>
 <div class="bal" style="font-family:SI;font-style:italic;font-size:44px;line-height:1.22;margin-top:auto;max-width:640px">Your maths teacher was right.<br>It just took ChatGPT to prove it.</div>
</div>
<div data-stamp class="stamp" style="left:790px;top:740px;width:150px;height:150px"><span style="font-size:15px;letter-spacing:1px">CHECKED</span><span style="font-size:40px;line-height:1">7/7</span><span style="font-size:14px;letter-spacing:1px">CHAPTERS</span></div>
<div style="position:absolute;left:60px;right:60px;top:1000px;display:flex;gap:18px">
 <div style="flex:1;background:{INK};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">SAVE</div><div style="font-size:25px;margin-top:6px;color:#CFC8B8">your AI maths map</div></div>
 <div style="flex:1;background:{RED};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">SHARE</div><div style="font-size:25px;margin-top:6px;color:#FFD9D4">to your <span style="white-space:nowrap">“maths kab kaam</span> <span style="white-space:nowrap">aayega?” friend</span></div></div>
 <div style="flex:1;background:{PEN};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">FOLLOW</div><div style="font-size:25px;margin-top:6px;color:#C9D4F5">next: <span style="white-space:nowrap">king − man +</span> <span style="white-space:nowrap">woman = ?</span></div></div>
</div>''', words=['Report Card', 'Mathematics', 'TEACHER’S REMARK', '“You will use this one day.”', 'Your maths teacher was right. It just took ChatGPT to prove it.',
                   'SAVE your AI maths map', 'SHARE to your “maths kab kaam aayega?” friend', 'FOLLOW next: king man woman ?'])

print('words:', WORDS)

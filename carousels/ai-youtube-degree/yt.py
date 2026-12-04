import os, html
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules'
OUT = D + '/yt'; os.makedirs(OUT, exist_ok=True)
N = 10
PAPER, INK, NAVY, RED, GOLD, MUTE = '#F3EDE0', '#1A1712', '#16233F', '#C8322B', '#B8892E', '#6E665A'
CHALK = '#1E3B2F'
import base64
KP = 'data:image/png;base64,' + base64.b64encode(open(D + '/yt_assets/karpathy.png', 'rb').read()).decode()
KPC = 'Photo of Karpathy: Gladwin Analytics, CC BY 3.0, via Wikimedia Commons'
def kimg(size, border='#fff'):
    return f'<img src="{KP}" style="width:{size}px;height:{size}px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:4px solid {border};flex:none">'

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
h1,h2,.bal{{text-wrap:balance}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.16;pointer-events:none}}
.top{{position:absolute;left:72px;right:72px;top:52px;display:flex;justify-content:space-between;font-family:M;font-size:22px;letter-spacing:1.5px}}
.rule{{position:absolute;left:72px;right:72px;top:92px;border-top:3px double}}
.sem{{font-family:M;font-weight:700;font-size:24px;letter-spacing:3px;color:{RED}}}
h1{{font-family:S;font-weight:600;font-size:64px;line-height:1.02;letter-spacing:-1.5px}}
.by{{font-size:27px;color:{MUTE}}} .by b{{font-weight:700}}
.take{{font-family:S;font-weight:500;font-size:38px;line-height:1.2;text-wrap:balance}}
.take span{{font-family:M;font-weight:700;font-size:22px;letter-spacing:2px;color:{RED};margin-right:12px;vertical-align:4px}}
.foot{{position:absolute;left:72px;right:72px;bottom:44px;font-family:M;font-size:23px;letter-spacing:1px}}
.stamp{{position:absolute;width:160px;height:160px;border-radius:50%;border:6px solid {RED};color:{RED};display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:M;font-weight:700;transform:rotate(-12deg);opacity:.92}}
.stamp:before{{content:'';position:absolute;inset:8px;border-radius:50%;border:2px dashed currentColor}}
.tag{{position:absolute;font-family:M;font-weight:700;font-size:20px;letter-spacing:2px;padding:5px 12px;border-radius:6px}}
'''
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 .35 0 0 0 0 .3 0 0 0 0 .22 0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

def page(n, inner, bg=PAPER, fg=MUTE, grain=True):
    h = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:{bg}">'
         f'<div class="top" style="color:{fg}"><span>THE FREE AI UNIVERSITY</span><span>{n:02d} / {N}</span></div>'
         f'<div class="rule" style="border-color:{fg}"></div>{inner}{GRAIN if grain else ""}</body></html>')
    open(f'{OUT}/slide-{n}.html', 'w').write(h)

def stamp(sem, x, y, col=RED, size=160):
    return (f'<div class="stamp" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;border-color:{col};color:{col}">'
            f'<span style="font-size:18px;letter-spacing:2px">FREE</span><span style="font-size:{int(size*.3)}px;line-height:1">{sem}/7</span>'
            f'<span style="font-size:14px;letter-spacing:2px">CREDITS</span></div>')

def T(x, y, s, size=30, col='#fff', fam='I', w=700, anchor='start', op=1):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" opacity="{op}" style="font-family:{fam};font-weight:{w};font-size:{size}px" fill="{col}">{s}</text>'

# ---------------- 1 cover ----------------
rows = ''.join(f'<div style="display:flex;align-items:center;gap:22px;padding:10px 0;border-bottom:2px solid #D8D0BF">'
               f'<div style="width:150px;height:84px;border-radius:10px;background:#0E0F12;position:relative;flex:none"><span style="position:absolute;right:6px;bottom:6px;background:rgba(0,0,0,.85);color:#fff;font-family:M;font-size:18px;padding:2px 6px;border-radius:4px">{d}</span>'
               f'<span style="position:absolute;left:58px;top:22px;color:{RED};font-size:32px">▶</span></div>'
               f'<div style="flex:1"><div style="height:20px;width:{w}px;background:#CFC6B3;border-radius:5px"></div><div style="height:16px;width:{w-140}px;background:#E0D9C9;border-radius:5px;margin-top:12px"></div></div>'
               f'<div style="font-family:M;font-weight:700;font-size:24px;color:{RED}">SEM {i+1}</div></div>'
               for i, (d, w) in enumerate([('7:58', 560), ('18:40', 480), ('27:14', 600), ('59:48', 520), ('≈3.5h', 440), ('≈1.5h', 580), ('1:56:20', 500)]))
page(1, f'''
<div style="position:absolute;left:72px;right:72px;top:128px">
 <div class="sem">KARPATHY · 3BLUE1BROWN · STANFORD</div>
 <h1 style="font-size:100px;line-height:.95;letter-spacing:-3px;margin-top:20px;max-width:760px">Your free AI degree is <span style="font-family:SI;font-style:italic;color:{RED}">7 YouTube videos.</span></h1>
 <div style="font-size:36px;margin-top:26px;font-weight:500">About 9 hours. Start with the 8-minute one.</div>
</div>
<div style="position:absolute;left:72px;right:72px;top:640px">{rows}</div>
<div style="position:absolute;left:72px;right:72px;top:640px;bottom:0;background:linear-gradient(transparent 30%,{PAPER} 85%)"></div>
<div class="foot" style="font-weight:700;font-size:26px;z-index:2;bottom:64px">THE 7 TITLES, ONE PER SLIDE →</div>
<div class="stamp" style="right:70px;top:150px;width:190px;height:190px"><span style="font-size:20px;letter-spacing:2px">TUITION</span><span style="font-size:58px;line-height:1">₹0</span><span style="font-size:15px;letter-spacing:2px">TO START</span></div>''')

# ---------------- 2 sem 1: big player, paper ----------------
words = [('mat', .62), ('sofa', .18), ('floor', .11), ('roof', .05), ('moon', .01)]
pw, ph = 1000, 640
nw = T(60, 120, 'The cat sat on the', 54, '#fff', 'S', 600) + '<rect x="532" y="76" width="170" height="60" rx="8" fill="none" stroke="#F2C14E" stroke-width="4" stroke-dasharray="10 8"/>'
for i, (w_, p) in enumerate(words):
    y = 200 + i * 66
    nw += T(60, y + 34, w_, 34, '#ddd', 'M', 500) + f'<rect x="230" y="{y+6}" width="{int(600*p)+8}" height="38" rx="6" fill="{"#F2C14E" if i == 0 else "#4B5563"}"/>' + T(256 + int(600 * p), y + 37, f'{int(p*100)}%', 28, '#fff', 'M', 700)
page(2, f'''
<div style="position:absolute;left:72px;right:260px;top:124px"><div class="sem">SEMESTER 1 OF 7</div>
 <h1 style="margin-top:12px">Large Language Models explained briefly</h1></div>
{stamp(1, 860, 110)}
<div style="position:absolute;left:40px;top:330px;width:{pw}px;height:{ph}px;border-radius:22px;overflow:hidden;background:#0E0F12;box-shadow:0 30px 60px -28px rgba(0,0,0,.55)">
 <svg width="{pw}" height="{ph}">{nw}</svg>
 <div class="tag" style="left:24px;bottom:84px;background:#2A2E38;color:#C9CED8">ILLUSTRATION · NOT REAL OUTPUT</div>
 <div class="tag" style="right:22px;top:22px;background:rgba(0,0,0,.8);color:#fff;font-size:28px">7:58</div>
 <div style="position:absolute;left:0;right:0;bottom:0;height:64px;display:flex;align-items:center;gap:18px;padding:0 26px;font-family:M;font-size:22px;color:#fff;background:rgba(0,0,0,.5)">▶<div style="flex:1;height:8px;border-radius:4px;background:rgba(255,255,255,.28)"><div style="width:6%;height:8px;border-radius:4px;background:{RED}"></div></div>1/7</div>
</div>
<div style="position:absolute;left:72px;right:72px;top:990px">
 <div class="by"><b style="color:{INK}">3Blue1Brown</b> · Nov 2024</div>
 <div class="take" style="margin-top:16px"><span>OUR TAKE</span>The best 8-minute “what is ChatGPT” out there.</div>
 <div style="font-family:M;font-size:23px;color:{MUTE};margin-top:14px">next: the picture that made neural nets click →</div>
</div>
<div class="foot" style="color:{RED};font-weight:700;bottom:34px">↗ send to the friend who says “AI is just autocomplete”</div>''')

# ---------------- 3 sem 2: navy full-bleed neural net ----------------
net = ''
grid = ['00111100', '01000010', '00000010', '00000100', '00001000', '00010000', '00100000', '00100000']
for r, row in enumerate(grid):
    for c, v in enumerate(row):
        net += f'<rect x="{20+c*50}" y="{160+r*50}" width="44" height="44" rx="6" fill="{"#fff" if v == "1" else "#24324F"}"/>'
layers = [(530, 8), (700, 6), (870, 10)]
pts = [[(x, 360 + (i - (n - 1) / 2) * 56) for i in range(n)] for x, n in layers]
for a, b in zip(pts, pts[1:]):
    for (x1, y1) in a:
        for (x2, y2) in b:
            net += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#7FA7FF" stroke-width="1.6" opacity=".33"/>'
for li, layer in enumerate(pts):
    for i, (x, y) in enumerate(layer):
        on = li == 2 and i == 7
        net += f'<circle cx="{x}" cy="{y}" r="16" fill="{"#F2C14E" if on else "#16233F"}" stroke="#AFC6FF" stroke-width="3.5"/>'
        if li == 2:
            net += T(x + 30, y + 10, str(i), 28, '#F2C14E' if on else '#8494B8', 'M', 700)
net += '<path d="M440 360 L490 360" stroke="#fff" stroke-width="6"/><path d="M476 346 L494 360 L476 374" fill="none" stroke="#fff" stroke-width="6"/>'
net += T(990, 700, 'it’s a 7', 30, '#F2C14E', 'S', 600, 'end')
page(3, f'''
<div style="position:absolute;left:72px;right:260px;top:124px;color:#fff"><div class="sem" style="color:#F2C14E">SEMESTER 2 OF 7</div>
 <h1 style="margin-top:12px">But what is a neural network?</h1></div>
{stamp(2, 860, 110, '#F2C14E')}
<svg style="position:absolute;left:40px;top:250px" width="1000" height="730">{net}</svg>
<div style="position:absolute;left:72px;right:72px;top:1010px;color:#fff">
 <div class="by" style="color:#AFC6FF"><b style="color:#fff">3Blue1Brown</b> · Grant Sanderson · Oct 2017 · 18:40</div>
 <div class="take" style="margin-top:16px"><span style="color:#F2C14E">OUR TAKE</span>Still the clearest picture of a neural network. No maths background needed.</div>
</div>
<div class="foot" style="color:#AFC6FF">next: the “T” in ChatGPT →</div>''', bg=NAVY, fg='#7C8AAD')

# ---------------- 4 sem 3: attention drawn on paper, no player ----------------
ws = ['a', 'fluffy', 'blue', 'creature', 'roamed', 'the', 'forest']
FS = 50
wid = [25, 128, 95, 183, 165, 73, 128]   # measured at 50px Newsreader 600
gap = (1000 - 30 - sum(wid)) / 6
wx, x = [], 10
for w_ in wid:
    wx.append(x); x += w_ + gap
cxo = {i: wid[i] / 2 for i in range(7)}
att = ''
for src, wgt in [(1, 12), (2, 10), (0, 3), (4, 3)]:
    x1, x2 = wx[src] + cxo[src], wx[3] + cxo[3]
    att += f'<path d="M{x1} 520 Q{(x1+x2)/2} {(12 - wgt) * 30 - 150} {x2} 560" fill="none" stroke="{RED}" stroke-width="{wgt}" opacity="{.3 + wgt/17}" stroke-linecap="round"/>'
for i, w_ in enumerate(ws):
    att += T(wx[i], 630, w_, FS, RED if i == 3 else INK, 'S', 600)
att += f'<line x1="10" y1="662" x2="990" y2="662" stroke="{INK}" stroke-width="2" opacity=".2"/>'
att += T(500, 712, 'thicker line = more attention (illustration)', 26, MUTE, 'M', 500, 'middle')
page(4, f'''
<div style="position:absolute;left:72px;right:260px;top:124px"><div class="sem">SEMESTER 3 OF 7</div>
 <h1 style="margin-top:12px">Transformers, the tech behind LLMs</h1></div>
{stamp(3, 860, 110)}
<svg style="position:absolute;left:40px;top:290px" width="1000" height="740">{att}</svg>
<div style="position:absolute;left:72px;right:72px;top:1040px">
 <div class="by"><b style="color:{INK}">3Blue1Brown</b> · Grant Sanderson · Apr 2024 · 27:14</div>
 <div class="take" style="margin-top:16px"><span>OUR TAKE</span>After this, “attention” stops being a buzzword.</div>
</div>
<div class="foot" style="color:{RED};font-weight:700">next: the plot twist →</div>''')

# ---------------- 5 sem 4: PLOT TWIST, two giant files ----------------
def file_icon(x, nm, sz, col):
    return (f'<path d="M{x} 40 h250 l80 80 v400 h-330z" fill="#1B1F2A" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M{x+250} 40 v80 h80" fill="none" stroke="{col}" stroke-width="8" stroke-linejoin="round"/>'
            + T(x + 165, 300, nm, 46, '#fff', 'M', 700, 'middle') + T(x + 165, 370, sz, 40, col, 'M', 700, 'middle'))
files = '<g transform="translate(-22 -10) scale(1.04)">' + file_icon(40, 'parameters', '140 GB', '#7FA7FF') + T(500, 310, '+', 110, '#fff', 'I', 700, 'middle') + file_icon(630, 'run.c', '~500 lines', '#F2C14E') + '</g>'
page(5, f'''
<div style="position:absolute;left:72px;right:250px;top:124px;color:#fff"><div class="sem" style="color:#F2C14E">SEMESTER 4 OF 7 · THE PLOT TWIST</div>
 <h1 style="font-size:84px;line-height:.98;letter-spacing:-2.5px;margin-top:14px">Llama 2 70B is just <span style="font-family:SI;font-style:italic;color:#F2C14E">two files.</span></h1></div>
{stamp(4, 870, 120, '#F2C14E')}
<svg style="position:absolute;left:40px;top:420px" width="1000" height="600">{files}</svg>
<div style="position:absolute;left:72px;right:72px;top:1030px;color:#fff;display:flex;gap:26px;align-items:center">{kimg(130)}
 <div><div class="take" style="color:#E9E2D2">One giant file of numbers. One small program to run it.</div>
 <div class="by" style="color:#9AA0AB;margin-top:10px"><b style="color:#fff">Andrej Karpathy</b> · Intro to LLMs · Nov 2023 · 59:48</div></div>
</div>
<div class="foot" style="color:#F2C14E;bottom:58px">next: our pick, and it’s 3.5 hours →</div>
<div style="position:absolute;left:72px;bottom:22px;font-family:M;font-size:16px;color:#6B6F78">{KPC}</div>''', bg='#0E0F12', fg='#6B6F78', grain=False)

# ---------------- 6 sem 5: the long one, three sittings ----------------
sit = [('SITTING 1', 'Pretraining', 'the internet → tokens → a base model', '#7FA7FF', 300),
       ('SITTING 2', 'Post-training', 'turning it into an assistant', '#F2C14E', 190),
       ('SITTING 3', 'Reinforcement learning', 'how it learns to “think”', RED, 190)]
blocks = ''.join(f'<div style="height:{h}px;background:{c};border-radius:22px;padding:24px 30px;margin-bottom:16px;display:flex;flex-direction:column;justify-content:flex-end;color:{"#fff" if c == RED else INK}">'
                 f'<div style="font-family:M;font-weight:700;font-size:22px;letter-spacing:2px">{a}</div><div style="font-family:S;font-weight:600;font-size:52px;line-height:1.05">{b}</div>'
                 f'<div style="font-size:28px;margin-top:4px;font-weight:500">{d}</div></div>' for a, b, d, c, h in sit)
page(6, f'''
<div style="position:absolute;left:72px;right:250px;top:124px"><div class="sem">SEMESTER 5 OF 7 · OUR PICK</div>
 <h1 style="font-size:76px;margin-top:12px">Deep Dive into LLMs like ChatGPT</h1>
 <div style="font-size:32px;margin-top:14px;font-weight:500">The best one is ≈ 3.5 hours. Do it in three sittings.</div></div>
{stamp(5, 870, 120)}
<div style="position:absolute;left:72px;right:72px;top:430px">{blocks}</div>
<div style="position:absolute;left:72px;right:72px;top:1180px;display:flex;gap:18px;align-items:center;font-size:25px;color:{MUTE}">{kimg(78, INK)}<div><b style="color:{INK}">Andrej Karpathy</b> · Feb 2025 · splits are approximate<br><span style="font-family:M;font-size:22px;color:{RED}">next: what Stanford says actually matters →</span></div></div>
<div style="position:absolute;left:72px;bottom:18px;font-family:M;font-size:16px;color:{MUTE}">{KPC}</div>''')

# ---------------- 7 sem 6: full chalkboard ----------------
page(7, f'''
<div style="position:absolute;inset:110px 34px 34px;border:22px solid #6B4A2B;border-radius:10px;background:{CHALK};box-shadow:inset 0 0 120px rgba(0,0,0,.45)"></div>
<div style="position:absolute;left:96px;right:96px;top:170px;color:#EDEAE0">
 <div style="font-family:M;font-weight:700;font-size:23px;letter-spacing:3px;color:#F2C14E">SEMESTER 6 OF 7 · A REAL STANFORD LECTURE</div>
 <div class="bal" style="font-family:K;font-weight:700;font-size:70px;line-height:1.05;margin-top:16px;max-width:720px">Stanford CS229: Building Large Language Models</div>
 <div style="font-family:K;font-weight:700;font-size:44px;margin-top:70px;color:#CFE0D6">What matters most in practice:</div>
 <div style="font-family:K;font-weight:700;font-size:96px;line-height:1.05;margin-top:10px">data.<br>evaluation.<br>systems.</div>
 <div style="font-family:K;font-weight:700;font-size:46px;margin-top:24px;color:#9DB5A8">architecture? less than you’d think.</div>
</div>
{stamp(6, 830, 200, '#EDEAE0', 150)}
<div style="position:absolute;left:96px;right:96px;bottom:84px;font-family:M;font-size:23px;color:#CFE0D6;line-height:1.45">Stanford Online · Yann Dubois · Aug 2024 · ≈ 1.5 h<br>the lecture’s point, paraphrased · <span style="color:#F2C14E">next: the nerd lane →</span></div>''',
     bg='#2A2118', fg='#9B8E7C', grain=True)

# ---------------- 8 sem 7: full code editor ----------------
code = open(D + '/../attn_test.py').read().rstrip('\n').split('\n')
KW = ('import ', ' as ', 'for ', ' in ', 'range')
def hl(line):
    cm = ''
    if '#' in line:
        line, cm = line.split('#', 1); cm = '#' + cm
    s = html.escape(line)
    for kw in KW:
        s = s.replace(kw, f'<span style="color:#C792EA">{kw}</span>')
    s = s.replace('np.', '<span style="color:#82AAFF">np</span>.')
    return s + (f'<span style="color:#7E86A8">{html.escape(cm)}</span>' if cm else '')
lines = ''.join(f'<div style="display:flex;gap:26px"><span style="color:#4B5263;width:34px;text-align:right;flex:none">{i+1}</span><span style="white-space:pre">{hl(l)}</span></div>' for i, l in enumerate(code))
page(8, f'''
<div style="position:absolute;left:40px;right:40px;top:120px;bottom:40px;background:#14161C;border-radius:22px;overflow:hidden">
 <div style="height:62px;background:#0D0F14;display:flex;align-items:center;gap:12px;padding:0 24px">
  <span style="width:16px;height:16px;border-radius:50%;background:#FF5F57"></span><span style="width:16px;height:16px;border-radius:50%;background:#FEBC2E"></span><span style="width:16px;height:16px;border-radius:50%;background:#28C840"></span>
  <span style="margin-left:24px;font-family:M;font-size:22px;color:#C9CED8;background:#14161C;padding:16px 22px 18px;border-radius:10px 10px 0 0">attention.py</span></div>
 <div style="padding:40px 46px 0">
  <div style="font-family:M;font-weight:700;font-size:23px;letter-spacing:3px;color:#F2C14E">SEMESTER 7 OF 7 · NERD LANE</div>
  <div class="bal" style="font-family:S;font-weight:600;font-size:60px;line-height:1.02;color:#fff;margin-top:12px;max-width:760px">Let’s build GPT: from scratch, in code, spelled out</div>
  <div style="font-family:M;font-size:23px;color:#7E86A8;margin-top:36px"># One attention head in 8 lines. You build all of GPT in PyTorch.</div>
  <div style="font-family:M;font-weight:500;font-size:25px;line-height:2.3;color:#E6E9EF;margin-top:14px">{lines}</div>
  <div style="font-family:M;font-size:22px;color:#7E86A8;margin-top:24px">$ python attention.py → runs. (numpy version, tested)</div>
 </div>
 <div style="position:absolute;left:46px;right:46px;bottom:26px;font-size:27px;color:#C9CED8"><div style="display:flex;gap:18px;align-items:center">{kimg(70)}<div><b style="color:#fff">Andrej Karpathy</b> · Jan 2023 · 1:56:20<br><span style="color:#F2C14E">Not coding? Skip to your checklist →</span></div></div><div style="font-family:M;font-size:16px;color:#6B6F78;margin-top:10px">{KPC}</div></div>
</div>
{stamp(7, 860, 220, '#F2C14E', 140)}''', bg='#0E0F12', fg='#6B6F78', grain=False)

# ---------------- 9 transcript ----------------
allv = [(1, 'LLMs explained briefly', '3Blue1Brown', '7:58'), (2, 'But what is a neural network?', '3Blue1Brown', '18:40'),
        (3, 'Transformers, the tech behind LLMs', '3Blue1Brown', '27:14'), (4, 'Intro to Large Language Models', 'Andrej Karpathy', '59:48'),
        (5, 'Deep Dive into LLMs like ChatGPT', 'Andrej Karpathy', '≈ 3.5 h'), (6, 'Stanford CS229: Building LLMs', 'Stanford Online', '≈ 1.5 h'),
        (7, "Let's build GPT from scratch", 'Andrej Karpathy', '1:56:20')]
tr = ''.join(f'<div style="display:flex;align-items:center;gap:18px;padding:13px 0;border-bottom:2px solid #D8D0BF">'
             f'<div style="width:40px;height:40px;border:4px solid {INK};border-radius:7px;flex:none"></div>'
             f'<div style="font-family:M;font-weight:700;font-size:22px;color:{RED};width:74px">SEM {s}</div>'
             f'<div style="flex:1"><div style="font-family:S;font-weight:600;font-size:34px;line-height:1.1;white-space:nowrap">{t}</div><div style="font-size:23px;color:{MUTE};margin-top:3px">{c}</div></div>'
             f'<div style="font-family:M;font-weight:700;font-size:24px">{d}</div></div>' for s, t, c, d in allv)
page(9, f'''
<div style="position:absolute;left:72px;right:72px;top:120px">
 <div class="sem">YOUR TRANSCRIPT · SCREENSHOT THIS</div>
 <h1 style="font-size:68px;margin-top:10px">Tick one a week. Done in 7 weeks.</h1>
 <div style="margin-top:14px">{tr}</div>
 <div style="display:flex;gap:18px;margin-top:28px">
  <div style="flex:1;background:{NAVY};color:#fff;border-radius:18px;padding:20px 24px"><div style="font-family:M;font-size:22px;letter-spacing:2px;color:#AFC6FF">NOT TECHNICAL?</div><div style="font-family:S;font-size:36px;font-weight:600;margin-top:4px">Do 1–4. Under 2 hours.</div></div>
  <div style="flex:1;background:{RED};color:#fff;border-radius:18px;padding:20px 24px"><div style="font-family:M;font-size:22px;letter-spacing:2px;color:#FFD9D4">WANT TO BUILD?</div><div style="font-family:S;font-size:36px;font-weight:600;margin-top:4px">All 7, in order.</div></div>
 </div>
</div>''')

# ---------------- 10 diploma closer ----------------
page(10, f'''
<div style="position:absolute;left:60px;right:60px;top:120px;height:700px;border:4px solid {GOLD};outline:2px solid {GOLD};outline-offset:-16px;background:#FBF7EC;padding:54px 60px;text-align:center">
 <div style="font-family:M;font-size:22px;letter-spacing:4px;color:{GOLD}">THE FREE AI UNIVERSITY</div>
 <div style="font-family:SI;font-style:italic;font-size:44px;margin-top:28px;color:{MUTE}">This certifies that</div>
 <div style="margin:18px auto 0;width:560px;border-bottom:3px solid {INK};height:66px"></div>
 <div style="font-family:M;font-size:22px;color:{MUTE};margin-top:10px;letter-spacing:1px">write your name · screenshot · post it</div>
 <div class="bal" style="font-family:S;font-size:42px;font-weight:600;line-height:1.2;margin-top:26px">has watched 7 videos and now understands AI better than most LinkedIn posts about it.</div>
 <div class="bal" style="font-family:SI;font-style:italic;font-size:30px;color:{MUTE};margin-top:22px">Not recognised by HR. Recognised by everyone you explain it to.</div>
</div>
<div class="stamp" style="left:790px;top:600px;width:160px;height:160px;transform:rotate(-10deg)"><span style="font-size:18px;letter-spacing:2px">TUITION</span><span style="font-size:50px;line-height:1">₹0</span><span style="font-size:15px;letter-spacing:2px">PAID</span></div>
<div style="position:absolute;left:60px;right:60px;top:870px;display:flex;gap:18px">
 <div style="flex:1;background:{INK};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">SAVE</div><div style="font-size:25px;margin-top:6px;color:#CFC8B8">your 7-week plan</div></div>
 <div style="flex:1;background:{RED};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">SHARE</div><div class="bal" style="font-size:25px;margin-top:6px;color:#FFD9D4">to your “I’ll learn AI” friend</div></div>
 <div style="flex:1;background:{NAVY};color:#fff;border-radius:20px;padding:22px;text-align:center"><div style="font-family:M;font-weight:700;font-size:34px">FOLLOW</div><div class="bal" style="font-size:25px;margin-top:6px;color:#AFC6FF">next: 7 prompts research says work</div></div>
</div>
<div class="bal" style="position:absolute;left:60px;right:60px;top:1110px;font-family:S;font-size:38px;font-weight:600;text-align:center">Starting with which semester? Comment 1–7.</div>
<div style="position:absolute;left:60px;right:60px;bottom:40px;font-family:M;font-size:22px;color:{MUTE};line-height:1.45;text-align:center">Free on YouTube, Dec 2026 · not sponsored · illustrations ours</div>''')
print('ok')

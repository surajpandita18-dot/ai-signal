import os, math, base64
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules'
IMG = D + '/../erdimg'
OUT = D + '/erdos'; os.makedirs(OUT, exist_ok=True)

BOARD, CHALK, YEL, PINK, BLUE = '#1F2B26', '#EEEDE6', '#F3D35B', '#F29A9A', '#9CCBEA'

def b64(f):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()

FONTS = f'''
@font-face{{font-family:K;src:url('file://{NM}/@fontsource/kalam/files/kalam-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:K;src:url('file://{NM}/@fontsource/kalam/files/kalam-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:I;src:url('file://{NM}/@fontsource/inter/files/inter-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:I;src:url('file://{NM}/@fontsource/inter/files/inter-latin-700-normal.woff2');font-weight:700}}
'''

CSS = FONTS + f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{BOARD};color:{CHALK};font-family:K}}
.bg{{position:absolute;inset:0;background:
 radial-gradient(ellipse 600px 380px at 20% 25%,rgba(255,255,255,.06),transparent 70%),
 radial-gradient(ellipse 700px 300px at 80% 70%,rgba(255,255,255,.05),transparent 70%),
 radial-gradient(ellipse 900px 600px at 50% 50%,transparent 50%,rgba(0,0,0,.35))}}
.wipe{{position:absolute;border-radius:50%;background:rgba(255,255,255,.035);filter:blur(30px)}}
.grain{{position:absolute;inset:0;mix-blend-mode:screen;opacity:.16;pointer-events:none}}
.frame{{position:absolute;inset:0;border:26px solid #6B4A2E;box-shadow:inset 0 0 0 4px #3E2A19,inset 0 0 40px rgba(0,0,0,.5);pointer-events:none}}
.tray{{position:absolute;left:0;right:0;bottom:0;height:44px;background:linear-gradient(#80593A,#5A3D25);box-shadow:0 -6px 12px rgba(0,0,0,.4)}}
.stick{{position:absolute;bottom:30px;height:16px;border-radius:5px}}
.ch{{filter:url(#chalk)}}
.lab{{position:absolute;top:70px;left:86px;font-family:I;font-weight:700;font-size:22px;letter-spacing:3px;color:rgba(238,237,230,.6)}}
.ctr{{position:absolute;top:70px;right:86px;font-family:I;font-weight:700;font-size:22px;letter-spacing:3px;color:rgba(238,237,230,.6)}}
.c{{position:absolute;left:86px;right:86px}}
h1{{font-weight:700;font-size:96px;line-height:1.02}}
h2{{font-weight:700;font-size:80px;line-height:1.05}}
p{{font-family:I;font-weight:500;font-size:40px;line-height:1.38;color:#E2E1D9}}
p b{{color:{YEL};font-weight:700}}
.y{{color:{YEL}}} .pk{{color:{PINK}}} .bl{{color:{BLUE}}}
.hand{{font-family:K;font-size:44px;line-height:1.2}}
.photo{{position:absolute;background:#F4F1E8;padding:16px 16px 60px;box-shadow:12px 16px 30px rgba(0,0,0,.55)}}
.photo img{{display:block;width:100%;height:100%;object-fit:cover;filter:sepia(.15) contrast(1.05)}}
.photo .cap{{position:absolute;left:18px;right:18px;bottom:12px;font-family:K;font-size:26px;color:#2A2A2A;line-height:1.1}}
.tape{{position:absolute;width:150px;height:44px;background:rgba(232,222,190,.75);box-shadow:0 2px 4px rgba(0,0,0,.2)}}
.credit{{position:absolute;font-family:I;font-size:17px;color:rgba(238,237,230,.45)}}
.note{{border:4px solid {YEL};border-radius:18px;padding:28px 34px}}
.box{{background:{CHALK};color:#1F2B26;border-radius:14px;padding:30px 36px;font-family:I;font-weight:500;font-size:40px;line-height:1.35}}
.box b{{color:#B3261E}}
.tweet{{background:#F7F7F5;color:#14171A;border-radius:22px;padding:30px 34px;font-family:I;box-shadow:0 18px 40px rgba(0,0,0,.5)}}
.strike{{position:absolute;height:12px;background:{PINK};border-radius:6px;transform-origin:left center}}
'''

DEFS = '''<svg width="0" height="0" style="position:absolute"><filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="3"/></filter></svg>'''
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

def page(n, inner, wipes=((120, 260, 500, 260), (560, 820, 520, 300))):
    w = ''.join(f'<div class="wipe" style="left:{x}px;top:{y}px;width:{a}px;height:{b}px"></div>' for x, y, a, b in wipes)
    tray = ('<div class="tray"></div><div class="stick" style="left:640px;width:110px;background:#F1EFE6"></div>'
            '<div class="stick" style="left:780px;width:70px;background:#F3D35B"></div>')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{DEFS}<div class="bg"></div>{w}'
            f'<div class="lab">STORIES YOU NEVER HEARD</div><div class="ctr">{n:02d} / 10</div>{inner}{tray}<div class="frame"></div>{GRAIN}</body></html>')
    open(f'{OUT}/slide-{n}.html', 'w').write(html)

def match(x1, y1, x2, y2, w=14):
    a = math.atan2(y2 - y1, x2 - x1); L = math.hypot(x2 - x1, y2 - y1)
    dx, dy = math.cos(a), math.sin(a)
    sx, sy = x1 + dx * 22, y1 + dy * 22; ex, ey = x2 - dx * 22, y2 - dy * 22
    hx, hy = ex - dx * 8, ey - dy * 8
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#D9B27A" stroke-width="{w}" stroke-linecap="round"/>'
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#B88A50" stroke-width="{w*0.35:.1f}" stroke-linecap="round" opacity=".5"/>'
            f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{w*1.15:.1f}" ry="{w*0.85:.1f}" transform="rotate({math.degrees(a):.1f} {hx:.1f} {hy:.1f})" fill="#C2352B"/>')

def dot(x, y, r=17):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{CHALK}" filter="url(#chalk)"/>'

def graph(pts, edges, w=14, r=17):
    return ''.join(match(*pts[a], *pts[b], w) for a, b in edges) + ''.join(dot(x, y, r) for x, y in pts)

# ---------- 1 cover
page(1, f'''
<div class="photo" style="left:610px;top:200px;width:380px;height:760px;transform:rotate(4deg)">
 <img src="{b64(IMG+'/budapest.jpg')}" style="object-position:50% 8%"><div class="cap">Paul Erdős, Budapest, 1992</div></div>
<div class="tape" style="left:720px;top:176px;transform:rotate(-6deg)"></div>
<div class="c" style="top:190px;right:520px">
 <div class="hand y" style="font-size:40px">1946</div>
 <h1 class="ch" style="font-size:92px;margin-top:6px">His guess<br>stood for<br>80 years.</h1>
 <h1 class="ch y" style="font-size:112px;margin-top:34px">An AI<br>broke it.</h1>
</div>
<div class="c" style="top:1010px">
 <p style="font-size:40px"><i>Seven months after the same company got laughed at for faking it.</i></p>
</div>
<div class="credit" style="left:640px;top:982px">Photo: Kmhkmh, CC BY 3.0, Wikimedia Commons</div>
''')

# ---------- 2 who
page(2, f'''
<div class="c" style="top:150px"><div class="hand y">Meet</div><h2 class="ch">Paul Erdős.</h2></div>
<div class="photo" style="left:150px;top:400px;width:780px;height:590px;transform:rotate(-2deg)">
 <img src="{b64(IMG+'/tao.jpg')}"><div class="cap">Erdős with 10-year-old Terence Tao, 1985</div></div>
<div class="tape" style="left:180px;top:380px;transform:rotate(-14deg)"></div><div class="tape" style="left:770px;top:388px;transform:rotate(9deg)"></div>
<div class="c" style="top:1030px"><p>Wrote around <b>1,500 papers</b>. (That boy later won the Fields Medal.) Lived out of a suitcase. Left behind hundreds of unsolved puzzles, some with <b>cash prizes</b> on them.</p></div>
<div class="credit" style="right:86px;top:1006px">Photo: Billy or Grace Tao, CC BY-SA 2.0, Wikimedia Commons</div>
''')

# ---------- 3 the puzzle
s = 200
rh = [(0, 0), (s, 0), (s / 2, s * math.sqrt(3) / 2), (s / 2, -s * math.sqrt(3) / 2)]
rh = [(230 + x, 720 + y) for x, y in rh]
hx = [(0, 0)] + [(s * math.cos(math.radians(60 * k)), s * math.sin(math.radians(60 * k))) for k in range(6)]
hx = [(760 + x, 720 + y) for x, y in hx]
page(3, f'''
<div class="c" style="top:150px"><div class="hand y">The puzzle</div>
<h2 class="ch" style="font-size:72px">Put dots on paper. Join any two that are exactly one matchstick apart.</h2></div>
<svg style="position:absolute;left:0;top:0" width="1080" height="1350">
{graph(rh, [(0,1),(0,2),(1,2),(0,3),(1,3)])}
{graph(hx, [(0,k) for k in range(1,7)] + [(k, k%6+1) for k in range(1,7)])}
</svg>
<div class="hand" style="position:absolute;left:130px;top:950px;text-align:center;width:400px;white-space:nowrap;font-size:40px">4 dots → <span class="y">5 matches</span></div>
<div class="hand" style="position:absolute;left:560px;top:950px;text-align:center;width:400px;white-space:nowrap;font-size:40px">7 dots → <span class="y">12 matches</span></div>
<div class="c" style="top:1080px"><p>How many matches can <b>n</b> dots ever hold?</p></div>
''')

# ---------- 4 Erdos's guess
tri = []
for r in range(5):
    for c in range(6 - (r % 2)):
        tri.append((210 + c * 130 + (65 if r % 2 else 0), 560 + r * 112.6))
ed = [(i, j) for i in range(len(tri)) for j in range(i + 1, len(tri))
      if abs(math.hypot(tri[i][0] - tri[j][0], tri[i][1] - tri[j][1]) - 130) < 1]
page(4, f'''
<div class="c" style="top:150px"><div class="hand y">Erdős's guess, 1946</div>
<h2 class="ch" style="font-size:72px">More dots? A few more matches per dot. <span class="y">But only just.</span></h2></div>
<svg style="position:absolute;left:0;top:0" width="1080" height="1350">{graph(tri, ed, 10, 13)}</svg>
<div class="c" style="top:1080px"><p>He guessed it grows so slowly it barely counts. For 80 years, nobody could prove him right. <b>Or wrong.</b></p></div>
''', wipes=((100, 500, 800, 500),))

# ---------- 5 the fake one
page(5, f'''
<div class="c" style="top:150px"><div class="hand pk">October 2025</div><h2 class="ch">First, the fake one.</h2></div>
<div class="tweet" style="position:absolute;left:110px;top:400px;width:860px;transform:rotate(-1.5deg)">
 <div style="font-weight:700;font-size:30px">Kevin Weil <span style="font-weight:500;color:#657786">· then OpenAI VP</span></div>
 <div style="font-size:38px;line-height:1.35;margin-top:14px">GPT-5 found solutions to 10 (!) previously unsolved Erdős problems…</div>
 <div style="font-size:20px;color:#657786;margin-top:16px">Post since deleted. Text as quoted by TechCrunch.</div>
</div>
<div style="position:absolute;left:640px;top:610px;transform:rotate(-10deg);border:7px solid #E0605A;color:#E0605A;font-family:I;font-weight:700;font-size:54px;letter-spacing:6px;padding:4px 22px;border-radius:10px;background:rgba(31,43,38,.15)">DELETED</div>
<div class="c" style="top:720px">
 <p class="hand" style="font-size:50px;color:{CHALK}">“a dramatic misrepresentation”<br><span class="pk" style="font-size:34px">Thomas Bloom, who runs erdosproblems.com</span></p>
 <p class="hand" style="font-size:50px;color:{CHALK};margin-top:30px">“This is embarrassing.”<br><span class="pk" style="font-size:34px">Demis Hassabis, Google DeepMind</span></p>
 <p style="margin-top:40px">The answers were already in <b>old papers</b>. The list just hadn't caught up.</p>
</div>
''')

# ---------- 6 the real one
page(6, f'''
<div class="c" style="top:150px"><div class="hand y">20 May 2026</div><h2 class="ch">Then, the real one.</h2></div>
<div class="c" style="top:360px;text-align:center">
 <div class="ch" style="font-weight:700;font-size:150px;line-height:1;white-space:nowrap">1946 <span class="y">→</span> 2026</div>
 <div class="hand" style="font-size:40px;margin-top:10px">80 years of “probably true”</div>
</div>
<div class="c" style="top:700px"><p>An OpenAI reasoning model, not built just for maths, found dot patterns that hold <b>more matches per dot than Erdős thought possible</b>. Not once. In an endless family of them.</p>
<p class="hand" style="font-size:34px;margin-top:22px;color:rgba(238,237,230,.65)">nerd note: at least n<sup>1+δ</sup> unit distances, for a fixed δ &gt; 0</p></div>
''')

# ---------- 7 who checked
page(7, f'''
<div class="c" style="top:150px"><div class="hand y">This time</div><h2 class="ch">Who checked?</h2></div>
<div class="c" style="top:400px"><p>The same day, top mathematicians including <b>Noga Alon</b>, <b>Tim Gowers</b> and <b>Thomas Bloom</b> posted their own checked, human-readable version of the proof.</p></div>
<svg style="position:absolute;left:700px;top:930px" width="260" height="220" class="ch"><path d="M20 120 L95 190 L240 20" fill="none" stroke="#F3D35B" stroke-width="26" stroke-linecap="round" stroke-linejoin="round" filter="url(#chalk)"/></svg>
<div class="c note" style="top:680px">
 <div class="hand pk" style="font-size:38px">wait. Thomas Bloom?</div>
 <p style="margin-top:10px;font-size:44px">The man who called out the fake one <b>checked the real one.</b></p>
</div>
''')

# ---------- 8 how + honest twist
page(8, f'''
<div class="c" style="top:150px"><div class="hand y">How it did it</div><h2 class="ch" style="font-size:72px">It borrowed a trick from another room of maths.</h2></div>
<div class="c" style="top:470px"><p><b>Algebraic number theory</b> (the study of number systems with extra “directions”). Not the geometry everyone had tried.</p></div>
<div class="c note" style="top:740px;border-color:{PINK}">
 <div class="hand pk" style="font-size:38px">the honest part</div>
 <p style="margin-top:10px">Mathematicians say the idea itself wasn't brand new. Making it actually work was the hard bit. And it's one problem, not “AI solved maths”.</p>
</div>
''')

# ---------- 9 meaning
page(9, f'''
<div class="c" style="top:150px"><div class="hand y">So what changed?</div>
<h2 class="ch" style="font-size:76px">Same company. Same kind of claim. Seven months apart.</h2></div>
<div class="c" style="top:560px;display:flex;gap:30px">
 <div style="flex:1;border:4px dashed {PINK};border-radius:18px;padding:26px"><div class="hand pk" style="font-size:38px">Oct 2025</div><p style="font-size:36px">A tweet.<br>Checked after.<br><b style="color:{PINK}">Fell apart.</b></p></div>
 <div style="flex:1;border:4px solid {YEL};border-radius:18px;padding:26px"><div class="hand y" style="font-size:38px">May 2026</div><p style="font-size:36px">A proof.<br>Checked same day.<br><b>Held up.</b></p></div>
</div>
<div class="c" style="top:930px"><p>The difference wasn't how loud the claim was. <b>It was who checked.</b></p></div>
''')

# ---------- 10 close
page(10, f'''
<div class="c" style="top:170px">
 <h1 class="ch" style="font-size:100px">Claims are cheap.<br><span class="y">Checked proofs are rare.</span></h1>
 <p style="margin-top:40px">Next time a headline says “AI solved X”, ask one question: <b>who checked?</b></p>
</div>
<div class="c box" style="top:720px"><b>Send this</b> to the friend who says AI can't do real maths. And to the one who believes every AI headline.</div>
<div class="c" style="top:1000px;font-family:I;font-size:19px;line-height:1.5;color:rgba(238,237,230,.55)">
Sources: OpenAI, “An OpenAI model has disproved a central conjecture in discrete geometry”, 20 May 2026 · Alon, Bloom, Gowers et al., arXiv:2605.20695 · TechCrunch, 19 Oct 2025 &amp; 20 May 2026 · Erdős 1946 · erdosproblems.com. Photos: Wikimedia Commons (CC BY 3.0 / CC BY-SA 2.0).</div>
''')
print('ok')

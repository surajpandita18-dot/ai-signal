# The AI that broke Erdős's 80-year guess, v2 (photo-first). Chalkboard deck: Kalam chalk headlines, wood frame,
# real Commons photos as full-width panels with the credit inside a gradient (like ai-metro-map/metro3.py), NEXT bar on the chalk tray.
# Build: ERDOS_PHOTOS=~/Projects/ai-signal/series/carousels/photos/ai-erdos-proof python3 erdos2.py
#        NODE_PATH=../diffusion/node_modules node render2.cjs v2 erdos 10
import os, glob, math, re, html as H
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules/@fontsource'
PH = os.path.expanduser(os.environ.get('ERDOS_PHOTOS', '~/Projects/ai-signal/series/carousels/photos/ai-erdos-proof'))
OUT = D + '/v2'; os.makedirs(OUT, exist_ok=True)
W, HT, N = 1080, 1350, 10

BOARD, CHALK, YEL, PINK, BLUE, RED = '#1F2B26', '#EEEDE6', '#F3D35B', '#F29A9A', '#9CCBEA', '#E0605A'

def ff(name, path, wt):
    rng = ';unicode-range:U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF' if 'latin-ext' in path else ''
    return f"@font-face{{font-family:'{name}';src:url('file://{NM}/{path}');font-weight:{wt}{rng}}}"
FONTS = '\n'.join([ff('K', f'kalam/files/kalam-latin-{w}-normal.woff2', w) for w in (400, 700)] +
                  [ff('K', f'kalam/files/kalam-latin-ext-{w}-normal.woff2', w) for w in (400, 700)] +
                  [ff('I', f'inter/files/inter-latin-{w}-normal.woff2', w) for w in (400, 500, 700, 800)] +
                  [ff('I', f'inter/files/inter-latin-ext-{w}-normal.woff2', w) for w in (400, 500, 700, 800)] +
                  [ff('M', f'ibm-plex-mono/files/ibm-plex-mono-latin-{w}-normal.woff2', w) for w in (400, 600)])

def photo(key):
    fs = sorted(glob.glob(f'{PH}/{key}*.jp*g') + glob.glob(f'{PH}/{key}*.png'))
    if not fs:
        raise SystemExit(f'missing photo {key} in {PH}')
    return 'file://' + fs[0]

CREDITS = []
def panel(key, x, y, w, h, credit, pos='center', zoom=1, grad=.45, filt='', extra=''):
    """Photo panel. Credit sits inside on a dark gradient (data-cap: not art). Last line of credit goes to credits.txt."""
    CREDITS.append(re.sub('<[^>]+>', '', credit.split('<br>')[-1]).replace('Photo: ', '').replace('Pictured: ', ''))
    pl, pr = max(16, 72 - x), max(16, x + w - 1008)
    for lic in ('CC BY-SA 2.0 de', 'CC BY-SA 2.0', 'CC BY-SA 3.0', 'CC BY-SA 4.0', 'CC BY 3.0', 'CC BY 4.0', 'public domain'):
        credit = credit.replace(lic, f'<span style="white-space:nowrap">{lic}</span>') if f'>{lic}<' not in credit else credit
    return (f'<div class="pan" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="{photo(key)}" style="object-position:{pos};transform:scale({zoom});transform-origin:{pos};{filt}">{extra}'
            f'<div class="grad" data-cap style="height:{grad*100:.0f}%"></div>'
            f'<div class="pcr" data-cap style="padding-left:{pl}px;padding-right:{pr}px">{credit}</div></div>')

NW = lambda t: f'<span style="white-space:nowrap">{t}</span>'

NEXT = {1: 'The man who made the guess', 2: 'The puzzle, in matchsticks', 3: 'What Erdős guessed', 4: 'October 2025: the false alarm',
        5: 'May 2026: the real one', 6: 'Who checked it?', 7: 'How did it do it?', 8: 'Your 3-question checklist', 9: 'One last thing'}

def page(n, inner, tint=BOARD):
    nxt = (f'<div class="next"><span class="nl">next</span><span class="nv">{NEXT[n]}</span><span class="na">→</span></div>' if n in NEXT else '')
    doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:{tint}">{DEFS}'
           f'<div class="bg"></div>{inner}'
           f'<div class="lab">STORIES YOU NEVER HEARD</div><div class="ctr">{n:02d} / 10</div>'
           f'<div class="tray"></div><div class="stick" style="left:820px;width:96px;background:#F1EFE6"></div>'
           f'<div class="stick" style="left:930px;width:56px;background:{YEL}"></div>{nxt}<div class="frame"></div>{GRAIN}</body></html>')
    open(f'{OUT}/slide-{n}.html', 'w').write(doc)

# ---------- chalk drawing helpers (matchsticks = unit distance)
def match(x1, y1, x2, y2, w=14):
    a = math.atan2(y2 - y1, x2 - x1); dx, dy = math.cos(a), math.sin(a)
    sx, sy = x1 + dx * 20, y1 + dy * 20; ex, ey = x2 - dx * 20, y2 - dy * 20
    hx, hy = ex - dx * 7, ey - dy * 7
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#D9B27A" stroke-width="{w}" stroke-linecap="round"/>'
            f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{w*1.1:.1f}" ry="{w*0.8:.1f}" transform="rotate({math.degrees(a):.1f} {hx:.1f} {hy:.1f})" fill="#C2352B"/>')
def dot(x, y, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{CHALK}"/>'
def tiles(pts, tris, fill='rgba(238,237,230,.10)'):
    return ''.join(f'<polygon points="{" ".join(f"{pts[i][0]:.1f},{pts[i][1]:.1f}" for i in t)}" fill="{fill}"/>' for t in tris)
def graph(pts, edges, w=14, r=15):
    return ''.join(match(*pts[a], *pts[b], w) for a, b in edges) + ''.join(dot(x, y, r) for x, y in pts)

S = {}
# ---------- 1 COVER: Erdős, tall print on the right; chalk headline left
S[1] = f'''
{panel('01-erdos-budapest', 420, 0, 660, 1206, 'Paul Erdős, Budapest, 1992 · Kmhkmh · CC BY 3.0', 'center 30%', grad=.13)}
<div class="t" style="left:72px;top:150px;width:328px">
 <div class="kick y" data-w>1946 · Paul Erdős</div>
 <div class="h1 ch" data-w style="font-size:74px;margin-top:18px">His guess stood for {NW('80 years.')}</div>
 <div class="h1 ch y" data-w style="font-size:90px;margin-top:40px">An AI broke&nbsp;it.</div>
 <div class="sub" data-w style="margin-top:46px">Seven months after OpenAI's last maths claim fell&nbsp;apart.</div>
</div>
'''
# ---------- 2 MEET: Erdős with Terence Tao (CC BY-SA photo: no text over it). Works as a cover too.
S[2] = f'''
<div class="t" style="left:72px;top:104px;width:936px"><div class="h2 ch" data-w>He put $500 on a dot puzzle. <span class="y">In 2026, an AI cracked&nbsp;it.</span></div></div>
{panel('02-erdos-tao', 0, 262, 1080, 736, 'Erdős with 10-year-old Terence Tao, Adelaide, 1985 · Billy or Grace Tao · CC BY-SA 2.0', '50% 30%', grad=.16, filt='filter:sepia(.12) contrast(1.04)')}
<div class="t" style="left:72px;top:1016px;width:936px">
 <div class="b" data-w><b>Paul Erdős:</b> about 1,500 papers, one&nbsp;suitcase. The boy: Terence Tao, future Fields&nbsp;medallist.</div>
</div>
'''
# ---------- 3 PUZZLE: chalk examples in a left column (filled tiles = honest hull) + real matches photo right (CC BY)
s = 150
rh = [(0, 0), (s, 0), (s / 2, s * math.sqrt(3) / 2), (s / 2, -s * math.sqrt(3) / 2)]
rh = [(147 + x, 610 + y) for x, y in rh]
hx = [(0, 0)] + [(s * math.cos(math.radians(60 * k)), s * math.sin(math.radians(60 * k))) for k in range(6)]
hx = [(222 + x, 935 + y) for x, y in hx]
S[3] = f'''
<div class="t" style="left:72px;top:104px;width:340px"><div class="kick y" data-w>The puzzle</div>
 <div class="b" data-w style="margin-top:6px;font-size:32px">Put dots on paper. Join two dots exactly one matchstick&nbsp;apart.</div>
 <div class="b" data-w style="margin-top:10px;font-size:32px"><b>With more dots, how many matches&nbsp;fit?</b></div></div>
<svg data-art style="position:absolute;left:0;top:460px" width="420" height="640" viewBox="0 460 420 640">
 {tiles(rh, [(0,1,2),(0,1,3)])}{graph(rh, [(0,1),(0,2),(1,2),(0,3),(1,3)], 12, 13)}
 {tiles(hx, [(0, k, k % 6 + 1) for k in range(1, 7)])}{graph(hx, [(0,k) for k in range(1,7)] + [(k, k%6+1) for k in range(1,7)], 12, 13)}
</svg>
<div class="lbl" style="left:72px;top:1118px;width:340px">4 dots: <span class="y">5 matches</span><br>7 dots: <span class="y">12 matches</span></div>
{panel('08-matches', 440, 96, 640, 1110, 'Real matchsticks · Charles Knowles · CC BY 2.0', '74% 50%', grad=.07)}
'''
# ---------- 4 GUESS: Erdős's own square grid; radius 5 squares hits 12 grid dots (illustration)
Y0, Y1 = 296, 1000; U = 64; CX, CY = 540, 648
gl = ''.join(f'<line x1="{CX+k*U}" y1="{Y0}" x2="{CX+k*U}" y2="{Y1}" stroke="rgba(238,237,230,.16)" stroke-width="2"/>' for k in range(-8, 9))
gl += ''.join(f'<line x1="0" y1="{CY+k*U}" x2="1080" y2="{CY+k*U}" stroke="rgba(238,237,230,.16)" stroke-width="2"/>' for k in range(-5, 6))
gd = ''.join(dot(CX+a*U, CY+b*U, 5) for a in range(-8, 9) for b in range(-5, 6))
hit = [(a, b) for a in range(-5, 6) for b in range(-5, 6) if a*a + b*b == 25]
assert len(hit) == 12
sticks = ''.join(match(CX, CY, CX+a*U, CY+b*U, 12) for a, b in hit)
hd = ''.join(f'<circle cx="{CX+a*U}" cy="{CY+b*U}" r="14" fill="{YEL}"/>' for a, b in hit) + dot(CX, CY, 17)
S[4] = f'''
<div class="t" style="left:72px;top:104px;width:936px"><div class="kick y" data-w>Erdős's guess, 1946</div>
<div class="h2 ch" data-w style="margin-top:6px;font-size:62px">More dots, a few more matches per dot. <span class="y">But&nbsp;barely.</span></div></div>
<svg data-art style="position:absolute;left:0;top:{Y0}px" width="1080" height="{Y1-Y0}" viewBox="0 {Y0} 1080 {Y1-Y0}">
 <rect data-bg x="0" y="{Y0}" width="1080" height="{Y1-Y0}" fill="rgba(238,237,230,.04)"/>
 {gl}<circle cx="{CX}" cy="{CY}" r="{5*U}" fill="rgba(238,237,230,.07)" stroke="{CHALK}" stroke-width="3" stroke-dasharray="10 10"/>
 {gd}{sticks}{hd}
</svg>
<div class="tag" style="left:72px;top:1012px">illustration: Erdős's square grid · 1 match = 5&nbsp;squares</div>
<div class="t" style="left:72px;top:1056px;width:936px"><div class="b" data-w>Nobody could prove him right, or wrong. <b>For 80&nbsp;years.</b></div></div>
'''
# ---------- 5 THE FALSE ALARM (plot-twist colour: red board). CC BY-SA photo: text stays in the left column.
S[5] = f'''
{panel('03b-hassabis', 396, 88, 684, 1118, 'Demis Hassabis, Google DeepMind CEO, Dec 2024 · Arthur Petron · CC BY-SA 4.0', '58% 30%', grad=.075)}
<div class="t" style="left:72px;top:110px;width:304px">
 <div class="h2 ch" data-w style="font-size:58px"><span class="pk">The false&nbsp;alarm.</span></div>
 <div class="tweet" data-w style="position:relative;margin-top:26px;padding-bottom:52px;transform:rotate(-2deg)">
  <div class="tw1">Kevin Weil, OpenAI VP<br>Oct 2025</div>
  <div class="tw2">“GPT-5 found solutions to 10&nbsp;(!) previously unsolved Erdős problems…”</div>
  <div class="stamp" style="left:26px;bottom:-22px">DELETED</div>
 </div>
 <div class="ovh q" data-w style="margin-top:70px;font-size:44px">“This is {NW("embarrassing.”")}</div>
 <div class="b" data-w style="margin-top:12px;font-size:30px">Demis Hassabis. The answers were in old&nbsp;papers.</div>
 <div class="src" style="margin-top:14px">TechCrunch, 19 Oct 2025<br>post as quoted there</div>
</div>
'''
# ---------- 6 THE REAL ONE: Erdős's grave (text stays on the board: no overlay on the stone's inscription)
S[6] = f'''
<div class="t" style="left:72px;top:104px;width:936px"><div class="kick y" data-w>20 May 2026</div>
 <div class="h2 ch" data-w style="margin-top:4px;font-size:62px">Nearly 30 years after he died, an AI proved him&nbsp;wrong.</div>
 <div class="b" data-w style="margin-top:14px;font-size:32px">An OpenAI model found endless dot patterns with more matches per dot than he thought&nbsp;possible.</div></div>
{panel('07-erdos-grave', 0, 470, 1080, 736, 'Pictured: Erdős’s grave, Kozma Street Cemetery, Budapest · Dr Varga József · CC BY-SA 3.0', 'center 22%', grad=.13, filt='filter:contrast(1.05)')}
'''
# ---------- 7 WHO CHECKED (Gowers CC BY-SA: no text over the photos)
S[7] = f'''
<div class="t" style="left:72px;top:104px;width:936px"><div class="h2 ch" data-w>This time, <span class="y">who&nbsp;checked?</span></div>
 <div class="b" data-w style="font-size:30px;margin-top:8px">Same day: 9 mathematicians, including Gowers and Alon, posted a checked&nbsp;version.</div></div>
{panel('10-gowers-2011', 0, 300, 540, 740, 'Tim Gowers, Fields Medal 1998 · Martin Greuel · CC BY-SA 2.0 de', '30% 30%', grad=.12)}
{panel('05-noga-alon', 540, 300, 540, 740, 'Noga Alon, 2020 · Nurit Alon · CC BY 4.0', 'center 25%', grad=.12)}
<div class="note" style="left:72px;top:1060px;width:936px" data-w>Also on it: <b>Thomas Bloom</b>, who called October's claim {NW("“a dramatic misrepresentation.”")}</div>
'''
# ---------- 8 HOW: Gauss
S[8] = f'''
<div class="t" style="left:72px;top:104px;width:936px"><div class="h2 ch" data-w style="margin-top:30px">How? <span class="y">Bigger number&nbsp;systems.</span></div></div>
{panel('06-gauss', 0, 300, 1080, 906, 'Pictured: Carl Friedrich Gauss, 1840 painting by Christian Albrecht Jensen · public domain', 'center 22%', grad=.5)}
<div class="ov" style="left:72px;top:850px;width:936px">
 <div class="ovh" data-w style="font-size:50px">Erdős used a square grid: in maths, Gauss's&nbsp;numbers.</div>
 <div class="ovb" data-w style="margin-top:14px">The AI swapped in bigger ones, where more dot pairs sit exactly one match&nbsp;apart.</div>
 <div class="src" style="margin-top:10px">OpenAI, 20 May 2026 · Alon, Bloom, Gowers et al., {NW('arXiv:2605.20695 (preprint)')}</div>
</div>
'''
# ---------- 9 USE IT: the screenshot checklist (exempt slide)
S[9] = f'''
<div class="t" style="left:72px;top:104px;width:936px"><div class="kick y">Screenshot this</div>
<div class="h2 ch" style="margin-top:4px">Next “AI solved X” headline? {NW('Ask 3 things.')}</div></div>
<div class="list" data-art style="left:72px;top:330px;width:936px">
 <div class="it"><div class="n">1</div><div><div class="q2">Who checked it?</div><div class="a">Oct 2025: checked only after the post, and it fell apart. May 2026: 9 mathematicians, same&nbsp;day.</div></div></div>
 <div class="it"><div class="n">2</div><div><div class="q2">Was it already solved?</div><div class="a">Oct 2025: yes, the answers were sitting in old papers. May 2026: no, the result was&nbsp;new.</div></div></div>
 <div class="it"><div class="n">3</div><div><div class="q2">One problem, or all of maths?</div><div class="a">May 2026: one problem. The experts add that the key ideas existed {NW('“at least in retrospect.”')}</div></div></div>
</div>
<div class="src" style="position:absolute;left:72px;top:1168px;width:936px;color:rgba(238,237,230,.7)">@thinksafari · OpenAI · arXiv:2605.20695 (preprint) · TechCrunch</div>
'''
# ---------- 10 CLOSER (CC BY 3.0 photo)
S[10] = f'''
{panel('09-graham-erdos', 0, 96, 1080, 780, 'Erdős (left) with Ron Graham and Fan Chung, Japan, 1986 · Che Graham · CC BY 3.0', '40% 25%', grad=.14)}
<div class="t" style="left:72px;top:890px;width:936px"><div class="h2 ch" data-w style="font-size:46px">Claims are cheap. <span class="y">Checked proofs are&nbsp;rare.</span></div></div>
<div class="cta" data-w style="left:72px;top:960px;width:936px;padding:20px 28px;font-size:31px"><b>Save</b> the checklist for the next AI headline. <b>Send this</b> to the friend who forwards every “AI&nbsp;solved&nbsp;X” headline.
<span>Follow <b>@thinksafari</b> for the next true&nbsp;story.</span></div>
'''

CSS = f'''
{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{HT}px;overflow:hidden;position:relative;color:{CHALK};font-family:I}}
.bg{{position:absolute;inset:0;background:
 radial-gradient(ellipse 600px 380px at 20% 18%,rgba(255,255,255,.06),transparent 70%),
 radial-gradient(ellipse 700px 300px at 80% 80%,rgba(255,255,255,.05),transparent 70%),
 radial-gradient(ellipse 900px 700px at 50% 50%,transparent 50%,rgba(0,0,0,.35))}}
.grain{{position:absolute;inset:0;mix-blend-mode:screen;opacity:.12;pointer-events:none}}
.frame{{position:absolute;inset:0;border:22px solid #6B4A2E;box-shadow:inset 0 0 0 4px #3E2A19,inset 0 0 40px rgba(0,0,0,.45);pointer-events:none;z-index:5}}
.tray{{position:absolute;left:0;right:0;bottom:0;height:54px;background:linear-gradient(#80593A,#5A3D25);box-shadow:0 -6px 12px rgba(0,0,0,.4);z-index:4}}
.stick{{position:absolute;bottom:36px;height:14px;border-radius:5px;z-index:6}}
.ch{{filter:url(#chalk)}}
.lab,.ctr{{position:absolute;top:50px;font-family:I;font-weight:700;font-size:22px;letter-spacing:3px;color:rgba(238,237,230,.72);z-index:6;text-shadow:0 1px 8px rgba(0,0,0,.8)}}
.lab{{left:72px}} .ctr{{right:72px}}
.t,.ov{{position:absolute;z-index:3}}
.kick{{font-family:K;font-weight:700;font-size:40px;line-height:1.1}}
.h1{{font-family:K;font-weight:700;line-height:1.02;text-wrap:balance}}
.h2{{font-family:K;font-weight:700;font-size:70px;line-height:1.05;text-wrap:balance}}
.sub{{font-family:I;font-style:italic;font-weight:500;font-size:32px;line-height:1.32;color:#E2E1D9;text-wrap:pretty}}
.b{{font-family:I;font-weight:500;font-size:36px;line-height:1.34;color:#E2E1D9;text-wrap:pretty}}
.b b{{color:{YEL}}}
.y{{color:{YEL}}} .pk{{color:{PINK}}}
.lbl{{position:absolute;font-family:K;font-weight:700;font-size:34px;line-height:1.15;z-index:3}}
.tag{{position:absolute;font-family:M;font-size:22px;color:rgba(238,237,230,.62);z-index:3}}
.pan{{position:absolute;overflow:hidden;background:#111;z-index:1}}
.pan img{{display:block;width:100%;height:100%;object-fit:cover}}
.grad{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(rgba(14,16,14,0),rgba(14,16,14,.86) 62%,rgba(14,16,14,.94))}}
.pcr{{position:absolute;left:0;right:0;bottom:12px;font-family:M;font-size:22px;line-height:1.3;color:#D2CCBF}}
.ovh{{font-family:K;font-weight:700;font-size:58px;line-height:1.06;color:#fff;text-wrap:balance;text-shadow:0 2px 14px rgba(0,0,0,.7)}}
.ovh.q{{font-size:60px;color:{PINK}}}
.ovb{{font-family:I;font-weight:500;font-size:34px;line-height:1.32;color:#EEE9DD;text-wrap:pretty;text-shadow:0 1px 8px rgba(0,0,0,.6)}}
.ovb b{{color:{YEL}}}
.src{{font-family:M;font-size:22px;line-height:1.35;color:#CFC9BC}}
.tweet{{position:absolute;z-index:3;background:#F7F7F5;color:#14171A;border-radius:18px;padding:20px 22px;box-shadow:0 18px 40px rgba(0,0,0,.55)}}
.tw1{{font-weight:700;font-size:22px;color:#536471}}
.tw2{{font-weight:500;font-size:28px;line-height:1.3;margin-top:8px}}
.stamp{{position:absolute;z-index:4;font-family:I;transform:rotate(-9deg);border:7px solid {RED};color:{RED};font-weight:800;font-size:40px;letter-spacing:5px;padding:2px 16px;border-radius:10px;background:rgba(247,247,245,.92)}}
.note{{position:absolute;z-index:3;border:4px solid {YEL};border-radius:16px;padding:16px 24px;font-size:32px;line-height:1.3;font-weight:500;color:#EEE9DD}}
.note b{{color:{YEL}}}
.ov .note{{position:static}}
.note.pkb{{border-color:{PINK};background:rgba(20,22,20,.55)}}
.list{{position:absolute;z-index:3;display:flex;flex-direction:column;gap:40px}}
.it{{display:flex;gap:26px;align-items:flex-start;border:4px solid rgba(238,237,230,.85);border-radius:18px;padding:34px 30px;background:rgba(255,255,255,.04)}}
.it .n{{font-family:K;font-weight:700;font-size:84px;line-height:.9;color:{YEL};width:56px;flex:none;filter:url(#chalk)}}
.q2{{font-family:K;font-weight:700;font-size:54px;line-height:1.08}}
.a{{font-size:32px;line-height:1.32;color:#DAD8CF;margin-top:8px}}
.cta{{position:absolute;z-index:3;background:{CHALK};color:{BOARD};border-radius:14px;padding:26px 32px;font-size:34px;line-height:1.36;font-weight:500}}
.cta b{{color:#B3261E}}
.cta span{{display:block;margin-top:14px;font-size:30px;color:#2E3A34}}
.cta span b{{color:{BOARD}}}
.next{{position:absolute;left:72px;width:936px;top:1222px;height:60px;z-index:6;display:flex;align-items:center;gap:18px;padding:0 22px;
  border:3px dashed rgba(238,237,230,.55);border-radius:10px;background:rgba(20,26,23,.92)}}
.nl{{font-family:K;font-weight:700;font-size:30px;color:{YEL}}}
.nv{{font-family:I;font-weight:700;font-size:28px;flex:1}}
.na{{font-family:K;font-weight:700;font-size:34px;color:{YEL}}}
.y2{{}}
'''
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" result="n"/>'
        '<feDisplacementMap in="SourceGraphic" in2="n" scale="3"/></filter></svg>')
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

TINT = {5: '#2B2222'}
for n in range(1, N + 1):
    page(n, S[n], TINT.get(n, BOARD))
open(OUT + '/credits.txt', 'w').write('; '.join(CREDITS) + '\n')
print('ok', OUT)

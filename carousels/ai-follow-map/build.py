#!/usr/bin/env python3
"""'Four levels deep' v2: art-directed. One idea carried through every slide = DESCENT.
- Background darkens slide by slide (surface -> B4), like going down a stairwell.
- A depth ruler runs edge-to-edge at the bottom of every slide, so swiping reads as one continuous strip.
- Giant floor numerals (B1..B4) bleed off the right edge as architecture.
- People are set like museum wall labels, not app cards."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'diffusion'))
from build import CSS as BASE, GRAIN  # noqa
N = 8

CSS = BASE + """
.tan  { background: radial-gradient(120% 90% at 20% 10%, #E9DDC6 0%, #DCCBAA 60%, #CDB994 100%); color:var(--ink); }
.deep { background: radial-gradient(120% 90% at 80% 0%, #24201B 0%, #161411 60%, #0D0C0A 100%); color:#F3EDE0; }
.deep .label, .deep .count { color:#8E8676; }
.deep .acc { color:var(--saffron); }
.deep .box { background:#2B2720; border-left-color:var(--saffron); }
.tan .label, .tan .count { color:#5E5548; }
.tan .grain { mix-blend-mode:multiply; opacity:.16; }
.deep .grain { mix-blend-mode:screen; opacity:.06; }
.floor { position:absolute; right:-40px; top:120px; font-weight:600; font-size:560px; line-height:.8; letter-spacing:-.05em;
         color:transparent; -webkit-text-stroke:3px rgba(27,26,23,.13); }
.dark .floor, .deep .floor { -webkit-text-stroke-color: rgba(227,155,45,.20); }
.lift { display:inline-flex; gap:14px; align-items:center; font-family:'Inter'; font-weight:700; font-size:22px; letter-spacing:.16em; }
.lift .b { padding:6px 12px; border:2px solid currentColor; border-radius:4px; }
.wall { padding:26px 0 24px; border-top:2px solid rgba(27,26,23,.18); }
.dark .wall, .deep .wall { border-top-color: rgba(243,237,224,.16); }
.wall .n { font-weight:600; font-size:56px; line-height:1; letter-spacing:-.01em; }
.wall .m { font-family:'Inter'; font-weight:600; font-size:24px; letter-spacing:.12em; text-transform:uppercase; margin-top:12px; color:var(--muted); }
.dark .wall .m, .deep .wall .m { color:#A59C8A; }
.wall .m b { color:var(--ox); letter-spacing:.04em; text-transform:none; font-size:28px; }
.dark .wall .m b, .deep .wall .m b { color:var(--saffron); }
.wall .d { font-style:italic; font-size:36px; line-height:1.28; margin-top:14px; }
.wall .t { font-family:'Inter'; font-size:24px; line-height:1.4; margin-top:12px; color:var(--muted); }
.dark .wall .t, .deep .wall .t { color:#A59C8A; }
.wall .t b { font-weight:700; }
.dark .wall .t b, .deep .wall .t b { color:#F3EDE0; } .light .wall .t b, .tan .wall .t b { color:var(--ink); }
"""

def ruler(i, theme):
    """Continuous depth ruler along the bottom edge of every slide."""
    col = '#E39B2D' if theme in ('dark', 'deep') else '#9E2B25'
    ticks = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{18 if (x // 40) % 5 == 0 else 9}" stroke="{col}" stroke-width="2"/>' for x in range(0, 1081, 40))
    names = ['SURFACE', 'SURFACE', 'B1', 'B2', 'B3', 'B4', 'B4', 'FLOOR 0']
    mark = (f'<circle cx="540" cy="0" r="9" fill="{col}"/>'
            f'<text x="556" y="40" font-family="Inter" font-weight="700" font-size="18" letter-spacing="3" fill="{col}">{names[i-1]}</text>')
    return (f'<svg width="1080" height="60" style="position:absolute; left:0; bottom:40px; overflow:visible;">'
            f'<line x1="0" y1="0" x2="1080" y2="0" stroke="{col}" stroke-width="2"/>{ticks}{mark}</svg>')

def page(i, theme, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="s {theme}">{body}{ruler(i, theme)}<div class="count">{i}/{N}</div>{GRAIN}</div></body></html>"""

def wall(name, medium, handle, desc, tip):
    return f"""<div class="wall"><div class="n">{name}</div><div class="m">{medium} &nbsp;<b>{handle}</b></div>
<div class="d">{desc}</div><div class="t">{tip}</div></div>"""

def lift(b, txt):
    return f'<div class="lift acc"><span class="b">{b}</span><span>{txt}</span></div>'

# Cover: looking straight down a stairwell. Nested slabs, each darker; drifting centre = perspective.
well = ''
for k in range(9):
    s = 1 - k * 0.105
    w, h = 900 * s, 700 * s
    cx, cy = 450 + k * 9, 360 + k * 16
    shade = ['#E39B2D', '#C7862A', '#A87026', '#8A5B21', '#6B471B', '#4F3515', '#382610', '#25190B', '#140E07'][k]
    well += f'<rect x="{cx - w/2:.0f}" y="{cy - h/2:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{shade}"/>'
    if k in (1, 3, 5, 7):
        well += (f'<text x="{cx - w/2 + 18:.0f}" y="{cy - h/2 + 34:.0f}" font-family="Inter" font-weight="700" font-size="20" '
                 f'letter-spacing="3" fill="#1B1A17" opacity=".75">B{(k+1)//2}</text>')

S = {}
S[1] = ('dark', f"""
<svg width="740" height="592" viewBox="0 0 900 720" style="position:absolute; left:170px; top:660px; filter:drop-shadow(0 30px 50px rgba(0,0,0,.5));">{well}</svg>
<div class="label">ThinkSafari · The AI follow map</div>
<h1 style="margin-top:70px; font-size:94px; position:relative;">Everyone follows<br>AI news.<br><span class="acc">Go four floors down.</span></h1>
<div class="sub" style="margin-top:30px; position:relative;">Every floor is slower. Every floor is more real.</div>""")

rows = [('B1', 'Notice', 'Instagram', '60 sec', 34), ('B2', 'Understand', 'YouTube', '20 min', 42),
        ('B3', 'Apply', 'LinkedIn', '5 min a day', 50), ('B4', 'Go deep', 'YouTube', '3.5 hours', 62)]
mp = ''
for k, (b, verb, plat, t, fs) in enumerate(rows):
    mp += f"""<div style="display:flex; align-items:baseline; gap:30px; padding:26px 0 26px {k*44}px; border-top:2px solid rgba(27,26,23,.16);">
<div style="font-family:'Inter'; font-weight:700; font-size:26px; letter-spacing:.12em; width:60px;" class="acc">{b}</div>
<div style="flex:1;"><div style="font-weight:600; font-size:48px; line-height:1;">{verb}</div><div style="font-family:'Inter'; font-size:24px; color:var(--muted); margin-top:6px;">{plat}</div></div>
<div style="font-weight:600; font-style:italic; font-size:{fs}px;">{t}</div></div>"""
S[2] = ('light', f"""
<div class="label">The stairwell</div>
<h2 style="margin-top:60px; font-size:86px;">The deeper you go,<br>the <span class="acc"><i>slower</i></span> time moves.</h2>
<p style="margin-top:30px; max-width:820px;">One minute at the top. An afternoon at the bottom. The slow floors are where AI finally starts to make sense.</p>
<div style="position:absolute; left:96px; right:96px; bottom:150px;">{mp}</div>""")

S[3] = ('light', f"""
<div class="floor">B1</div>
{lift('B1', 'NOTICE · INSTAGRAM · 60 SEC')}
<h2 style="margin-top:40px; font-size:80px; position:relative;">Know what<br>just happened.</h2>
<div style="margin-top:34px; position:relative;">
{wall('Cleo Abram', 'Instagram', '@cleoabram', 'Big tech shifts, explained like a journalist. Hopeful, never hype.', 'Longer version: her YouTube show <b>Huge If True</b>')}
{wall('Varun Mayya', 'Instagram', '@thevarunmayya', 'New AI tools the week they land, from a Bengaluru founder.', 'Look for: <b>what to try</b>, not just what launched')}
{wall('Allie K. Miller', 'Instagram', '@alliekmiller', 'AI news turned into "here&rsquo;s how to use it at work".', 'Also big on <b>LinkedIn</b>')}
</div>""")

net = '<svg width="888" height="300" style="position:absolute; left:96px; bottom:150px;">'
layers = [4, 6, 6, 3]; xs = [40, 300, 560, 840]
pos = [[(xs[i], 20 + (230 / (n - 1)) * j) for j in range(n)] for i, n in enumerate(layers)]
for a, b in zip(pos, pos[1:]):
    for (x1, y1) in a:
        for k, (x2, y2) in enumerate(b):
            net += f'<line x1="{x1}" y1="{y1:.0f}" x2="{x2}" y2="{y2:.0f}" stroke="#1B1A17" stroke-opacity="{0.10 + 0.28 * ((x1 + k) % 3 == 0)}" stroke-width="2"/>'
for L in pos:
    for (x, y) in L:
        net += f'<circle cx="{x}" cy="{y:.0f}" r="15" fill="#E9DDC6" stroke="#9E2B25" stroke-width="3"/>'
net += ('<text x="0" y="292" font-family="Inter" font-weight="700" font-size="18" fill="#5E5548" letter-spacing="3">WORDS IN</text>'
        '<text x="888" y="292" text-anchor="end" font-family="Inter" font-weight="700" font-size="18" fill="#5E5548" letter-spacing="3">NEXT WORD OUT</text></svg>')
S[4] = ('tan', f"""
<div class="floor">B2</div>
{lift('B2', 'UNDERSTAND · YOUTUBE · 20 MIN')}
<h2 style="margin-top:40px; font-size:80px; position:relative;">See how it<br>actually works.</h2>
<div style="margin-top:34px; position:relative;">
{wall('3Blue1Brown', 'YouTube', '@3blue1brown', 'Grant Sanderson animates the maths inside AI, so you can <i>see</i> it instead of memorising it.', 'Start with: <b>"But what is a GPT?"</b> (2024)')}
</div>
{net}""")

S[5] = ('dark', f"""
<div class="floor">B3</div>
{lift('B3', 'APPLY · LINKEDIN · 5 MIN A DAY')}
<h2 style="margin-top:40px; font-size:80px; position:relative;">Use it in your<br>real work.</h2>
<div style="margin-top:34px; position:relative;">
{wall('Ethan Mollick', 'LinkedIn', 'in/emollick', 'A Wharton professor who tests AI on real work and reports what actually happened.', 'Also: newsletter <b>One Useful Thing</b> · book <b>Co-Intelligence</b> (2024)')}
{wall('Andrew Ng', 'LinkedIn', 'in/andrewyng', 'Co-founded Coursera and Google Brain. Calm, weekly, zero drama.', 'Not technical? His course <b>AI for Everyone</b> is built for you.')}
</div>""")

S[6] = ('deep', f"""
<div class="floor">B4</div>
{lift('B4', 'GO DEEP · YOUTUBE · 3.5 HOURS')}
<div style="margin-top:60px; font-weight:600; font-size:210px; line-height:.85; letter-spacing:-.04em; position:relative;" class="acc">3h 31m</div>
<p style="margin-top:28px; font-size:46px; line-height:1.2; position:relative;">One video. All of ChatGPT, from raw internet text to the answer on your screen.</p>
<div style="margin-top:20px; position:relative;">
{wall('Andrej Karpathy', 'YouTube', '@AndrejKarpathy', 'Founding member of OpenAI, former head of AI at Tesla. Made this one for a general audience.', 'Watch: <b>"Deep Dive into LLMs like ChatGPT"</b> (2025)')}
</div>
<div style="position:absolute; left:96px; right:96px; bottom:150px;">
<div style="display:flex; height:58px; border-radius:4px; overflow:hidden; font-family:'Inter'; font-weight:700; font-size:21px; letter-spacing:.12em;">
<div style="flex:1; background:#E39B2D; color:#1B1A17; display:flex; align-items:center; padding-left:22px;">SATURDAY · 1H 45M</div>
<div style="flex:1; background:#3A2A16; color:#F3EDE0; display:flex; align-items:center; padding-left:22px;">SUNDAY · 1H 46M</div></div></div>""")

top = """<svg width="430" height="553" viewBox="0 0 330 420" style="position:absolute; right:-70px; bottom:150px; transform:rotate(-9deg); filter:drop-shadow(0 40px 40px rgba(0,0,0,.55)); overflow:visible;">
<defs><linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="#7A1F1A"/><stop offset=".45" stop-color="#B8352C"/><stop offset="1" stop-color="#5E1612"/></linearGradient></defs>
<ellipse cx="165" cy="400" rx="140" ry="13" fill="#000" opacity=".35"/>
<rect x="156" y="20" width="18" height="100" rx="6" fill="#8E8676"/>
<path d="M40 150 Q165 92 290 150 L182 384 Q165 404 148 384 Z" fill="url(#tg)"/>
<path d="M40 150 Q165 208 290 150" stroke="#000" stroke-width="5" fill="none" opacity=".35"/>
<path d="M66 205 Q165 248 264 205" stroke="#E39B2D" stroke-width="5" fill="none" opacity=".7"/>
<path d="M14 118 q-22 44 0 88 M316 118 q22 44 0 88 M-6 100 q-30 62 0 124 M336 100 q30 62 0 124" stroke="#E39B2D" stroke-width="4" fill="none" opacity=".45" stroke-linecap="round"/>
</svg>"""
S[7] = ('deep', f"""
{top}
<div class="label">The totem</div>
<h2 style="margin-top:60px; font-size:96px; max-width:640px; position:relative;">Awake,<br>or still<br><span class="acc">dreaming?</span></h2>
<p style="margin-top:34px; max-width:560px; position:relative; color:#CFC6B4;">Spin it on anyone before you follow them:</p>
<div style="max-width:560px; position:relative;">
<p style="margin-top:18px;"><span class="acc">i.</span> Do they show where AI <i>fails</i>?</p>
<p style="margin-top:12px;"><span class="acc">ii.</span> Do they name their sources?</p>
<p style="margin-top:12px;"><span class="acc">iii.</span> Do you need them <i>less</i> over time?</p>
</div>
<p style="margin-top:40px; max-width:540px; font-style:italic; font-size:40px; line-height:1.25; position:relative;">If every post says "game-changer", the top never falls.</p>""")

up = ''
for k in range(9):
    s = 0.16 + k * 0.105
    w, h = 900 * s, 520 * s
    up += f'<rect x="{450 - w/2:.0f}" y="{150 - h/2 * .55:.0f}" width="{w:.0f}" height="{h*.55:.0f}" fill="none" stroke="#E39B2D" stroke-opacity="{0.85 - k*0.09:.2f}" stroke-width="2"/>'
up += '<rect x="378" y="128" width="144" height="44" fill="#E39B2D"/>'
S[8] = ('dark', f"""
<div class="label">The way out</div>
<h1 style="margin-top:70px; font-size:96px;">Don't follow more.<br><span class="acc">Follow deeper.</span></h1>
<p style="margin-top:34px; font-size:44px;">Seven people. Four floors. One weekend from scrolling to understanding.</p>
<div class="box" style="margin-top:50px;"><p style="font-size:40px;"><b>Save</b> it for the weekend. <b>Send</b> it to the friend who keeps asking "AI kahan se seekhun?"</p></div>
<svg width="900" height="300" style="position:absolute; left:90px; bottom:190px; overflow:visible;">{up}</svg>
<p style="position:absolute; left:96px; right:96px; bottom:120px; text-align:center; font-family:'Inter'; font-size:28px; color:#CFC6B4;">Floor zero? You're on it. Follow <b style="color:#F3EDE0">@thinksafari</b> · <span style="color:#8E8676">Not sponsored.</span></p>""")

for i, (theme, body) in S.items():
    open(os.path.join(D, f'slide-{i}.html'), 'w').write(page(i, theme, body))
print('wrote', len(S))

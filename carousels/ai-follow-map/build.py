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
N = 9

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
.door { position:absolute; left:96px; right:96px; bottom:104px; font-style:italic; font-size:34px; }
.door .acc { font-style:normal; }
.q { font-style:italic; font-size:46px; line-height:1.3; border-left:6px solid var(--ox); padding-left:30px; }
.dark .q, .deep .q { border-left-color:var(--saffron); }
.dark .wall .t b, .deep .wall .t b { color:#F3EDE0; } .light .wall .t b, .tan .wall .t b { color:var(--ink); }
"""

def ruler(i, theme):
    """Continuous depth ruler along the bottom edge of every slide."""
    col = '#E39B2D' if theme in ('dark', 'deep') else '#9E2B25'
    ticks = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{18 if (x // 40) % 5 == 0 else 9}" stroke="{col}" stroke-width="2"/>' for x in range(0, 1081, 40))
    names = ['SURFACE', 'THE DARK WOOD', 'SURFACE', 'B1', 'B2', 'B3', 'B4', 'THE BOTTOM', 'BACK UP']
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

# Slide content, written at the table of five storytellers:
#   Dante (structure: descent with a guide, then back up to the stars),
#   Scheherazade (every slide ends on a door line that makes you swipe),
#   Hemingway (cut every word that isn't load-bearing),
#   Vyasa (the Abhimanyu twist: knowing the way in, not the way out),
#   Homer (the return: the journey only counts if you come home changed).

def door(t):
    return f'<div class="door acc">{t}</div>'

# Cover: Dante's funnel. Nine rings narrowing downward, each darker.
funnel = ''
for k in range(9):
    rx = 430 - k * 44; ry = 120 - k * 11; cy = 90 + k * 52
    shade = ['#E39B2D', '#C7862A', '#A87026', '#8A5B21', '#6B471B', '#4F3515', '#382610', '#25190B', '#140E07'][k]
    funnel += f'<ellipse cx="450" cy="{cy}" rx="{rx}" ry="{ry}" fill="{shade}"/>'
    if k in (1, 3, 5, 7):
        funnel += (f'<text x="{450 + rx - 30}" y="{cy + 6}" text-anchor="end" font-family="Inter" font-weight="700" '
                   f'font-size="20" letter-spacing="3" fill="#1B1A17" opacity=".7">B{(k+1)//2}</text>')

S = {}
S[1] = ('dark', f"""
<svg width="760" height="524" viewBox="0 0 900 620" style="position:absolute; left:160px; top:740px; filter:drop-shadow(0 30px 50px rgba(0,0,0,.5));">{funnel}</svg>
<div class="label">ThinkSafari · The AI follow map</div>
<h1 style="margin-top:70px; font-size:88px; position:relative;">The best guide<br>to learning AI<br>was written<br><span class="acc">700 years ago.</span></h1>
<div class="sub" style="margin-top:30px; position:relative;">It's a poem about going down.</div>""")

S[2] = ('light', f"""
<div class="label">Italy, about 700 years ago</div>
<h2 style="margin-top:60px; font-size:84px;">A man is lost<br>in a dark wood.</h2>
<div class="q" style="margin-top:40px;">"Midway upon the journey of our life<br>I found myself within a forest dark."</div>
<div class="src" style="margin-top:14px; position:static;">Dante, <i>Inferno</i>, Canto I · tr. Longfellow</div>
<p style="margin-top:40px;">He doesn't escape by running faster. He goes <span class="acc"><b>down</b></span>, circle by circle, with a guide.</p>
<p style="margin-top:22px;">Lost in AI news? Same move.</p>
<div class="box" style="margin-top:34px;">
<div style="font-family:'Inter'; font-weight:700; font-size:22px; letter-spacing:.14em; color:var(--ox);">PICK A GUIDE WHO</div>
<p style="margin-top:14px; font-size:38px;">✓ shows where AI fails<br>✓ names their sources<br>✓ makes you need them <i>less</i> over time</p></div>
{door('↓ Here is the way down.')}""")

rows = [('B1', 'Notice', 'Instagram', '60 sec', 34), ('B2', 'Understand', 'YouTube', '20 min', 42),
        ('B3', 'Apply', 'LinkedIn', '5 min a day', 50), ('B4', 'Go deep', 'YouTube', '3.5 hours', 62)]
mp = ''
for k, (b, verb, plat, t, fs) in enumerate(rows):
    mp += f"""<div style="display:flex; align-items:baseline; gap:30px; padding:24px 0 24px {k*44}px; border-top:2px solid rgba(27,26,23,.16);">
<div style="font-family:'Inter'; font-weight:700; font-size:26px; letter-spacing:.12em; width:60px;" class="acc">{b}</div>
<div style="flex:1;"><div style="font-weight:600; font-size:48px; line-height:1;">{verb}</div><div style="font-family:'Inter'; font-size:24px; color:var(--muted); margin-top:6px;">{plat}</div></div>
<div style="font-weight:600; font-style:italic; font-size:{fs}px;">{t}</div></div>"""
S[3] = ('light', f"""
<div class="label">The stairwell</div>
<h2 style="margin-top:60px; font-size:86px;">The deeper you go,<br>the <span class="acc"><i>slower</i></span> time moves.</h2>
<p style="margin-top:30px; max-width:820px;">A minute at the top. An afternoon at the bottom. The slow floors are where it starts to make sense.</p>
<div style="position:absolute; left:96px; right:96px; bottom:170px;">{mp}</div>
{door('↓ Floor one takes sixty seconds.')}""")

S[4] = ('light', f"""
<div class="floor">B1</div>
{lift('B1', 'NOTICE · INSTAGRAM · 60 SEC')}
<h2 style="margin-top:40px; font-size:80px; position:relative;">Know what<br>just happened.</h2>
<div style="margin-top:30px; position:relative;">
{wall('Cleo Abram', 'Instagram', '@cleoabram', 'Big tech shifts, told like a journalist. Hopeful, never hype.', 'Longer: her YouTube show <b>Huge If True</b>')}
{wall('Varun Mayya', 'Instagram', '@thevarunmayya', 'New AI tools the week they land. From a Bengaluru founder.', 'Watch for: <b>what to try</b>, not just what launched')}
{wall('Allie K. Miller', 'Instagram', '@alliekmiller', 'AI news, turned into how to use it at work.', 'Also big on <b>LinkedIn</b>')}
</div>
{door('But knowing what happened isn’t knowing how. ↓')}""")

net = '<svg width="888" height="280" style="position:absolute; left:96px; bottom:180px;">'
layers = [4, 6, 6, 3]; xs = [40, 300, 560, 840]
pos = [[(xs[i], 20 + (210 / (n - 1)) * j) for j in range(n)] for i, n in enumerate(layers)]
for a, b in zip(pos, pos[1:]):
    for (x1, y1) in a:
        for k, (x2, y2) in enumerate(b):
            net += f'<line x1="{x1}" y1="{y1:.0f}" x2="{x2}" y2="{y2:.0f}" stroke="#1B1A17" stroke-opacity="{0.10 + 0.28 * ((x1 + k) % 3 == 0)}" stroke-width="2"/>'
for L in pos:
    for (x, y) in L:
        net += f'<circle cx="{x}" cy="{y:.0f}" r="15" fill="#E9DDC6" stroke="#9E2B25" stroke-width="3"/>'
net += ('<text x="0" y="272" font-family="Inter" font-weight="700" font-size="18" fill="#5E5548" letter-spacing="3">WORDS IN</text>'
        '<text x="888" y="272" text-anchor="end" font-family="Inter" font-weight="700" font-size="18" fill="#5E5548" letter-spacing="3">NEXT WORD OUT</text></svg>')
S[5] = ('tan', f"""
<div class="floor">B2</div>
{lift('B2', 'UNDERSTAND · YOUTUBE · 20 MIN')}
<h2 style="margin-top:40px; font-size:80px; position:relative;">See how it<br>actually works.</h2>
<div style="margin-top:30px; position:relative;">
{wall('3Blue1Brown', 'YouTube', '@3blue1brown', 'Grant Sanderson animates the maths inside AI. You don’t memorise it. You see it.', 'Start with: <b>"But what is a GPT?"</b> (2024)')}
</div>
{net}
{door('Seeing it is good. Using it is the point. ↓')}""")

S[6] = ('dark', f"""
<div class="floor">B3</div>
{lift('B3', 'APPLY · LINKEDIN · 5 MIN A DAY')}
<h2 style="margin-top:40px; font-size:80px; position:relative;">Use it in your<br>real work.</h2>
<div style="margin-top:30px; position:relative;">
{wall('Ethan Mollick', 'LinkedIn', 'in/emollick', 'A Wharton professor. Tests AI on real work, then tells you what happened.', 'Also: newsletter <b>One Useful Thing</b> · book <b>Co-Intelligence</b> (2024)')}
{wall('Andrew Ng', 'LinkedIn', 'in/andrewyng', 'Co-founded Coursera and Google Brain. Calm. Weekly. No drama.', 'Not technical? His course <b>AI for Everyone</b> is built for you.')}
</div>
{door('Now, the floor almost nobody reaches. ↓')}""")

S[7] = ('deep', f"""
<div class="floor">B4</div>
{lift('B4', 'GO DEEP · YOUTUBE · 3.5 HOURS')}
<div style="margin-top:56px; font-weight:600; font-size:210px; line-height:.85; letter-spacing:-.04em; position:relative;" class="acc">3h 31m</div>
<p style="margin-top:26px; font-size:46px; line-height:1.2; position:relative;">One video. All of ChatGPT, from raw internet text to the answer on your screen.</p>
<div style="margin-top:16px; position:relative;">
{wall('Andrej Karpathy', 'YouTube', '@AndrejKarpathy', 'Founding member of OpenAI. Former head of AI at Tesla. Made this for everyone.', 'Watch: <b>"Deep Dive into LLMs like ChatGPT"</b> (2025)')}
</div>
<div style="position:absolute; left:96px; right:96px; bottom:180px;">
<div style="display:flex; height:58px; border-radius:4px; overflow:hidden; font-family:'Inter'; font-weight:700; font-size:21px; letter-spacing:.12em;">
<div style="flex:1; background:#E39B2D; color:#1B1A17; display:flex; align-items:center; padding-left:22px;">SATURDAY · 1H 45M</div>
<div style="flex:1; background:#3A2A16; color:#F3EDE0; display:flex; align-items:center; padding-left:22px;">SUNDAY · 1H 46M</div></div></div>
{door('But there is a trap at the bottom. ↓')}""")

# Chakravyuh: concentric broken rings, the gap rotating each ring, so the way in never lines up with the way out
vyuh = ''
import math
for k in range(7):
    r = 40 + k * 38
    gap = 0.5; start = k * 1.15
    a0, a1 = start + gap, start + 2 * math.pi
    x0, y0 = 300 + r * math.cos(a0), 300 + r * math.sin(a0)
    x1, y1 = 300 + r * math.cos(a1), 300 + r * math.sin(a1)
    vyuh += f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 1 1 {x1:.1f} {y1:.1f}" stroke="#E39B2D" stroke-opacity="{0.9 - k*0.1:.2f}" stroke-width="5" fill="none" stroke-linecap="round"/>'
vyuh += '<circle cx="300" cy="300" r="12" fill="#E39B2D"/>'
S[8] = ('deep', f"""
<svg width="600" height="600" style="position:absolute; right:-150px; top:330px; opacity:.85;">{vyuh}</svg>
<div class="label">The trap at the bottom</div>
<h2 style="margin-top:60px; font-size:84px; max-width:700px; position:relative;">Abhimanyu knew<br>the way in.<br><span class="acc">Not the way out.</span></h2>
<p style="margin-top:36px; max-width:640px; position:relative;">In the Mahabharata, he breaks into the chakravyuh alone. Nobody taught him the exit.</p>
<p style="margin-top:22px; max-width:640px; position:relative;">That's how most people learn AI. Watch. Read. Go deeper. Never come back up to <i>use</i> any of it.</p>
<div class="box" style="margin-top:40px; max-width:700px; position:relative;"><p style="font-size:38px;"><b>The exit:</b> after every floor, make one thing. A prompt you reuse. A note. A tiny tool.</p></div>
{door('↓ And then, the stars.')}""")

stars = ''.join(f'<circle cx="{(i*97)%1080}" cy="{(i*53)%420 + 20}" r="{1.2 + (i%4)*0.6}" fill="#F3EDE0" opacity="{0.25 + (i%5)*0.12:.2f}"/>' for i in range(70))
S[9] = ('dark', f"""
<svg width="1080" height="460" style="position:absolute; left:0; top:0;">{stars}</svg>
<div class="label" style="position:relative;">Back up</div>
<p style="margin-top:60px; position:relative; color:#CFC6B4;">Dante's whole trip down ends on one line:</p>
<div class="q" style="margin-top:24px; font-size:60px; line-height:1.15; position:relative;">"Thence we came forth<br>to rebehold the <span class="acc">stars</span>."</div>
<h2 style="margin-top:56px; font-size:70px; position:relative;">Go down.<br><span class="acc">Come back up.<br>Build something.</span></h2>
<div class="box" style="margin-top:46px;"><p style="font-size:38px;"><b>Save</b> this map for the weekend. <b>Send</b> it to the friend who keeps asking "AI kahan se seekhun?"</p></div>
<p style="position:absolute; left:96px; right:96px; bottom:150px; font-family:'Inter'; font-size:28px; color:#CFC6B4;">Follow <b style="color:#F3EDE0">@thinksafari</b> for the next floor.<br><span style="font-size:22px; color:#8E8676">Not sponsored. Dante quotes: Longfellow translation, public domain.</span></p>""")
for i, (theme, body) in S.items():
    open(os.path.join(D, f'slide-{i}.html'), 'w').write(page(i, theme, body))
print('wrote', len(S))

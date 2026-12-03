#!/usr/bin/env python3
"""Karpathy 'Deep Dive into LLMs like ChatGPT' in 9 slides, for @thinksafari.
Art idea: the whole carousel is the lecture on fast-forward. A scrubber bar runs along the bottom of every
slide; the playhead advances one chapter per swipe. Cover = a human head made of tokens."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'diffusion'))
from build import CSS as BASE, GRAIN  # noqa
N = 9
CHAPTERS = ['THE STRANGER', 'DATA', 'TOKENS', 'COST', 'BASE MODEL', 'ASSISTANT', 'MAKING THINGS UP', 'PRACTICE', 'USE IT WELL']

CSS = BASE + """
.tan  { background: radial-gradient(120% 90% at 20% 10%, #E9DDC6 0%, #DCCBAA 60%, #CDB994 100%); color:var(--ink); }
.tan .grain { mix-blend-mode:multiply; opacity:.16; }
.tan .label, .tan .count { color:#5E5548; }
.chip { display:inline-block; font-family:'Inter'; font-weight:600; font-size:40px; padding:14px 18px; margin:0 6px 12px 0; border-radius:8px; }
.mini { font-family:'Inter'; font-weight:700; font-size:22px; letter-spacing:.14em; text-transform:uppercase; }
.bubble { border-radius:22px; padding:22px 28px; font-size:36px; line-height:1.3; max-width:760px; }
.col { flex:1; border-top:4px solid var(--ox); padding-top:18px; }
.dark .col { border-top-color:var(--saffron); }
.col .k { font-family:'Inter'; font-weight:700; font-size:22px; letter-spacing:.14em; text-transform:uppercase; color:var(--muted); }
.dark .col .k { color:#A59C8A; }
.col .v { font-weight:600; font-size:40px; line-height:1.1; margin-top:12px; }
.col .sm { font-size:30px; line-height:1.3; margin-top:10px; color:var(--muted); }
.dark .col .sm { color:#CFC6B4; }
"""

def scrub(i, theme):
    """Lecture scrubber: playhead advances one chapter per slide."""
    on_dark = theme == 'dark'
    col = '#E39B2D' if on_dark else '#9E2B25'
    base = 'rgba(243,237,224,.18)' if on_dark else 'rgba(27,26,23,.15)'
    x = 96 + (888 * (i - 1) / (N - 1))
    ticks = ''.join(f'<rect x="{96 + 888*k/(N-1) - 1:.0f}" y="-9" width="2" height="18" fill="{col}" opacity=".5"/>' for k in range(N))
    tc = ['0:00', '0:01', '0:12', '0:40', '0:55', '1:20', '1:50', '2:30', '3:31']
    return (f'<svg width="1080" height="70" style="position:absolute; left:0; bottom:46px; overflow:visible;">'
            f'<rect x="96" y="-3" width="888" height="6" rx="3" fill="{base}"/>'
            f'<rect x="96" y="-3" width="{x-96:.0f}" height="6" rx="3" fill="{col}"/>{ticks}'
            f'<circle cx="{x:.0f}" cy="0" r="13" fill="{col}"/>'
            f'<text x="96" y="44" font-family="Inter" font-weight="700" font-size="18" letter-spacing="3" fill="{col}">{CHAPTERS[i-1]}</text>'
            f'<text x="984" y="44" text-anchor="end" font-family="Inter" font-weight="600" font-size="18" letter-spacing="2" fill="{col}" opacity=".8">3:31:00 LECTURE</text></svg>')
# (timecodes above are not shown; chapters are ours, not the video's official chapter times)

def page(i, theme, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="s {theme}">{body}{scrub(i, theme)}<div class="count">{i}/{N}</div>{GRAIN}</div></body></html>"""

# ---------- Cover: a head in profile, made entirely of word-pieces ----------
words = ('the of and to in is it that for you was on are as with be this have from or one had by '
         'but not what all were we when your can said there use an each which she do how their if will up '
         'other about out many then them these so some her would make like him into time has look two more '
         'write go see number no way could people my than first water been call who oil its now find long '
         'down day did get come made may part ').split()
txt = ''
r = 0
for row in range(46):
    line = ' '.join(words[(row * 7 + k) % len(words)] for k in range(22))
    txt += f'<text x="0" y="{row*17}" font-family="Inter" font-size="15" font-weight="{700 if row%3==0 else 500}">{line}</text>'
head_path = ("M300 40 C 410 40 500 120 510 240 C 516 300 500 330 520 370 L 560 450 C 568 466 556 478 540 480 "
             "L 515 484 C 520 510 512 530 516 548 C 520 570 500 590 470 592 L 420 596 C 410 640 410 690 420 760 "
             "L 120 760 C 140 680 150 620 120 560 C 70 470 60 400 70 320 C 85 160 180 40 300 40 Z")
cover_art = f"""<svg width="540" height="702" viewBox="0 0 600 780" style="position:absolute; right:-30px; bottom:118px; filter:drop-shadow(0 0 40px rgba(227,155,45,.25));">
<defs><clipPath id="hc"><path transform="translate(600,0) scale(-1,1)" d="{head_path}"/></clipPath>
<linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E39B2D"/><stop offset="1" stop-color="#7A4A16"/></linearGradient></defs>
<g clip-path="url(#hc)" fill="url(#hg)">{txt}</g>
<path transform="translate(600,0) scale(-1,1)" d="{head_path}" fill="none" stroke="#E39B2D" stroke-opacity=".35" stroke-width="2"/></svg>"""

S = {}
big_head = cover_art.replace('width="540" height="702"', 'width="900" height="1170"').replace(
    'right:-30px; bottom:118px; filter:drop-shadow(0 0 40px rgba(227,155,45,.25));',
    'right:-330px; top:110px; opacity:.2;')
S[1] = ('dark', f"""
{big_head}
<style>@keyframes b{{50%{{opacity:0}}}}</style>
<div class="label" style="position:relative;">ThinkSafari · 3.5-hour lecture, 9 slides</div>
<div style="position:absolute; right:96px; top:250px; background:#F3EDE0; color:#1B1A17; border-radius:30px 30px 6px 30px;
            padding:24px 34px; font-family:'Inter'; font-weight:600; font-size:38px;">Who am I really talking to?</div>
<div style="position:absolute; left:96px; top:420px; display:flex; gap:18px; align-items:center;">
  <div style="width:62px; height:62px; border-radius:50%; background:#E39B2D; color:#1B1A17; font-family:'Inter'; font-weight:700;
              font-size:24px; display:flex; align-items:center; justify-content:center;">AI</div>
  <div class="mini" style="color:#A59C8A;">typing…</div></div>
<div style="position:absolute; left:96px; right:96px; top:520px; font-weight:600; font-size:132px; line-height:.98; letter-spacing:-.025em;">
You're talking to a simulation of a <span class="acc">str</span><span style="display:inline-block; width:62px; height:112px; background:#E39B2D; vertical-align:-12px; margin-left:6px;"></span></div>
<div style="position:absolute; left:96px; right:96px; bottom:150px; display:flex; justify-content:space-between; align-items:flex-end;">
  <div class="sub" style="font-size:38px; max-width:640px;">Finish the sentence. It's how an OpenAI founding member explains ChatGPT.</div>
  <div style="flex:none; width:104px; height:104px; border-radius:50%; background:#E39B2D; color:#1B1A17; font-family:'Inter'; font-weight:700; font-size:56px; display:flex; align-items:center; justify-content:center;">→</div></div>""")

S[2] = ('light', """
<div class="label">Step 1 · Download the internet</div>
<div class="sub" style="margin-top:44px; font-size:40px;"><span class="acc" style="font-style:normal; font-weight:600;">…stranger.</span> Here's how that stranger gets built.</div>
<h2 style="margin-top:34px; font-size:84px;">It starts by reading<br><span class="acc">the internet.</span></h2>
<p style="margin-top:30px;">Companies crawl the web, then throw most of it away: spam, junk, duplicates. What's left is a giant pile of clean text.</p>
<div style="display:flex; gap:40px; margin-top:56px;">
  <div class="col"><div class="k">One public example</div><div class="v">FineWeb</div><div class="sm">the dataset Karpathy uses to explain this step</div></div>
  <div class="col"><div class="k">Size</div><div class="v acc">~44 TB</div><div class="sm">of filtered web text</div></div>
  <div class="col"><div class="k">In AI units</div><div class="v acc">~15 trillion</div><div class="sm">tokens (next slide)</div></div>
</div>
<p style="margin-top:60px; font-style:italic; color:var(--muted);">That's the raw material. No answers, no manners. Just text.</p>""")

chips = [('Chat', '#F2C98A'), ('G', '#E3A0A0'), ('PT', '#A8C7A0'), (' isn', '#9FB7D9'), ("'t", '#D7B2E0'), (' magic', '#F2C98A'), ('.', '#E3A0A0')]
S[3] = ('light', f"""
<div class="label">Step 2 · Chop it into tokens</div>
<h2 style="margin-top:60px; font-size:84px;">AI doesn't read words.<br>It reads <span class="acc">pieces.</span></h2>
<p style="margin-top:30px;">All that text is chopped into small chunks called tokens, a bit like syllables. Each piece gets a number.</p>
<div style="margin-top:60px;">{''.join(f'<span class="chip" style="background:{c}; color:#1B1A17;">{t.replace(" ", "&nbsp;")}</span>' for t, c in chips)}</div>
<div class="mini" style="color:var(--muted); margin-top:6px;">Illustration · real splits vary by model</div>
<div class="box" style="margin-top:56px;"><p style="font-size:40px;">A model like GPT-4 knows about <span class="acc"><b>100,000</b></span> different pieces. That's its whole alphabet.</p></div>
<p style="margin-top:34px; color:var(--muted); font-size:36px;">This is also why it can stumble on spelling and counting letters: it never sees the letters.</p>""")

S[4] = ('dark', """
<div class="label">How much does it cost?</div>
<p style="margin-top:70px; font-size:44px; color:#CFC6B4;">Training GPT-2 in 2019 cost about</p>
<div style="font-weight:600; font-size:220px; line-height:.9; letter-spacing:-.04em; margin-top:10px;" class="acc">$40,000</div>
<p style="margin-top:50px; font-size:44px; color:#CFC6B4;">Karpathy later rebuilt it himself for about</p>
<div style="font-weight:600; font-size:150px; line-height:.9; letter-spacing:-.03em; margin-top:10px;">$672</div>
<p style="margin-top:50px; font-size:42px;">Same recipe. Cheaper kitchen. That's why there are suddenly so many AI models.</p>
<div class="src" style="position:absolute; left:96px; bottom:150px;">GPT-2: ~1.5 billion parameters, ~100 billion tokens of training text. Figures as cited in the lecture.</div>""")

S[5] = ('light', """
<div class="label">Step 3 · The base model</div>
<h2 style="margin-top:60px; font-size:84px;">At first, it's just<br><span class="acc">autocomplete.</span></h2>
<p style="margin-top:30px;">After months of training on that text, you get a "base model". It doesn't answer you. It just continues whatever you type, like the internet would.</p>
<div style="margin-top:56px;">
  <div class="mini" style="color:var(--muted);">You type</div>
  <div class="bubble" style="background:#1B1A17; color:#F6F1E7; margin-top:12px;">What is the capital of France?</div>
  <div class="mini" style="color:var(--muted); margin-top:30px;">A base model might continue</div>
  <div class="bubble" style="background:#EFE4CC; margin-top:12px; font-style:italic;">What is the capital of Germany? What is the capital of Spain? Quiz answers at the bottom of the page…</div>
  <div class="mini" style="color:var(--muted); margin-top:14px;">Illustration</div>
</div>""")

S[6] = ('light', """
<div class="label">Step 4 · Teaching it to be an assistant</div>
<h2 style="margin-top:60px; font-size:80px;">Then humans show it<br>how a good answer <span class="acc">sounds.</span></h2>
<p style="margin-top:30px;">Companies hire people to write thousands of ideal conversations, following long rulebooks: be helpful, be honest, be harmless. The model learns to imitate them.</p>
<div class="box" style="margin-top:56px;"><p style="font-size:42px; line-height:1.25;">So every reply is roughly: <i>"what would one of those trained writers probably say here?"</i></p></div>
<p style="margin-top:44px; font-size:46px; line-height:1.2;">That's the <span class="acc"><b>stranger</b></span> from slide 1.</p>""")

# Swiss cheese wedge
holes = [(250, 300, 34), (380, 250, 22), (330, 390, 40), (470, 360, 26), (190, 410, 20), (420, 450, 18), (560, 420, 30)]
cheese = ('<svg width="420" height="285" viewBox="120 140 620 420" style="position:absolute; right:30px; bottom:170px; transform:rotate(-6deg); '
          'filter:drop-shadow(0 22px 26px rgba(0,0,0,.22));"><defs><mask id="m"><rect x="0" y="0" width="900" height="900" fill="#fff"/>'
          + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#000"/>' for x, y, r in holes) +
          '</mask></defs><path d="M140 520 L700 520 L700 300 L140 200 Z" fill="#E8B84A" mask="url(#m)"/>'
          '<path d="M140 200 L700 300 L700 330 L140 230 Z" fill="#F3D27A" mask="url(#m)"/></svg>')
S[7] = ('tan', f"""
<div class="label">Why it makes things up</div>
<h2 style="margin-top:60px; font-size:80px;">It was never taught<br>to say <span class="acc">"I don't know."</span></h2>
<p style="margin-top:30px; max-width:880px;">The example answers it learned from always sound confident. So when it doesn't know, it does what it learned: it sounds confident anyway.</p>
<p style="margin-top:22px; max-width:880px;"><b>The fixes:</b> train it to admit gaps, and give it tools like web search and a calculator.</p>
<div style="margin-top:40px; max-width:470px;">
<div class="mini acc">The Swiss cheese</div>
<p style="margin-top:10px; font-size:36px;">Brilliant at hard maths. Then randomly unsure whether 9.11 or 9.9 is bigger. Full of holes, in odd places.</p></div>
{cheese}""")

S[8] = ('dark', """
<div class="label">Step 5 · Practice problems</div>
<h2 style="margin-top:60px; font-size:80px;">Think of a<br><span class="acc">school textbook.</span></h2>
<div style="display:flex; gap:34px; margin-top:56px;">
  <div class="col"><div class="k">The chapter</div><div class="v">Reading</div><div class="sm">= training on the internet</div></div>
  <div class="col"><div class="k">Worked examples</div><div class="v">Copying</div><div class="sm">= learning from human-written answers</div></div>
  <div class="col"><div class="k">Exercises</div><div class="v acc">Practising</div><div class="sm">= trying again and again, rewarded when right</div></div>
</div>
<p style="margin-top:60px;">That last step is newer. When DeepSeek's researchers trained a model this way, it started writing <i>"wait"</i> and re-checking its own work. Nobody told it to. They called it an <span class="acc">"aha moment"</span>.</p>
<div class="src" style="position:absolute; left:96px; bottom:150px;">DeepSeek-R1 paper, January 2025. "Thinking" models write long working notes before answering.</div>""")

S[9] = ('dark', """
<div class="label">So how do you use it?</div>
<h1 style="margin-top:70px; font-size:92px;">A tool,<br><span class="acc">not an oracle.</span></h1>
<p style="margin-top:40px;">Use it for first drafts and ideas. Check anything that matters. Ask for sources. Let it use search or code for facts and maths.</p>
<div class="box" style="margin-top:56px;"><p style="font-size:40px;"><b>Save</b> this. <b>Send</b> it to the friend who says "ChatGPT ne bola hai, toh sahi hoga."</p></div>
<p style="margin-top:46px; font-family:'Inter'; font-size:28px; color:#CFC6B4;">Full lecture: Andrej Karpathy, <b style="color:#F3EDE0">"Deep Dive into LLMs like ChatGPT"</b> (YouTube, 2025). Worth every minute.</p>
<p style="margin-top:18px; font-family:'Inter'; font-size:28px; color:#CFC6B4;">Follow <b style="color:#F3EDE0">@thinksafari</b> · <span style="color:#8E8676">Summary by us. Not affiliated.</span></p>""")

for i, (theme, body) in S.items():
    open(os.path.join(D, f'slide-{i}.html'), 'w').write(page(i, theme, body))
print('wrote', len(S))

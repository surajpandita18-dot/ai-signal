#!/usr/bin/env python3
"""'Four levels deep' AI follow-roadmap carousel for @thinksafari. Reuses the diffusion carousel's CSS + fonts."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'diffusion'))
from build import CSS as BASE, GRAIN  # noqa (also rewrites diffusion html, harmless)
N = 8

CSS = BASE + """
.pill { display:inline-block; font-family:'Inter'; font-weight:700; font-size:20px; letter-spacing:.14em; text-transform:uppercase; padding:8px 16px; border-radius:999px; border:2px solid currentColor; }
.card { display:flex; gap:28px; align-items:flex-start; padding:30px 0; border-top:2px solid rgba(27,26,23,.14); }
.dark .card { border-top-color: rgba(243,237,224,.14); }
.mono { flex:none; width:92px; height:92px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-weight:600; font-size:40px; background:#E9DDC4; color:var(--ox); }
.dark .mono { background:#2E2A23; color:var(--saffron); }
.who { font-weight:600; font-size:44px; line-height:1.05; }
.handle { font-family:'Inter'; font-weight:700; font-size:30px; color:var(--ox); margin-top:6px; }
.dark .handle { color:var(--saffron); }
.why { font-size:36px; line-height:1.28; margin-top:10px; }
.start { font-family:'Inter'; font-size:25px; line-height:1.4; color:var(--muted); margin-top:10px; }
.dark .start { color:#A59C8A; }
.start b { color:var(--ink); } .dark .start b { color:#F3EDE0; }
.gauge { position:absolute; right:96px; top:180px; display:flex; flex-direction:column; gap:10px; align-items:flex-end; font-family:'Inter'; font-weight:700; font-size:20px; letter-spacing:.12em; }
.gauge div { padding:6px 12px; border-radius:4px; color:var(--muted); opacity:.45; }
.gauge .on { opacity:1; background:var(--ox); color:#F6F1E7; }
.dark .gauge .on { background:var(--saffron); color:#1B1A17; }
.dark .gauge div { color:#A59C8A; }
.clock { font-weight:600; font-size:150px; line-height:.9; letter-spacing:-.03em; }
"""

def gauge(n):
    return '<div class="gauge">' + ''.join(
        f'<div class="{"on" if i == n else ""}">Level {i}</div>' for i in range(1, 5)) + '</div>'

def card(mono, who, handle, why, start):
    return f"""<div class="card"><div class="mono">{mono}</div><div>
<div class="who">{who}</div><div class="handle">{handle}</div>
<div class="why">{why}</div><div class="start">{start}</div></div></div>"""

def page(i, theme, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="s {theme}">{body}<div class="count">{i}/{N}</div>{GRAIN}</div></body></html>"""

# Cover visual: four floors receding downward, each one narrower and darker = deeper
floors = ''
for k in range(4):
    w = 820 - k * 150; x = (1080 - w) / 2 - 96; y = k * 118
    op = .95 - k * .12
    col = ['#E39B2D', '#C9852A', '#A06A24', '#6E4A1C'][k]
    floors += (f'<g transform="translate({x},{y})"><path d="M0 40 L{w} 40 L{w-60} 100 L60 100 Z" fill="{col}" opacity="{op}"/>'
               f'<text x="{w/2}" y="80" text-anchor="middle" font-family="Inter" font-weight="700" font-size="22" letter-spacing="3" fill="#1B1A17">LEVEL {k+1}</text></g>')

S = {}
S[1] = ('dark', f"""
<div class="label">ThinkSafari · The AI follow map</div>
<h1 style="margin-top:70px; font-size:100px;">Everyone follows<br>AI news.<br><span class="acc">Go four levels deeper.</span></h1>
<div class="sub" style="margin-top:34px;">Each level is slower.<br>Each level is more real.</div>
<svg width="888" height="520" style="position:absolute; left:96px; bottom:90px; overflow:visible;">{floors}
<text x="444" y="515" text-anchor="middle" font-family="Newsreader" font-style="italic" font-size="34" fill="#A59C8A">↓ swipe to go down</text></svg>""")

# The map: time per level grows, like time slowing in a dream
rows = [('1', 'Notice', 'Instagram', '60 sec'), ('2', 'Understand', 'YouTube', '20 min'),
        ('3', 'Apply', 'LinkedIn', '5 min a day'), ('4', 'Go deep', 'YouTube', '3.5 hours')]
mp = ''
for k, (n, verb, plat, t) in enumerate(rows):
    mp += f"""<div style="display:flex; align-items:center; gap:26px; margin-left:{k*56}px; padding:22px 0; border-top:2px solid rgba(27,26,23,.14);">
<div style="font-weight:600; font-size:64px; width:60px;" class="acc">{n}</div>
<div style="flex:1;"><div style="font-weight:600; font-size:46px;">{verb}</div><div class="start" style="margin-top:2px;">{plat}</div></div>
<div style="font-family:'Inter'; font-weight:700; font-size:{30 + k*6}px;">{t}</div></div>"""
S[2] = ('light', f"""
<div class="label">The map</div>
<h2 style="margin-top:60px;">The deeper you go,<br>the <span class="acc">slower</span> time moves.</h2>
<p style="margin-top:30px;">Level 1 takes a minute. Level 4 takes an afternoon. That's the point: the slow levels are where AI actually starts to make sense.</p>
<div style="position:absolute; left:96px; right:96px; bottom:110px;">{mp}</div>""")

S[3] = ('light', f"""
{gauge(1)}
<div class="label">Level 1 · Notice</div>
<div style="margin-top:56px;"><span class="pill acc">Instagram · 60 sec</span></div>
<h2 style="margin-top:28px; font-size:70px;">Know what just<br>happened.</h2>
<div style="margin-top:36px;">
{card('C', 'Cleo Abram', '@cleoabram', 'Journalist-quality explainers on big tech shifts. Optimistic, never hype.', 'Her long show: <b>Huge If True</b> on YouTube')}
{card('V', 'Varun Mayya', '@thevarunmayya', 'New AI tools the week they drop, from a Bengaluru founder.', 'Watch for: <b>what to try, not just what launched</b>')}
{card('A', 'Allie K. Miller', '@alliekmiller', 'Turns AI news into "here&rsquo;s how to use it at work".', 'Also big on <b>LinkedIn</b>')}
</div>""")

S[4] = ('dark', f"""
{gauge(2)}
<div class="label">Level 2 · Understand</div>
<div style="margin-top:56px;"><span class="pill acc">YouTube · 20 min</span></div>
<h2 style="margin-top:28px; font-size:70px;">See how it<br>actually works.</h2>
<div style="margin-top:36px;">
{card('3', '3Blue1Brown', 'YouTube · @3blue1brown', 'Grant Sanderson animates the maths behind AI so you can <i>see</i> it. No equations needed to follow along.', 'Start with: <b>"But what is a GPT?"</b> (2024)')}
</div>
<p style="margin-top:40px; color:#CFC6B4;">One video here teaches more than a month of headlines.</p>
<svg width="888" height="330" style="position:absolute; left:96px; bottom:96px;"><line x1="40" y1="22" x2="300" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="22" x2="300" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="22" x2="300" y2="122" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="22" x2="300" y2="172" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="22" x2="300" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="22" x2="300" y2="272" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="122" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="172" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="105" x2="300" y2="272" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="189" x2="300" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="189" x2="300" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="189" x2="300" y2="122" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="189" x2="300" y2="172" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="189" x2="300" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="189" x2="300" y2="272" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="272" x2="300" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="272" x2="300" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="272" x2="300" y2="122" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="40" y1="272" x2="300" y2="172" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="272" x2="300" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="40" y1="272" x2="300" y2="272" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="22" x2="560" y2="22" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="22" x2="560" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="22" x2="560" y2="122" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="22" x2="560" y2="172" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="22" x2="560" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="22" x2="560" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="72" x2="560" y2="22" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="72" x2="560" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="72" x2="560" y2="122" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="72" x2="560" y2="172" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="72" x2="560" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="72" x2="560" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="122" x2="560" y2="22" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="122" x2="560" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="122" x2="560" y2="122" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="122" x2="560" y2="172" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="122" x2="560" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="122" x2="560" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="172" x2="560" y2="22" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="172" x2="560" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="172" x2="560" y2="122" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="172" x2="560" y2="172" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="172" x2="560" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="172" x2="560" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="222" x2="560" y2="22" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="222" x2="560" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="222" x2="560" y2="122" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="222" x2="560" y2="172" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="222" x2="560" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="222" x2="560" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="272" x2="560" y2="22" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="272" x2="560" y2="72" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="272" x2="560" y2="122" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="272" x2="560" y2="172" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="300" y1="272" x2="560" y2="222" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="300" y1="272" x2="560" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="22" x2="840" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="22" x2="840" y2="147" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="560" y1="22" x2="840" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="72" x2="840" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="72" x2="840" y2="147" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="560" y1="72" x2="840" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="122" x2="840" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="122" x2="840" y2="147" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="560" y1="122" x2="840" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="172" x2="840" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="172" x2="840" y2="147" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="560" y1="172" x2="840" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="222" x2="840" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="222" x2="840" y2="147" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="560" y1="222" x2="840" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="272" x2="840" y2="22" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><line x1="560" y1="272" x2="840" y2="147" stroke="#E39B2D" stroke-opacity="0.37" stroke-width="2"/><line x1="560" y1="272" x2="840" y2="272" stroke="#E39B2D" stroke-opacity="0.12" stroke-width="2"/><circle cx="40" cy="22" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="40" cy="105" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="40" cy="189" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="40" cy="272" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="300" cy="22" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="300" cy="72" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="300" cy="122" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="300" cy="172" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="300" cy="222" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="300" cy="272" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="560" cy="22" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="560" cy="72" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="560" cy="122" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="560" cy="172" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="560" cy="222" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="560" cy="272" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="840" cy="22" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="840" cy="147" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><circle cx="840" cy="272" r="16" fill="#2B2720" stroke="#E39B2D" stroke-width="3"/><text x="0" y="322" font-family="Inter" font-size="20" fill="#A59C8A" letter-spacing="2">WORDS IN</text><text x="888" y="322" text-anchor="end" font-family="Inter" font-size="20" fill="#A59C8A" letter-spacing="2">NEXT WORD OUT</text></svg>""")

S[5] = ('light', f"""
{gauge(3)}
<div class="label">Level 3 · Apply</div>
<div style="margin-top:56px;"><span class="pill acc">LinkedIn · 5 min a day</span></div>
<h2 style="margin-top:28px; font-size:70px;">Use it in<br>your real work.</h2>
<div style="margin-top:36px;">
{card('E', 'Ethan Mollick', 'linkedin.com/in/emollick', 'Wharton professor who tests AI on real work and reports what happened.', 'Also: newsletter <b>One Useful Thing</b> · book <b>Co-Intelligence</b> (2024)')}
{card('A', 'Andrew Ng', 'linkedin.com/in/andrewyng', 'Co-founded Coursera and Google Brain. Calm, weekly, zero drama.', 'For non-tech people: his course <b>AI for Everyone</b>')}
</div>""")

S[6] = ('dark', f"""
{gauge(4)}
<div class="label">Level 4 · Go deep</div>
<div style="margin-top:56px;"><span class="pill acc">YouTube · 3.5 hours</span></div>
<div class="clock acc" style="margin-top:40px;">3h 31m</div>
<p style="margin-top:20px; font-size:46px; line-height:1.2;">One video. The whole of ChatGPT, from raw internet text to the answer on your screen.</p>
<div style="margin-top:24px;">
{card('K', 'Andrej Karpathy', 'YouTube · @AndrejKarpathy', 'Founding member of OpenAI, former head of AI at Tesla. Explains it for a general audience.', 'Watch: <b>"Deep Dive into LLMs like ChatGPT"</b> (2025). Split it over a weekend.')}
</div>
<div style="position:absolute; left:96px; right:96px; bottom:110px;">
<div style="display:flex; height:64px; border-radius:6px; overflow:hidden; font-family:'Inter'; font-weight:700; font-size:22px; letter-spacing:.1em;">
<div style="flex:1; background:#E39B2D; color:#1B1A17; display:flex; align-items:center; padding-left:22px;">SATURDAY · 1H 45M</div>
<div style="flex:1; background:#6E4A1C; color:#F3EDE0; display:flex; align-items:center; padding-left:22px;">SUNDAY · 1H 46M</div></div>
<div class="cap" style="text-align:left; margin-top:14px;">Pause anytime. It is built to be watched in pieces.</div></div>""")

# Totem: a spinning top
top = """<svg width="330" height="420" viewBox="0 0 330 420" style="position:absolute; right:70px; bottom:110px; transform:rotate(-8deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.22));">
<ellipse cx="165" cy="398" rx="120" ry="14" fill="#1B1A17" opacity=".12"/>
<rect x="155" y="30" width="20" height="90" rx="6" fill="#6B6355"/>
<path d="M45 150 Q165 95 285 150 L180 380 Q165 400 150 380 Z" fill="#9E2B25"/>
<path d="M45 150 Q165 205 285 150" stroke="#1B1A17" stroke-width="5" fill="none" opacity=".35"/>
<path d="M70 200 Q165 240 260 200" stroke="#F6F1E7" stroke-width="6" fill="none" opacity=".5"/>
<path d="M20 120 q-20 40 0 80 M310 120 q20 40 0 80 M0 105 q-26 55 0 110 M330 105 q26 55 0 110" stroke="#9E2B25" stroke-width="5" fill="none" opacity=".4" stroke-linecap="round"/>
</svg>"""
S[7] = ('light', f"""
<div class="label">Your totem</div>
<h2 style="margin-top:60px;">How to tell a real AI voice from a dream.</h2>
<p style="margin-top:34px; max-width:560px;">Before you follow anyone, ask three things:</p>
<div style="margin-top:26px; max-width:580px;">
<p style="margin-top:14px;"><span class="acc"><b>1.</b></span> Do they show where AI <i>fails</i>?</p>
<p style="margin-top:14px;"><span class="acc"><b>2.</b></span> Do they name their sources?</p>
<p style="margin-top:14px;"><span class="acc"><b>3.</b></span> Do you need them <i>less</i> over time?</p>
</div>
<div class="box" style="margin-top:44px; max-width:530px;"><p style="font-size:38px;">If every post says "game-changer", the top never falls. You're still dreaming.</p></div>
{top}""")

S[8] = ('dark', f"""
<div class="label">The way out</div>
<h1 style="margin-top:70px; font-size:90px;">Don't follow more.<br><span class="acc">Follow deeper.</span></h1>
<p style="margin-top:40px; font-size:44px;">Seven people. Four levels. One weekend to go from scrolling to understanding.</p>
<div class="box" style="margin-top:60px;"><p style="font-size:40px;"><b>Save</b> this map for the weekend. <b>Send</b> it to the friend who keeps asking "AI kahan se seekhun?"</p></div>
<p style="margin-top:46px; font-family:'Inter'; font-size:30px; color:#CFC6B4;">And Level 0? You're on it. Follow <b style="color:#F3EDE0">@thinksafari</b></p>
<svg width="888" height="300" style="position:absolute; left:96px; bottom:190px; opacity:.55; transform:scale(.5); transform-origin:bottom center; overflow:visible;">{floors}</svg>
<div class="src" style="position:absolute; left:96px; bottom:70px;">Not sponsored. Nobody on this list paid or was asked to be on it.</div>""")

for i, (theme, body) in S.items():
    open(os.path.join(D, f'slide-{i}.html'), 'w').write(page(i, theme, body))
print('wrote', len(S))

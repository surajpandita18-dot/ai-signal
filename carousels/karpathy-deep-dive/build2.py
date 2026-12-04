#!/usr/bin/env python3
"""Karpathy 'Deep Dive into LLMs like ChatGPT', v2 (photo-first, watch-guide engine), for @thinksafari.
Story engine: ANNOTATED WATCH GUIDE. The deck is the lecture's own player: a scrubber across the top of every
slide carries tick marks at the real chapter times, and the playhead sits at the moment each slide comes from
(▶ h:mm:ss chip). Slide 9 is the tickable watch guide (the save slide). A real photo is the main visual on
every other slide; credits are auto-built into v2/credits.txt.
Photos live OUTSIDE the repo: KARPATHY_PHOTOS=~/Projects/ai-signal/series/carousels/photos/karpathy-deep-dive
Build:  KARPATHY_PHOTOS=... python3 build2.py && NODE_PATH=../diffusion/node_modules node render2.cjs
"""
import os, glob
D = os.path.dirname(os.path.abspath(__file__))
NMF = f"file://{D}/../diffusion/node_modules"
PH = os.path.expanduser(os.environ.get('KARPATHY_PHOTOS', '~/Projects/ai-signal/series/carousels/photos/karpathy-deep-dive'))
OUT = os.path.join(D, 'v2'); os.makedirs(OUT, exist_ok=True)
N = 10
INK, PAPER, SAF, OX, MUTE = '#1B1A17', '#F6F1E7', '#E39B2D', '#9E2B25', '#6B6355'
LEN = 3 * 3600 + 31 * 60          # lecture length ≈ 3:31:00
def sec(t):
    h, m, s_ = (int(x) for x in t.split(':')); return h * 3600 + m * 60 + s_
# Chapter moments (from the timestamped summary; approximate, ±1 min). Ticks on every scrubber.
TICKS = ['0:02:13', '0:11:48', '0:33:33', '0:43:27', '1:02:51', '1:20:33', '1:33:42', '2:01:11', '2:10:06', '2:28:52']
# per slide: (chapter label, timestamp shown or None, playhead position as a time)
CH = {1: ('START', None, '0:00:00'), 2: ('DATA', '0:02:13', '0:02:13'), 3: ('TOKENS', '0:11:48', '0:11:48'),
      4: ('COST', '0:33:33', '0:33:33'), 5: ('BASE MODEL', '0:43:27', '0:43:27'), 6: ('WHO’S REPLYING', '1:17:40', '1:17:40'),
      7: ('MAKING THINGS UP', '1:20:33', '1:20:33'), 8: ('PRACTICE', '2:11:36', '2:11:36'), 9: ('WATCH GUIDE', None, '3:31:00'),
      10: ('THE END', None, '3:31:00')}
NEXT = {1: 'Before it imitates anyone: 44 TB', 2: 'Why it can’t see letters', 3: 'What training it cost',
        4: 'The first thing that comes out', 5: 'Who’s really replying', 6: 'Why it sounds sure when it’s wrong',
        7: 'How it learns to think', 8: 'Your watch guide, with timestamps', 9: 'The one rule he ends on', 10: None}


def photo(key):
    fs = sorted(glob.glob(f'{PH}/{key}*'))
    assert fs, f'missing photo {key} in {PH}'
    return 'file://' + fs[0]


CREDITS = []
def lic(t):
    for l in ('CC BY-SA 4.0', 'CC BY-SA 3.0', 'CC BY 4.0', 'CC BY 3.0', 'CC BY 2.0', 'public domain', 'CC0'):
        t = t.replace(l, f'<span style="white-space:nowrap">{l}</span>')
    return t

def panel(key, x, y, w, h, credit, pos='center', zoom=1, grad=.4, extra='', cred_inside=True, origin=None):
    """Photo panel. The credit sits inside on a dark gradient (data-cap: not counted as art),
    or, with cred_inside=False, is only collected here and printed by the slide next to the photo."""
    CREDITS.append(credit)
    img = f'<img src="{photo(key)}" style="object-position:{pos};transform:scale({zoom});transform-origin:{origin or pos}">'
    if not cred_inside:
        return f'<div class="pan" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{img}{extra}</div>'
    pl, pr = max(24, 72 - x), max(24, x + w - 1008)
    g = f'<div class="grad" data-cap style="height:{grad*100:.0f}%"></div>' if grad else ''
    return (f'<div class="pan" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{img}{extra}'
            f'{g}<div class="pcr" data-cap style="padding-left:{pl}px;padding-right:{pr}px">{lic(credit)}</div></div>')

def top(i, dark=False):
    """Chrome: chapter label + timestamp chip + counter + the lecture scrubber (ticks = real chapter times)."""
    col = SAF if dark else OX
    base = 'rgba(243,237,224,.22)' if dark else 'rgba(27,26,23,.16)'
    X = lambda t: 90 + 900 * sec(t) / LEN   # playhead stays inside the 72px margins
    name, ts, at = CH[i]
    x = X(at)
    ticks = ''.join(f'<rect x="{X(t) - 1.5:.1f}" y="12" width="3" height="16" fill="{col}" opacity=".6"/>' for t in TICKS)
    chip = f'<span class="ts" style="background:{col};color:{INK if dark else "#fff"}">▶ {ts}</span>' if ts else ''
    return (f'<div class="top" style="color:{col}"><span class="tl">{chip}<span>{name}</span></span>'
            f'<span style="color:{"#CFC6B4" if dark else MUTE}">{i:02d} / {N:02d}</span></div>'
            f'<svg class="scrub" width="1080" height="40"><rect x="72" y="17" width="936" height="6" rx="3" fill="{base}"/>'
            + (f'<rect x="72" y="17" width="{x-72:.0f}" height="6" rx="3" fill="{col}"/>' if x > 110 else '') + f'{ticks}'
            f'<circle cx="{x:.0f}" cy="20" r="14" fill="{col}" stroke="{INK if dark else PAPER}" stroke-width="4"/></svg>')

def nxt(i):
    t = NEXT[i]
    if not t:
        return ''
    return f'<div class="next"><span class="nl">NEXT</span><span class="nv">{t}</span><span class="na">→</span></div>'

NW = lambda t: f'<span style="white-space:nowrap">{t}</span>'
S = {}

# 1 · COVER: Karpathy at a lectern + the unfinished sentence
S[1] = ('dark', f"""
<div class="kick" style="left:72px;top:150px;width:936px">Andrej Karpathy’s 3.5-hour lecture, with a watch guide</div>
<div class="h1" style="left:72px;top:196px;width:936px;font-size:84px">Your ChatGPT replies imitate one kind of person. <span class="acc">Karpathy says&nbsp;who.</span></div>
{panel('01-karpathy-2019-x2', 0, 490, 1080, 752, 'Andrej Karpathy, OpenAI founding member · Gladwin Analytics · CC BY 3.0', 'center 22%', grad=.14)}
""")

# 2 · DATA: CERN data centre, the 44 TB number (stand-alone second cover)
S[2] = ('light', f"""
<div class="h2" style="left:72px;top:150px;width:936px">Before it imitates anyone, it reads the&nbsp;internet.</div>
{panel('02-cern', 0, 330, 1080, 912, 'CERN’s data centre, 2010 · Hugovanmeijeren · CC BY-SA 3.0', 'center 60%', grad=.42)}
<div class="big" style="left:72px;top:850px">44&nbsp;TB</div>
<div class="ovb" style="left:72px;top:1036px;width:936px">of cleaned-up web text in FineWeb, Karpathy’s example: about <b>15&nbsp;trillion</b> word-pieces.</div>
<div class="ovs" style="left:72px;top:1148px;width:936px">FineWeb, Hugging Face, 2024</div>
""")

# 3 · TOKENS: printer's type case = a fixed set of pieces
chips = [('Chat', '#F2C98A'), ('G', '#E3A0A0'), ('PT', '#A8C7A0'), (' isn', '#9FB7D9'), ('’t', '#D7B2E0'), (' magic', '#F2C98A'), ('.', '#E3A0A0')]
chip_html = ''.join(f'<span class="chip" style="background:{c}">{t.replace(" ", "&nbsp;")}</span>' for t, c in chips)
S[3] = ('light', f"""
{panel('03-type', 0, 130, 1080, 800, 'Type in a printer’s sort case, Edinburgh · Edinburgh City of Print · CC BY 2.0', 'center 20%', grad=.2,
       extra=f'<div class="chips">{chip_html}<div class="ill">illustration · real splits vary by model</div></div>')}
<div class="h2" style="left:72px;top:950px;width:936px;font-size:66px">It doesn’t see letters. It sees <span class="acc">pieces.</span></div>
<div class="b2" style="left:72px;top:1046px;width:936px">GPT-4 knows <b>100,277</b> of them. So counting the r’s in “strawberry” can trip&nbsp;it&nbsp;up.</div>
<div class="src" style="left:72px;top:1180px;width:936px;color:{MUTE}">GPT-4’s tokenizer (cl100k_base), as shown in the lecture</div>
""")

# 4 · COST: H100 cards, $40,000 → $672
S[4] = ('dark', f"""
<div class="cost" style="left:72px;top:150px;width:470px"><div class="k">GPT-2 · 2019</div><div class="v strike">$40,000</div><div class="sm">estimated cost to train it, cited in the&nbsp;lecture</div></div>
<div class="cost" style="left:600px;top:150px;width:408px"><div class="k" style="color:{SAF}">Karpathy · 2024</div><div class="v acc">$672</div><div class="sm">same size model, one day on 8&nbsp;H100&nbsp;chips</div></div>
{panel('04-h100', 0, 420, 1080, 822, 'NVIDIA H100 graphics cards · 极客湾Geekerwan · CC BY 3.0', '58% 70%', zoom=1.0, grad=.30)}
<div class="ovh" style="left:72px;top:1040px;width:936px">Better chips, code and&nbsp;data.</div>
<div class="ovs" style="left:72px;top:1118px;width:936px">$672: Karpathy, llm.c GitHub post, July 2024</div>
""")

# 5 · BASE MODEL: full-bleed typewriter, it just keeps typing
S[5] = ('dark', f"""
<div class="pan" data-art style="left:0;top:0;width:1080px;height:1350px"><img src="{photo('05-remington')}" style="object-position:46% 40%">
 <div data-cap style="position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(rgba(14,13,11,.96),rgba(14,13,11,.92) 72%,rgba(14,13,11,0))"></div>
 <div data-cap style="position:absolute;left:0;right:0;bottom:0;height:330px;background:linear-gradient(rgba(14,13,11,0),rgba(14,13,11,.9) 30%,rgba(14,13,11,.95))"></div></div>
<div class="h2" style="left:72px;top:150px;width:936px;color:#fff">At first, it’s just <span class="acc">autocomplete.</span></div>
<div class="bubble you" style="left:72px;top:300px">What is the capital of France?</div>
<div class="bubble base" style="left:72px;top:930px;width:936px"><span class="ill2">A base model might continue (illustration)</span>What is the capital of Germany? What is&nbsp;the…</div>
<div class="b2" style="left:72px;top:1120px;width:936px;font-size:30px;color:#F3EDE0">It doesn’t answer. It just keeps the page&nbsp;going.</div>
<div class="pcr" style="left:72px;top:1206px;width:936px;bottom:auto">{lic('A 1907 Remington typewriter · Gianni Careddu · CC BY-SA 4.0')}</div>
""")
CREDITS.append('A 1907 Remington typewriter · Gianni Careddu · CC BY-SA 4.0')

# 6 · WHO'S REPLYING (the plot-twist slide, ox red): the payoff of the cover
S[6] = ('red', f"""
{panel('06-annot', 0, 130, 1080, 742, 'A trainer and a data annotator (image labelling) · Nacho Kamenov & Humans in the Loop · CC BY 4.0', '20% 100%', zoom=2.15, grad=.14, origin='14% 100%')}
<div class="kick2" style="left:72px;top:900px;width:936px">Who’s replying? Karpathy’s answer:</div>
<div class="h2" style="left:72px;top:950px;width:936px;color:#fff">roughly, a simulation of a human <span style="color:#FFD36B">labeller.</span></div>
<div class="b2" style="left:72px;top:1112px;width:936px;color:#F6E7DF">People hired to write ideal answers by the rules: helpful, truthful, harmless. It learned to copy&nbsp;them.</div>
""")

# 7 · MAKING THINGS UP: Swiss cheese
S[7] = ('light', f"""
<div class="h2" style="left:72px;top:150px;width:936px">Its example answers sounded&nbsp;sure.</div>
<div class="b" style="left:72px;top:316px;width:936px">So it sounds sure <b>even when it doesn’t&nbsp;know.</b></div>
{panel('07-emmental', 0, 400, 1080, 842, 'Emmental · Coyau · CC BY-SA 3.0', 'center 50%', zoom=1.08, grad=.34)}
<div class="ovh" style="left:72px;top:990px;width:936px">Karpathy: <span style="color:#FFD36B">“Swiss&nbsp;cheese”</span> skills.</div>
<div class="ovb" style="left:72px;top:1068px;width:936px">Brilliant at hard maths. Then a hole: is 9.11 or 9.9&nbsp;bigger?</div>
""")

# 8 · PRACTICE: school textbooks + DeepSeek's "aha moment"
S[8] = ('dark', f"""
{panel('08-siyavula', 0, 130, 1080, 730, 'Siyavula open textbooks, South Africa · Siyavula Education · CC BY 2.0', '85% 0%', zoom=1.55, grad=.12)}
<div class="h3" style="left:72px;top:874px;width:936px;color:#F3EDE0">Think of a <span class="acc">school textbook.</span></div>
<div class="cols" style="left:72px;top:954px;width:936px">
 <div class="col"><div class="k">Reading</div><div class="v">the internet</div></div>
 <div class="col"><div class="k">Worked examples</div><div class="v">expert answers</div></div>
 <div class="col"><div class="k">Practice</div><div class="v acc">try, get rewarded</div></div></div>
<div class="b2" style="left:72px;top:1068px;width:936px;color:#E9E2D2">With practice, Chinese lab DeepSeek’s model began writing “Wait…” and re-checking: an <span class="acc">“aha&nbsp;moment”</span>.</div>
<div class="src" style="left:72px;top:1200px;width:936px">DeepSeek-R1 paper, January 2025</div>
""")

# 9 · WATCH GUIDE: the save slide (screenshot; exempt from visual ≥50%)
GUIDE = [('0:02', 'Where the data comes from (FineWeb)'), ('0:11', 'Tokens: text into pieces'), ('0:33', 'What training GPT-2 cost'),
         ('0:43', 'The base model: autocomplete'), ('1:02', 'Teaching it to be an assistant'), ('1:20', 'Hallucinations, and the fixes'),
         ('1:33', 'Tool use: search and code'), ('2:01', 'Why it struggles to spell and count'), ('2:10', 'Reinforcement learning'),
         ('2:28', 'DeepSeek’s “aha moment”')]
rows = ''.join(f'<div class="gr"><span class="bx"></span><span class="gt">{t}</span><span class="gx">{x}</span></div>' for t, x in GUIDE)
S[9] = ('dark', f"""
<div class="h3" style="left:72px;top:150px;width:936px;color:#F3EDE0">Your <span class="acc">watch guide.</span> Tick as you&nbsp;go.</div>
<div class="guide" data-art style="left:72px;top:280px;width:936px"><div class="gh">“Deep Dive into LLMs like ChatGPT” · Karpathy · YouTube, 2025</div>{rows}
 <div class="gh" style="margin-top:14px">USE IT LIKE HE DOES</div>
 <div class="gr"><span class="bx"></span><span class="gx">Treat it as a tool, not the final answer</span></div>
 <div class="gr"><span class="bx"></span><span class="gx">Check anything that matters</span></div>
 <div class="gr"><span class="bx"></span><span class="gx">Facts and maths: let it search or run code</span></div></div>
<div class="srcl" style="left:72px;top:1196px;width:936px">Times checked against the video’s transcript · <b style="color:#F3EDE0">@thinksafari</b> · save this</div>
""")

# 10 · CLOSER: Delphi, home of the oracle (tourists cropped out on the right)
S[10] = ('dark', f"""
{panel('09-delphi', 0, 130, 1080, 830, 'Temple of Apollo, Delphi, home of the ancient oracle · Andy Hay · CC BY 2.0', '0% 45%', zoom=1.22, grad=.3, origin='0% 40%')}
<div class="h1c" style="left:72px;top:722px;width:936px">A tool, <span style="color:#FFD36B">not an oracle.</span></div>
<div class="cta" style="left:72px;top:984px;width:936px"><b>Save</b> slide 9. <b>Send</b> this to the friend who says “ChatGPT ne bola hai, toh sahi hoga.”</div>
<div class="fol" style="left:72px;top:1132px;width:936px">Follow <b>@thinksafari</b>. Next: Karpathy’s “How I use LLMs”, in&nbsp;slides.</div>
<div class="srcl" style="left:72px;top:1268px;width:936px">Summary ours, not affiliated · sources and photo credits in the caption</div>
""")

CSS = f"""
@font-face {{ font-family:'NR'; src:url('{NMF}/@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2'); font-weight:200 800; }}
@font-face {{ font-family:'NR'; src:url('{NMF}/@fontsource-variable/newsreader/files/newsreader-latin-wght-italic.woff2'); font-weight:200 800; font-style:italic; }}
@font-face {{ font-family:'IN'; src:url('{NMF}/@fontsource/inter/files/inter-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'IN'; src:url('{NMF}/@fontsource/inter/files/inter-latin-600-normal.woff2'); font-weight:600; }}
@font-face {{ font-family:'IN'; src:url('{NMF}/@fontsource/inter/files/inter-latin-700-normal.woff2'); font-weight:700; }}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'NR',serif}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.s>div{{position:absolute}}
.light{{background:radial-gradient(120% 90% at 20% 10%,#FBF7EE 0%,{PAPER} 55%,#EDE5D4 100%);color:{INK}}}
.dark{{background:radial-gradient(120% 90% at 80% 0%,#2A2722 0%,{INK} 60%,#141310 100%);color:#F3EDE0}}
.red{{background:radial-gradient(120% 90% at 20% 10%,#B43A2F 0%,#9E2B25 55%,#7E1F1A 100%);color:#fff}}
.red .grain{{mix-blend-mode:screen;opacity:.05}}
.tan{{background:radial-gradient(120% 90% at 20% 10%,#F6E3A6 0%,#EFD27E 60%,#E4BF5E 100%);color:{INK}}}
.acc{{color:{OX}}} .dark .acc{{color:{SAF}}}
.top{{position:absolute;left:72px;top:46px;width:936px;display:flex;justify-content:space-between;font-family:'IN';font-weight:700;font-size:22px;letter-spacing:.14em}}
.tl{{display:flex;align-items:center;gap:14px}}
.ts{{font-family:'IN';font-weight:700;font-size:22px;letter-spacing:.06em;padding:4px 10px;border-radius:6px}}
.kick2{{font-family:'IN';font-weight:700;font-size:26px;letter-spacing:.08em;text-transform:uppercase;color:#FFD9C9}}
.fol{{font-family:'IN';font-weight:600;font-size:32px;line-height:1.3;color:#F3EDE0;text-wrap:balance}}
.fol b{{color:#E39B2D}}
.guide{{background:#F3EDE0;color:#1B1A17;border-radius:12px;padding:22px 30px 18px}}
.gh{{font-family:'IN';font-weight:700;font-size:22px;letter-spacing:.06em;color:#9E2B25;margin-bottom:6px}}
.gr{{display:flex;align-items:center;gap:16px;height:52px;border-bottom:1px solid rgba(27,26,23,.12)}}
.bx{{flex:none;width:30px;height:30px;border:3px solid #1B1A17;border-radius:5px}}
.gt{{flex:none;width:74px;font-family:'IN';font-weight:700;font-size:28px;color:#9E2B25}}
.gx{{font-family:'IN';font-weight:600;font-size:29px;white-space:nowrap}}
.scrub{{position:absolute;left:0;top:80px;overflow:visible}}
.kick{{font-family:'IN';font-weight:600;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:#CFC6B4}}
.h1{{font-weight:600;font-size:96px;line-height:1;letter-spacing:-.02em;text-wrap:balance}}
.cur{{display:inline-block;width:52px;height:82px;background:{SAF};vertical-align:-8px;margin-left:6px}}
.h1c{{font-weight:600;font-size:104px;line-height:1;letter-spacing:-.02em;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.6);text-wrap:balance}}
.h2{{font-weight:600;font-size:74px;line-height:1.04;letter-spacing:-.015em;text-wrap:balance}}
.h3{{font-weight:600;font-size:60px;line-height:1.06;letter-spacing:-.01em;text-wrap:balance}}
.b{{font-size:40px;line-height:1.28;text-wrap:pretty}}
.b2{{font-size:36px;line-height:1.3;text-wrap:pretty}}
.note{{font-size:34px;line-height:1.3;border-left:8px solid {OX};padding:4px 0 4px 22px;font-style:italic;text-wrap:pretty}}
.cred{{font-family:'IN';font-size:22px;line-height:1.3;color:#6B6355}}
.src,.srcl{{font-family:'IN';font-size:22px;line-height:1.35;color:#A59C8A}}
.next{{position:absolute;left:72px;top:1258px;width:936px;height:62px;background:{INK};color:#fff;border-radius:8px;display:flex;align-items:center;padding:0 24px;gap:20px;font-family:'IN'}}
.dark .next{{background:#F3EDE0;color:{INK}}}
.nl{{font-size:22px;font-weight:700;letter-spacing:.14em;color:{SAF}}}
.dark .nl{{color:{OX}}}
.nv{{font-weight:600;font-size:30px;flex:1}}
.na{{font-weight:700;font-size:32px}}
.pan{{overflow:hidden;background:#222}}
.pan img{{display:block;width:100%;height:100%;object-fit:cover}}
.grad{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(rgba(14,13,11,0),rgba(14,13,11,.86) 62%,rgba(14,13,11,.94))}}
.pcr{{position:absolute;left:0;right:0;bottom:12px;font-family:'IN';font-size:22px;line-height:1.3;color:#D8D1C3}}
.ovh{{font-weight:600;font-size:64px;line-height:1.04;color:#fff;text-wrap:balance;text-shadow:0 2px 14px rgba(0,0,0,.6)}}
.ovb{{font-size:38px;line-height:1.28;color:#F1EBDD;text-wrap:pretty;text-shadow:0 1px 10px rgba(0,0,0,.5)}}
.ovb b{{color:#fff}}
.ovs{{font-family:'IN';font-size:22px;color:#CFC9BC}}
.big{{font-family:'IN';font-weight:700;font-size:200px;line-height:.9;letter-spacing:-.04em;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.5)}}
.chips{{position:absolute;left:72px;top:250px;width:936px}}
.chip{{display:inline-block;font-family:'IN';font-weight:700;font-size:54px;padding:16px 20px;margin:0 8px 12px 0;border-radius:10px;color:{INK};box-shadow:0 10px 24px rgba(0,0,0,.45)}}
.ill{{font-family:'IN';font-weight:600;font-size:22px;letter-spacing:.1em;text-transform:uppercase;color:#fff;text-shadow:0 1px 8px #000,0 0 3px #000;margin-top:6px}}
.ill2{{display:block;font-family:'IN';font-style:normal;font-weight:600;font-size:22px;letter-spacing:.1em;text-transform:uppercase;color:{MUTE};margin-bottom:8px}}
.bubble{{border-radius:22px;padding:20px 28px;font-size:36px;line-height:1.28}}
.bubble.you{{background:{INK};color:#F6F1E7;font-family:'IN';font-size:32px;box-shadow:0 12px 30px rgba(0,0,0,.35)}}
.bubble.base{{background:#EFE4CC;color:#1B1A17;font-style:italic}}
.cost .k{{font-family:'IN';font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:#CFC6B4}}
.cost .v{{font-family:'IN';font-weight:700;font-size:108px;line-height:1;letter-spacing:-.04em;margin-top:10px}}
.cost .sm{{font-size:30px;line-height:1.25;text-wrap:balance;color:#CFC6B4;margin-top:12px}}
.strike{{color:#F3EDE0;text-decoration:line-through;text-decoration-color:{SAF};text-decoration-thickness:8px}}
.cols{{display:flex;gap:30px}}
.col{{flex:1;border-top:4px solid {SAF};padding-top:14px}}
.col .k{{font-family:'IN';font-weight:700;font-size:22px;letter-spacing:.12em;text-transform:uppercase;color:#A59C8A}}
.col .v{{font-weight:600;font-size:38px;line-height:1.1;margin-top:8px}}
.list div{{font-family:'IN';font-weight:600;font-size:34px;line-height:1.5;color:#F3EDE0}}
.cta{{text-wrap:balance;background:#2B2720;border-left:10px solid {SAF};border-radius:6px;padding:20px 28px;font-size:34px;line-height:1.3}}
.cta b{{color:{SAF}}}
.grain{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;opacity:.10}}
.dark .grain{{mix-blend-mode:screen;opacity:.05}}
"""
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" '
         'numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

for i, (theme, body) in S.items():
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s {theme}">{body}{top(i, theme in ("dark", "red"))}{nxt(i)}{GRAIN}</div></body></html>')
    open(os.path.join(OUT, f'slide-{i}.html'), 'w').write(html)
# credits.txt: one line per photo (slide order), then the caption-ready line built from the same strings
open(os.path.join(OUT, 'credits.txt'), 'w').write('\n'.join(f's{next(k for k in S if lic(c) in S[k][1] or c in S[k][1])}: {c}' for c in CREDITS) + '\n\nCAPTION: Photos: ' + ' | '.join(CREDITS) + '. Photos cropped by @thinksafari (the Karpathy still also upscaled 2x).\n')
print('ok', OUT)

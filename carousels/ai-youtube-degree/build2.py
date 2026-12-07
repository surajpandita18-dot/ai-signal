#!/usr/bin/env python3
"""Your free AI degree is 7 YouTube videos: v2 (system v2, photo-first, built with kit/deck.py), for @thinksafari.
Story engine: COURSE CATALOGUE. Cover = prospectus; one semester per slide, each with a red FREE n/7 CREDITS stamp;
slide 5 (semester 4) is the ox-red plot twist; slide 9 is an India elective (NPTEL, IIT Delhi + IIT Bombay);
slide 10 is the transcript (the one save/screenshot slide); slide 11 is the diploma closer.
v1 (yt.py, slides/) is untouched. Photos live outside the repo in ~/Projects/ai-signal/series/carousels/photos/ai-youtube-degree.
Build (from carousels/):  python3 ai-youtube-degree/build2.py      (--no-render: HTML only)
"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(D, '..', 'kit'))
import deck as K

SLUG, OUT, PREFIX, N = 'ai-youtube-degree', os.path.join(D, 'v2'), 'ai-youtube-degree', 11
OX, OXD, CREAM = '#8E2A22', '#6E1F19', '#FBF7EC'
NS = K.font_face('NS', 'newsreader', 600) + K.font_face('NS', 'newsreader', 500, 'italic')

def ctr_ph(i):
    """Counter on a photo: same kit counter, on a dark chip so it reads over sky or leaves."""
    return K.counter(i, N, dark=True).replace('class="ctr"', 'class="ctr onph"')

def blur(x, y, w, h):
    """Privacy blur over small modern bystanders inside a photo (brief: crop or hide unnamed people)."""
    return f'<div class="pblur" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>'

K.reset_credits()
S = []


def pp(short, x, y, w, h, caption, **kw):
    return K.photo_panel(SLUG, short, x, y, w, h, caption=caption, **kw)


def stamp(n, x, y, col=K.RED, size=176, top='FREE', bot='CREDITS', big=None):
    """Catalogue stamp. Text is art-label (not counted); data-stamp lets measure.cjs check its clearance."""
    return (f'<div class="stamp" data-stamp data-role="art-label" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;'
            f'border-color:{col};color:{col}"><span class="st1">{top}</span><span class="st2">{big or f"{n}/7"}</span>'
            f'<span class="st1">{bot}</span></div>')


def title(x, y, w, t, color=None, size=32):
    """The video's exact YouTube title (searchable). Counted (body)."""
    return f'<div class="vt" data-role="body" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{f"color:{color}" if color else ""}">{t}</div>'


def hl(x, y, w, t, size=60, color=None, cls='hs'):
    return f'<div class="{cls}" data-role="headline" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{f"color:{color}" if color else ""}">{t}</div>'


def bd(x, y, w, t, size=32, color=None):
    return f'<div class="bb" data-role="body" style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;{f"color:{color}" if color else ""}">{t}</div>'


def src(x, y, w, t, color=None):
    return f'<div class="srcx" data-role="credit" style="left:{x}px;top:{y}px;width:{w}px;{f"color:{color}" if color else ""}">{K.nowrap_licences(t)}</div>'


def lab(x, y, t, color=K.INK, size=24, role='label', bg=None):
    b = f';background:{bg};padding:8px 14px 5px;border-radius:6px' if bg else ''
    return f'<div class="lb" data-role="{role}" style="left:{x}px;top:{y}px;color:{color};font-size:{size}px{b}">{t}</div>'


def card(x, y, w, h, inner, bg=K.PAPER):
    return f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg}">{inner}</div>'


RED_IT = lambda t: f'<span class="it" style="color:{K.RED}">{t}</span>'
GOLD_IT = lambda t: f'<span class="it" style="color:{K.GOLD}">{t}</span>'

# ------------------------------------------------------------------ 1 · COVER (prospectus: text top, photo bottom)
S.append(K.slide(1, f'''
{K.banner('THE FREE AI UNIVERSITY', 'Class of 2027', K.RED)}{K.counter(1, N)}
{lab(72, 138, f'KARPATHY{K.SEP}3BLUE1BROWN{K.SEP}STANFORD', K.RED, 26)}
{hl(72, 180, 720, f'Your free AI degree is {RED_IT("7 YouTube videos.")}', 84)}
{bd(72, 366, 740, f'Said {K.nw("“I’ll learn AI this year”")}? About 9 hours. Start with an 8‑minute one.', 30)}
{stamp(0, 818, 152, K.RED, 180, 'TUITION', 'TO START', '₹0')}
{pp('lecture-hall', 0, 466, 1080, 774, 'Lecture hall, Ohio University', pos='center 62%', grad=.12)}
{K.next_bar('Semester 1: the 8‑minute start')}
'''))

# ------------------------------------------------------------------ 2 · SEM 1 (photo top, text below) — must work as a cover
S.append(K.slide(2, f'''
{pp('library-bengaluru', 0, 0, 1080, 800, 'State Central Library, Bengaluru', pos='center 38%', grad=.16)}
{K.banner('SEMESTER 1', f'3Blue1Brown{K.SEP}7:58', K.RED, dark=True)}{ctr_ph(2)}
{title(72, 830, 720, 'Large Language Models explained briefly')}
{hl(72, 884, 740, 'Reading GPT‑3’s training text non‑stop would take you 2,600+ years.', 52)}
{bd(72, 1078, 740, 'This 8‑minute video shows how it works. Start here.', 30)}
{src(72, 1178, 760, '3Blue1Brown, “over 2600 years” at ▶1:34 · Nov 2024')}
{stamp(1, 840, 860)}
{blur(455, 420, 230, 200)}
{K.next_bar('Semester 2: what a “neuron” is')}
'''))

# ------------------------------------------------------------------ 3 · SEM 2 (tall microscope photo on the right, catalogue sidebar left)
S.append(K.slide(3, f'''
{pp('neurons', 440, 0, 640, 1244, 'Neurons, microscope', pos='center 35%', grad=.1)}
{K.banner('SEMESTER 2', '18:40', K.RED)}{ctr_ph(3)}
{stamp(2, 90, 134, K.RED, 160)}
{title(72, 340, 340, 'But what is a neural network?', None, 30)}
{hl(72, 440, 340, f'In AI, a “neuron” starts as {RED_IT("“a thing that holds a number.”")}', 50)}
{bd(72, 800, 340, 'Right: real ones. The video builds AI’s simple version, picture first.', 27)}
{src(72, 1040, 340, f'Grant Sanderson, 3Blue1Brown, {K.nw("▶2:52" + K.SEP + "Oct 2017")}')}
{K.next_bar('Semester 3: the “T” in ChatGPT')}
'''))

# ------------------------------------------------------------------ 4 · SEM 3 (joke headline on the sky, paper band below)
S.append(K.slide(4, f'''
{pp('pole-transformer', 0, 0, 1080, 900, 'A pole‑mounted transformer (the other kind)', pos='0% 50%', grad=.1)}
{K.banner('SEMESTER 3', f'3Blue1Brown{K.SEP}27:14', K.RED, dark=True)}{ctr_ph(4)}
{hl(72, 150, 470, 'The “T” in ChatGPT. Not this kind of transformer.', 58, '#fff', 'ho')}
{title(72, 930, 720, 'Transformers, the tech behind LLMs')}
{bd(72, 984, 740, f'GPT = Generative Pre‑trained {RED_IT("Transformer")}: the invention behind today’s AI boom.', 36)}
{src(72, 1180, 740, '3Blue1Brown, ▶0:00 and ▶0:23 · Apr 2024')}
{stamp(3, 846, 960, K.RED, 160)}
{K.next_bar('Plot twist: a whole AI in two files')}
'''))

# ------------------------------------------------------------------ 5 · SEM 4 · PLOT TWIST (ox red, photo as a middle band)
S.append(K.slide(5, f'''
<div class="bg" style="left:0;top:0;width:1080px;height:1350px;background:{OX}"></div>
{K.banner('PLOT TWIST', f'Semester 4{K.SEP}59:48', K.GOLD, dark=True)}{K.counter(5, N, dark=True)}
{hl(72, 130, 720, f'Llama 2 70B, a whole AI, is just {GOLD_IT("two files.")}', 66, '#fff', 'hs')}
{stamp(4, 852, 118, K.GOLD, 150)}
{pp('hdd', 0, 300, 1080, 770, 'A hard drive, opened (any disk will do)', pos='center 50%', grad=.14)}
{lab(96, 336, f'parameters: 70 billion numbers{K.SEP}140 GB', '#fff', 28, 'art-label', K.INK)}
{lab(96, 398, f'run.c{K.SEP}~500 lines of C', K.INK, 28, 'art-label', K.GOLD)}
{title(72, 1086, 936, '[1hr Talk] Intro to Large Language Models', '#F6E3DF', 30)}
{bd(72, 1128, 936, 'Copy both to a laptop. It runs offline (slowly, he admits).', 34, '#fff')}
{src(72, 1190, 936, 'Andrej Karpathy, ▶0:26–3:41 · Nov 2023', '#E9C9C3')}
{K.next_bar('Semester 5: 3.5 hours, three sittings')}
'''))

# ------------------------------------------------------------------ 6 · SEM 5 (photo left column, sittings right)
rows = ''.join(f'<div class="sit" style="border-left-color:{c}"><span class="sitt">{t}</span><span class="sitn">{nm}</span></div>'
               for t, nm, c in [('0:01:00', 'Pretraining', K.BLUE), ('0:59:23', 'Post‑training', K.GOLD), ('2:07:28', 'Reinforcement learning', K.RED)])
S.append(K.slide(6, f'''
{pp('chai', 0, 0, 640, 1244, 'Chai, Kerala', pos='center 60%', grad=.1)}
{K.banner('SEMESTER 5', '', K.RED, dark=True)}{K.counter(6, N)}
{stamp(5, 838, 120, K.RED, 150)}
{title(676, 300, 332, 'Deep Dive into LLMs like ChatGPT', None, 30)}
{hl(676, 396, 332, '3.5 hours? Three sittings. Three chais.', 52)}
<div data-role="label" style="left:676px;top:660px;width:332px">{rows}</div>
{bd(676, 1040, 332, 'Slide‑by‑slide guide: our 18 Dec post.', 28)}
{src(676, 1140, 332, f'Times: Andrej Karpathy’s own chapters{K.SEP}{K.nw("Feb 2025")}')}
{K.next_bar('Semester 6: a Stanford lecturer’s verdict')}
'''))

# ------------------------------------------------------------------ 7 · SEM 6 (quote on paper top, campus photo bottom)
S.append(K.slide(7, f'''
{K.banner('SEMESTER 6', f'Stanford Online{K.SEP}1:44:31', K.RED)}{K.counter(7, N)}
{title(72, 126, 740, 'Stanford CS229 I Machine Learning I Building Large Language Models (LLMs)', None, 26)}
{hl(72, 204, 740, f'“What matters in practice is mostly… {RED_IT("data, evaluation and systems.")}”', 46)}
{bd(72, 374, 760, 'Academia focuses on architecture, he says.', 28)}
{src(72, 448, 760, 'Yann Dubois, Stanford, ▶2:36 · Aug 2024')}
{stamp(6, 846, 150, K.RED, 160)}
{pp('stanford', 0, 500, 1080, 740, 'Memorial Church, Stanford University', pos='50% 0%', zoom=1.27, grad=.14)}
{K.next_bar('Semester 7: build your own GPT')}
'''))

# ------------------------------------------------------------------ 8 · SEM 7 (dark: First Folio photo top, text on dark below)
S.append(K.slide(8, f'''
<div class="bg" style="left:0;top:0;width:1080px;height:1350px;background:#15120F"></div>
{pp('first-folio', 0, 100, 1080, 760, 'Shakespeare’s First Folio, 1623, Folger Library', pos='50% 42%', zoom=1.05, grad=.16)}
{K.banner('SEMESTER 7', f'Nerd lane{K.SEP}1:56:20', K.GOLD, dark=True)}{K.counter(8, N, dark=True)}
{title(72, 880, 740, 'Let’s build GPT: from scratch, in code, spelled out.', '#CFC9BC', 30)}
{hl(72, 944, 740, f'Build a tiny GPT that writes {GOLD_IT("fake Shakespeare.")}', 56, '#fff', 'hs')}
{bd(72, 1086, 760, 'Needs Python, plus basic calculus and statistics, Karpathy says.', 28, K.ON_PHOTO)}
{src(72, 1166, 760, 'Andrej Karpathy, ▶4:46 and ▶7:22 · Jan 2023', K.ON_PHOTO_MUTE)}
{stamp(7, 852, 920, K.GOLD, 150)}
{K.next_bar('Not coding? An elective, then your checklist')}
'''))

# ------------------------------------------------------------------ 9 · ELECTIVE (India): NPTEL, IIT Delhi + IIT Bombay — photo as a middle band
S.append(K.slide(9, f'''
<div class="bg" style="left:0;top:0;width:1080px;height:1350px;background:{CREAM}"></div>
{K.banner('ELECTIVE', 'Made in India', K.BLUE)}{K.counter(9, N)}
{title(72, 126, 760, 'NPTEL: Introduction to Large Language Models (LLMs)', None, 28)}
{hl(72, 176, 760, f'{RED_IT("IIT Delhi and IIT Bombay")} teach LLMs, free.', 54)}
{pp('iit-delhi', 0, 330, 1080, 760, 'Main Building and Dogra Hall, IIT Delhi', pos='85% 0%', zoom=1.35, grad=.12)}
{bd(72, 1104, 936, f'12 weeks on YouTube. Certificate: {K.nw("₹1,000")} exam, optional. Python and machine learning first.', 28)}
{src(72, 1190, 936, 'Tanmoy Chakraborty and Soumen Chakraborti · nptel.ac.in')}
{stamp(0, 860, 140, K.BLUE, 150, 'NPTEL', 'EXTRA', '+1')}
{blur(560, 880, 136, 186)}
{K.next_bar('Your transcript: tick one a week')}
'''))

# ------------------------------------------------------------------ 10 · TRANSCRIPT (the one screenshot / save slide)
allv = [(1, 'Large Language Models explained briefly', '3Blue1Brown', '7:58'),
        (2, 'But what is a neural network?', '3Blue1Brown', '18:40'),
        (3, 'Transformers, the tech behind LLMs', '3Blue1Brown', '27:14'),
        (4, '[1hr Talk] Intro to Large Language Models', 'Andrej Karpathy', '59:48'),
        (5, 'Deep Dive into LLMs like ChatGPT', 'Andrej Karpathy', '3:31:23'),
        (6, 'Stanford CS229 I Machine Learning I Building Large Language Models (LLMs)', 'Stanford Online', '1:44:31'),
        (7, 'Let’s build GPT: from scratch, in code, spelled out.', 'Andrej Karpathy', '1:56:20'),
        ('+', 'NPTEL: Introduction to LLMs (12 weeks)', 'IIT Delhi + IIT Bombay', 'elective')]
tr = ''.join(f'<div class="tr"><span class="box"></span><span class="sem">{"SEM " + str(s) if s != "+" else "EXTRA"}</span>'
             f'<span class="tt"><b style="white-space:{"normal" if len(t) > 56 else "nowrap"};{"font-size:25px" if len(t) > 46 else ""}">{t}</b><i>{c}</i></span><span class="dur">{d}</span></div>' for s, t, c, d in allv)
board = (f'<div class="bh"><span>YOUR TRANSCRIPT</span><span>SCREENSHOT THIS</span></div>{tr}'
         f'<div class="lanes"><div class="ln" style="background:{K.BLUE}"><span>NOT TECHNICAL?</span>Do 1–4: under 2 hours.</div>'
         f'<div class="ln" style="background:{K.RED}"><span>WANT TO BUILD?</span>All 7, in order.</div></div>'
         f'<div class="bf">@thinksafari{K.SEP}all free on YouTube{K.SEP}lengths checked 4 Dec 2026</div>')
S.append(K.slide(10, f'''
{K.banner('TRANSCRIPT', '', K.INK)}{K.counter(10, N)}
{hl(72, 124, 936, 'Tick one a week. Done in 7 weeks.', 54)}
{K.screenshot(72, 210, 936, 1030, board)}
{K.next_bar('Your diploma')}
'''))

# ------------------------------------------------------------------ 11 · DIPLOMA closer
S.append(K.slide(11, f'''
{pp('convocation-hall', 0, 0, 1080, 760, 'Convocation Hall, University of Mumbai', pos='center 40%', grad=.16)}
{K.banner('DIPLOMA', '', K.GOLD, dark=True)}{ctr_ph(11)}
<div class="dip" data-role="closer" style="left:72px;top:788px;width:936px">
 <div class="d1">Certified: you can now explain how ChatGPT works.</div>
 <div class="d2">Not recognised by HR. Recognised by everyone you explain it to.</div>
</div>
{K.closer(72, 1040, 936, f'<b>Send this</b> to the friend who keeps saying {K.nw("“I’ll learn AI this year.”")} <b>Save</b> slide 10. <b>Follow</b>: next, the AI words these videos use.')}
{src(72, 1262, 936, '@thinksafari · not sponsored · sources, credits: caption')}
'''))

CSS = f'''
{NS}
.hs{{font-family:NS;font-weight:600;line-height:1.04;letter-spacing:-1px;color:{K.INK};text-wrap:balance}}
.ho{{font-family:NS;font-weight:600;line-height:1.04;letter-spacing:-1px;color:#fff;text-wrap:balance;text-shadow:0 2px 16px rgba(0,0,0,.55)}}
.it{{font-family:NS;font-style:italic;font-weight:500}}
.vt{{font-family:NS;font-style:italic;font-weight:500;line-height:1.2;color:{K.MUTE};text-wrap:balance}}
.bb{{line-height:1.3;color:{K.BODY};text-wrap:pretty}}
.srcx{{font-family:PM;font-size:22px;line-height:1.35;color:{K.MUTE}}}
.lb{{font-family:PM;font-weight:600;letter-spacing:1.5px;white-space:nowrap}}
.card{{border-radius:14px;box-shadow:0 18px 40px -18px rgba(0,0,0,.5)}}
.stamp{{border-radius:50%;border:6px solid;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:PM;font-weight:600;transform:rotate(-10deg)}}
.st1{{font-size:22px;letter-spacing:0;white-space:nowrap}}
.st2{{font-size:46px;line-height:1}}
.sit{{border-left:12px solid;padding:10px 0 10px 18px;margin-bottom:22px;background:{CREAM}}}
.sitt{{display:block;font-family:PM;font-weight:600;font-size:26px;color:{K.MUTE}}}
.sitn{{display:block;font-family:NS;font-weight:600;font-size:36px;line-height:1.1}}
.board{{display:flex;flex-direction:column;justify-content:space-between;background:#1F1E1B}}
.bh{{display:flex;justify-content:space-between;font-family:PM;font-weight:600;font-size:24px;letter-spacing:2px;color:{K.GOLD}}}
.tr{{display:flex;align-items:center;gap:18px;padding:13px 0;border-top:2px solid #3A3934}}
.box{{width:34px;height:34px;border:3px solid #F4F2EC;border-radius:6px;flex:none}}
.sem{{font-family:PM;font-weight:600;font-size:22px;color:{K.LR};width:72px;flex:none}}
.tt{{flex:1;display:flex;flex-direction:column}}
.tt b{{font-family:NS;font-weight:600;font-size:28px;line-height:1.12;color:#F4F2EC}}
.tt i{{font-style:normal;font-size:22px;color:#BDB8AC}}
.dur{{font-family:PM;font-weight:600;font-size:24px;color:{K.GOLD};white-space:nowrap}}
.lanes{{display:flex;gap:16px}}
.ln{{flex:1;border-radius:10px;padding:14px 18px;font-family:NS;font-weight:600;font-size:30px;color:#fff}}
.ln span{{display:block;font-family:PM;font-weight:600;font-size:22px;letter-spacing:1.5px;opacity:.85}}
.bf{{font-family:PM;font-size:22px;color:#BDB8AC}}
.dip{{background:{CREAM};border:4px solid {K.GOLD};outline:2px solid {K.GOLD};outline-offset:-14px;border-radius:6px;padding:36px 44px;text-align:center}}
.d1{{font-family:NS;font-weight:600;font-size:46px;line-height:1.12;text-wrap:balance}}
.d2{{font-family:NS;font-style:italic;font-weight:500;font-size:32px;line-height:1.25;color:{K.MUTE};margin-top:16px;text-wrap:balance}}
.cta{{font-size:32px}}
.pblur{{position:absolute;backdrop-filter:blur(9px);-webkit-backdrop-filter:blur(9px);-webkit-mask-image:radial-gradient(closest-side,#000 52%,transparent 100%);mask-image:radial-gradient(closest-side,#000 52%,transparent 100%)}}
.onph{{background:rgba(21,18,15,.74);color:#F4F2EC !important;padding:2px 12px;border-radius:8px;margin-left:-12px}}
'''

html_dir = K.write(OUT, S, css=CSS, panorama=False)
# credits.txt: one line per photo with its slide, then a caption-ready line (from the same strings the slides print)
per = [(i, c) for i, c in zip([1, 2, 3, 4, 5, 6, 7, 8, 9, 11], K.CREDITS)]
open(os.path.join(OUT, 'credits.txt'), 'w').write(
    ''.join(f's{i}: {c}\n' for i, c in per) + '\nCAPTION: Photos (Wikimedia Commons): ' + ' | '.join(K.CREDITS) + '. Photos cropped by @thinksafari.\n')
K.alt_text([
    'An empty tiered lecture hall under the headline "Your free AI degree is 7 YouTube videos", with a red ₹0 tuition stamp.',
    'The reading room of the State Central Library in Bengaluru, above the claim that reading GPT-3\'s training text non-stop would take over 2,600 years.',
    'Real neurons (Purkinje cells) under a microscope, with a card: in AI, a neuron is just a thing that holds a number.',
    'An electrical transformer on a pole against blue sky, captioned: the T in ChatGPT, not this kind of transformer.',
    'Plot twist on dark red: an opened hard drive labelled "parameters: 70 billion numbers, 140 GB" and "run.c, ~500 lines of C": Llama 2 70B is just two files, and it runs offline on a laptop, slowly.',
    'A glass of chai beside a three-sitting plan for Karpathy\'s 3.5-hour Deep Dive: pretraining from 0:01:00, post-training from 0:59:23, reinforcement learning from 2:07:28.',
    'Stanford\'s Memorial Church under Yann Dubois\'s quote: what matters in practice is mostly data, evaluation and systems.',
    'Shakespeare\'s 1623 First Folio in a dark display case: build a tiny GPT that writes fake Shakespeare.',
    'IIT Delhi\'s main building with a card about NPTEL\'s free LLM course from IIT Delhi and IIT Bombay; the certificate exam is optional and costs ₹1,000.',
    'A dark transcript card listing all seven videos with lengths and tick boxes, plus an NPTEL elective row.',
    'The Convocation Hall of the University of Mumbai, with a diploma: certified, you can now explain how ChatGPT works.'], OUT)
print('wrote', html_dir)
if '--no-render' not in sys.argv:
    K.render(html_dir, OUT, PREFIX, N, panorama=False)
    sys.exit(0 if K.gates(OUT, N) else 1)

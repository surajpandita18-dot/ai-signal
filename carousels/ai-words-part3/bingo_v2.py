# AI meeting bingo (v2 of ai-words-part3): a standalone 12-slide deck built only from kit/deck.py.
# Engine: the meeting. Each slide is one buzzword you hear (speech bubble), what it means in plain words, and the one
# question to ask back. Slide 11 is the real bingo card (empty tick boxes) = the save slide.
#   python3 ai-words-part3/bingo_v2.py            (from carousels/; --no-render writes HTML only)
# Old files (part3.py, aiwords3-slide-*.png, aiwords3-cover.mp4) are untouched.
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, next(p for p in (os.path.join(D, *['..'] * k, 'kit') for k in range(4)) if os.path.exists(os.path.join(p, 'deck.py'))))
import deck as K

SLUG, OUT, N, PREFIX = 'ai-words-part3', os.path.join(D, 'v2'), 12, 'bingo'
W, M = K.W, K.MARGIN
RED, INK, GOLD, PAPER = '#B8261C', K.INK, K.GOLD, K.PAPER
KALAM = '\n'.join(K.font_face('KA', 'kalam', w) for w in (400, 700))
TERMS = ['AGENTIC', 'AGI', 'MCP', 'GPU', 'OPEN WEIGHTS', 'REASONING', 'BENCHMARK', 'VIBE CODING']


def head(i, sq=None, dark=False, label='AI MEETING BINGO', color=None, onphoto=False, ctr_on_photo=None, subtext=None):
    """Banner pill + 8-square progress strip (chrome) + counter. sq = which square this slide ticks (1-8).
    onphoto: the banner sits on a photo, so it gets its own paper backing; ctr_on_photo likewise for the counter."""
    boxes = ''
    if sq:
        boxes = '<span class="prog">' + ''.join(
            f'<i class="{"on" if k == sq else "done" if k < sq else ""}"></i>' for k in range(1, 9)) + '</span>'
    sub = subtext or (f'square {sq} of 8' if sq else '')
    ctr_on_photo = onphoto if ctr_on_photo is None else ctr_on_photo
    ctr = K.counter(i, N, dark)
    if ctr_on_photo:
        ctr = ctr.replace('class="ctr"', 'class="ctr onp"').replace('color:#BDB8AC', 'color:#F4F2EC').replace(f'color:{K.MUTE}', 'color:#F4F2EC')
    return (f'<div class="ban{" onp" if onphoto else ""}" data-role="chrome" style="left:{M}px"><span class="pill" style="background:{color or (GOLD if dark else INK)};'
            f'color:{INK if (dark and not color) else "#fff"}">{label}</span>'
            + (f'<span class="bsub" style="color:{INK if onphoto else ("#F4F2EC" if dark else INK)}">{sub}</span>{boxes}' if sq else '') + '</div>' + ctr)


def bubble(x, y, w, text, tail='left', tag='YOU’LL HEAR', src=''):
    """Speech bubble: a line you hear in the meeting (our illustration, not a real quote: no quote marks)."""
    t = 'left:46px' if tail == 'left' else 'right:46px'
    s = f'<div class="bsrc" data-role="credit">{src}</div>' if src else ''
    return (f'<div class="bub" style="left:{x}px;top:{y}px;width:{w}px"><div class="btag" data-role="art-label">{tag}</div>'
            f'<div class="btx" data-role="body">{text}</div>{s}<span class="tail" style="{t}"></span></div>')


def ask(x, y, w, q, dark=False, stack=False, slim=False):
    """ASK BACK box: the one question that turns the buzzword back into a plan. stack: tag above the question."""
    c = "ask" + (" askd" if dark else "") + (" askst" if stack else "") + (" asksl" if slim else "")
    return (f'<div class="{c}" style="left:{x}px;top:{y}px;width:{w}px">'
            f'<span class="atag" data-role="art-label">ASK BACK</span><span class="aq" data-role="body">{q}</span></div>')


def stamp(x, y, text, rot=-8, color=RED, size=34, badge=False):
    """Rubber stamp (data-stamp: measure.cjs keeps it 16px clear of everything). badge=True: a rectangular badge beside
    other content; measure models stamps as circles, so a wide 2-line badge is checked by eye instead (NOTES)."""
    return (f'<div class="stamp" data-role="art-label"{"" if badge else " data-stamp"} style="left:{x}px;top:{y}px;transform:rotate({rot}deg);'
            f'color:{color};border-color:{color};font-size:{size}px">{text}</div>')


def H(x, y, w, t, size=60, color=None):
    return K.headline(x, y, w, t, size=size, color=color)


def B(x, y, w, t, size=32, color=None):
    st = f';color:{color}' if color else ''
    return K.body(x, y, w, t, size=size).replace('style="', f'style="{st[1:]};' if st else 'style="', 1)


K.reset_credits()
S, ALT = [], []
R = lambda c: f'<span style="color:{c}">'

# 1 · COVER: dark band with the hook, the meeting room, the card
card_cells = ''.join(
    f'<div class="cc{" free" if t == "FREE" else ""}{" hit" if t in ("Agentic", "MCP") else ""}"><span data-role="art-label">{t}</span></div>'
    for t in ['Agentic', 'AGI', 'MCP', 'GPU', 'FREE', 'Open<br>weights', 'Reasoning<br>model', 'Benchmark', 'Vibe<br>coding'])
S.append(K.slide(1, f'''
<div style="left:0;top:0;width:{W}px;height:368px;background:{INK}"></div>
{K.kicker(M, 64, '@THINKSAFARI · AI, DECODED')}{K.counter(1, N, True)}
{H(M, 112, 936, f'Your next meeting is AI&nbsp;bingo. {R(GOLD)}Here’s how to&nbsp;win.</span>', size=68, color='#fff')}
{B(M, 256, 490, '8 buzzwords, from Gartner to Karpathy, plus one question that calls each&nbsp;bluff.', size=26, color='#D9D3C6')}
{K.photo_panel(SLUG, '01-seminar', 0, 368, W, 882, pos='center 45%', grad=.1, caption='A seminar room, before the meeting')}
<div class="ccard" data-art style="left:574px;top:280px;transform:rotate(4deg)"><div class="cch" data-role="art-label">AI MEETING BINGO</div><div class="ccg">{card_cells}</div></div>
<div class="sticky" data-art style="left:380px;top:690px;transform:rotate(-6deg)"><span data-role="art-label">Heard {K.nw('“MCP”')} and just nodded? Same.</span></div>
{K.next_bar('Square 1: the word in every meeting')}
'''))
ALT.append('Dark cover: "Your next meeting is AI bingo. Here’s how to win. 8 buzzwords, from Gartner to Karpathy, plus one question that calls each bluff." A yellow sticky note on the card: Heard MCP and just nodded? Same. Below, an empty seminar room with a tilted bingo card: agentic, AGI, MCP, GPU, free, open weights, reasoning model, benchmark, vibe coding; agentic and MCP circled.')

# 2 · AGENTIC: photo from the top edge, text below
S.append(K.slide(2, f'''
{K.photo_panel(SLUG, '02-dabbawala', 0, 0, W, 870, pos='72% bottom', zoom=1.42, grad=.08, caption='A Mumbai dabbawala’s bike, 2007')}
{head(2, 1, onphoto=True)}
{bubble(M, 136, 470, 'By 2028, 33% of apps go agentic!', src='Gartner forecast for enterprise software, ' + K.nw('Jun 2025'))}
{H(M, 900, 936, f'{R(RED)}Agentic</span> AI acts, not just talks.', size=60)}
{B(M, 990, 936, 'A chatbot tells you the route. An agent delivers the tiffin.', size=32)}
{ask(M, 1098, 936, 'Which step runs with no human?')}
{K.next_bar('Plot twist: most of it isn’t real')}
'''))
ALT.append('A Mumbai dabbawala’s bicycle loaded with steel tiffins. Speech bubble: by 2028, 33% of apps go agentic (Gartner forecast for enterprise software). Headline: agentic AI acts, not just talks; a chatbot tells you the route, an agent delivers the tiffin. Ask back: which step runs with no human?')

# 3 · PLOT TWIST (red): text on top, photo below
S.append(K.slide(3, f'''
<div style="left:0;top:0;width:{W}px;height:{K.H}px;background:{RED}"></div>
{head(3, 1, label='PLOT TWIST', dark=True, color=INK, onphoto=True, ctr_on_photo=False, subtext='after square 1')}
{H(M, 126, 936, 'Thousands of vendors sell ' + K.nw('“agentic AI”') + '. Gartner estimates about <span style="color:#FFD27A">130</span> are&nbsp;real.', size=54, color='#fff')}
{B(M, 316, 640, 'Many are old chatbots and assistants, relabelled. Gartner calls it agent washing.', size=30, color='#F6E3DE')}
{stamp(780, 306, 'AGENT<br>WASHING', rot=-7, color='#fff', size=28)}
{K.source(M, 422, 936, 'Gartner, 25 Jun 2025, via ' + K.nw('Staffing Industry Analysts'), on='photo')}
{K.photo_panel(SLUG, '03-dhobi-ghat', 0, 470, W, 770, pos='center 30%', grad=.1, caption='Dhobi Ghat, Mumbai, 2009')}
{K.next_bar('The word with no finish line')}
'''))
ALT.append('Red plot-twist slide: "Thousands of vendors sell agentic AI. Gartner estimates about 130 are real. Many are old chatbots and assistants, relabelled. Gartner calls it agent washing," with an AGENT WASHING stamp, above colourful clothes drying at Dhobi Ghat, Mumbai.')

# 4 · AGI: text column left, goalpost right
S.append(K.slide(4, f'''
{K.photo_panel(SLUG, '04-goalpost', 430, 0, 650, 1220, pos='14% center', grad=.07, caption='The goalposts keep moving')}
{head(4, 2, onphoto=True, ctr_on_photo=True)}
{bubble(M, 136, 320, 'AGI is two years away.')}
{H(M, 340, 340, f'{R(RED)}AGI</span><br>has no single<br>definition.', size=46)}
{B(M, 530, 340, 'Google DeepMind researchers compared nine in 2023. OpenAI’s: AI that can “outperform humans at most economically valuable work”.', size=28)}
{K.source(M, 830, 340, K.nw('Morris et al., 2023') + ' · ' + K.nw('OpenAI Charter'))}
{ask(M, 960, 330, 'Whose definition?', stack=True)}
{K.next_bar('One plug for every tool')}
'''))
ALT.append('Split slide. Left: speech bubble "AGI is two years away"; headline: AGI has no single definition; Google DeepMind researchers compared nine in 2023; OpenAI’s says AI that can outperform humans at most economically valuable work. Ask back: whose definition? Right: a tall crop of a football goal post on an empty field.')

# 5 · MCP: quote on top, photo, two boxes
S.append(K.slide(5, f'''
{head(5, 3)}
{H(M, 124, 640, f'{R(RED)}MCP</span>: “a USB-C port for AI applications.”', size=56)}
{K.source(M, 268, 640, 'MCP’s official docs, ' + K.nw('modelcontextprotocol.io'))}
{bubble(748, 124, 260, 'Just plug it in with MCP.', tail='right')}
{K.photo_panel(SLUG, '05-usb-c', 0, 326, W, 730, pos='center', grad=.1, caption='A USB-C cable and port')}
<div class="note" style="left:{M}px;top:1072px;width:470px"><span class="ntag" data-role="art-label">IN INDIA</span><span data-role="body">Zerodha’s Kite MCP lets AI see your portfolio. Mostly read-only.</span><span class="nsrc" data-role="credit">Zerodha, May 2025</span></div>
{ask(566, 1072, 442, 'Can it only read, or also act?', stack=True)}
{K.next_bar('The chip everyone wants')}
'''))
ALT.append('Headline: MCP is "a USB-C port for AI applications", as its official docs describe it. Speech bubble: just plug it in with MCP. Photo: a USB-C cable beside a laptop’s USB-C port. In India: Zerodha’s Kite MCP lets AI see your portfolio, mostly read-only. Ask back: can it only read, or also act?')

# 6 · GPU (dark): photo top, number row, headline
S.append(K.slide(6, f'''
<div style="left:0;top:0;width:{W}px;height:{K.H}px;background:#1F1E1B"></div>
{K.photo_panel(SLUG, '06-gpu', 0, 0, W, 800, pos='center 60%', grad=.08, caption='A desktop graphics card (GPU)')}
{head(6, 4, dark=True, onphoto=True)}
{bubble(640, 136, 368, 'We need more GPUs.', tail='right')}
<div class="big" data-role="body" style="left:{M}px;top:830px">38,000+</div>
{B(592, 836, 416, 'GPUs onboarded by India’s IndiaAI Mission for startups and academia.', size=28, color='#E9E4D8')}
{H(M, 966, 936, f'{R(GOLD)}GPU</span>: a chip doing thousands of small sums at&nbsp;once.', size=50, color='#fff')}
{K.source(M, 1092, 936, 'MeitY, Mar 2026, via TelecomTalk · NVIDIA blog', on='photo')}
{ask(M, 1140, 936, 'Building AI, or running it?', dark=True)}
{K.next_bar('Open, but how open?').replace('class="next"', 'class="next nextl"')}
'''))
ALT.append('Dark slide: a graphics card on a desk. Speech bubble: we need more GPUs. Big number: 38,000+ GPUs onboarded by India’s IndiaAI Mission for startups and academia. Headline: a GPU is a chip doing thousands of small sums at once. Ask back: building AI, or running it?')

# 7 · OPEN WEIGHTS: jar left, text column right
S.append(K.slide(7, f'''
{K.photo_panel(SLUG, '07-pickle', 0, 0, 660, 1240, pos='100% 80%', zoom=1.22, grad=.07, caption='Raw mango in a jar, Kerala')}
{head(7, 5, onphoto=True, ctr_on_photo=False)}
{bubble(700, 136, 308, 'It’s open!', tail='left')}
{H(700, 330, 308, f'{R(RED)}Open weights</span>: the jar, not always the recipe.', size=46)}
<div class="legend" data-role="label" style="left:700px;top:620px;width:308px">jar = model<br>recipe = data</div>
<div class="note" style="left:700px;top:724px;width:308px"><span class="ntag" data-role="art-label">IN INDIA</span><span data-role="body">IIT Madras’s AI4Bharat shares its IndicTrans2 translator: weights and data.</span><span class="nsrc" data-role="credit">AI4Bharat on GitHub</span></div>
{ask(700, 1046, 308, 'Is the data open too?', stack=True)}
{K.next_bar('The model that does rough work')}
'''))
ALT.append('Left: a tall photo of a glass jar of cut raw mango from a Kerala kitchen. Right: speech bubble "It’s open!"; headline: open weights, the jar, not always the recipe; jar is the model, recipe is the data. In India: IIT Madras’s AI4Bharat shares its IndicTrans2 translator, both the weights and the training data. Ask back: is the data open too?')

# 8 · REASONING MODEL: text on top, photo to the bottom
S.append(K.slide(8, f'''
{head(8, 6)}
{H(M, 124, 600, f'{R(RED)}Reasoning model</span>: it does rough work before answering.', size=50)}
{B(M, 300, 936, 'OpenAI trained o1 (2024) to “spend more time thinking” before it responds.', size=30)}
{bubble(688, 124, 320, 'Use the reasoning model.', tail='right')}
{ask(M, 390, 936, 'Does this need thinking, or speed?')}
{K.photo_panel(SLUG, '08-rough-work', 0, 510, W, 730, pos='center', grad=.1, caption='Rough work on paper')}
{K.next_bar('The AI board exam')}
'''))
ALT.append('Headline: a reasoning model does rough work before answering; OpenAI trained o1 (2024) to spend more time thinking before it responds. Speech bubble: use the reasoning model. Ask back: does this need thinking, or speed? Below, a photo of handwritten maths working with a pen.')

# 9 · BENCHMARK (dark): exam hall, score card
S.append(K.slide(9, f'''
<div style="left:0;top:0;width:{W}px;height:{K.H}px;background:#1F1E1B"></div>
{K.photo_panel(SLUG, '09-exam-hall', 0, 0, W, 900, pos='right top', zoom=1.16, grad=.08, caption='An empty exam hall, 2010')}
{head(9, 7, dark=True, onphoto=True)}
{bubble(M, 136, 470, 'It tops every benchmark.')}
<div class="score" style="left:680px;top:150px"><div class="sh" data-role="art-label">JEEBENCH</div><div class="sn" data-role="body">&lt;40%</div><div class="ss" data-role="label">GPT-4, 2023</div></div>
{H(M, 924, 936, f'{R("#FFB4A8")}Benchmark</span>: the same exam, every&nbsp;AI.', size=52, color='#fff')}
{B(M, 1004, 936, 'JEEBench gave models 515 JEE Advanced problems.', size=30, color='#EEE9DD')}
{K.source(M, 1054, 936, 'Arora, Singh &amp; Mausam, EMNLP 2023', on='photo')}
{ask(M, 1112, 936, 'Which test? Seen the questions before?', dark=True)}
{K.next_bar('The 2025 word of the year').replace('class="next"', 'class="next nextl"')}
'''))
ALT.append('Dark slide: an empty exam hall with rows of desks. Speech bubble: it tops every benchmark. Score card: JEEBench, under 40%, GPT-4, 2023. Headline: a benchmark is the same exam, every AI; JEEBench gave models 515 JEE Advanced problems. Ask back: which test? Seen the questions before?')

# 10 · VIBE CODING: headline, photo band, quote + ask
S.append(K.slide(10, f'''
{head(10, 8)}
{H(M, 124, 600, f'{R(RED)}Vibe coding</span>: AI writes the code, you don’t review&nbsp;it.', size=50)}
{bubble(708, 124, 300, 'I vibe coded it last night.', tail='right')}
{K.photo_panel(SLUG, '10-code', 0, 316, W, 724, pos='center', grad=.1, caption='Code on a laptop screen')}
{B(M, 1058, 600, '“…forget that the code even exists.”', size=32)}
{K.source(M, 1104, 620, 'Andrej Karpathy, who coined it (X, ' + K.nw('Feb 2025') + ')')}
{stamp(712, 1062, 'COLLINS WORD<br>OF THE YEAR 2025', rot=-4, color=RED, size=22, badge=True)}
{ask(M, 1162, 936, 'Who read the code before launch?', slim=True)}
{K.next_bar('Your bingo card')}
'''))
ALT.append('Headline: vibe coding, AI writes the code, you don’t review it. Speech bubble: I vibe coded it last night. Photo: code on a laptop screen. Quote from Andrej Karpathy, who coined it: "forget that the code even exists." Stamp: Collins Word of the Year 2025. Ask back: who read the code before launch?')

# 11 · THE BINGO CARD (save slide: words exempt, visual exempt)
CELLS = [
    ('AGENTIC', 'acts, not just talks', 'Which step runs with no human?'),
    ('AGI', 'no single definition', 'Whose definition?'),
    ('MCP', 'a USB-C port for AI apps', 'Only read, or also act?'),
    ('GPU', 'thousands of small sums at once', 'Building AI, or running it?'),
    ('FREE', 'someone says ' + K.nw('“just use AI”'), ''),
    ('OPEN WEIGHTS', 'the jar, not always the recipe', 'Is the data open too?'),
    ('REASONING MODEL', 'rough work before answering', 'Thinking, or speed?'),
    ('BENCHMARK', 'the same exam for every AI', 'Which test? Seen the questions&nbsp;before?'),
    ('VIBE CODING', 'AI writes the code, you don’t review it', 'Who read the&nbsp;code?'),
]
grid = ''.join(
    f'<div class="bc{" bfree" if w == "FREE" else ""}"><div class="bw"><span class="tick"></span>{w}</div><div class="bm">{m}</div>'
    + (f'<div class="bq">ask: {q}</div>' if q else '<div class="bq">tick it for&nbsp;free</div>') + '</div>'
    for w, m, q in CELLS)
board = (f'<div class="bh"><span>AI MEETING BINGO</span><span>TAKE IT TO MONDAY’S MEETING</span></div>'
         f'<div class="bt">Tick a square when you hear it. Ask back to&nbsp;win.</div>'
         f'<div class="bg">{grid}</div>'
         f'<div class="bf"><span>@thinksafari · sources in the caption</span><span>3 in a row = bingo</span></div>')
S.append(K.slide(11, f'''
{head(11, label='YOUR CARD')}
{K.screenshot(M, 124, 936, 1112, board)}
{K.next_bar('Last: how to actually win')}
'''))
ALT.append('The save slide: a printable AI meeting bingo card, 3 by 3, each square with an empty tick box, the word, its plain meaning and the question to ask back: agentic, AGI, MCP, GPU, a free square, open weights, reasoning model, benchmark, vibe coding. Three in a row is bingo.')

# 12 · CLOSER (chai)
S.append(K.slide(12, f'''
{K.photo_panel(SLUG, '12-chai', 480, 0, 600, 1350, pos='center 55%', grad=.06, caption='Cutting chai')}
{head(12, label='MEETING OVER', ctr_on_photo=True)}
{H(M, 130, 370, 'Meeting over. Chai?', size=60)}
{B(M, 300, 370, 'You don’t win bingo by hearing the words. You win by asking&nbsp;back.', size=32)}
{K.closer(M, 620, 370, '<b>Send this</b> to the colleague who says “agentic” in every meeting. <b>Save</b> the card for Monday. <b>Follow @thinksafari</b> for more AI, decoded.')}
{K.source(M, 1200, 370, '@thinksafari · sources and photo credits in the caption')}
'''))
ALT.append('Closing slide: a tall photo of a glass of cutting chai on the right. Left: "Meeting over. Chai? You don’t win bingo by hearing the words. You win by asking back." Send this to the colleague who says agentic in every meeting, save the card for Monday, follow @thinksafari for more AI, decoded.')

CSS = f'''
{KALAM}
.ctr.onp{{background:rgba(20,20,18,.72);border-radius:22px;padding:4px 16px 2px;top:58px}}
.ban.onp{{background:rgba(244,242,236,.94);border-radius:40px;padding:4px 16px 4px 4px}}
.ask.askst{{flex-direction:column;align-items:flex-start;gap:6px}}
.next.nextl{{background:#F4F2EC;color:{INK}}} .next.nextl .nl{{color:{RED}}}
.asksl{{padding:12px 22px}} .asksl .aq{{font-size:30px}}
.cta{{text-wrap:pretty}}
.stamp{{text-align:center;line-height:1.15}}
.prog{{display:flex;gap:6px;margin-left:6px}}
.prog i{{display:block;width:20px;height:20px;border:3px solid currentColor;border-radius:3px;color:#8C8C86}}
.prog i.done{{background:#8C8C86}}
.prog i.on{{background:{RED};border-color:{RED}}}
.bub{{background:#FFFDF8;border:4px solid {INK};border-radius:22px;padding:14px 22px 16px;box-shadow:6px 8px 0 rgba(0,0,0,.28)}}
.bub .btag{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:2px;color:{RED}}}
.bub .btx{{font-family:KA;font-weight:700;font-size:34px;line-height:1.15;color:{INK};text-wrap:balance}}
.bub .bsrc{{font-family:PM;font-size:22px;color:{K.MUTE};margin-top:4px}}
.bub .tail{{position:absolute;bottom:-26px;width:0;height:0;border-left:16px solid transparent;border-right:16px solid transparent;border-top:26px solid {INK}}}
.ask{{display:flex;align-items:center;gap:22px;background:{INK};border-radius:12px;padding:20px 26px}}
.ask .atag{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:2px;color:{GOLD};white-space:nowrap}}
.ask .aq{{font-weight:900;font-size:36px;line-height:1.15;color:#fff;text-wrap:balance}}
.askd{{background:#FFFDF8}} .askd .aq{{color:{INK}}} .askd .atag{{color:{RED}}}
.stamp{{font-family:PM;font-weight:600;letter-spacing:3px;border:5px solid;border-radius:8px;padding:8px 16px 6px;white-space:nowrap;background:rgba(0,0,0,.18)}}
.note{{display:flex;flex-direction:column;gap:6px;background:#FFFDF8;border-left:8px solid {RED};padding:14px 20px;font-size:28px;line-height:1.25;text-wrap:balance;color:{INK};box-shadow:4px 6px 0 rgba(0,0,0,.18)}}
.note .nsrc{{font-family:PM;font-size:22px;color:{K.MUTE}}}
.note .ntag{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:2px;color:{RED}}}
.legend{{font-family:KA;font-weight:700;font-size:32px;line-height:1.3;color:{K.BODY}}}
.big{{font-weight:900;font-size:120px;line-height:1;letter-spacing:-4px;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.6)}}
.score{{background:#FFFDF8;border:5px solid {INK};border-radius:14px;padding:16px 24px;text-align:center;transform:rotate(3deg);box-shadow:6px 8px 0 rgba(0,0,0,.35)}}
.score .sh,.score .ss{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px;color:{K.MUTE}}}
.score .sn{{font-weight:900;font-size:104px;line-height:1.05;color:{RED}}}
.sticky{{width:236px;background:#FFE27A;padding:14px 18px;font-family:KA;font-weight:700;font-size:28px;line-height:1.15;color:{INK};box-shadow:6px 8px 0 rgba(0,0,0,.35);text-wrap:balance}}
.ccard{{width:392px;background:#FFFDF8;border:6px solid {INK};border-radius:16px;padding:16px;box-shadow:12px 16px 0 rgba(0,0,0,.45)}}
.cch{{font-family:PM;font-weight:600;font-size:24px;letter-spacing:4px;text-align:center;color:{RED};margin-bottom:12px}}
.ccg{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.cc{{position:relative;height:104px;border:4px solid {INK};display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;font-size:22px;line-height:1.05;letter-spacing:-.4px;padding:2px;hyphens:manual}}
.cc.free{{background:{GOLD}}}
.cc.hit::after{{content:'';position:absolute;inset:20px 2px;border:5px solid {RED};border-radius:50%;transform:rotate(-8deg)}}
.board{{display:flex;flex-direction:column;background:#FFFDF8;color:{INK};border:6px solid {INK};padding:24px 26px}}
.bh{{display:flex;justify-content:space-between;font-family:PM;font-weight:600;font-size:22px;letter-spacing:2px;color:{RED}}}
.bt{{font-weight:900;font-size:38px;line-height:1.1;margin:12px 0 16px}}
.bg{{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);flex:1;border:4px solid {INK}}}
.bc{{border:2px solid {INK};padding:14px 14px 12px;display:flex;flex-direction:column;gap:8px}}
.bc .bw{{display:flex;align-items:center;gap:10px;font-weight:900;font-size:25px;line-height:1.05;letter-spacing:.5px}}
.bc .tick{{flex:none;width:30px;height:30px;border:3px solid {INK};border-radius:4px;background:#fff}}
.bc .bm{{font-size:24px;line-height:1.2;color:{K.BODY};text-wrap:balance}}
.bc .bq{{margin-top:auto;font-family:KA;font-weight:700;font-size:25px;line-height:1.15;color:{RED};text-wrap:balance}}
.bfree{{background:#FBE7B5}}
.bf{{display:flex;justify-content:space-between;font-family:PM;font-size:22px;color:{K.MUTE};margin-top:14px}}
'''

K.write(OUT, S, css=CSS, panorama=False)
open(os.path.join(OUT, 'credits.txt'), 'w').write(K.credits_text() + '\n')
K.alt_text(ALT, OUT)
print('wrote', OUT, '\ncredits:', K.credits_text())
if '--no-render' not in sys.argv:
    K.render(OUT, OUT, PREFIX, N, panorama=False)
    sys.exit(0 if K.gates(OUT, N) else 1)

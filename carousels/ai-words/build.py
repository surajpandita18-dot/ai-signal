# AI Words, merged (parts 1 + 2) · "One question, six words" · Watch-it-happen engine.
# One real question ("Will it rain in Delhi tomorrow?", typed in Hindi) travels through ChatGPT;
# each stop teaches the next word: token → embedding (king − man + woman reveal) → LLM → parameters
# → context window → hallucination (red plot twist) → 6-word sheet → closer.
# Build, render and gate (from carousels/):   python3 ai-words/build.py        (--no-render: HTML only)
# Photos + CREDITS.md live outside the repo: ~/Projects/ai-signal/series/carousels/photos/ai-words/
# Token counts on s2 come from ai-words/tokens.py (OpenAI tiktoken 0.14.0), hard-coded here so the build has no extra deps.
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, next(p for p in (os.path.join(D, *['..'] * k, 'kit') for k in range(4)) if os.path.exists(os.path.join(p, 'deck.py'))))
import deck as K

SLUG, OUT, N, PREFIX = 'ai-words', os.path.join(D, 'v2'), 11, 'aiwords'
INK, PAPER, RED, GOLD, BLUE, MUTE = K.INK, K.PAPER, K.RED, K.GOLD, K.BLUE, K.MUTE
NIGHT = '#151513'
DEV = "'Kohinoor Devanagari','Devanagari Sangam MN','ITF Devanagari',sans-serif"
Q_HI = 'क्या कल दिल्ली में बारिश होगी?'
Q_EN = 'Will it rain in Delhi tomorrow?'
S = []
K.reset_credits()   # credits are collected as photo_panel() runs below
KICK = 'AI WORDS' + K.SEP + 'ONE QUESTION, 6 WORDS'


def P(slug_short, x, y, w, h, **kw):
    return K.photo_panel(SLUG, slug_short, x, y, w, h, **kw)


def decode(x, y, w, word, text, dark=False, color=None):
    """DECODE card: the word (art-label stamp) + one plain-language line (body, counted)."""
    bg = '#F4F2EC' if dark else INK
    fg = INK if dark else '#F4F2EC'
    c = color or (RED if dark else GOLD)
    return (f'<div class="dec" style="left:{x}px;top:{y}px;width:{w}px;background:{bg};color:{fg}">'
            f'<div class="dw" data-role="art-label" style="color:{c}">{word}</div>'
            f'<div class="dt" data-role="body">{text}</div></div>')


def side_banner(x, label, sub, color=BLUE):
    """Banner placed in a side column (keeps chrome off a BY-SA photo)."""
    return (f'<div class="ban" data-role="chrome" style="left:{x}px"><span class="pill" style="background:{color}">{label}</span>'
            f'<span class="bsub" style="color:#F4F2EC">{sub}</span></div>')


def side_next(x, w, text):
    return (f'<div class="next" data-role="chrome" style="left:{x}px;width:{w}px"><span class="nl">NEXT</span>'
            f'<span class="nv">{text}</span><span class="na">→</span></div>')


# ------------------------------------------------------------------ 1 · COVER
S.append(K.slide(1, f'''
{K.kicker(72, 64, KICK)}{K.counter(1, N)}
{K.headline(72, 118, 936, 'What actually happens after you hit send on ChatGPT? <span style="color:' + RED + '">6 words.</span>', size=66)}
{P('cover-rain', 0, 400, 1080, 840, pos='72% 40%', grad=.08, caption='Rain at Connaught Place, New Delhi')}
<div class="plate" style="left:634px;top:484px;width:88px;height:96px"></div>
<div class="bubble" data-role="art-label" style="left:72px;top:930px">
  <div class="bh" style="font-family:{DEV}">{Q_HI}</div><div class="be">{Q_EN}</div></div>
<div class="trust" data-role="art-label" style="left:72px;top:1080px">GPT‑4 cut this into <b>28 pieces</b> · our count, OpenAI’s tokenizer</div>
{K.next_bar('Word 1: 4× the tokens for the same question')}
'''))

# ------------------------------------------------------------------ 2 · TOKEN
def chips(pieces, cls='', dev=False, color=None):
    f = f'font-family:{DEV};' if dev else ''
    c = f'background:{color};' if color else ''
    return ''.join(f'<span class="chip {cls}" style="{f}{c}">{p.replace(" ", "&nbsp;") if p.strip() else "&nbsp;"}</span>' for p in pieces)

EN = ['Will', ' it', ' rain', ' in', ' Delhi', ' tomorrow', '?']
HG = ['K', 'ya', ' kal', ' Delhi', ' mein', ' baar', 'ish', ' hog', 'i', '?']
HI4O = ['क्या', ' कल', ' दिल्ली', ' में', ' बारिश', ' होगी', '?']
frag = ''.join(f'<span class="frag" style="background:{["#F2B33D", "#E5A22A"][k % 2]}"></span>' for k in range(28))
row = lambda lab, sub, inner, n, col: (f'<div class="trow"><div class="tl" data-role="art-label"><div class="tlab">{lab}</div><div class="tsub">{sub}</div></div>'
                                      f'<div class="tc" data-role="art-label">{inner}</div><div class="tn" data-role="art-label" style="color:{col}">{n}</div></div>')
board = (row('ENGLISH', 'GPT‑4 and 4o', chips(EN), 7, '#F4F2EC')
         + row('HINGLISH', 'GPT‑4o', chips(HG), 10, '#F4F2EC')
         + row('HINDI', 'GPT‑4, 2023', f'<div class="frags">{frag}</div>', 28, GOLD)
         + row('HINDI', 'GPT‑4o, 2024', chips(HI4O, dev=True, color='#9DBBFF'), 7, '#9DBBFF'))
S.append(K.slide(2, f'''
{K.banner('WORD 1 OF 6', 'Token', BLUE)}{K.counter(2, N)}
{K.headline(72, 128, 936, 'Same question. In Hindi, GPT‑4 chopped it into <span style="color:' + RED + '">28 pieces.</span>', size=62)}
<div class="tboard" data-art style="left:0;top:300px;width:1080px;height:684px">
  <div class="tq" data-role="art-label"><span style="font-family:{DEV}">{Q_HI}</span> = {Q_EN}</div>{board}
  <div class="tfoot" data-role="art-label">each box = 1 token · many gold boxes are less than one letter</div></div>
{decode(72, 1004, 936, 'TOKEN', 'A word‑piece. AI reads, counts and prices text in tokens. GPT‑4o’s tokenizer cut the Hindi to 7.')}
{K.source(72, 1184, 936, 'Our count, OpenAI’s tiktoken (cl100k_base, o200k_base), Dec 2026. OpenAI’s own Hindi sample: 2.9× fewer tokens on GPT‑4o (May 2024).')}
{K.next_bar('Word 2: what each piece turns into')}
'''))

# ------------------------------------------------------------------ 3 · EMBEDDING
def emb_map():
    pts = [('rain', 96, 136, BLUE), ('monsoon', 164, 92, BLUE), ('umbrella', 56, 214, BLUE),
           ('Delhi', 290, 282, RED), ('Mumbai', 330, 220, RED), ('Kolkata', 240, 336, RED)]
    s = ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>'
                f'<text data-role="art-label" x="{x + 30}" y="{y + 8}" font-family="PM" font-weight="600" font-size="24" fill="{INK}">{t}</text>' for t, x, y, c in pts)
    return (f'<svg data-art style="left:72px;top:796px" width="488" height="420">'
            f'<rect x="1" y="1" width="486" height="418" rx="12" fill="#FFFDF8" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="140" cy="136" rx="126" ry="100" fill="{BLUE}" opacity=".12"/>'
            f'<ellipse cx="320" cy="282" rx="130" ry="96" fill="{RED}" opacity=".10"/>{s}'
            f'<circle cx="96" cy="136" r="22" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<circle cx="290" cy="282" r="22" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<circle cx="196" cy="40" r="12" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 4"/>'
            f'<text data-role="art-label" x="216" y="48" font-family="PM" font-size="22" fill="{INK}">= in your question</text>'
            f'<text data-role="art-label" x="24" y="398" font-family="PM" font-size="22" fill="{MUTE}">meaning map · illustration · 2D</text></svg>')

S.append(K.slide(3, f'''
{K.banner('WORD 2 OF 6', 'Embedding', BLUE)}{K.counter(3, N)}
{P('jars', 0, 120, 1080, 520, pos='center 38%', grad=.08, caption='Spice jars, New Market, Kolkata')}
{K.headline(72, 664, 936, 'Next, every token becomes a list of numbers.', size=56)}
{emb_map()}
{decode(592, 796, 416, 'EMBEDDING<div class="vec">rain → [0.21, −0.73, …]<span>illustration, made‑up</span></div>', 'That list is the token’s spot on a meaning map. Like a spice shop: similar things sit close.')}
{K.source(592, 1150, 416, 'Mikolov, Yih & Zweig, 2013: “similar words are likely to have similar vectors”')}
{K.next_bar('So can you do maths with meaning?')}
'''))

# ------------------------------------------------------------------ 4 · KING − MAN + WOMAN = ?
S.append(K.slide(4, f'''
<div class="night" data-bg></div>
{P('king', 0, 0, 576, 1350, pos='center 40%', grad=.07, caption='Lewis chessmen king, 12th century')}
{side_banner(600, 'WORD 2 OF 6', 'Embedding')}
<div class="ctr" data-role="chrome" style="left:600px;top:118px;text-align:left;color:#BDB8AC">04 / 11</div>
<div class="eq" data-role="headline" style="left:600px;top:190px;width:408px">
  <div>king</div><div><span class="op">−</span>&#8202;man</div><div><span class="op">+</span>&#8202;woman</div><div class="q">= ?</div></div>
{K.body(600, 720, 408, 'In 2013, Microsoft researchers did this sum with word numbers. Guess before you swipe.', on='photo')}
{side_next(600, 408, 'The answer')}
'''))

# ------------------------------------------------------------------ 5 · = QUEEN
S.append(K.slide(5, f'''
<div class="night" data-bg></div>
{P('queen', 504, 0, 576, 1350, pos='center 35%', grad=.07, caption='Lewis chessmen queen, 12th century')}
{K.banner('WORD 2 OF 6', 'Embedding', BLUE, dark=True)}
<div class="ctr" data-role="chrome" style="left:72px;top:118px;text-align:left;color:#BDB8AC">05 / 11</div>
<div class="ans" data-role="headline" style="left:72px;top:190px;width:412px">≈ queen.</div>
{K.body(72, 360, 412, 'The closest word to that sum. Nobody labelled “male” or “female”: it learned that from text.', on='photo')}
{K.body(72, 620, 412, 'Not always neat: the 2013 method got almost 40% of grammar analogies right.', on='photo')}
{K.source(72, 860, 412, 'Mikolov, Yih & Zweig (Microsoft Research), NAACL 2013. Answer = the closest word, with the 3 input words ruled out (Nissim et al., Computational Linguistics, 2020).', on='photo')}
{side_next(72, 412, 'Word 3: LLM')}
'''))

# ------------------------------------------------------------------ 6 · LLM
S.append(K.slide(6, f'''
{K.banner('WORD 3 OF 6', 'LLM', BLUE)}{K.counter(6, N)}
{P('library', 0, 120, 1080, 780, pos='center 80%', grad=.08, caption='State Central Library, Hyderabad')}
<div class="prov" data-art style="left:72px;top:156px"><span data-role="headline">Jaisi karni, waisi <span class="blank">______</span>&#8202;?</span></div>
{K.headline(72, 922, 936, 'You guessed “bharni”. An LLM guesses too.', size=54)}
{K.body(72, 1052, 936, 'A large language model writes by guessing the next token, again and again, after reading huge amounts of text.')}
{K.source(72, 1170, 936, 'OpenAI (Kalai et al.), Sep 2025: pretraining is “predicting the next word in huge amounts of text”.')}
{K.next_bar('Word 4: how it learned to guess')}
'''))

# ------------------------------------------------------------------ 7 · PARAMETERS
S.append(K.slide(7, f'''
{K.banner('WORD 4 OF 6', 'Parameters', BLUE)}{K.counter(7, N)}
{P('faders', 0, 120, 1080, 780, pos='center 45%', grad=.08, caption='Faders on a sound mixer')}
<div class="stat" data-art style="left:72px;top:152px"><span class="sn" data-role="art-label">105 billion</span><span class="sl2" data-role="art-label">parameters in Sarvam’s 105B model<br>(Indian AI lab, Feb 2026)</span></div>
{K.headline(72, 926, 936, 'Parameters are its sliders.', size=58)}
{K.body(72, 1010, 936, 'Training: guess the next token, check the real one, nudge every slider a little. Repeat. Those numbers are what it learned.')}
{K.source(72, 1180, 936, 'Sarvam’s 30B and 105B models: TechCrunch, 18 Feb 2026.')}
{K.next_bar('Word 5: how much it can see at once')}
'''))

# ------------------------------------------------------------------ 8 · CONTEXT WINDOW
S.append(K.slide(8, f'''
{K.banner('WORD 5 OF 6', 'Context window', BLUE)}{K.counter(8, N)}
{K.headline(72, 124, 936, 'It only sees what fits its window.', size=62)}
{P('window', 0, 284, 1080, 776, pos='center 50%', grad=.08, caption='A train window seat')}
<div class="win" data-art style="left:72px;top:316px"><span class="wn" data-role="art-label">128,000</span><span class="wl" data-role="art-label">tokens · Sarvam 105B</span></div>
{K.body(72, 1082, 936, 'Context window: how many tokens it can see at once. Beyond it, it can’t see. Text that takes more tokens fills it sooner.')}
{K.source(72, 1206, 936, 'Sarvam’s window sizes: TechCrunch, 18 Feb 2026.')}
{K.next_bar('Word 6: the catch')}
'''))

# ------------------------------------------------------------------ 9 · PLOT TWIST · HALLUCINATION
S.append(K.slide(9, f'''
<div class="redbg" data-bg></div>
{K.banner('WORD 6 OF 6', 'Hallucination', INK, dark=True)}{K.counter(9, N, dark=True)}
{K.headline(72, 124, 936, 'The catch: it predicts what sounds right, not what’s true.', size=62, color='#fff')}
{P('court', 0, 290, 1080, 720, pos='center 60%', grad=.08, caption='Supreme Court of India, New Delhi')}
{K.body(72, 1030, 936, '2026: India’s Supreme Court flagged a trial court relying on 4 non‑existent, allegedly AI‑generated judgments as possible misconduct.', on='photo')}
{K.source(72, 1172, 936, 'Gummadi Usha Rani v. Sure Mallikarjuna Rao: LiveLaw, 2 Mar 2026. OpenAI, Sep 2025: hallucinations are “plausible but false statements”.', on='photo')}
{K.next_bar('All 6 words on one card')}
'''))

# ------------------------------------------------------------------ 10 · SAVE SHEET (screenshot, exempt)
rows = [('TOKEN', 'A word‑piece. Same Hindi question: 28 pieces on GPT‑4, 7 on GPT‑4o.'),
        ('EMBEDDING', 'A token’s meaning as a list of numbers. king − man + woman ≈ queen.'),
        ('LLM', 'Writes by guessing the next token, again and again.'),
        ('PARAMETERS', 'The sliders training tunes. Sarvam’s 105B model: 105 billion.'),
        ('CONTEXT WINDOW', 'How many tokens it can see at once. Sarvam 105B: 128,000.'),
        ('HALLUCINATION', 'Sounds right, isn’t. Check anything that matters.')]
sheet = (f'<div class="shh"><span>6 AI WORDS, ONE LINE EACH</span></div>'
         + ''.join(f'<div class="shr"><span class="box"></span><span class="shn">{i}</span><div><div class="shw">{w}</div><div class="shd">{d}</div></div></div>'
                   for i, (w, d) in enumerate(rows, 1))
         + '<div class="shf"><span>Tick each one you can explain to a friend: __ / 6</span></div>'
         + '<div class="shf2">Follow @thinksafari for more AI, explained</div>')
S.append(K.slide(10, f'''
{K.banner('SAVE THIS', 'All 6 words', INK)}{K.counter(10, N)}
{K.screenshot(72, 128, 936, 1100, sheet, cls='sheet')}
{K.next_bar('One last question')}
'''))

# ------------------------------------------------------------------ 11 · CLOSER
S.append(K.slide(11, f'''
{K.kicker(72, 64, KICK)}{K.counter(11, N)}
{P('rain-cp', 0, 120, 1080, 714, pos='right 64%', zoom=1.14, grad=.1, caption='Connaught Place, Delhi, at night')}
<div class="plate" style="left:876px;top:206px;width:92px;height:84px"></div>
{K.headline(72, 856, 936, 'Next time ChatGPT says it’ll rain tomorrow, ask: did it check, or just predict?', size=50)}
{K.closer(72, 1030, 936, '<b>Send this</b> to the friend who asks ChatGPT everything. <b>Save</b> the 6‑word sheet before your next ChatGPT chat. <b>Follow @thinksafari</b> for more AI, explained.')}
{K.source(72, 1262, 936, '@thinksafari · sources and photo credits in the caption')}
'''))

CSS = f'''
.night{{left:0;top:0;width:1080px;height:1350px;background:{NIGHT}}}
.redbg{{left:0;top:0;width:1080px;height:1350px;background:#B3141F}}
.plate{{backdrop-filter:blur(9px);-webkit-backdrop-filter:blur(9px);border-radius:6px}}
.bubble{{background:#FFFDF8;border-radius:28px 28px 28px 6px;padding:22px 30px 18px;box-shadow:0 8px 30px rgba(0,0,0,.45)}}
.bubble .bh{{font-size:44px;line-height:1.25;color:{INK}}}
.bubble .be{{font-family:PM;font-size:24px;color:{MUTE};margin-top:6px}}
.tboard{{background:#1F1E1B;padding:30px 72px 26px;color:#F4F2EC;display:flex;flex-direction:column;gap:14px}}
.tq{{font-family:PM;font-size:22px;color:#BDB8AC}}
.trow{{display:flex;align-items:center;gap:18px;border-top:2px solid #3A3934;padding-top:18px;min-height:108px}}
.tl{{width:186px;flex:none}}
.tlab{{font-weight:900;font-size:26px;letter-spacing:1px}}
.tsub{{font-family:PM;font-size:22px;color:#BDB8AC}}
.tc{{flex:1;display:flex;flex-wrap:wrap;gap:5px}}
.chip{{font-family:PM;font-size:23px;background:#4A4943;color:#fff;border-radius:6px;padding:6px 6px 3px;white-space:pre}}
.chip[style*="Devanagari"]{{font-size:28px;color:{INK};padding:2px 10px 0}}
.frags{{display:flex;flex-wrap:wrap;gap:6px;width:560px}}
.frag{{display:block;width:34px;height:36px;border-radius:5px}}
.tn{{width:96px;flex:none;text-align:right;font-weight:900;font-size:64px;line-height:1}}
.tfoot{{font-family:PM;font-size:22px;color:#BDB8AC;margin-top:auto}}
.dec{{border-radius:10px;padding:22px 28px 22px}}
.dw{{font-family:PM;font-weight:600;font-size:24px;letter-spacing:3px;margin-bottom:6px}}
.dt{{font-size:32px;line-height:1.3}}
.eq{{font-weight:900;font-size:96px;line-height:1.12;letter-spacing:-2px;color:#F4F2EC}}
.eq .op{{color:{GOLD}}}
.eq .q{{color:{GOLD};margin-top:18px}}
.ans{{white-space:nowrap;font-weight:900;font-size:104px;line-height:1;letter-spacing:-3px;color:{GOLD}}}
.prov{{white-space:nowrap;background:#FFFDF8;border:4px solid {INK};border-radius:12px;padding:20px 26px 14px;font-weight:900;font-size:46px;line-height:1.1;box-shadow:8px 8px 0 {INK}}}
.prov .blank{{color:{RED};letter-spacing:2px}}
.stat{{background:{INK};color:#fff;border-radius:10px;padding:14px 22px 10px;display:flex;align-items:baseline;gap:20px}}
.sn{{font-weight:900;font-size:56px;line-height:1;color:{GOLD}}}
.sl2{{font-family:PM;font-size:22px;color:#D2CCBF;white-space:nowrap;line-height:1.3}}
.win{{background:rgba(20,20,18,.82);color:#fff;border-radius:10px;padding:16px 24px 12px;display:flex;flex-direction:column}}
.wn{{font-weight:900;font-size:76px;line-height:1;color:{GOLD}}}
.wl{{font-family:PM;font-size:22px;color:#D2CCBF;margin-top:4px}}
.trust{{background:rgba(20,20,18,.86);color:#F4F2EC;font-family:PM;font-size:22px;border-radius:6px;padding:10px 16px 7px}}
.trust b{{color:{GOLD};font-weight:600}}
.vec{{font-family:PM;font-size:24px;letter-spacing:0;color:#F4F2EC;margin:8px 0 4px;white-space:nowrap}}
.vec span{{display:block;font-size:22px;color:#BDB8AC;margin-top:2px}}
.stamp{{position:absolute;background:{INK};color:#fff;font-family:PM;font-weight:600;font-size:26px;letter-spacing:4px;padding:10px 18px 7px;border-radius:6px;transform:rotate(-3deg)}}
.sheet{{background:#1F1E1B;border-radius:14px;padding:28px 34px;color:#F4F2EC;display:flex;flex-direction:column;justify-content:space-between}}
.shh{{display:flex;justify-content:space-between;font-family:PM;font-weight:600;font-size:24px;letter-spacing:2px;color:{GOLD}}}
.shr{{display:flex;align-items:flex-start;gap:20px;border-top:2px solid #3A3934;padding-top:18px}}
.box{{width:30px;height:30px;border:3px solid #BDB8AC;border-radius:4px;flex:none;margin-top:6px}}
.shn{{font-family:PM;font-weight:600;font-size:28px;color:{GOLD};width:26px;flex:none;margin-top:2px}}
.shw{{font-weight:900;font-size:34px;letter-spacing:1px}}
.shd{{font-size:28px;line-height:1.3;color:#D8D3C7;text-wrap:balance}}
.shf{{display:flex;justify-content:space-between;font-family:PM;font-size:22px;color:#BDB8AC;border-top:2px solid #3A3934;padding-top:16px}}
.shf2{{font-family:PM;font-size:22px;color:{GOLD}}}
'''

if __name__ == '__main__':
    out = K.write(OUT, S, css=CSS, panorama=False)
    open(os.path.join(OUT, 'credits.txt'), 'w').write(K.credits_text() + '\n')
    K.alt_text([
        'A wet street at night at Connaught Place, New Delhi, with a parked scooter and bicycle in the rain. A chat bubble asks, in Hindi, "Will it rain in Delhi tomorrow?" Headline: What actually happens after you hit send on ChatGPT? 6 words. A tag reads: GPT-4 cut this into 28 pieces.',
        'A dark board of coloured boxes, one per token: the question takes 7 tokens in English, 10 in Hinglish, 28 fragments in Hindi on GPT-4\'s tokenizer, and 7 in Hindi on GPT-4o\'s.',
        'Shelves of spice and masala jars in Kolkata\'s New Market, above a small meaning map where rain, monsoon and umbrella sit together and Delhi, Mumbai and Kolkata sit together; rain and Delhi, the words from the question, are circled.',
        'A 12th-century Lewis chessmen king on black, beside the sum king minus man plus woman equals question mark.',
        'A 12th-century Lewis chessmen queen with her hand on her cheek, beside the answer: approximately equals queen, the closest word to that sum.',
        'Book racks in the State Central Library, Hyderabad, with a fill-in-the-blank card: Jaisi karni, waisi blank.',
        'Close-up of numbered faders on a sound mixer, with the number 105 billion: the parameters, or sliders, in Indian AI lab Sarvam\'s 105B model.',
        'The view through a meshed train window, with the number 128,000 tokens: Sarvam 105B\'s context window.',
        'On a red slide, the Supreme Court of India building, with the 2026 case in which it flagged a trial court that relied on four non-existent, allegedly AI-generated judgments as possible misconduct.',
        'A dark checklist card: six AI words (token, embedding, LLM, parameters, context window, hallucination), one plain line each, with tick boxes.',
        'Rain at night at Connaught Place, New Delhi, with the closing line: Next time ChatGPT says it\'ll rain tomorrow, ask: did it check, or just predict?'], OUT)
    print('wrote', out, '\ncredits:', K.credits_text())
    if '--no-render' not in sys.argv:
        K.render(out, OUT, PREFIX, N, panorama=False)
        sys.exit(0 if K.gates(OUT, N) else 1)

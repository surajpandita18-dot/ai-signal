# ai-user-types v2 (photo-first, system v2): "Which AI user are you?" as a trading-card deck.
# Every habit card's art window is a real free-licence photo of the object behind the study (CREDITS.md in the
# photo folder outside the repo). Built only from kit/deck.py helpers. Old files (cards.py, slides/, NOTES.md) untouched.
#   cd carousels && python3 ai-user-types/build-v2.py          (add --no-render to only write HTML)
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(D, '..', 'kit'))
import deck as K

SLUG, OUT, N, PREFIX = 'ai-user-types', os.path.join(D, 'v2'), 10, 'ai-user-types'
INK, CREAM, CARD = '#16130F', '#FFF4DC', '#FFFDF7'
S = []


def stat_row(big, big_color, text, src, y=1000, flip=False):
    """Big number + one stat sentence + source line (credit: not counted)."""
    return (f'<div class="statrow" style="top:{y}px{";flex-direction:row-reverse" if flip else ""}">'
            f'<div class="big" data-role="headline" style="color:{big_color}">{big}</div>'
            f'<div class="stx"><div class="st" data-role="body">{text}</div>'
            f'<div class="srcl" data-role="credit">{K.nowrap_licences(src)}</div></div></div>')


def fix_strip(text, y=1150, label='THE FIX', bg=INK, fg='#fff', lc=K.GOLD):
    return (f'<div class="fix" style="top:{y}px;background:{bg};color:{fg}">'
            f'<span class="fl" data-role="chrome" style="color:{lc}">{label}</span>'
            f'<span class="ft" data-role="body">{text}</span></div>')


def card_frame(color, gold=False):
    """The slide is the trading card: a cream card with a thick ink border on the persona colour."""
    b = K.GOLD if gold else INK
    return f'<div class="cardf" style="background:{"#FFE9A8" if gold else CARD};border-color:{b};box-shadow:0 0 0 24px {color}"></div>'


def habit(i, n_label, color, name, quip, photo, pos, zoom, caption, big, big_color, stat, src, fix, nxt,
          gold=False, extra='', flip=False, fix_label='THE FIX'):
    banner = K.banner(n_label, 'Which AI user are you?', INK if not gold else K.GOLD)
    return K.slide(i, f'''
<div class="bg" style="background:{color}"></div>
{card_frame(color, gold)}
{banner}{K.counter(i, N)}
{K.headline(72, 124, 936, name, size=64)}
{K.body(72, 200, 936, quip, size=32)}
{K.photo_panel(SLUG, photo, 32, 252, 1016, 740, pos=pos, zoom=zoom, grad=.22, caption=caption)}
{extra}
{stat_row(big, big_color, stat, src, flip=flip)}
{fix_strip(fix, bg=INK if not gold else K.GOLD, fg='#fff' if not gold else INK, lc=K.GOLD if not gold else INK, label=fix_label)}
{K.next_bar(nxt)}
''')


# 1 · COVER: identity question + "6 real studies" + a real hand of face cards
S.append(K.slide(1, f'''
<div class="bg" style="background:{CREAM}"></div>
{K.kicker(72, 64, '@THINKSAFARI · A CARD GAME')}{K.counter(1, N)}
{K.headline(72, 112, 936, 'Which AI user are&nbsp;you?', size=116)}
<div class="pill6" data-role="headline" style="left:72px;top:376px">6 bad habits. 6 studies. 1 court case.</div>
<div class="b2" data-role="body" style="left:72px;top:476px;width:936px;font-size:30px;color:{INK}">Studies from MIT, Harvard, Anthropic and METR.</div>
{K.photo_panel(SLUG, 'cards', 0, 530, 1080, 710, pos='22% 92%', zoom=1.45, grad=.34, caption='Face cards')}
<div class="cov" data-role="body" style="left:72px;top:1122px;background:none;padding:0;font-size:40px;text-shadow:0 2px 12px #000">Count your habits. Score on slide 9.</div>
{K.next_bar('Card 1: the Applause Addict')}
'''))

# 2 · APPLAUSE ADDICT (works as a second cover: art + a number)
S.append(habit(2, 'HABIT 1/6', '#D8342C', 'The Applause Addict',
               'Asks if the idea is good. Hears yes.',
               'applause-dog', '36% 57%', 1.15, 'A nodding-dog toy',
               '5 of 5', '#D8342C', 'AI assistants tested leaned toward the user’s beliefs over the truth.',
               'Sharma et al., Anthropic, 2023', 'Ask: “Argue against me.”', 'The Over-Truster'))

# 3 · OVER-TRUSTER (jagged frontier)
S.append(habit(3, 'HABIT 2/6', '#E8743B', 'The Over-Truster',
               'Aced my essay. Surely it can do my taxes.',
               'ridge', 'center 40%', 1, 'Peaks in Greenland. Researchers call AI’s skills a “jagged frontier”',
               '−19&nbsp;pts', '#C9541C', 'Consultants using AI beyond its skills were less often correct.',
               'Dell’Acqua, Mollick et al., HBS WP 2023 · n=758', 'Test it on what you know.',
               'The Copy-Paster, a Bengaluru case'))

# 4 · COPY-PASTER (India hook)
S.append(habit(4, 'HABIT 3/6', '#3B6FE0', 'The Copy-Paster',
               'Ctrl+C. Ctrl+V. Never reads it.',
               'law-books', 'center 60%', 1, 'A law library',
               f'{K.nw("₹669 cr")}', '#2A55B8',
               'tax case in Bengaluru. The tribunal’s order cited rulings that don’t exist, reportedly from ChatGPT.',
               f'ITAT Bengaluru, {K.nw("30 Dec 2024")} · Taxscan, Mint', 'Check every case it cites.',
               'Plot twist: the Speed Believer',
               extra='<div class="stampr" data-role="art-label" style="left:676px;top:300px">RECALLED<br>7 JAN 2025</div>'))

# 5 · SPEED BELIEVER: the plot twist (dark slide, split felt vs clock on the stopwatch photo)
S.append(K.slide(5, f'''
<div class="bg" style="background:{INK}"></div>
<div class="cardf" style="background:#0E0D0B;border-color:#9BE7C8;box-shadow:0 0 0 24px {INK}"></div>
{K.banner('HABIT 4/6', 'The plot twist', '#1FA37A', dark=True)}{K.counter(5, N, dark=True)}
{K.headline(72, 124, 936, 'The Speed Believer', size=64, color='#fff')}
<div class="b2" data-role="body" style="left:72px;top:200px;width:936px;font-size:32px;color:#E9E2D2">“10x faster!” Never timed it.</div>
{K.photo_panel(SLUG, 'stopwatch', 32, 252, 1016, 740, pos='100% 46%', zoom=1.1, grad=.22, caption='A stopwatch')}
<div class="vs" style="left:72px;top:290px;color:#9BE7C8;border-color:#9BE7C8"><div class="vl" data-role="art-label">HOW IT FELT</div><div class="vn" data-role="headline">+20% faster</div></div>
<div class="vs" style="left:72px;top:420px;color:#FF7A70;border-color:#FF7A70"><div class="vl" data-role="art-label">WHAT THE CLOCK SAID</div><div class="vn" data-role="headline">19% slower</div></div>
<div class="b2" data-role="body" style="left:72px;top:1012px;width:936px;font-size:30px;color:#fff">Expert devs, real tasks, early-2025 AI. METR now calls it outdated.</div>
<div class="srcl" data-role="credit" style="left:72px;top:1098px;width:936px;color:#B8B1A2">METR, Jul 2025 (arXiv preprint) · 16 devs · 246 tasks</div>
{fix_strip('Time yourself. Feelings aren’t data.', bg='#9BE7C8', fg=INK, lc=INK)}
{K.next_bar('The Sleepwalker')}
'''))

# 6 · SLEEPWALKER
S.append(habit(6, 'HABIT 5/6', '#6B4FD8', 'The Sleepwalker',
               'It’s usually right. So I stopped reading.',
               'wheel', 'center 55%', 1, 'The paper’s title: “Falling Asleep at the Wheel”',
               'Worse', '#5A3FC4', 'Recruiters with a good AI did worse than those with a bad one.',
               'Dell’Acqua, working paper, 2022, 181 recruiters', 'Answer first. Then compare.', 'The Autopilot'))

# 7 · AUTOPILOT
S.append(habit(7, 'HABIT 6/6', '#F0A500', 'The Autopilot',
               'Wrote an essay with AI. Can’t quote one line.',
               'eeg-cap', 'center 0%', 1.5, 'An EEG cap. The study recorded brain activity',
               '83%', '#B87C00', 'of the ChatGPT group (session 1) had trouble quoting the essay they’d just written.',
               'Kosmyna et al., MIT preprint 2025 · n=54, 3 groups', 'Outline first. AI second.', 'The card worth collecting', flip=True))

# 8 · APPRENTICE (the goal card, gold)
S.append(habit(8, 'THE GOAL ★', INK, 'The Apprentice',
               'Learns from the best, via AI.',
               'headset', 'center 50%', 1, 'An office headset',
               '+34%', INK, 'issues resolved per hour, novice agents. AI seemed to spread top agents’ best practices.',
               'Brynjolfsson, Li &amp; Raymond, QJE 2025 · n=5,179', 'Learn from it. Don’t lean on it.',
               'Your score + the 6 fixes', gold=True, fix_label='THE MOVE'))

# 9 · SCORE + 6 FIXES (the one screenshot/save slide: words and visual exempt)
tiers = [('0', 'Clean sheet. Teach the rest of us.'), ('1–2', 'Normal human. Fix one this week.'),
         ('3–4', 'ChatGPT’s favourite customer.'), ('5–6', 'You’re why this post exists.')]
FIX = [('#D8342C', 'Applause Addict', 'Ask it: “Argue against me.”'), ('#E8743B', 'Over-Truster', 'Test it on what you know.'),
       ('#3B6FE0', 'Copy-Paster', 'Check every case it cites.'), ('#1FA37A', 'Speed Believer', 'Time yourself.'),
       ('#6B4FD8', 'Sleepwalker', 'Answer first. Then compare.'), ('#F0A500', 'Autopilot', 'Outline first. AI second.')]
board = ('<div class="bh"><span>HOW MANY OF HABITS 1–6 ARE YOU?</span><span>SCREENSHOT THIS</span></div>'
         + ''.join(f'<div class="tier"><span class="tn">{a}</span><span>{b}</span></div>' for a, b in tiers)
         + '<div class="bh" style="margin-top:22px"><span>THE 6 FIXES</span><span></span></div>'
         + ''.join(f'<div class="frow"><span class="dot" style="background:{c}"></span><b>{n}</b><span>{f}</span></div>' for c, n, f in FIX)
         + '<div class="goal"><b>THE GOAL · The Apprentice</b><span>Learn from it. Don’t lean on it.</span></div>'
         + '<div class="bf">@thinksafari · next: Stable Diffusion, static to picture</div>')
S.append(K.slide(9, f'''
<div class="bg" style="background:{CREAM}"></div>
{K.banner('YOUR SCORE', 'out of 6 bad habits', INK)}{K.counter(9, N)}
{K.screenshot(72, 130, 936, 1000, board)}
<div class="cov" data-role="body" style="left:72px;top:1164px;background:{INK};color:#fff">Comment your score (0–6). No judging. Mostly.</div>
{K.next_bar('Who to send this to')}
'''))

# 10 · CLOSER: tie-back joke + one real ask + true next (diffusion deck, Fri 25 Dec)
S.append(K.slide(10, f'''
<div class="bg" style="background:{INK}"></div>
{K.kicker(72, 64, '@THINKSAFARI')}{K.counter(10, N, dark=True)}
{K.photo_panel(SLUG, 'tech-park', 0, 120, 1080, 700, pos='center 60%', zoom=1, grad=.2, caption='Bagmane Tech Park, Bengaluru')}
{K.headline(72, 880, 936, f'Send this to your team. <span style="color:{K.GOLD}">Compare&nbsp;scores.</span>', size=62, color='#fff')}
{K.closer(72, 1036, 936, 'Whoever scored 6 won’t read it. They’ll ask ChatGPT to summarise it. <b>Save</b> it, re-take it next month. <b>Follow</b> for the next one: how Stable Diffusion turns TV static into a picture.')}
'''))

CSS = f'''
.bg{{position:absolute;inset:0}}
.cardf{{position:absolute;left:24px;top:24px;width:1032px;height:1212px;border:8px solid;border-radius:34px}}
.pill6{{position:absolute;background:{INK};color:{K.GOLD};font-weight:900;font-size:52px;letter-spacing:-1px;padding:12px 24px 6px;border-radius:14px;transform:rotate(-1.5deg);white-space:nowrap}}
.cov{{position:absolute;font-weight:700;font-size:34px;color:#fff;background:rgba(22,19,15,.86);padding:12px 22px 8px;border-radius:10px;white-space:nowrap}}
.statrow{{position:absolute;left:72px;width:936px;display:flex;gap:26px;align-items:center}}
.big{{font-weight:900;font-size:84px;line-height:1;letter-spacing:-2px;white-space:nowrap;flex:none}}
.stx{{flex:1}}
.st{{font-size:28px;line-height:1.25;color:{K.BODY};text-wrap:pretty}}
.statrow .srcl{{margin-top:6px}}
.fix{{position:absolute;left:72px;width:936px;height:72px;border-radius:14px;display:flex;align-items:center;gap:20px;padding:6px 26px 0}}
.fl{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:2px;flex:none}}
.ft{{font-weight:800;font-size:34px;white-space:nowrap}}
.vs{{position:absolute;width:450px;padding:6px 0 4px 26px;border-left:8px solid;text-shadow:0 2px 12px #000}}
.vl{{font-family:PM;font-weight:600;font-size:24px;letter-spacing:2px}}
.vn{{font-weight:900;font-size:58px;line-height:1;letter-spacing:-3px;margin-top:10px;white-space:nowrap}}
.board{{display:flex;flex-direction:column;gap:2px;background:#fff;color:{INK};border:6px solid {INK};box-shadow:12px 14px 0 {INK}}}
.bh{{display:flex;justify-content:space-between;font-family:PM;font-weight:600;font-size:24px;letter-spacing:2px;color:{K.MUTE};padding-bottom:6px}}
.tier{{display:flex;gap:26px;align-items:center;padding:12px 0;border-bottom:3px dashed {INK};font-weight:700;font-size:32px}}
.tn{{font-weight:900;font-size:52px;width:120px;flex:none}}
.frow{{display:flex;gap:16px;align-items:center;font-size:28px;padding:7px 0}}
.frow b{{width:250px;flex:none}}
.dot{{width:22px;height:22px;border-radius:50%;border:3px solid {INK};flex:none}}
.bf{{font-family:PM;font-size:22px;color:{K.MUTE};margin-top:auto}}
.cta{{background:#26231E}}
.stampr{{position:absolute;font-family:PM;font-weight:600;font-size:30px;line-height:1.2;letter-spacing:3px;color:#FF6B5E;border:5px solid #FF6B5E;border-radius:10px;padding:10px 18px 6px;transform:rotate(-8deg);text-shadow:0 2px 10px rgba(0,0,0,.8);text-align:center}}
.goal{{display:flex;gap:18px;align-items:center;margin-top:18px;background:{K.GOLD};border-radius:10px;padding:14px 18px 10px;font-size:28px}}
.goal b{{font-family:PM;font-size:22px;letter-spacing:1px;flex:none}}
.sl img[src*="wheel.jpg"]{{filter:brightness(1.5) contrast(1.08)}}
'''

html = K.write(OUT, S, css=CSS, panorama=False)
open(os.path.join(OUT, 'credits.txt'), 'w').write(K.credits_text() + '\n')
K.alt_text([
    'Cream cover: "Which AI user are you?" above a black tag "6 bad habits. 6 studies. 1 court case." and the line "Studies from MIT, Harvard, Anthropic and METR." Below, a photo of jacks and a queen on a table, and "Count your habits. Score on slide 9."',
    'Red trading card "The Applause Addict": a nodding-dog toy. "Asks if the idea is good. Hears yes." 5 of 5 AI assistants tested leaned toward the user\'s beliefs over the truth. The fix: ask, "Argue against me."',
    'Orange card "The Over-Truster": jagged snowy peaks in Greenland; researchers call AI\'s skills a "jagged frontier". "Aced my essay. Surely it can do my taxes." Minus 19 points: consultants using AI beyond its skills were less often correct. The fix: test it on what you know.',
    'Blue card "The Copy-Paster": a law library shelf with a red stamp "Recalled 7 Jan 2025". "Ctrl+C. Ctrl+V. Never reads it." A ₹669-crore tax case in Bengaluru: the tribunal\'s order cited rulings that don\'t exist, reportedly from ChatGPT. The fix: check every case it cites.',
    'Black plot-twist card "The Speed Believer": a stopwatch, with "How it felt: +20% faster" and "What the clock said: 19% slower". Expert devs, real tasks, early-2025 AI; METR now calls it outdated. The fix: time yourself, feelings aren\'t data.',
    'Purple card "The Sleepwalker": a car steering wheel and lit dashboard at night, from the paper "Falling Asleep at the Wheel". "It\'s usually right. So I stopped reading." Recruiters with a good AI did worse than those with a bad one. The fix: answer first, then compare.',
    'Amber card "The Autopilot": an EEG electrode cap. "Wrote an essay with AI. Can\'t quote one line." 83% of the ChatGPT group (session 1) had trouble quoting the essay they\'d just written. The fix: outline first, AI second.',
    'Gold goal card "The Apprentice": an office headset. "Learns from the best, via AI." Plus 34% issues resolved per hour for novice agents; AI seemed to spread top agents\' best practices. The move: learn from it, don\'t lean on it.',
    'Score card: how many of habits 1 to 6 are you? 0, clean sheet; 1 to 2, normal human; 3 to 4, ChatGPT\'s favourite customer; 5 to 6, you\'re why this post exists. Then the six fixes, one per habit, and the goal: learn from it, don\'t lean on it. Comment your score.',
    'Dark closing slide: Bagmane Tech Park in Bengaluru at night. "Send this to your team. Compare scores." Whoever scored 6 won\'t read it; they\'ll ask ChatGPT to summarise it. Save it, re-take it next month, and follow for how Stable Diffusion turns TV static into a picture.',
], OUT)
print('wrote', html, '\ncredits:', K.credits_text())
if '--no-render' not in sys.argv:
    K.render(html, OUT, PREFIX, N, panorama=False)
    sys.exit(0 if K.gates(OUT, N) else 1)

# Kit example: a 3-slide panorama deck built only from kit/deck.py helpers (photo, diagram, screenshot + closer).
# Not a real post. Build, render and gate:
#   python3 kit/example/build.py            (from carousels/; add --no-render to only write HTML)
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True   # no __pycache__ in the repo
# find carousels/kit from here (works in kit/example/ and in a deck folder like carousels/my-deck/)
sys.path.insert(0, next(p for p in (os.path.join(D, *['..'] * k, 'kit') for k in range(4)) if os.path.exists(os.path.join(p, 'deck.py'))))
import deck as K

OUT, N, PREFIX = os.path.join(D, 'v1'), 3, 'ex'
S = []

# 1 · COVER: question headline + real photo (credit is read from photos/metro/CREDITS.md)
S.append(K.slide(1, f'''
{K.kicker(72, 64, 'KIT EXAMPLE · THE TURING TEST')}{K.counter(1, N)}
{K.headline(72, 120, 936, f'In 1950, Alan Turing asked: <span style="color:{K.RED}">“Can machines&nbsp;think?”</span>', size=68)}
{K.body(72, 292, 936, 'His answer was a party game.')}
{K.photo_panel('metro', '01-turing', 0, 400, 1080, 842, pos='center 22%', grad=.3, caption='Alan Turing, 1951')}
{K.next_bar('The game he proposed')}
'''))

# 2 · DIAGRAM: full-bleed SVG (data-bg panel counts only because the drawing spans it)
def card(x, y, w, h, title, sub, c):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFFDF8" stroke="{K.INK}" stroke-width="5"/>'
            f'<circle cx="{x + w / 2}" cy="{y + 88}" r="40" fill="{c}"/>'
            f'<path d="M{x + w / 2 - 70},{y + 200} Q{x + w / 2},{y + 110} {x + w / 2 + 70},{y + 200} Z" fill="{c}"/>'
            f'<text data-role="art-label" x="{x + w / 2}" y="{y + 244}" text-anchor="middle" font-family="PM" font-weight="600" font-size="26" fill="{K.INK}">{title}</text>'
            + (f'<text data-role="art-label" x="{x + w / 2}" y="{y + 278}" text-anchor="middle" font-family="PM" font-size="22" fill="{K.MUTE}">{sub}</text>' if sub else ''))
art = (f'<svg data-art style="left:0;top:130px" width="1080" height="720">'
       f'<rect data-bg width="1080" height="720" fill="#E9E4D8"/>'
       f'<path d="M390,360 C520,360 560,200 690,200" stroke="{K.BLUE}" stroke-width="8" fill="none" stroke-dasharray="18 14"/>'
       f'<path d="M390,360 C520,360 560,520 690,520" stroke="{K.BLUE}" stroke-width="8" fill="none" stroke-dasharray="18 14"/>'
       + card(90, 200, 300, 320, 'JUDGE', 'types questions', K.INK)
       + card(690, 50, 300, 300, 'PLAYER A', 'hidden', K.GREY)
       + card(690, 380, 300, 300, 'PLAYER B', 'hidden', K.GREY)
       + '</svg>')
S.append(K.slide(2, f'''
{K.banner('THE TEST', 'The imitation game', K.BLUE)}{K.counter(2, N)}
{art}
{K.headline(72, 890, 936, 'A judge chats with two hidden players.', size=56)}
{K.body(72, 1020, 936, 'One is a person, one is a machine. If the judge can’t tell which is which, the machine passes.')}
{K.source(72, 1196, 936, 'Turing, Computing Machinery and Intelligence, Mind, 1950')}
{K.next_bar('Could you catch the machine?')}
'''))

# 3 · SCREENSHOT CARD (words exempt, one per deck) + CLOSER (45-word cap)
rows = ''.join(f'<div class="row"><span class="n">{i}</span><span>{t}</span></div>' for i, t in enumerate([
    'Ask what happened to it yesterday', 'Ask it to explain a joke you made up', 'Ask the same question twice, a minute apart',
    'Ask what it can’t do', 'Watch for perfect spelling every time'], 1))
board = (f'<div class="bh"><span>YOUR JUDGE’S CHECKLIST</span><span>SAVE THIS</span></div>{rows}'
         f'<div class="bf">@thinksafari · an example card, not a proven test</div>')
S.append(K.slide(3, f'''
{K.banner('YOUR TURN', 'Be the judge', K.INK)}{K.counter(3, N)}
{K.screenshot(72, 130, 936, 780, board)}
{K.closer(72, 950, 936, '<b>Comment “machine”</b> if you’d catch it in five questions. <b>Send this</b> to the friend who argues with chatbots. <b>Follow @thinksafari</b>: next, what Turing got wrong.')}
{K.source(72, 1268, 936, '@thinksafari · photo credits in the caption')}
'''))

CSS = f'''
.board{{display:flex;flex-direction:column;justify-content:space-between}}
.bh{{display:flex;justify-content:space-between;font-family:PM;font-weight:600;font-size:24px;letter-spacing:2px;color:{K.GOLD}}}
.row{{display:flex;align-items:center;gap:24px;font-size:34px;padding:22px 0;border-top:2px solid #3A3934}}
.row .n{{font-family:PM;font-weight:600;font-size:30px;color:{K.GOLD};width:36px}}
.bf{{font-family:PM;font-size:22px;color:#BDB8AC}}
'''

html = K.write(OUT, S, css=CSS, panorama=True)
open(os.path.join(OUT, 'credits.txt'), 'w').write(K.credits_text() + '\n')
K.alt_text(['Headline asking whether machines can think, over a 1951 portrait photo of Alan Turing.',
            'Diagram: a judge card linked by dashed lines to two hidden players, A and B.',
            'A dark checklist card with five questions to catch a machine, and a comment, share and follow prompt.'], OUT)
print('wrote', html, '\ncredits:', K.credits_text())
if '--no-render' not in sys.argv:
    K.render(html, OUT, PREFIX, N)
    sys.exit(0 if K.gates(OUT, N, pan_file=os.path.basename(html)) else 1)

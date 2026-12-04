import os
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules'
OUT = D + '/cards'; os.makedirs(OUT, exist_ok=True)
N = 10
INK = '#16130F'

FONTS = f'''
@font-face{{font-family:B;src:url('file://{NM}/@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-standard-normal.woff2');font-weight:200 800}}
@font-face{{font-family:P;src:url('file://{NM}/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2');font-weight:600}}
'''
CSS = FONTS + f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:B;color:{INK}}}
.half{{position:absolute;inset:0;background-image:radial-gradient(rgba(0,0,0,.13) 2.2px,transparent 2.4px);background-size:22px 22px}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.14;pointer-events:none}}
.top{{position:absolute;left:64px;right:64px;top:50px;display:flex;justify-content:space-between;font-family:P;font-size:22px;letter-spacing:2px}}
.card{{position:absolute;width:860px;height:1110px;left:110px;top:120px;border:9px solid {INK};border-radius:44px;padding:30px;box-shadow:18px 22px 0 {INK}}}
.hd{{display:flex;align-items:center;justify-content:space-between}}
.nm{{font-weight:800;font-size:66px;letter-spacing:-1.5px;line-height:1}}
.rar{{font-family:P;font-size:23px;letter-spacing:2px;border:4px solid {INK};border-radius:999px;padding:6px 16px;background:#fff}}
.art{{margin-top:22px;height:560px;border:6px solid {INK};border-radius:26px;overflow:hidden;position:relative}}
.lbl{{font-family:P;font-size:20px;letter-spacing:2.5px}}
.move{{font-weight:600;font-size:38px;line-height:1.18;margin-top:22px}}
.stat{{display:flex;gap:22px;align-items:center;margin-top:20px;padding-top:18px;border-top:4px dashed {INK}}}
.big{{font-weight:800;font-size:86px;line-height:.9;letter-spacing:-2px;white-space:nowrap}}
.sc{{font-weight:500;font-size:27px;line-height:1.22}}
.src{{font-family:P;font-size:20px;margin-top:6px;opacity:.75}}
.fix{{position:absolute;left:30px;right:30px;bottom:28px;background:{INK};color:#fff;border-radius:20px;padding:18px 24px;font-weight:700;font-size:34px;display:flex;gap:16px;align-items:center}}
.fix span{{font-family:P;font-size:20px;letter-spacing:2px;color:#FFD84A}}
'''
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 .3 0 0 0 0 .28 0 0 0 0 .25 0 0 0 .9 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

def page(n, bg, inner, top_l='WHICH AI USER ARE YOU?', fg=INK):
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="background:{bg}"><div class="half"></div>'
            f'<div class="top" style="color:{fg}"><span>{top_l}</span><span>{n:02d} / {N}</span></div>{inner}{GRAIN}</body></html>')
    open(f'{OUT}/slide-{n}.html', 'w').write(html)

# ---------------- character kit (flat, bold, outlined) ----------------
S = f'stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
def person(skin, shirt, hair, eyes='open', mouth='smile', brow='calm', extra_back='', extra_front='', arms=None, hairstyle='short'):
    e = {
      'open': f'<circle cx="262" cy="214" r="10" fill="{INK}"/><circle cx="318" cy="214" r="10" fill="{INK}"/>',
      'closed': f'<path d="M250 216 Q262 226 274 216 M306 216 Q318 226 330 216" fill="none" {S}/>',
      'wide': f'<circle cx="262" cy="212" r="16" fill="#fff" {S}/><circle cx="318" cy="212" r="16" fill="#fff" {S}/><circle cx="264" cy="214" r="6" fill="{INK}"/><circle cx="320" cy="214" r="6" fill="{INK}"/>',
      'happy': f'<path d="M250 218 Q262 204 274 218 M306 218 Q318 204 330 218" fill="none" {S}/>',
      'stars': f'<path d="M262 200 l5 10 11 2 -8 8 2 11 -10 -5 -10 5 2 -11 -8 -8 11 -2z M318 200 l5 10 11 2 -8 8 2 11 -10 -5 -10 5 2 -11 -8 -8 11 -2z" fill="#FFD84A" {S} stroke-width="4"/>',
    }[eyes]
    m = {
      'smile': f'<path d="M268 262 Q290 284 312 262" fill="none" {S}/>',
      'grin': f'<path d="M262 256 Q290 300 318 256 Z" fill="#fff" {S}/>',
      'flat': f'<path d="M272 266 L308 266" {S}/>',
      'o': f'<ellipse cx="290" cy="268" rx="12" ry="15" fill="{INK}"/>',
      'smug': f'<path d="M268 266 Q296 278 316 258" fill="none" {S}/>',
    }[mouth]
    b = {'calm': f'<path d="M248 188 L276 186 M304 186 L332 188" {S}/>',
         'up': f'<path d="M246 182 L276 174 M304 174 L334 182" {S}/>',
         'none': ''}[brow]
    h = {'short': f'<path d="M206 200 Q200 118 290 112 Q380 118 374 200 Q360 150 290 150 Q232 150 206 200Z" fill="{hair}" {S}/>',
         'long': f'<path d="M200 300 Q186 120 290 110 Q394 120 380 300 Q372 236 366 196 Q350 150 290 150 Q230 150 214 196 Q208 236 200 300Z" fill="{hair}" {S}/>',
         'bun': f'<circle cx="290" cy="96" r="34" fill="{hair}" {S}/><path d="M206 200 Q200 118 290 112 Q380 118 374 200 Q360 150 290 150 Q232 150 206 200Z" fill="{hair}" {S}/>'}[hairstyle]
    a = arms or f'<path d="M190 360 Q150 420 170 470" fill="none" {S} stroke-width="30" stroke="{shirt}"/><path d="M390 360 Q430 420 410 470" fill="none" {S} stroke-width="30" stroke="{shirt}"/>'
    return f'''{extra_back}
<path d="M170 520 L170 400 Q170 330 290 324 Q410 330 410 400 L410 520 Z" fill="{shirt}" {S}/>
{a}
<rect x="270" y="290" width="40" height="44" fill="{skin}" {S}/>
<circle cx="290" cy="214" r="86" fill="{skin}" {S}/>
{h}{b}{e}{m}
<circle cx="236" cy="246" r="12" fill="#E98A7A" opacity=".45"/><circle cx="344" cy="246" r="12" fill="#E98A7A" opacity=".45"/>
{extra_front}'''

def art(body, bg):
    return f'<svg width="100%" height="100%" viewBox="0 0 580 500" preserveAspectRatio="xMidYMid slice"><rect width="580" height="500" fill="{bg}"/>{body}</svg>'

def txt(x, y, s, size=30, col=INK, w=800, anchor='middle', rot=0):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" transform="rotate({rot} {x} {y})" style="font-family:B;font-weight:{w};font-size:{size}px" fill="{col}">{s}</text>'

ARMS_UP = lambda c: f'<path d="M190 370 Q140 320 150 250" fill="none" {S} stroke-width="30" stroke="{c}"/><path d="M390 370 Q440 320 430 250" fill="none" {S} stroke-width="30" stroke="{c}"/>'

ART = {}
# 1 Copy-Paster: giant keys Ctrl / V
ART[1] = art(person('#C68863', '#3B6FE0', '#2A1D14', eyes='closed', mouth='smug', arms=f'<path d="M190 370 Q150 330 130 300" fill="none" {S} stroke-width="30" stroke="#3B6FE0"/><path d="M390 370 Q430 330 450 300" fill="none" {S} stroke-width="30" stroke="#3B6FE0"/>',
  extra_front=f'''<g transform="rotate(-12 80 260)"><rect x="20" y="210" width="120" height="110" rx="18" fill="#fff" {S}/><rect x="20" y="300" width="120" height="20" rx="8" fill="#D9D4C7" {S} stroke-width="5"/>{txt(80, 275, "Ctrl", 34)}</g>
<g transform="rotate(10 500 260)"><rect x="440" y="210" width="120" height="110" rx="18" fill="#FFD84A" {S}/>{txt(500, 285, "V", 64)}</g>
'''), '#9DB8FF')
# 2 Over-Truster: blindfold, walking toward cliff following AI arrow
ART[2] = art(person('#8D5A3B', '#E8743B', '#1B1410', eyes='open', mouth='grin', hairstyle='long',
  extra_front=f'''<rect x="196" y="190" width="188" height="44" rx="10" fill="#1B1410" {S}/><path d="M384 210 L430 196 L424 226 Z" fill="#1B1410" {S} stroke-width="5"/>
<g><rect x="400" y="60" width="150" height="88" rx="16" fill="#fff" {S}/>{txt(475, 98, "AI says:", 22, INK, 600)}{txt(475, 130, "walk left!", 26)}</g>'''), '#FFD0A8')
# 3 Sleepwalker: asleep, nightcap, Zzz, AI hand driving wheel
ART[3] = art(person('#D9A07A', '#6B4FD8', '#3A2A1E', eyes='closed', mouth='o', brow='none',
  extra_back=f'<circle cx="290" cy="300" r="250" fill="#2B2A5C" opacity=".25"/>',
  extra_front=f'''<path d="M210 150 Q290 40 400 120 Q440 110 455 150 L380 150 Q330 120 210 150Z" fill="#6B4FD8" {S}/><circle cx="460" cy="150" r="20" fill="#fff" {S}/>
{txt(110, 170, "Z", 70, "#fff")}{txt(150, 120, "z", 48, "#fff")}{txt(90, 100, "z", 34, "#fff")}
<g transform="translate(290 450)"><circle r="70" fill="none" {S} stroke-width="16"/><path d="M-70 0 L70 0 M0 0 L0 70" {S} stroke-width="14"/></g>
<rect x="420" y="330" width="140" height="70" rx="14" fill="#fff" {S}/>{txt(490, 375, "AI: 99%", 26)}'''), '#B9A8FF')
# 4 Speed Believer: running in place on treadmill, speed lines, stopwatch
ART[4] = art(person('#B97A56', '#1FA37A', '#120E0A', eyes='wide', mouth='grin', brow='up', arms=ARMS_UP('#1FA37A'),
  extra_back=f'<path d="M30 140 L140 140 M10 200 L120 200 M40 260 L130 260" {S} stroke="#fff" stroke-width="10"/>',
  extra_front=f'''<rect x="120" y="470" width="340" height="30" rx="10" fill="#555" {S}/>
<g transform="translate(480 120)"><circle r="62" fill="#fff" {S}/><rect x="-12" y="-82" width="24" height="18" fill="{INK}"/><path d="M0 0 L0 -40" {S}/><path d="M0 0 L28 18" {S}/>{txt(0, 34, "−19%", 26, "#D8342C")}</g>
{txt(110, 450, "10x!!", 44, "#fff", 800, "middle", -10)}'''), '#9BE7C8')
# 5 Applause Addict: crown, clapping hands and "brilliant!" bubbles
ART[5] = art(person('#E0AC83', '#D8342C', '#2B1B12', eyes='happy', mouth='grin', hairstyle='bun',
  extra_front=f'''<path d="M232 120 L246 70 L270 106 L290 60 L310 106 L334 70 L348 120 Z" fill="#FFD84A" {S}/>
<g transform="rotate(-8 110 110)"><rect x="20" y="70" width="190" height="80" rx="40" fill="#fff" {S}/>{txt(115, 122, "Brilliant!", 32)}</g>
<g transform="rotate(8 470 220)"><rect x="380" y="180" width="180" height="76" rx="38" fill="#fff" {S}/>{txt(470, 230, "Genius!", 32)}</g>
<g transform="rotate(-6 480 90)"><rect x="400" y="50" width="160" height="70" rx="35" fill="#FFD84A" {S}/>{txt(480, 96, "So true!", 28)}</g>'''), '#FFB3AD')
# 6 Outsourced brain: thought bubble empty, essay sheet
ART[6] = art(person('#A8714E', '#F0A500', '#16110D', eyes='open', mouth='flat', hairstyle='long',
  extra_front=f'''<g><circle cx="470" cy="125" r="62" fill="#fff" {S}/><circle cx="400" cy="160" r="14" fill="#fff" {S}/><circle cx="378" cy="186" r="8" fill="#fff" {S}/>{txt(470, 140, "...?", 44)}</g>
<g transform="rotate(-10 110 380)"><rect x="40" y="290" width="150" height="190" rx="8" fill="#fff" {S}/>{txt(115, 330, "ESSAY", 24)}<path d="M60 360 L170 360 M60 390 L160 390 M60 420 L170 420 M60 450 L140 450" {S} stroke-width="5"/></g>'''), '#FFE08A')
# 7 Apprentice: gold, confident, holding book + AI spark
ART[7] = art(person('#C08A64', '#16130F', '#16130F', eyes='open', mouth='smile', brow='up',
  arms=f'<path d="M190 370 Q160 420 210 440" fill="none" {S} stroke-width="30" stroke="#16130F"/><path d="M390 370 Q420 420 370 440" fill="none" {S} stroke-width="30" stroke="#16130F"/>',
  extra_back=''.join(f'<path d="M290 260 L{290+int(300*__import__("math").cos(a/9*3.1416*2))} {260+int(300*__import__("math").sin(a/9*3.1416*2))}" stroke="#fff" stroke-width="26" opacity=".35"/>' for a in range(9)),
  extra_front=f'''<g transform="translate(290 450)"><path d="M-110 -40 L0 -20 L110 -40 L110 40 L0 60 L-110 40Z" fill="#fff" {S}/><path d="M0 -20 L0 60" {S}/></g>
<g transform="translate(470 110)"><path d="M0 -50 L12 -12 L50 0 L12 12 L0 50 L-12 12 L-50 0 L-12 -12Z" fill="#fff" {S}/></g>
<g transform="translate(100 140)"><path d="M0 -34 L8 -8 L34 0 L8 8 L0 34 L-8 8 L-34 0 L-8 -8Z" fill="#fff" {S}/></g>'''), '#F2C14E')

P = [
 ('The Copy-Paster', 'HABIT 1/6', '#3B6FE0', '#DCE6FF',
  'Ctrl+C from ChatGPT. Ctrl+V into the client email. Reads it? Never.',
  '$5,000', 'fine for lawyers who cited 6 court cases ChatGPT made up.', 'Mata v. Avianca, 2023',
  'Check every name, number and link.'),
 ('The Over-Truster', 'HABIT 2/6', '#E8743B', '#FFE6D3',
  "It aced my essay, so surely it can do my taxes.",
  '−19 pts', 'Consultants lost 19 points of accuracy on a task outside AI’s skills.', 'Harvard/BCG, 758 consultants, 2023',
  'Test it on 3 things you already know.'),
 ('The Sleepwalker', 'HABIT 3/6', '#6B4FD8', '#E6E0FF',
  "It’s usually right. So I stopped reading.",
  'Worse', '181 recruiters: those given a near-perfect AI judged CVs worse than those given a flawed one.', 'Dell’Acqua 2022, working paper',
  'Answer first. Then compare.'),
 ('The Speed Believer', 'HABIT 4/6', '#1FA37A', '#D8F5EA',
  "“I’m 10x faster with AI.” Has never once timed it.",
  '−19%', 'Expert devs felt 20% faster with AI. The stopwatch said 19% slower.', 'METR randomised trial, 2025',
  'Time it. A feeling isn’t data.'),
 ('The Applause Addict', 'HABIT 5/6', '#D8342C', '#FFE0DE',
  'Asked ChatGPT if my startup idea is good. It said yes. Again.',
  '5 of 5', 'AI assistants tested tended to agree with the user.', 'Anthropic study, 2023',
  'Ask it: “Argue against me.”'),
 ('The Autopilot', 'HABIT 6/6', '#F0A500', '#FFF1C7',
  "Wrote a whole essay with AI. Can’t remember one line of it.",
  '83%', 'of the ChatGPT group struggled to quote the essay they’d just “written”.', 'MIT preprint, 54 people, 2025',
  'Outline first. AI second.'),
 ('The Apprentice', 'THE GOAL ★', '#16130F', '#F2C14E',
  "Uses AI to learn what the top performers know.",
  '+34%', 'for the newest support agents. The AI passed on the top agents’ best answers.', 'Brynjolfsson et al., QJE 2025',
  'Be this one.'),
]

ORDER = [4, 1, 0, 3, 2, 5, 6]   # fresh, shareable card first; plot twist stays at slide 5
ART = {j + 1: ART[k + 1] for j, k in enumerate(ORDER)}
P = [P[k] for k in ORDER]
P = [(p[0], (f'HABIT {j+1}/6' if j < 6 else p[1]),) + p[2:] for j, p in enumerate(P)]
def back(x, y, r, c, gold=False):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:250px;height:340px;transform:rotate({r}deg);border:8px solid {INK};'
            f'border-radius:26px;background:{c};box-shadow:10px 12px 0 {INK};display:flex;align-items:center;justify-content:center">'
            f'<div style="width:190px;height:280px;border:5px dashed {INK if not gold else "#fff"};border-radius:18px;display:flex;align-items:center;justify-content:center;'
            f'font-weight:800;font-size:120px;color:{"#fff" if gold else INK}">?</div></div>')
fan = ''.join(back(x, y, r, c) for x, y, r, c in [(60, 820, -16, '#9DB8FF'), (210, 780, -9, '#FFD0A8'), (360, 760, -2, '#B9A8FF'),
                                                  (510, 770, 6, '#9BE7C8'), (660, 800, 13, '#FFB3AD')])
fan += back(790, 860, 20, '#F2C14E', gold=True)
page(1, '#FFF4DC', f"""
<div style="position:absolute;left:64px;right:64px;top:120px">
 <div style="font-weight:800;font-size:138px;line-height:.88;letter-spacing:-5px">Which AI<br>user are<br>you?</div>
 <div style="font-weight:800;font-size:58px;line-height:1;letter-spacing:-1.5px;margin-top:30px;background:{INK};color:#FFD84A;display:inline-block;padding:12px 22px 16px;border-radius:16px;transform:rotate(-2deg)">6 bad habits. 6 real studies.</div>
 <div style="font-weight:500;font-size:38px;margin-top:30px">Count your cards. <b>Score on slide 9.</b></div>
</div>{fan}""")

SHARE = {4: 'send to the dev who says “10x”', 1: 'send to your founder friend', 6: 'send to the friend writing their thesis'}
light_txt = ('#16130F', '#6B4FD8', '#3B6FE0', '#D8342C')
slide = 2
for i, (nm, rar, col, bg, mv, big, sc, src, fix) in enumerate(P):
    gold = i == 6
    if i == 3:   # plot twist: Speed Believer, split felt vs clock, no card
        page(slide, '#16130F', f"""
<div style="position:absolute;left:64px;right:64px;top:110px;color:#fff">
 <div class="lbl" style="color:#9BE7C8">HABIT 4/6 · THE PLOT TWIST</div>
 <div style="font-weight:800;font-size:84px;line-height:.95;letter-spacing:-3px;margin-top:14px">The Speed Believer</div>
 <div style="font-weight:500;font-size:38px;margin-top:16px;color:#E9E2D2">“I’m 10x faster with AI.” Has never once timed it.</div>
</div>
<div style="position:absolute;left:64px;top:380px;width:462px;height:580px;background:#9BE7C8;border:8px solid #fff;border-radius:34px;padding:34px;transform:rotate(-2deg)">
 <div class="lbl">WHAT THEY FELT</div><div style="font-weight:800;font-size:170px;letter-spacing:-6px;line-height:1;margin-top:40px">+20%</div>
 <div style="font-weight:600;font-size:36px;margin-top:20px">faster</div>
 <svg width="150" height="120" style="position:absolute;right:30px;bottom:30px"><path d="M10 110 L140 10 M90 10 L140 10 L140 60" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div style="position:absolute;left:554px;top:380px;width:462px;height:580px;background:#FF5A4E;border:8px solid #fff;border-radius:34px;padding:34px;transform:rotate(2deg)">
 <div class="lbl">WHAT THE CLOCK SAID</div><div style="font-weight:800;font-size:170px;letter-spacing:-6px;line-height:1;margin-top:40px">−19%</div>
 <div style="font-weight:600;font-size:36px;margin-top:20px">slower</div>
 <svg width="130" height="130" style="position:absolute;right:30px;bottom:30px"><circle cx="65" cy="72" r="52" fill="#fff" stroke="{INK}" stroke-width="9"/><rect x="53" y="4" width="24" height="14" fill="{INK}"/><path d="M65 72 L65 38 M65 72 L90 86" stroke="{INK}" stroke-width="9" stroke-linecap="round"/></svg></div>
<div style="position:absolute;left:64px;right:64px;top:1030px;color:#fff">
 <div style="font-weight:600;font-size:30px;line-height:1.3">Experienced open-source devs, 246 real tasks, early-2025 AI tools.</div>
 <div style="font-family:P;font-size:20px;color:#B8B1A2;margin-top:6px">METR randomised trial, July 2025</div>
 <div style="margin-top:22px;background:#FFD84A;color:{INK};border-radius:20px;padding:16px 24px;font-weight:700;font-size:34px;display:inline-block"><span style="font-family:P;font-size:20px;letter-spacing:2px;margin-right:14px">THE FIX</span>{fix}</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:34px;text-align:center;font-family:P;font-size:24px;letter-spacing:2px;color:#9BE7C8">{SHARE[4]}</div>""", fg='#fff')
        slide += 1; continue
    rot = [-2.5, 2, -1.5, 0, -2, 1.5, 0][i]
    cardbg = '#FFE9A8' if gold else '#FFFDF7'
    foot = SHARE.get(i + 1) or ('is this you? +1' if not gold else 'the only card worth collecting')
    page(slide, col if not gold else '#16130F', f"""
<div class="card" style="background:{cardbg};transform:rotate({rot}deg);{"border-color:#F2C14E;box-shadow:18px 22px 0 #F2C14E;" if gold else ""}">
 <div class="hd"><div class="nm" style="font-size:{58 if len(nm)>16 else 66}px">{nm}</div><div class="rar" style="{"background:#16130F;color:#F2C14E;border-color:#16130F" if gold else ""}">{rar}</div></div>
 <div class="art">{ART[i+1]}</div>
 <div class="move">{mv}</div>
 <div class="stat"><div class="big" style="color:{col if not gold else INK}">{big}</div><div><div class="sc">{sc}</div><div class="src">{src}</div></div></div>
 <div class="fix" style="{"background:#F2C14E;color:"+INK if gold else ""}"><span style="{"color:"+INK if gold else ""}">{"THE FIX" if not gold else "GOAL"}</span>{fix}</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:30px;text-align:center;font-family:P;font-size:25px;letter-spacing:2px;color:{"#fff" if col in light_txt or gold else INK}">{foot}</div>""",
         fg='#fff' if (col in light_txt or gold) else INK)
    slide += 1

tiers = [('0', 'The Apprentice. Please teach the rest of us.'), ('1–2', 'Perfectly normal human. Fix one this week.'),
         ('3–4', 'ChatGPT’s favourite customer.'), ('5–6', 'You are the reason this post exists.')]
tier_html = ''.join(f'<div style="display:flex;gap:26px;align-items:center;padding:16px 0;border-bottom:4px dashed {INK}">'
                    f'<div style="font-weight:800;font-size:62px;width:150px">{a}</div><div style="font-weight:600;font-size:36px;line-height:1.15">{b}</div></div>' for a, b in tiers)
fixes = ''.join(f'<div style="display:flex;gap:12px;align-items:center;font-size:27px;font-weight:600;padding:6px 0"><span style="width:20px;height:20px;border-radius:50%;background:{c};border:3px solid {INK};flex:none"></span>'
                f'<b style="width:290px;flex:none">{n.replace("The ","")}</b><span>{f}</span></div>' for n, _, c, _, _, _, _, _, f in P[:6])
page(9, '#FFF4DC', f"""
<div style="position:absolute;left:64px;right:64px;top:110px">
 <div class="lbl">YOUR SCORE · out of 6 bad habits</div>
 <div style="font-weight:800;font-size:88px;letter-spacing:-3px;line-height:.95;margin-top:12px">How many cards were you?</div>
 <div style="margin-top:12px">{tier_html}</div>
 <div style="margin-top:26px;background:#fff;border:6px solid {INK};border-radius:28px;padding:20px 28px;box-shadow:10px 12px 0 {INK}">
  <div class="lbl" style="margin-bottom:6px">THE 6 FIXES · screenshot this</div>{fixes}</div>
 <div style="margin-top:34px;font-weight:800;font-size:40px">Comment your score (0–6). <span style="font-weight:500">No judging. Mostly.</span></div>
</div>""")

page(10, '#16130F', f"""
<div style="position:absolute;left:64px;right:64px;top:150px;color:#fff">
 <div style="font-weight:800;font-size:96px;line-height:.96;letter-spacing:-3px">Send this to your team.<br><span style="color:#FFD84A">Compare scores.</span></div>
 <div style="font-weight:500;font-size:42px;line-height:1.28;margin-top:40px;color:#E9E2D2">Whoever scored 6 won’t read it.<br>They’ll ask ChatGPT to summarise it.</div>
</div>
<div style="position:absolute;left:64px;right:64px;top:600px;display:flex;gap:20px">
 <div style="flex:1;background:#FFD84A;border-radius:26px;padding:26px;text-align:center"><div style="font-weight:800;font-size:46px">SAVE</div><div style="font-size:27px;font-weight:500;margin-top:6px">re-take it next month</div></div>
 <div style="flex:1;background:#9DB8FF;border-radius:26px;padding:26px;text-align:center"><div style="font-weight:800;font-size:46px">SHARE</div><div style="font-size:27px;font-weight:500;margin-top:6px">find your team’s Copy-Paster</div></div>
 <div style="flex:1;background:#9BE7C8;border-radius:26px;padding:26px;text-align:center"><div style="font-weight:800;font-size:46px">FOLLOW</div><div style="font-size:27px;font-weight:500;margin-top:6px">level up to Apprentice</div></div>
</div>
<div style="position:absolute;left:64px;right:64px;top:860px;color:#CFC8B8;font-size:34px;font-weight:500;line-height:1.3">Next deck from @thinksafari:<br><b style="color:#fff">7 YouTube videos that add up to a free AI degree.</b></div>
<div style="position:absolute;left:64px;right:64px;bottom:50px;font-family:P;font-size:18px;color:#8C8577;line-height:1.5">Sources: Mata v. Avianca (S.D.N.Y. 2023) · Dell’Acqua, Mollick et al. 2023 · Dell’Acqua 2022 (working paper) · METR 2025 · Sharma et al., Anthropic 2023 · Kosmyna et al., MIT 2025 (preprint) · Brynjolfsson, Li &amp; Raymond, QJE 2025. Characters are illustrations.</div>""", fg='#fff')
print('ok')

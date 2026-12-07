"""Case File Nº1 v2 (photo-first): the $25M deepfake call.
Same story, series identity (red/black/cream, Bebas, masks) and facts as case2.py, rebuilt around real free-licence photos.
Build:  CASE_PHOTOS=~/Projects/ai-signal/series/carousels/photos/case-deepfake-call python3 build2.py
Render: NODE_PATH=../diffusion/node_modules node render2.cjs v2 12
Photos live OUTSIDE the repo (CREDITS.md there). Credits are collected from panel() into v2/credits.txt.
Fonts: Bebas Neue / Courier Prime from @fontsource if installed in diffusion/node_modules, else BEBAS_TTF (local OFL copy) + IBM Plex Mono.
"""
import os, glob, subprocess
D = os.path.dirname(os.path.abspath(__file__))
PH = os.path.expanduser(os.environ.get('CASE_PHOTOS', '~/Projects/ai-signal/series/carousels/photos/case-deepfake-call'))
OUT = os.path.join(D, os.environ.get('CASE_OUT', 'v2')); os.makedirs(OUT, exist_ok=True)
NM = os.path.join(D, '../diffusion/node_modules/@fontsource')
TOTAL = 12
RED = '#D23C1E'; BK = '#141210'; CR = '#EFE6D2'; MUS = '#E8A33D'; TEAL = '#3B5B6B'; OL = '#6B6A3A'; GR = '#8A8174'

# ---------- fonts
def fsrc(*cands):
    for c in cands:
        if c and os.path.exists(c): return 'file://' + c
    return ''
BEBAS = fsrc(f'{NM}/bebas-neue/files/bebas-neue-latin-400-normal.woff2', os.environ.get('BEBAS_TTF'),
             '/Applications/Wondershare Filmora Mac.app/Contents/Resources/Fonts/BebasNeue Regular.ttf')
CP7 = fsrc(f'{NM}/courier-prime/files/courier-prime-latin-700-normal.woff2', f'{NM}/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2')
CP4 = fsrc(f'{NM}/courier-prime/files/courier-prime-latin-400-normal.woff2', f'{NM}/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2')
INTER = {w: fsrc(f'{NM}/inter/files/inter-latin-{w}-normal.woff2') for w in (400, 600, 700, 800)}
FONTS = (f"@font-face{{font-family:'Bebas';src:url('{BEBAS}')}}"
         f"@font-face{{font-family:'CP';src:url('{CP4}');font-weight:400}}@font-face{{font-family:'CP';src:url('{CP7}');font-weight:700}}"
         + ''.join(f"@font-face{{font-family:'Inter';src:url('{u}');font-weight:{w}}}" for w, u in INTER.items()))

# ---------- photos
def photo(key):
    fs = sorted(glob.glob(f'{PH}/{key}*.jp*g') + glob.glob(f'{PH}/{key}*.png'))
    if not fs: raise SystemExit(f'missing photo {key} in {PH}')
    return fs[0]
def dims(path):
    o = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', path], capture_output=True, text=True).stdout.split()
    return int(o[o.index('pixelWidth:') + 1]), int(o[o.index('pixelHeight:') + 1])

CREDITS = []
def panel(key, x, y, w, h, crop, credit, cb=14, grad=.22, cls='', extra='', ccol='#E9E2D2', calign='left', ctop=None, tg=0):
    """Photo panel. crop=(sx,sy,sw,sh) in source pixels; the crop is scaled to cover the panel.
    The credit sits inside on a light gradient (max .5 opacity, never a >=70%-dark text panel); data-cap = not art."""
    CREDITS.append(credit)
    p = photo(key); SW, SH = dims(p)
    sx, sy, sw, sh = crop
    s = max(w / sw, h / sh)
    ox = sx * s - (sw * s - w) / 2 * 0; oy = sy * s
    pl, pr = max(14, 72 - x), max(14, x + w - 1008)
    for lic in ('CC BY-SA 4.0', 'CC BY-SA 3.0', 'CC BY-SA 2.0', 'CC BY 3.0', 'CC BY 2.0', 'public domain'):
        credit = credit.replace(lic, f'<span style="white-space:nowrap">{lic}</span>')
    g = f'<div class="grad" data-cap style="height:{grad*100:.0f}%"></div>' if grad else ''
    if tg: g += f'<div class="tgrad" data-cap style="height:{tg}px"></div>'
    return (f'<div class="pan {cls}" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">'
            f'<img src="file://{p}" style="left:{-ox:.1f}px;top:{-oy:.1f}px;width:{SW*s:.1f}px;height:{SH*s:.1f}px">{g}'
            f'<div class="pcr" data-cap data-nc style="{('top:%dpx' % ctop) if ctop is not None else ('bottom:%dpx' % cb)};padding-left:{pl}px;padding-right:{pr}px;color:{ccol};text-align:{calign}"><span class="c">{credit}</span></div></div>')

# ---------- masked silhouettes (from case2.py)
def sil(face='mask', i=0):
    tilt = [-6, 4, -3, 7, -5, 0][i % 6]
    eyes = f'<path d="M78,80 Q88,71 97,80 Q88,85 78,80Z" fill="{BK}"/><path d="M103,80 Q112,71 122,80 Q112,85 103,80Z" fill="{BK}"/><path d="M92,108 L108,108" stroke="{BK}" stroke-width="4"/>'
    mask = f'<ellipse cx="100" cy="86" rx="31" ry="40" fill="{CR}"/>{eyes}'
    return f'''<svg viewBox="0 0 200 200" preserveAspectRatio="xMidYMax meet"><g filter="url(#rough)">
      <path d="M18,200 C22,150 58,134 100,134 C142,134 178,150 182,200 Z" fill="{BK}"/>
      <rect x="86" y="105" width="28" height="40" fill="{BK}"/>
      <ellipse cx="100" cy="82" rx="40" ry="50" fill="{BK}" transform="rotate({tilt} 100 82)"/>{mask}</g></svg>'''

TB = [MUS, TEAL, OL, MUS, TEAL, CR]
NAMES = ['CFO · UK', 'Colleague', 'Colleague', 'Colleague', 'Colleague', 'HIM · HK']
def call(x, y, w, th, mode='mask', title='Video call · illustration'):
    bl = ' bleed' if w >= 1080 else ''
    t = ''
    for i in range(6):
        me = i == 5
        st = ''
        if mode == 'reveal':
            st = f'<div class="st {"real" if me else "fake"}" data-nc>{"REAL" if me else "FAKE"}</div>'
        t += f'<div class="tile" style="height:{th}px;background:{TB[i]}">{sil("mask", i)}<div class="nm" data-nc>{NAMES[i]}</div>{st}</div>'
    return (f'<div class="win{bl}" data-art style="left:{x}px;top:{y}px;width:{w}px"><div class="bar" data-nc><i></i><i></i><i></i>'
            f'<span style="margin-left:8px">{title}</span><span class="rec">● REC</span></div><div class="grid">{t}</div></div>')

# ---------- page chrome
NEXT = {1: '4 clues. Would you have caught it?', 2: 'Then came the video call', 3: 'Clue 1: what nobody did',
        4: 'Clue 2: the voices', 5: 'Clue 3: where the faces came from', 6: 'Clue 4: why his doubt vanished',
        7: 'Your turn: solve it', 8: 'The answer', 9: 'Who was the company?', 10: 'How not to fall for it',
        11: 'Last slide: one thing to do tonight'}
def top(n, col=None, shadow=False):
    sh = 'text-shadow:0 1px 10px rgba(0,0,0,.9),0 0 3px #000;' if shadow else ''
    c = f'color:{col};' if col else ''
    return (f'<div class="tl" data-nc style="{c}{sh}">CASE FILE Nº1 · HONG KONG · 2024</div>'
            f'<div class="cnt" data-nc style="{c}{sh}">{n:02d}/{TOTAL}</div>')
def nxt(n, dark=False):
    if n not in NEXT: return ''
    st = f'background:{CR};color:{BK}' if dark else f'background:{BK};color:{CR}'
    return (f'<div class="next" data-nc style="{st}"><span class="nl">NEXT</span><span class="nv">{NEXT[n]}</span>'
            f'<span class="na">→</span></div>')

GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .4 0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#n)"/></svg>')
DEFS = ('<svg width="0" height="0" style="position:absolute"><defs><filter id="rough" x="-5%" y="-5%" width="110%" height="110%">'
        '<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="7"/>'
        '</filter></defs></svg>')

CSS = f"""{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter'}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.s>div{{position:absolute}}
.cr{{background:{CR};color:{BK}}} .bk{{background:{BK};color:{CR}}} .rd{{background:{RED};color:{BK}}} .ol{{background:{OL};color:{CR}}}
.grain{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;opacity:.16;z-index:9}}
.bk .grain,.ol .grain{{mix-blend-mode:screen;opacity:.07}}
.tl{{top:62px;left:72px;font-family:'CP';font-weight:700;font-size:24px;letter-spacing:.06em;z-index:5}}
.cnt{{top:62px;right:72px;font-family:'CP';font-weight:700;font-size:24px;z-index:5}}
.B{{font-family:'Bebas';line-height:.9;letter-spacing:.01em;text-wrap:balance}}
.tag{{display:inline-block;font-family:'Bebas';font-size:44px;line-height:1;padding:10px 18px 5px;background:{RED};color:{CR}}}
.note{{font-family:'CP';font-size:29px;line-height:1.4;background:#FBF8F1;color:{BK};padding:28px 32px;box-shadow:10px 12px 0 rgba(0,0,0,.85)}}
.note:before{{content:'';position:absolute;top:-14px;left:50%;width:150px;height:34px;margin-left:-75px;background:rgba(20,18,16,.85);transform:rotate(-3deg)}}
.note b{{font-weight:700;background:{MUS};padding:0 4px}}
.dec{{background:{BK};color:{CR};padding:22px 30px 24px 44px}}
.dec:after{{content:'';position:absolute;left:0;top:0;bottom:0;width:14px;background:{RED}}}
.dec .k{{font-family:'CP';font-weight:700;font-size:22px;color:{MUS};letter-spacing:.08em}}
.dec .w{{font-family:'Bebas';font-size:64px;line-height:.95;margin:4px 0 6px}}
.dec .p{{font-size:30px;line-height:1.3;text-wrap:pretty}}
.ev{{font-size:31px;line-height:1.3;text-wrap:pretty}}
.ev b{{background:{MUS};color:{BK};padding:0 6px;font-weight:700}}
.src{{font-family:'CP';font-weight:700;font-size:22px;letter-spacing:.03em;line-height:1.35}}
.win{{background:{BK};border:6px solid {BK};box-shadow:14px 16px 0 rgba(0,0,0,.45)}}
.bar{{height:46px;background:{BK};display:flex;align-items:center;padding:0 14px;gap:10px;font-family:'CP';font-weight:700;font-size:22px;color:{CR}}}
.bar i{{width:13px;height:13px;border-radius:50%;background:{CR};opacity:.5;display:block}}
.bar .rec{{margin-left:auto;color:{RED}}}
.bleed .bar{{padding:0 66px}} .bleed .tile:nth-child(3n+1) .nm{{left:66px}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.tile{{position:relative;overflow:hidden}}
.tile svg{{position:absolute;left:0;right:0;bottom:0;margin:auto;height:94%;width:100%}}
.tile .nm{{position:absolute;left:0;bottom:0;font-family:'CP';font-weight:700;font-size:22px;color:{CR};background:{BK};padding:4px 10px}}
.st{{position:absolute;left:50%;top:42%;transform:translate(-50%,-50%) rotate(-10deg);font-family:'Bebas';font-size:62px;line-height:1;padding:8px 14px 2px}}
.st.fake{{background:{BK};color:{RED}}} .st.real{{background:{CR};color:{BK};outline:5px solid {BK}}}
.pan{{position:absolute;overflow:hidden;background:#222}}
.pan img{{position:absolute;display:block;max-width:none}}
.grad{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(rgba(10,10,8,0),rgba(10,10,8,.5))}}
.tgrad{{position:absolute;left:0;right:0;top:0;background:linear-gradient(rgba(10,10,8,.5),rgba(10,10,8,0))}}
.pcr .c{{background:rgba(10,10,8,.62);padding:1px 8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.pcr{{position:absolute;left:0;right:0;font-family:'CP';font-weight:700;font-size:22px;line-height:1.3;text-shadow:0 1px 6px rgba(0,0,0,.95),0 0 2px #000}}
.next{{top:1258px;left:72px;width:936px;height:62px;border-radius:6px;display:flex;align-items:center;padding:4px 24px 0;gap:20px;z-index:6}}
.nl{{font-family:'CP';font-weight:700;font-size:22px;letter-spacing:2px;color:{MUS}}}
.nv{{font-weight:700;font-size:30px;flex:1}}
.na{{font-weight:800;font-size:34px}}
.ovh{{color:#fff;text-shadow:0 2px 16px rgba(0,0,0,.75),0 0 3px rgba(0,0,0,.6)}}
.pin{{position:absolute;background:#FBF8F1;padding:12px 12px 0;box-shadow:8px 10px 0 rgba(0,0,0,.6)}}
.pin .ph{{position:relative;overflow:hidden}}
.pin .ph img{{position:absolute;max-width:none}}
.pin .cap{{font-family:'CP';font-weight:700;font-size:26px;color:{BK};padding:14px 6px 14px;line-height:1.2;white-space:nowrap}}
.pin .cap span{{color:{RED}}}
.rule{{display:flex;gap:26px;padding:28px 0;border-bottom:3px solid #3A352E;align-items:flex-start}}
.box{{width:46px;height:46px;border:5px solid {CR};flex:none;margin-top:6px}}
.rule .a{{font-family:'Bebas';font-size:66px;line-height:.95}}
.rule .b{{font-size:32px;line-height:1.3;color:#C9C0AE;margin-top:6px}}
.cta{{background:{BK};color:{CR};padding:24px 30px;font-size:31px;line-height:1.32}}
.cta b{{color:{MUS}}}
"""

def page(body, theme):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s {theme}">{DEFS}{body}{GRAIN}</div></body></html>'

S = {}
# 1 COVER: red headline over the Hong Kong photo, masked call window on top
S[1] = page(f'''{top(1, CR)}
<div style="left:72px;top:104px;width:936px">
  <div class="B" style="font-size:96px;color:{CR}">He saw his CFO.</div>
  <div class="B" style="font-size:96px;color:{CR}">He heard his team.</div>
  <div class="B" style="font-size:124px;margin-top:10px;white-space:nowrap">He still sent $25M.</div></div>
{panel('01-hk-night-fog', 0, 470, 1080, 880, (0, 0, 1920, 1276), 'Hong Kong, where he worked (2013) · Wilfredo Rodríguez · CC0', cb=96, grad=.25)}
{call(200, 560, 680, 236)}
{nxt(1)}''', 'rd')

# 2 THE EMAIL: London photo + paraphrased email note
S[2] = page(f'''{top(2)}
<div class="B" style="left:72px;top:104px;width:936px;font-size:104px">A $25M scam started with <span style="color:{RED}">one email.</span></div>
{panel('02-city-of-london', 0, 316, 1080, 780, (170, 0, 1488, 1062), 'Pictured: London. The real CFO was UK-based · Colin and Kim Hansen · CC BY-SA 4.0', ctop=12, grad=0, calign='right')}
<div class="note" data-card style="left:72px;top:960px;width:600px;transform:rotate(-1.2deg)">FROM: the CFO (UK)<br>We need a <b>secret transaction</b>.</div>
<div style="left:700px;top:1112px;width:308px"><div class="B" style="font-size:64px;color:{RED}">He suspected phishing.</div></div>
<div class="src" data-nc style="left:72px;top:1200px;width:600px;color:{GR}">ILLUSTRATION, PARAPHRASED FROM POLICE</div>
{nxt(2)}''', 'cr')

# 3 THE CALL: full-bleed masked call + Hong Kong at night with the numbers
S[3] = page(f'''{top(3)}
{call(0, 110, 1080, 286)}
<div style="left:72px;top:770px;width:936px"><div class="ev" style="font-size:40px;line-height:1.28">On screen: the CFO and colleagues he knew. They <span style="color:{MUS}">looked and sounded right.</span></div></div>
{panel('x-hk-central-night', 0, 890, 1080, 460, (0, 262, 1920, 818), 'Hong Kong Central at night · Lawrence W.K. Ho · CC BY-SA 3.0', cb=104, grad=.0)}
<div style="left:0;top:890px;width:1080px;height:228px;background:linear-gradient(rgba(10,10,8,.5),rgba(10,10,8,.42))" data-cap></div>
<div style="left:72px;top:908px;width:936px;display:flex;gap:26px" class="ovh">
  <div style="flex:1"><div class="B" style="font-size:96px">15</div><div class="src">TRANSFERS</div></div>
  <div style="flex:1"><div class="B" style="font-size:96px">5</div><div class="src">BANK ACCOUNTS</div></div>
  <div style="flex:1.6"><div class="B" style="font-size:96px;color:{MUS}">HK$200M</div><div class="src">≈ US$25.6 MILLION</div></div></div>
<div class="src" data-nc style="left:72px;top:1062px;width:936px;color:#E9E2D2;text-shadow:0 1px 6px #000">HONG KONG POLICE, FEB 2024 · VIA CNN, THE REGISTER</div>
{nxt(3, dark=True)}''', 'bk')

def tagdiv(k, x, y): return f'<div style="left:{x}px;top:{y}px" data-nc><span class="tag">CLUE {k} OF 4</span></div>'

# 4 CLUE 1: photo top, text below
S[4] = page(f'''{top(4)}
{panel('04-digidoug-ted2019', 0, 110, 1080, 720, (0, 300, 1035, 690), 'Pictured: DigiDoug, Doug Roble’s AI-driven digital double, TED2019 · Steve Jurvetson · CC BY 2.0', grad=.2)}
{tagdiv(1, 72, 136)}
<div class="B" style="left:72px;top:852px;width:936px;font-size:100px">Nobody talked with him.</div>
<div class="ev" style="left:72px;top:950px;width:936px">Police: the videos were <b>pre-recorded</b>. No dialogue, no interaction. <span class="src" data-nc style="color:{GR}">HKFP, FEB 2024</span></div>
<div class="dec" data-card style="left:72px;top:1046px;width:936px"><div class="k" data-nc>DECODE</div><div class="w">Deepfake</div><div class="p">AI-made video of a real person. A recording can’t answer back.</div></div>
{nxt(4)}''', 'cr')

# 5 CLUE 2: full-bleed microphone, overlay text, decode card at the bottom
S[5] = page(f'''{top(5)}
{tagdiv(2, 72, 116)}
<div class="B" style="left:72px;top:178px;width:936px;font-size:104px">The voices sounded right.</div>
<div class="ev" style="left:72px;top:284px;width:936px">Police believe AI added <b>fake voices</b> to downloaded videos. <span class="src" data-nc style="color:#BDB5A6">THE REGISTER, FEB 2024</span></div>
{panel('05-neumann-u87', 0, 390, 1080, 960, (40, 0, 1440, 1280), 'Pictured: a studio microphone · Will Fisher · CC BY-SA 2.0', cb=330, grad=0, calign='right')}
<div class="dec" data-card style="left:72px;top:1036px;width:936px"><div class="k" data-nc>DECODE</div><div class="w">Voice cloning</div><div class="p">AI copies a voice from a short clip. Microsoft’s VALL-E research needed 3&nbsp;seconds. <span class="src" data-nc style="color:#BDB5A6">ARXIV, JAN 2023</span></div></div>
{nxt(5, dark=True)}''', 'bk')

# 6 CLUE 3: text top, photo bottom (faces cropped out: lenses only)
S[6] = page(f'''{top(6)}
{tagdiv(3, 72, 116)}
<div class="B" style="left:72px;top:182px;width:936px;font-size:84px;white-space:nowrap">Their faces came from YouTube.</div>
<div class="ev" style="left:72px;top:272px;width:936px">Police: scammers used <b>public videos</b> of senior staff. <span class="src" data-nc style="color:{GR}">HKFP, FEB 2024</span></div>
{panel('06-g8-cameras', 0, 368, 1080, 982, (400, 318, 1064, 960), 'Pictured: TV cameras at the G8 summit, Deauville, 2011 · Guillaume Paumier · CC BY 3.0', cb=336, grad=0, calign='right')}
<div class="dec" data-card style="left:72px;top:1040px;width:936px"><div class="k" data-nc>DECODE</div><div class="w">Training data</div><div class="p">The examples an AI learns from. Here: public videos of the bosses.</div></div>
{nxt(6)}''', 'cr')

# 7 CLUE 4: the meeting room inside a call window (olive)
S[7] = page(f'''{top(7, CR)}
{tagdiv(4, 72, 116)}
<div class="B" style="left:72px;top:176px;width:936px;font-size:88px;color:{CR}">He had already doubted once.</div>
<div class="ev" style="left:72px;top:262px;width:936px;color:{CR}">He doubted one email. Who doubts a whole meeting?</div>
<div class="win bleed" data-art style="left:0;top:318px;width:1080px;border-left:0;border-right:0"><div class="bar" data-nc style="padding:0 72px"><i></i><i></i><i></i><span style="margin-left:8px">Meeting room · everyone “there”</span><span class="rec">● REC</span></div>
  {panel('07-boardroom', 0, 0, 1080, 690, (0, 40, 1920, 1227), 'Pictured: a boardroom · Benjamin Child (Unsplash) · CC0', grad=.18, extra='position:relative')}</div>
<div class="dec" data-card style="left:72px;top:1080px;width:936px;padding-top:14px;padding-bottom:16px"><div class="k" data-nc>DECODE</div><div class="w" style="font-size:56px">Social proof</div><div class="p" style="font-size:29px">One stranger feels wrong. A room of bosses feels normal.</div></div>
{nxt(7, dark=True)}''', 'ol')

# 8 YOUR TURN: evidence board, four pinned photos + red string
def pin(key, x, y, w, h, crop, rot, k, cap, captop=False):
    p = photo(key); SW, SH = dims(p); sx, sy, sw, sh = crop; s = max(w / sw, h / sh)
    c = f'<div class="cap"><span data-nc>Nº{k}</span> {cap}</div>'
    ph = (f'<div class="ph" style="width:{w}px;height:{h}px"><img src="file://{p}" style="left:{-sx*s:.1f}px;top:{-sy*s:.1f}px;'
          f'width:{SW*s:.1f}px;height:{SH*s:.1f}px"></div>')
    pad = 'padding:0 12px 12px' if captop else 'padding:12px 12px 0'
    return (f'<div class="pin" data-art style="left:{x}px;top:{y}px;width:{w+24}px;transform:rotate({rot}deg);{pad}">'
            + (c + ph if captop else ph + c) + '</div>')
pins = (pin('04-digidoug-ted2019', 66, 108, 470, 330, (0, 330, 1000, 688), -2.5, 1, 'Nobody talked with him.', True)
        + pin('05-neumann-u87', 520, 100, 470, 330, (380, 120, 1000, 688), 2, 2, 'The voices sounded right.', True)
        + pin('06-g8-cameras', 60, 560, 470, 330, (420, 318, 1100, 757), 1.6, 3, 'Faces from YouTube.')
        + pin('07-boardroom', 516, 566, 470, 330, (300, 120, 1400, 963), -2, 4, 'He’d already doubted once.'))
PTS = [(320, 330), (780, 320), (770, 690), (300, 700)]
string = (f'<svg data-nc style="position:absolute;left:0;top:0;z-index:4" width="1080" height="1350"><path d="M{" L".join(f"{x},{y}" for x, y in PTS)} Z" '
          f'stroke="{RED}" stroke-width="7" fill="none" stroke-linejoin="round"/>'
          + ''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="{RED}" stroke="{BK}" stroke-width="4"/>' for x, y in PTS) + '</svg>')
S[8] = page(f'''{top(8)}
{pins}{string}
<div class="B" style="left:72px;top:1040px;width:936px;font-size:136px;color:{CR}">Solved it?</div>
<div class="ev" style="left:72px;top:1166px;width:936px;font-size:34px">Which clue gives it away? Comment <b>1–4</b> before you swipe.</div>
{nxt(8, dark=True)}''', 'bk')

# 9 SOLVED (plot twist, red): stamped call + the police quote beside police HQ
S[9] = page(f'''{top(9, BK)}
<div style="left:72px;top:104px;width:936px"><div class="B" style="font-size:92px">Everyone on the call was fake.</div><div class="B" style="font-size:92px;color:{CR}">Except him.</div></div>
{call(0, 362, 1080, 300, 'reveal', 'The call · illustration')}
<div class="card" data-card style="left:72px;top:1042px;width:520px"><div style="font-weight:700;font-size:30px;line-height:1.28">“(In the) multi-person video conference, it turns out that everyone [he saw] was fake.”</div>
<div class="src" data-nc style="margin-top:10px">SENIOR SUPT. BARON CHAN, HONG KONG POLICE, FEB 2024 (VIA CNN)</div></div>
{panel('09-hk-police-hq', 620, 1034, 460, 216, (0, 120, 960, 451), 'Hong Kong Police HQ · WiNG · CC BY 3.0', cb=8, grad=.3)}
{nxt(9)}''', 'rd')

# 10 THE COMPANY: Sydney Opera House
S[10] = page(f'''{top(10, CR, shadow=True)}
{panel('10-sydney-opera-house-night', 0, 0, 1080, 820, (150, 0, 1620, 1216), 'Sydney Opera House, 2016 · Thomas Adams · CC BY-SA 4.0', grad=.3, tg=150)}
<div style="left:72px;top:560px;width:936px" class="ovh"><span class="tag" data-nc>IDENTIFIED · MAY 2024</span><div class="B" style="font-size:150px;margin-top:12px">The victim: <span style="color:{MUS}">Arup.</span></div></div>
<div style="left:72px;top:852px;width:936px"><div style="font-weight:700;font-size:44px;line-height:1.2;text-wrap:balance">The engineers behind the Opera&nbsp;House.</div>
<div class="ev" style="margin-top:12px">Arup: no internal systems were compromised. <span class="src" data-nc style="color:{GR}">VIA CNN, MAY 2024</span></div></div>
<div class="dec" data-card style="left:72px;top:1030px;width:936px"><div class="k" data-nc>IN INDIA TOO</div><div class="p" style="font-size:33px;font-weight:700">They hacked trust, not computers. Kerala, 2023: a deepfake “ex-colleague” took ₹40,000 from a&nbsp;retiree. <span class="src" data-nc style="font-size:20px;font-weight:400;color:#B9B2A4">ONMANORAMA, JUL 2023</span></div></div>
{nxt(10)}''', 'cr')

# 11 PROTOCOL (the screenshot / save slide)
rules = [('Urgent + secret + money = stop.', 'That combo is the scam’s fingerprint.'), ('Hang up. Call back.', 'On a number you already have. Not one they give you.'),
         ('Set a family safe word.', 'Never written online. Ask for it on any “emergency” call.'), ('Ask what only they’d know.', 'A shared memory beats a familiar face.')]
rs = ''.join(f'<div class="rule"><div class="box"></div><div><div class="a">{a}</div><div class="b">{b}</div></div></div>' for a, b in rules)
S[11] = page(f'''{top(11)}
<div style="left:72px;top:110px;width:936px"><span class="tag" data-nc>SAVE THIS · PROTOCOL</span>
<div class="B" style="font-size:96px;margin-top:20px">How not to be the only <span style="color:{RED}">real person</span> on the call.</div>
<div style="margin-top:14px">{rs}</div>
<div style="display:flex;justify-content:space-between;margin-top:30px;font-family:'CP';font-weight:700;font-size:28px"><span>Your family’s score: __ / 4</span><span style="color:{MUS}" data-nc>@thinksafari</span></div></div>
{nxt(11, dark=True)}''', 'bk')

# 12 CLOSER: the phone
S[12] = page(f'''{top(12, BK)}
<div style="left:72px;top:104px;width:936px"><div class="B" style="font-size:108px">Seeing is no longer believing.</div><div class="B" style="font-size:108px;color:{CR}">Calling back is.</div></div>
{panel('12-rotary-phone', 0, 404, 1080, 684, (0, 80, 1920, 1216), 'Pictured: a rotary phone · Wilfredo Rodríguez · CC BY-SA 4.0', ctop=10, grad=0, calign='right', extra='background:#fff')}
<div class="cta" data-card style="left:72px;top:1104px;width:936px;font-size:30px;padding:18px 28px;text-wrap:balance"><b>Send this to your parents.</b> Pick a family safe word tonight.<div style="margin-top:8px;font-size:27px;color:#E9E2D2;text-wrap:balance">Follow @thinksafari for Case File Nº2: another AI mystery, solved in&nbsp;slides.</div></div>
<div class="src" data-nc style="left:72px;top:1306px;width:936px;color:{BK}">SOURCES AND PHOTO CREDITS: IN THE CAPTION · @THINKSAFARI</div>
''', 'rd')

if __name__ == '__main__':
    for n, h in S.items():
        h = h.replace('class="pan mult"', 'class="pan mult" ').replace('.pan img{', '.pan img{')
        open(f'{OUT}/slide-{n}.html', 'w').write(h.replace('</style>', '.mult img{mix-blend-mode:multiply}.mult .pcr{text-shadow:none}.card{padding:0}</style>', 1))
    open(f'{OUT}/credits.txt', 'w').write(' · '.join(dict.fromkeys(c.replace('Pictured: ', '') for c in CREDITS)) + '\n')
    print('ok', OUT, 'bebas:', BEBAS[-40:], 'mono:', CP7[-40:])

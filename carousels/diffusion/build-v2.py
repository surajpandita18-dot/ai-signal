#!/usr/bin/env python3
"""Diffusion carousel v2 (photo-first) for @thinksafari. Writes v2/slide-N.html + v2/credits.txt.
Build:  DIFF_PHOTOS=~/Projects/ai-signal/series/carousels/photos/diffusion NODE_PATH=node_modules node noise-v2.cjs   (once: computed noise frames)
        DIFF_PHOTOS=~/Projects/ai-signal/series/carousels/photos/diffusion python3 build-v2.py
        NODE_PATH=node_modules node render-v2.cjs
Photos live OUTSIDE the repo (DIFF_PHOTOS); see CREDITS.md there."""
import os
D = os.path.dirname(os.path.abspath(__file__))
NM = f"file://{D}/node_modules/@fontsource"
PH = os.path.expanduser(os.environ.get('DIFF_PHOTOS', '~/Projects/ai-signal/series/carousels/photos/diffusion'))
OUT = os.path.join(D, 'v2'); os.makedirs(OUT, exist_ok=True)
N = 10

# Photo registry: credits.txt is built from the photos the slides actually load (via ph()), never retyped.
REG = {'01-tv-static': ('TV static on a CRT screen', 'Rollcloud, Wikimedia Commons', 'CC BY 3.0'),
       '01b-tv-set-static': ('An analogue TV showing static, 2006', 'Mysid, Wikimedia Commons', 'public domain'),
       '02-ink-in-water': ('Ink in water', 'Leonardo Aguiar (Flickr)', 'CC BY 2.0'),
       '03-sunrise-hill': ('“Absolute Sunrise”, the photo behind every noise frame (noise computed by ThinkSafari: illustration)', 'Umberto Nicoletti (Flickr)', 'CC BY-SA 2.0'),
       '07-moonrise-hills': ('“Moonrise Over Santa Teresa”', 'Dawn Ellner (Flickr)', 'CC BY 2.0'),
       '08-photographing-sunset': ('“Photographing the Sunset”', 'Susanne Nilsson (Flickr)', 'CC BY-SA 2.0')}
USED = []
def ph(name):
    key = '03-sunrise-hill' if name.startswith('derived/') else name.rsplit('.', 1)[0]
    if key not in USED:
        USED.append(key)
    return f"file://{PH}/{name}"

PAPER, INK, MUTE, SAF, OX = '#F6F1E7', '#1B1A17', '#6B6355', '#E39B2D', '#9E2B25'
FONTS = '\n'.join(
    [f"@font-face{{font-family:'NR';src:url('{NM}/newsreader/files/newsreader-latin-{w}-normal.woff2');font-weight:{w};font-style:normal}}" for w in (400, 600, 700)] +
    [f"@font-face{{font-family:'NR';src:url('{NM}/newsreader/files/newsreader-latin-{w}-italic.woff2');font-weight:{w};font-style:italic}}" for w in (400, 600)] +
    [f"@font-face{{font-family:'IN';src:url('{NM}/inter/files/inter-latin-{w}-normal.woff2');font-weight:{w}}}" for w in (400, 600, 700, 800)])

CSS = FONTS + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'NR',serif}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.s>div{{position:absolute}}
.light{{background:radial-gradient(120% 90% at 20% 10%,#FBF7EE 0%,{PAPER} 55%,#EDE5D4 100%);color:{INK}}}
.dark{{background:radial-gradient(120% 90% at 80% 0%,#2A2722 0%,{INK} 60%,#141310 100%);color:#F3EDE0}}
.ox{{background:radial-gradient(120% 90% at 20% 0%,#A8352D 0%,#8A241F 60%,#6E1B17 100%);color:#FBF3E4}}
.kick{{left:72px;top:60px;font-family:'IN';font-weight:600;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.dark .kick,.ox .kick{{color:#CFC6B4}}
.ctr{{right:72px;top:60px;font-family:'IN';font-weight:600;font-size:24px;letter-spacing:.1em;color:{MUTE}}}
.dark .ctr,.ox .ctr{{color:#CFC6B4}}
.h1{{font-weight:600;font-size:76px;line-height:1.04;letter-spacing:-.02em;text-wrap:balance}}
.h2{{font-weight:600;font-size:68px;line-height:1.05;letter-spacing:-.015em;text-wrap:balance}}
.b{{font-size:36px;line-height:1.3;text-wrap:pretty}}
.sub{{font-style:italic;font-size:42px;line-height:1.2;color:#CFC6B4}}
.acc{{color:{OX}}} .dark .acc,.ox .acc{{color:#F2B33D}}
.src{{font-family:'IN';font-size:22px;line-height:1.35;color:{MUTE}}}
.dark .src,.ox .src{{color:#BDB4A2}}
.next{{left:72px;width:936px;top:1258px;height:62px;background:{INK};color:#fff;border-radius:8px;display:flex;align-items:center;padding:0 24px;gap:20px}}
.dark .next{{background:#F3EDE0;color:{INK}}} .ox .next{{background:#FBF3E4;color:#6E1B17}}
.nl{{font-family:'IN';font-weight:700;font-size:22px;letter-spacing:.16em;color:{SAF}}}
.dark .nl,.ox .nl{{color:{OX}}}
.nv{{font-family:'IN';font-weight:700;font-size:29px;flex:1}}
.na{{font-family:'IN';font-weight:800;font-size:32px}}
.pan{{overflow:hidden;background:#222}}
.pan img{{display:block;width:100%;height:100%;object-fit:cover}}
.grad{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(rgba(14,14,12,0),rgba(14,14,12,.86) 62%,rgba(14,14,12,.94))}}
.pcr{{position:absolute;left:0;right:0;bottom:12px;font-family:'IN';font-size:22px;line-height:1.3;color:#E2DCCF}}
.pcr.dk{{color:#4A453D}}
.tag{{position:absolute;font-family:'IN';font-weight:700;font-size:22px;letter-spacing:.08em;text-transform:uppercase;background:rgba(20,19,16,.82);color:#F3EDE0;padding:7px 12px 6px;border-radius:5px;white-space:nowrap}}
.tag.lt{{background:rgba(246,241,231,.92);color:{INK}}}
.q{{white-space:nowrap}}
.grain{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;opacity:.10}}
.dark .grain,.ox .grain{{mix-blend-mode:screen;opacity:.05}}
"""
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" '
         'stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

LIC = ('CC BY-SA 2.0', 'CC BY 2.0', 'CC BY 3.0', 'public domain')
def nw(credit):
    for lic in LIC:
        credit = credit.replace(lic, f'<span class="q">{lic}</span>')
    return credit


def panel(src, x, y, w, h, credit, pos='center', grad=.0, dark_credit=False, extra=''):
    """Photo panel (data-art). Credit sits inside: on a dark gradient (data-cap, not art) or, on a light photo, plain dark text."""
    pl, pr = max(16, 72 - x), max(16, x + w - 1008)
    g = f'<div class="grad" data-cap style="height:{grad*100:.0f}%"></div>' if grad else ''
    return (f'<div class="pan" data-art style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="{src}" style="object-position:{pos}">{g}{extra}'
            f'<div class="pcr{" dk" if dark_credit else ""}" data-cap style="padding-left:{pl}px;padding-right:{pr}px">{nw(credit)}</div></div>')

def nxt(t):
    return f'<div class="next"><span class="nl">NEXT</span><span class="nv">{t}</span><span class="na">→</span></div>'

SUN = 'Photo: Umberto Nicoletti · CC BY-SA 2.0'
SUNN = 'Photo: Umberto Nicoletti · CC BY-SA 2.0 · noise added by us'

S = {}
# 1 · COVER (hook lab winner #2)
S[1] = ('dark', f"""
<div class="kick">Stable Diffusion: a free image AI, 2022</div>
<div class="h1" style="left:72px;top:118px;width:936px;font-size:76px">Type “sunset” into Stable&nbsp;Diffusion.<br><span class="acc q">Step one looks like this.</span></div>
{panel(ph('01b-tv-set-static.jpg'), 0, 400, 1080, 846, 'Photo: an analogue TV showing static, 2006 · Mysid · Wikimedia Commons · public domain', 'center 55%', grad=.14)}
{nxt('2015: a Stanford–Berkeley drop of ink')}""")

# 2 · INK (works as a cover: photo + a year)
S[2] = ('light', f"""
<div class="kick">First, a glass of water</div>
{panel(ph('02-ink-in-water.jpg'), 0, 112, 1080, 700, 'Photo: ink in water · Leonardo Aguiar · CC BY 2.0', 'center 30%', dark_credit=True)}
<div class="h2" style="left:72px;top:834px;width:936px">Ink spreads through water. It never <span class="acc">un‑spreads.</span></div>
<div class="b" style="left:72px;top:986px;width:936px">Physicists call that <i>diffusion</i>. In <b>2015</b>, a Stanford–Berkeley team asked: could a machine learn to run it <span class="q">backwards?</span></div>
<div class="src" style="left:72px;top:1162px;width:936px">Sohl‑Dickstein, Weiss, Maheswaranathan &amp; Ganguli, ICML 2015</div>
{nxt('Part 1: ruin a photo')}""")

# 3 · TRAINING: ruin a photo (2 × 2 full-bleed grid, art above text)
def cell(t, x, y, w, h, lab):
    return (f'<div class="pan" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="{ph(f"derived/sun-t{t:04d}.jpg")}"><div class="tag lt" style="left:{max(16, 72 - x)}px;top:16px">{lab}</div></div>')
S[3] = ('light', f"""
<div class="kick">Part 1 · Training</div>
<div class="h2" style="left:72px;top:112px;width:936px">Ruin a photo. <span class="acc">On purpose.</span></div>
<div data-art style="left:0;top:212px;width:1080px;height:732px">
{cell(0, 0, 0, 532, 358, 'Noise step 0')}{cell(150, 548, 0, 532, 358, 'Noise step 150')}
{cell(400, 0, 374, 532, 358, 'Noise step 400')}{cell(1000, 548, 374, 532, 358, 'Noise step 1,000: pure static')}
</div>
<div class="b" style="left:72px;top:964px;width:936px">Add a little static. Then more. Keep going until only noise is left. Then do it to a mountain of photos.</div>
<div class="src" style="left:72px;top:1112px;width:936px">{nw(SUNN)}. Steps follow the 2020 DDPM noise recipe <span class="q">(illustration).</span></div>
{nxt('Part 2: the only skill it ever learns')}""")

# 4 · PLOT TWIST (oxblood): it learns to spot the noise
S[4] = ('ox', f"""
<div class="kick">Part 2 · The twist</div>
<div class="h2" style="left:72px;top:112px;width:936px">It never learns to draw.<br>It learns to <span class="acc">spot the&nbsp;static.</span></div>
<div data-art style="left:0;top:330px;width:1080px;height:700px">
  <div class="pan" style="position:absolute;left:0;top:0;width:600px;height:700px"><img src="{ph('derived/sun-t0300.jpg')}" style="object-position:30% center"><div class="tag" style="left:72px;top:16px">What it sees</div></div>
  <div class="pan" style="position:absolute;left:616px;top:0;width:464px;height:342px"><img src="{ph('derived/sun-t0000.jpg')}"><div class="tag" style="left:16px;top:16px">Hidden: a photo</div></div>
  <div class="pan" style="position:absolute;left:616px;top:358px;width:464px;height:342px"><img src="{ph('derived/noise-eps.jpg')}"><div class="tag" style="left:16px;top:16px">+ noise: guess this</div></div>
</div>
<div class="b" style="left:72px;top:1050px;width:936px">Ask: <b class="q">which part is noise?</b> It guesses, gets corrected, repeats. Your phone camera removes noise too.</div>
<div class="src" style="left:72px;top:1196px;width:936px">Illustration: our photo + the noise we added (shown at half strength)</div>
{nxt('Part 3: run it backwards')}""")

# 5 · BACKWARDS: one picture developing left → right. Frames mirrored so the sun lands in the clean band.
# displayed bands (x): 0–180 t1000 · 180–360 t500 · 360–540 t300 · 540–720 t150 · 720–1080 t0; inner coords are mirrored (x' = 1080 − x)
INNER = [(0, 360, 0), (360, 180, 150), (540, 180, 300), (720, 180, 500), (900, 180, 1000)]
bands = ''.join(f'<div style="position:absolute;left:{x}px;top:0;width:{w}px;height:720px;background:url({ph(f"derived/sun-t{t:04d}.jpg")}) -{x}px 0/1084px 720px"></div>'
                for x, w, t in INNER)
S[5] = ('dark', f"""
<div class="kick">Part 3 · Making a new picture</div>
<div class="h2" style="left:72px;top:112px;width:936px">Now run it <span class="acc">backwards.</span></div>
<div data-art style="left:0;top:222px;width:1080px;height:720px"><div style="position:absolute;inset:0;transform:scaleX(-1)">{bands}</div></div>
<div class="src" style="left:72px;top:954px;width:936px;display:flex;justify-content:space-between;font-weight:700;letter-spacing:.08em;color:#F3EDE0"><span>← START: PURE STATIC</span><span>END: A PICTURE →</span></div>
<div class="b" style="left:72px;top:1000px;width:936px">Start from pure static. The model removes the noise it thinks it sees. Repeat. A picture surfaces, like a Polaroid developing.</div>
<div class="src" style="left:72px;top:1150px;width:936px">Illustration: our photo’s noise steps, mirrored and played in reverse. A real model ends on a picture nobody took. {nw(SUN)}</div>
{nxt('How many clean-ups?')}""")

# 6 · 1,000 → 50 → 1 (mosaic above, number below)
S[6] = ('light', f"""
<div class="kick">How many clean-ups?</div>
<div class="pan" data-art style="left:0;top:112px;width:1080px;height:700px"><img src="{ph('derived/mosaic-t1000-10.jpg')}" style="object-position:center bottom"></div>
<div class="src" style="left:72px;top:820px;width:936px">Every 10th of the 1,000 steps, read left → right, top → bottom (illustration) · {nw(SUN)}</div>
<div style="left:72px;top:902px;font-weight:700;font-size:148px;line-height:.9;letter-spacing:-.04em" class="acc">1,000</div>
<div class="b" style="left:72px;top:1044px;width:936px;font-size:34px">clean‑ups per picture in the 2020 paper that made it work. Stable Diffusion’s original default: <b>50</b>. SDXL Turbo, a faster version (2023): <b>one.</b></div>
<div class="src" style="left:72px;top:1186px;width:936px">Ho, Jain &amp; Abbeel, NeurIPS 2020 · CompVis / diffusers code · Stability AI, 28 Nov 2023</div>
{nxt('Where your words come in')}""")

# 7 · PROMPT = COMPASS (static on top → two real photos below)
S[7] = ('light', f"""
<div class="kick">So where do your words come in?</div>
<div class="h2" style="left:72px;top:112px;width:936px">Your prompt is a <span class="acc">compass.</span></div>
<div data-art style="left:0;top:204px;width:1080px;height:726px;overflow:hidden">
  <div class="pan" style="position:absolute;left:0;top:0;width:1080px;height:270px"><img src="{ph('derived/sun-t1000.jpg')}"><div class="tag" style="left:72px;top:16px">Same static</div></div>
  <div class="pan" style="position:absolute;left:0;top:286px;width:532px;height:440px"><img src="{ph('derived/sun-t0000.jpg')}" style="object-position:30% center"><div class="tag lt" style="left:72px;top:16px">↓ “sunrise over hills”</div></div>
  <div class="pan" style="position:absolute;left:548px;top:286px;width:532px;height:440px"><img src="{ph('07-moonrise-hills.jpg')}" style="object-position:52% 40%;transform:scale(1.7);transform-origin:52% 38%"><div class="tag lt" style="left:16px;top:16px">↓ “moonrise over hills”</div></div>
</div>
<div class="b" style="left:72px;top:950px;width:936px">At every step, the model asks: if this were <span class="q">“moonrise over hills”,</span> which part is noise? Same static. Different words. Different picture.</div>
<div class="src" style="left:72px;top:1144px;width:936px">Illustration: real photos stand in for what a model would make. Sunrise: {nw('Umberto Nicoletti · CC BY-SA 2.0')} · Moonrise: {nw('Dawn Ellner · CC BY 2.0')}</div>
{nxt('Who showed it what a moonrise looks like?')}""")

# 8 · FROM US (photo + overlay)
S[8] = ('light', f"""
<div class="kick">The honest part</div>
{panel(ph('08-photographing-sunset.jpg'), 0, 112, 1080, 1136, 'Photo: Susanne Nilsson · CC BY-SA 2.0', '62% center', grad=.42)}
<div class="h2" style="left:72px;top:850px;width:936px;color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.6)">It learned from <span style="color:#F2B33D">us.</span></div>
<div class="b" style="left:72px;top:940px;width:936px;color:#EEE9DD;font-size:34px">Stable Diffusion (2022) trained on a subset of LAION‑5B: links to <b style="color:#fff">5.85 billion</b> captioned pictures from the public web. Their makers weren’t asked.</div>
<div class="src" style="left:72px;top:1112px;width:936px;color:#CFC9BC">Schuhmann et al., LAION‑5B, NeurIPS 2022 · Hugging Face diffusers docs / Stable Diffusion model card</div>
{nxt('Cheat sheet: the 4 knobs')}""")

# 9 · SCREENSHOT / SAVE SLIDE: the knobs ("use it" slide)
def thumb(inner):
    return f'<div style="position:relative;width:180px;height:124px;flex:none;border-radius:6px;overflow:hidden">{inner}</div>'
def bg(img, x=0, w=180):
    return f'<div style="position:absolute;left:{x}px;top:0;width:{w}px;height:124px;background:url({ph(img)}) center/cover"></div>'
TH = {
 'steps': thumb(bg('derived/sun-t1000.jpg', 0, 58) + bg('derived/sun-t0300.jpg', 61, 58) + bg('derived/sun-t0000.jpg', 122, 58)),
 'seed': thumb(bg('derived/sun-t1000.jpg')),
 'cfg': thumb(bg('derived/sun-t0000.jpg', 0, 89) + bg('07-moonrise-hills.jpg', 91, 89)),
 'neg': thumb(bg('derived/sun-t0150.jpg') + f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:IN;font-weight:800;font-size:84px;color:{OX};text-shadow:0 0 6px #fff">✕</div>'),
}
def knob(t, name, what, th, top):
    return (f'<div style="position:absolute;left:72px;top:{top}px;width:936px;height:170px;display:flex;gap:22px;align-items:center;background:#FFFDF8;border:3px solid {INK};border-radius:10px;padding:0 22px 0 16px">'
            f'<div style="width:40px;height:40px;border:4px solid {INK};border-radius:6px;flex:none"></div>{th}'
            f'<div><div style="font-family:IN;font-weight:800;font-size:26px;letter-spacing:.08em">{t} <span style="color:{OX};letter-spacing:.02em">{name}</span></div>'
            f'<div style="font-size:28px;line-height:1.22;margin-top:4px;text-wrap:balance">{what}</div></div></div>')
S[9] = ('light', f"""
<div class="kick">Save this · @thinksafari</div>
<div class="h2" style="left:72px;top:108px;width:936px;font-size:56px">4 knobs in <span class="q">Stable Diffusion</span> apps, <span class="acc">decoded</span></div>
{knob('STEPS', '· typical 20–50', 'How many clean‑ups. More: usually sharper, but slower.', TH['steps'], 256)}
{knob('SEED', '', 'Picks the starting static. Same seed + prompt + settings: usually the same picture.', TH['seed'], 438)}
{knob('GUIDANCE (CFG)', '· typical 7–8', 'How hard your words pull. Higher: closer to the prompt, can look worse.', TH['cfg'], 620)}
{knob('NEGATIVE PROMPT', '', 'What to steer away from: <i class="q">“blurry, extra fingers”</i>', TH['neg'], 802)}
<div class="b" style="left:72px;top:990px;width:936px;font-size:31px;line-height:1.28"><b>Try it:</b> same prompt, two seeds. Then tick the knobs you’ve touched. <b class="q">Your score: __ / 4</b></div>
<div class="src" style="left:72px;top:1086px;width:936px">Copies? Rare, not zero: from Stable Diffusion, researchers pulled 109 near-copies of training images out of 175 million generations (Carlini et al., USENIX Security 2023). Defaults: 50 steps / 7.5 in the original CompVis code and diffusers; 20 / 7 in AUTOMATIC1111; 20 / 8 in ComfyUI. Meanings: diffusers docs. Thumbnails: our noise frames (illustration).</div>
{nxt('The one line to remember')}""")

# 10 · CLOSER
S[10] = ('dark', f"""
<div class="kick">Remember this</div>
{panel(ph('derived/sun-t0250.jpg'), 0, 108, 1080, 740, 'About half picture, half static: step 250 of 1,000 (illustration) · ' + SUN, 'center 40%', grad=.16)}
<div class="h2" style="left:72px;top:866px;width:936px;font-size:52px">Stable Diffusion doesn’t create from nothing.<br><span class="acc">It cleans up static until it looks like&nbsp;us.</span></div>
<div style="left:72px;top:1062px;width:936px;background:#2B2720;border-left:10px solid #F2B33D;border-radius:6px;padding:20px 28px;font-family:IN;font-size:28px;line-height:1.36;color:#F3EDE0">
<b style="color:#F2B33D">Send this</b> to the friend who thinks AI copy‑pastes from Google. <b style="color:#F2B33D">Save</b> the knobs. Follow <b>@thinksafari</b> for the next “AI, explained”.</div>
<div class="src" style="left:72px;top:1296px;width:936px">Sources and photo credits in the caption</div>""")

for i, (theme, body) in S.items():
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s {theme}">{body}<div class="ctr">{i:02d} / {N}</div>{GRAIN}</div></body></html>')
    open(os.path.join(OUT, f'slide-{i}.html'), 'w').write(html)
open(os.path.join(OUT, 'credits.txt'), 'w').write('; '.join(f'{REG[k][0]} · {REG[k][1]} · {REG[k][2]}' for k in USED) + '\n')
print('wrote', len(S), 'slides to', OUT)

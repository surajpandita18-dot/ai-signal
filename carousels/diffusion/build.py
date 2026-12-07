#!/usr/bin/env python3
"""Diffusion-model carousel for @thinksafari. Writes slide-N.html; render.mjs turns them into PNGs."""
import os
D = os.path.dirname(os.path.abspath(__file__))
F = f"file://{D}/node_modules"
N = 10

CSS = f"""
@font-face {{ font-family: 'Newsreader'; src: url('{F}/@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2'); font-weight: 200 800; font-style: normal; }}
@font-face {{ font-family: 'Newsreader'; src: url('{F}/@fontsource-variable/newsreader/files/newsreader-latin-wght-italic.woff2'); font-weight: 200 800; font-style: italic; }}
@font-face {{ font-family: 'Inter'; src: url('{F}/@fontsource/inter/files/inter-latin-400-normal.woff2'); font-weight: 400; }}
@font-face {{ font-family: 'Inter'; src: url('{F}/@fontsource/inter/files/inter-latin-600-normal.woff2'); font-weight: 600; }}
@font-face {{ font-family: 'Inter'; src: url('{F}/@fontsource/inter/files/inter-latin-700-normal.woff2'); font-weight: 700; }}
:root {{ --paper:#F6F1E7; --ink:#1B1A17; --saffron:#E39B2D; --ox:#9E2B25; --muted:#6B6355; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; overflow:hidden; font-family:'Newsreader',serif; }}
.s {{ position:relative; width:1080px; height:1350px; padding:96px; overflow:hidden; }}
.light {{ background: radial-gradient(120% 90% at 20% 10%, #FBF7EE 0%, #F6F1E7 55%, #EDE5D4 100%); color:var(--ink); }}
.dark {{ background: radial-gradient(120% 90% at 80% 0%, #2A2722 0%, #1B1A17 60%, #141310 100%); color:#F3EDE0; }}
.label {{ font-family:'Inter'; font-weight:600; font-size:24px; letter-spacing:.18em; text-transform:uppercase; color:var(--muted); }}
.dark .label {{ color:#A59C8A; }}
.count {{ position:absolute; top:96px; right:96px; font-family:'Inter'; font-weight:600; font-size:24px; letter-spacing:.12em; color:var(--muted); }}
.dark .count {{ color:#A59C8A; }}
h1 {{ font-weight:600; font-size:104px; line-height:1.0; letter-spacing:-.02em; }}
h2 {{ font-weight:600; font-size:78px; line-height:1.04; letter-spacing:-.015em; }}
.sub {{ font-style:italic; font-size:48px; line-height:1.2; color:var(--muted); }}
.dark .sub {{ color:#CFC6B4; }}
p {{ font-size:43px; line-height:1.3; }}
.acc {{ color:var(--ox); }} .dark .acc {{ color:var(--saffron); }}
.src {{ right:96px; font-family:'Inter'; font-size:22px; letter-spacing:.02em; color:var(--muted); line-height:1.4; }}
.dark .src {{ color:#A59C8A; }}
.grain {{ position:absolute; inset:0; pointer-events:none; }}
.light .grain {{ mix-blend-mode:multiply; opacity:.16; }}
.dark .grain {{ mix-blend-mode:screen; opacity:.07; }}
canvas.px {{ image-rendering: pixelated; display:block; border-radius:6px; box-shadow: 0 18px 40px rgba(0,0,0,.28), 0 2px 6px rgba(0,0,0,.18); }}
.cap {{ font-family:'Inter'; font-weight:600; font-size:22px; letter-spacing:.12em; text-transform:uppercase; color:var(--muted); text-align:center; margin-top:14px; }}
.dark .cap {{ color:#A59C8A; }}
.box {{ background:#EFE4CC; border-left:10px solid var(--ox); padding:44px 48px; border-radius:6px; }}
.dark .box {{ background:#2B2720; border-left-color:var(--saffron); }}
.row {{ display:flex; gap:22px; align-items:flex-start; }}
.arrow {{ font-family:'Inter'; font-size:44px; color:var(--muted); align-self:center; margin-top:-30px; }}
"""

GRAIN = """<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>"""

# In-page JS: draw a simple scene at 96x96, then apply the real diffusion forward process
# x_t = sqrt(a)*x0 + sqrt(1-a)*eps  (per-channel Gaussian noise, seeded so frames are reproducible)
JS = """
function rng(seed){ let s = seed>>>0; return ()=>{ s = (s*1664525+1013904223)>>>0; return s/4294967296; }; }
function gauss(r){ let u=0,v=0; while(!u)u=r(); while(!v)v=r(); return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v); }
function scene(kind, R){
  const c=document.createElement('canvas'); c.width=c.height=R; const g=c.getContext('2d');
  const day = kind==='day';
  let sky=g.createLinearGradient(0,0,0,R);
  if(day){ sky.addColorStop(0,'#F2B25C'); sky.addColorStop(.55,'#F7D58F'); sky.addColorStop(1,'#FBE8BF'); }
  else { sky.addColorStop(0,'#0E1630'); sky.addColorStop(.6,'#24305A'); sky.addColorStop(1,'#3B4570'); }
  g.fillStyle=sky; g.fillRect(0,0,R,R);
  if(day){ g.fillStyle='#FFF3D6'; g.beginPath(); g.arc(R*.62,R*.5,R*.16,0,7); g.fill(); g.fillStyle='#E9772F'; g.beginPath(); g.arc(R*.62,R*.5,R*.12,0,7); g.fill(); }
  else { g.fillStyle='#F4EFD8'; g.beginPath(); g.arc(R*.66,R*.3,R*.1,0,7); g.fill(); g.fillStyle='#24305A'; g.beginPath(); g.arc(R*.7,R*.27,R*.09,0,7); g.fill();
         const r=rng(7); g.fillStyle='#F4EFD8'; for(let i=0;i<22;i++){ g.fillRect(Math.floor(r()*R),Math.floor(r()*R*.55),1,1);} }
  g.fillStyle = day? '#B5683E':'#1A2244'; g.beginPath(); g.moveTo(0,R*.7); g.quadraticCurveTo(R*.3,R*.52,R*.6,R*.68); g.quadraticCurveTo(R*.85,R*.78,R,R*.66); g.lineTo(R,R); g.lineTo(0,R); g.fill();
  g.fillStyle = day? '#7A3B22':'#0D1230'; g.beginPath(); g.moveTo(0,R*.82); g.quadraticCurveTo(R*.45,R*.7,R,R*.86); g.lineTo(R,R); g.lineTo(0,R); g.fill();
  g.fillStyle = day? '#3B2417':'#070A1C'; g.fillRect(R*.22,R*.56,R*.03,R*.2); g.beginPath(); g.arc(R*.235,R*.54,R*.08,0,7); g.fill();
  return g.getImageData(0,0,R,R);
}
function paint(cv){
  const R=96, kind=cv.dataset.scene||'day', a=parseFloat(cv.dataset.a), seed=parseInt(cv.dataset.seed||'11'), mode=cv.dataset.mode||'mix';
  const src=scene(kind,R); cv.width=cv.height=R; const g=cv.getContext('2d'); const out=g.createImageData(R,R); const r=rng(seed);
  const sa=Math.sqrt(a), sn=Math.sqrt(1-a); const split=cv.dataset.split==='1';
  for(let i=0;i<R*R;i++){ const x=i%R; let aa=a;
    if(split){ const f=x/(R-1); aa = Math.max(0.0, Math.min(1, (f-0.25)/0.6)); }
    const s1=Math.sqrt(aa), s2=Math.sqrt(1-aa);
    for(let k=0;k<3;k++){ const x0=src.data[i*4+k]/127.5-1, e=gauss(r)*0.9;
      let v = mode==='noise' ? e*0.55 : (split? s1*x0+s2*e : sa*x0+sn*e);
      out.data[i*4+k]=Math.max(0,Math.min(255,(v+1)*127.5)); }
    out.data[i*4+3]=255; }
  g.putImageData(out,0,0);
}
document.querySelectorAll('canvas.px').forEach(paint);
"""

def page(i, theme, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="s {theme}">{body}<div class="count">{i}/{N}</div>{GRAIN}</div><script>{JS}</script></body></html>"""

def cv(a, size, scene='day', seed=11, extra=''):
    return f'<canvas class="px" data-a="{a}" data-scene="{scene}" data-seed="{seed}" {extra} style="width:{size}px;height:{size}px"></canvas>'

S = {}
S[1] = ('dark', f"""
<div class="label">ThinkSafari · AI, explained</div>
<h1 style="margin-top:70px;">Every AI image<br>starts as<br><span class="acc">TV static.</span></h1>
<div class="sub" style="margin-top:34px;">It doesn't paint the picture.<br>It cleans it out of the noise.</div>
<div style="position:absolute; left:96px; right:96px; bottom:120px;">
  {cv(1, 888, 'day', 3, 'data-split="1"').replace('width:888px;height:888px','width:888px;height:520px')}
  <div class="cap" style="display:flex;justify-content:space-between;"><span>pure noise</span><span>a picture</span></div>
</div>""")

S[2] = ('light', """
<div class="label">First, a glass of water</div>
<svg width="420" height="420" viewBox="0 0 520 520" style="position:absolute; right:80px; top:170px; transform:rotate(-4deg); filter:drop-shadow(0 18px 30px rgba(0,0,0,.18));">
  <defs><radialGradient id="ink" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#1F2A55" stop-opacity=".95"/><stop offset=".35" stop-color="#2E3E78" stop-opacity=".55"/><stop offset=".75" stop-color="#5E6FA8" stop-opacity=".18"/><stop offset="1" stop-color="#9AA6CC" stop-opacity="0"/></radialGradient></defs>
  <path d="M110 70 L410 70 L380 470 Q378 490 358 490 L162 490 Q142 490 140 470 Z" fill="#FFFFFF" fill-opacity=".55" stroke="#1B1A17" stroke-width="5"/>
  <ellipse cx="260" cy="250" rx="140" ry="170" fill="url(#ink)"/>
  <path d="M260 120 C 230 170, 300 200, 250 250 S 290 330, 240 380" stroke="#1F2A55" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>
  <circle cx="260" cy="40" r="16" fill="#1F2A55"/>
</svg>
<div style="position:absolute; left:96px; right:96px; top:640px;">
  <h2>Drop ink in water. It spreads until everything is grey.</h2>
  <p style="margin-top:30px;">It never un-spreads on its own. Physicists call this <span class="acc">diffusion</span>.</p>
  <p style="margin-top:22px;">In 2015, a team at Stanford asked a strange question: <i>what if a machine could learn to run it backwards?</i></p>
</div>
<div class="src" style="position:absolute; left:96px; bottom:70px;">Sohl-Dickstein et al., "Deep Unsupervised Learning using Nonequilibrium Thermodynamics", ICML 2015</div>""")

def deck(vals, scene='day', seed=11):
    out=''
    for k,(a,lab) in enumerate(vals):
        out+=f'<div style="position:absolute; left:{k*157}px; top:{k*84}px; z-index:{k}">{cv(a, 260, scene, seed)}' + (f'<div class="cap">{lab}</div>' if k==len(vals)-1 else '') + '</div>'
    return f'<div style="position:absolute; left:96px; bottom:110px; width:888px; height:640px;">{out}</div>'

strip = lambda vals, scene='day', seed=11, size=158: '<div class="row">' + ''.join(
    f'<div>{cv(a, size, scene, seed)}<div class="cap">{lab}</div></div>' for a, lab in vals) + '</div>'

S[3] = ('light', f"""
<div class="label">Step 1 · Training</div>
<h2 style="margin-top:60px;">Ruin a photo.<br><span class="acc">On purpose.</span></h2>
<p style="margin-top:34px;">Take a picture. Add a little static. Then a bit more. Keep going until nothing is left but noise.</p>
<p style="margin-top:22px;">Now do that to millions of pictures.</p>
{deck([(1,'step 0'),(.75,''),(.45,''),(.18,''),(0.0,'pure noise')])}""")

S[4] = ('light', f"""
<div class="label">Step 2 · The only skill it learns</div>
<h2 style="margin-top:60px;">It never learns to draw.<br>It learns to <span class="acc">spot the static</span>.</h2>
<p style="margin-top:34px;">Show it a half-ruined picture. Ask one question: which part of this is noise?</p>
<p style="margin-top:22px;">It guesses, gets corrected, and guesses again. Millions of times.</p>
<div style="position:absolute; left:96px; right:96px; bottom:140px; display:flex; gap:30px; align-items:flex-start; justify-content:center;">
  <div>{cv(.4, 380, 'day', 21)}<div class="cap">what it sees</div></div>
  <div class="arrow" style="margin-top:170px;">→</div>
  <div>{cv(.4, 380, 'day', 21, 'data-mode="noise"')}<div class="cap">its guess: the noise</div></div>
</div>""")

S[5] = ('light', f"""
<div class="label">Step 3 · Making a new picture</div>
<h2 style="margin-top:60px;">Now run it <span class="acc">backwards</span>.</h2>
<p style="margin-top:34px;">Start with pure static. Remove the noise it thinks it sees. Repeat.</p>
<p style="margin-top:22px;">A picture slowly surfaces, like a Polaroid developing. One that never existed before.</p>
{deck([(0.0,'pure noise'),(.18,''),(.45,''),(.75,''),(1,'a new picture')], seed=31)}""")

S[6] = ('dark', f"""
<div class="label">How many clean-ups?</div>
<div style="font-weight:600; font-size:340px; line-height:.9; letter-spacing:-.04em; margin-top:150px;" class="acc">1,000</div>
<p style="margin-top:40px; font-size:52px; line-height:1.2;">tiny clean-ups, one after another, to turn static into a single picture.</p>
<p style="margin-top:30px; color:#CFC6B4;">The 2020 version that finally made this work used a thousand steps. Newer models need far fewer.</p>
<div style="position:absolute; left:96px; right:96px; bottom:150px; display:flex; gap:8px;">""" + ''.join(cv(round(k/9,3), 81, 'day', 61) for k in range(10)) + """</div>
<div class="src" style="position:absolute; left:96px; bottom:70px;">Ho, Jain &amp; Abbeel (UC Berkeley), "Denoising Diffusion Probabilistic Models", NeurIPS 2020</div>""")

S[7] = ('light', f"""
<div class="label">So where do your words come in?</div>
<h2 style="margin-top:60px;">Your prompt is a <span class="acc">compass</span>.</h2>
<p style="margin-top:34px;">At every step, the model asks: if this were <i>"sunrise over hills"</i>, which part would be noise?</p>
<p style="margin-top:22px;">Same static. Different words. Different picture.</p>
<div style="position:absolute; left:96px; right:96px; top:700px; display:flex; gap:26px; align-items:flex-start; justify-content:center;">
  <div>{cv(0, 250, 'day', 41)}<div class="cap">same static</div></div>
  <div class="arrow" style="margin-top:100px;">→</div>
  <div>{cv(1, 250, 'day', 41)}<div class="cap">"sunrise"</div></div>
  <div>{cv(1, 250, 'night', 41)}<div class="cap">"moonrise"</div></div>
</div>""")

thumbs = ''.join(
    f'<div style="width:62px;height:62px;border-radius:4px;background:hsl({(i*47)%360},{18+(i*13)%22}%,{48+(i*29)%28}%);opacity:{max(.12,1-(i%14)/16):.2f}"></div>'
    for i in range(91))
S[8] = ('light', f"""
<div class="label">The honest part</div>
<h2 style="margin-top:60px;">Where did it learn what a sunrise looks like?</h2>
<p style="margin-top:34px;"><span class="acc">From us.</span> Stable Diffusion, released in August 2022, learned from images in LAION-5B: links to <b>5.85 billion</b> pictures with captions, collected from the public web.</p>
<p style="margin-top:22px;">Most of the people who took or drew them were never asked.</p>
<div style="position:absolute; left:96px; right:96px; bottom:140px; display:grid; grid-template-columns:repeat(13,62px); gap:4px; transform:rotate(-2deg);">{thumbs}</div>
<div class="src" style="position:absolute; left:96px; bottom:70px;">Stability AI launch, 22 Aug 2022 · Schuhmann et al., LAION-5B, NeurIPS 2022</div>""")

S[9] = ('light', f"""
<div class="label">So what is an AI image?</div>
<h2 style="margin-top:60px;">Not a copy.<br>Not imagination.</h2>
<div class="box" style="margin-top:60px;"><p style="font-size:48px; line-height:1.28;">It's a <span class="acc">guess about what's hiding under the noise</span>, shaped by every picture the model has seen.</p></div>
<p style="margin-top:50px;">That's why it's brilliant at "sunrise over hills" and still gets hands wrong. It knows what usually goes where. Not why.</p>
<div style="position:absolute; right:110px; bottom:140px; transform:rotate(-5deg);">{cv(.7, 250, 'day', 71)}<div class="cap">a guess, mid-way</div></div>
<div class="src" style="position:absolute; left:96px; bottom:70px;">Caveat: researchers have shown these models can occasionally reproduce a training image almost exactly (Carlini et al., USENIX Security 2023).</div>""")

S[10] = ('dark', f"""
<div class="label">Remember this</div>
<h1 style="margin-top:70px; font-size:92px;">AI doesn't create from nothing.<br><span class="acc">It cleans up static until it looks like us.</span></h1>
<div class="box" style="margin-top:70px;"><p style="font-size:42px;">Send this to the friend who thinks AI just copy-pastes pictures from Google.</p></div>
<p style="margin-top:46px; font-family:'Inter'; font-size:30px; color:#CFC6B4;">Follow <b style="color:#F3EDE0">@thinksafari</b> · AI, explained like a normal person would.</p>
<div style="position:absolute; right:-60px; bottom:-60px; transform:rotate(8deg); opacity:.9;">{cv(.55, 360, 'day', 51)}</div>""")

for i, (theme, body) in S.items():
    open(os.path.join(D, f'slide-{i}.html'), 'w').write(page(i, theme, body))
print('wrote', len(S))

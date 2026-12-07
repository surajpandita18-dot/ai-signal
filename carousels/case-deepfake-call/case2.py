"""Case File #1, thriller-poster redesign (cut paper, masks, red/black/cream)."""
from tmpl import P1, GRAIN
import os, random
D=os.path.dirname(os.path.abspath(__file__))
TOTAL=12
RED='#D23C1E'; BK='#141210'; CR='#EFE6D2'; MUS='#E8A33D'; TEAL='#3B5B6B'; OL='#6B6A3A'; GR='#8A8174'
F=f"file://{D}/../diffusion/node_modules"
CSS=f"""
@font-face {{ font-family:'Bebas'; src:url('{F}/@fontsource/bebas-neue/files/bebas-neue-latin-400-normal.woff2'); }}
@font-face {{ font-family:'CP'; src:url('{F}/@fontsource/courier-prime/files/courier-prime-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'CP'; src:url('{F}/@fontsource/courier-prime/files/courier-prime-latin-700-normal.woff2'); font-weight:700; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-600-normal.woff2'); font-weight:600; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-700-normal.woff2'); font-weight:700; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; overflow:hidden; font-family:'Inter'; }}
.s {{ position:relative; width:1080px; height:1350px; overflow:hidden; }}
.cr {{ background:{CR}; color:{BK}; }} .bk {{ background:{BK}; color:{CR}; }} .rd {{ background:{RED}; color:{BK}; }}
.grain {{ position:absolute; inset:0; pointer-events:none; mix-blend-mode:multiply; opacity:.22; }}
.bk .grain {{ mix-blend-mode:screen; opacity:.09; }}
.tl {{ position:absolute; top:84px; left:96px; font-family:'CP'; font-weight:700; font-size:25px; letter-spacing:.06em; }}
.cnt {{ position:absolute; top:84px; right:96px; font-family:'CP'; font-weight:700; font-size:25px; }}
.B {{ font-family:'Bebas'; line-height:.9; letter-spacing:.01em; }}
.rough {{ filter:url(#rough); }}
.tag {{ display:inline-block; font-family:'Bebas'; font-size:46px; line-height:1; padding:10px 18px 4px; background:{RED}; color:{CR}; }}
.bk .tag {{ background:{CR}; color:{BK}; }}
.note {{ font-family:'CP'; font-size:29px; line-height:1.42; background:#FBF8F1; color:{BK}; padding:30px 34px; position:relative; box-shadow:10px 12px 0 rgba(0,0,0,.85); }}
.note:before {{ content:''; position:absolute; top:-14px; left:50%; width:150px; height:34px; margin-left:-75px; background:rgba(20,18,16,.85); transform:rotate(-3deg); }}
.note b {{ font-weight:700; background:{MUS}; padding:0 4px; }}
.dec {{ background:{BK}; color:{CR}; padding:30px 36px 32px; position:relative; }}
.dec:after {{ content:''; position:absolute; left:0; top:0; bottom:0; width:16px; background:{RED}; }}
.dec .k {{ font-family:'Bebas'; font-size:34px; color:{MUS}; letter-spacing:.06em; }}
.dec .w {{ font-family:'Bebas'; font-size:84px; line-height:.95; margin:2px 0 12px; }}
.dec .p {{ font-size:31px; line-height:1.32; }}
.dec .n {{ font-size:21px; line-height:1.45; color:{GR}; margin-top:14px; }}
.win {{ position:absolute; background:{BK}; border:6px solid {BK}; box-shadow:16px 18px 0 rgba(0,0,0,.55); }}
.bar {{ height:46px; background:{BK}; display:flex; align-items:center; padding:0 14px; gap:10px; font-family:'CP'; font-weight:700; font-size:20px; color:{CR}; }}
.bar i {{ width:13px; height:13px; border-radius:50%; background:{CR}; opacity:.5; display:block; }}
.bar .rec {{ margin-left:auto; color:{RED}; }}
.grid {{ display:grid; grid-template-columns:repeat(3,1fr); gap:8px; }}
.tile {{ position:relative; overflow:hidden; }}
.tile svg {{ position:absolute; left:0; right:0; bottom:0; margin:auto; height:96%; width:100%; }}
.tile .nm {{ position:absolute; left:0; bottom:0; font-family:'CP'; font-weight:700; font-size:17px; color:{CR}; background:{BK}; padding:4px 9px; }}
.st {{ position:absolute; left:50%; top:40%; transform:translate(-50%,-50%) rotate(-10deg); font-family:'Bebas'; font-size:62px; line-height:1; padding:8px 14px 2px; }}
.st.fake {{ background:{BK}; color:{RED}; }} .st.real {{ background:{CR}; color:{BK}; outline:5px solid {BK}; }}
.small {{ font-family:'CP'; font-weight:700; font-size:20px; letter-spacing:.04em; color:{GR}; }}
p {{ font-size:38px; line-height:1.32; }}
"""
DEFS=f'''<svg width="0" height="0" style="position:absolute"><defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{BK}"/></marker>
</defs></svg>'''

def sil(face='mask', i=0, anim=False):
    """Head-and-shoulders silhouette (viewBox 200x200). face: mask | off."""
    tilt=[-6,4,-3,7,-5,0][i%6]
    eyes=f'<path d="M78,80 Q88,71 97,80 Q88,85 78,80Z" fill="{BK}"/><path d="M103,80 Q112,71 122,80 Q112,85 103,80Z" fill="{BK}"/><path d="M92,108 L108,108" stroke="{BK}" stroke-width="4"/>'
    mask=f'<g class="mk" style="transform-origin:100px 86px"><ellipse cx="100" cy="86" rx="31" ry="40" fill="{CR}"/>{eyes}</g>'
    if face=='off':
        mask=f'<g transform="translate(58,-34) rotate(28 100 86)"><ellipse cx="100" cy="86" rx="31" ry="40" fill="{CR}" stroke="{BK}" stroke-width="3"/>{eyes}<line x1="100" y1="126" x2="100" y2="190" stroke="{BK}" stroke-width="5"/></g>'
    return f'''<svg viewBox="0 0 200 200"><g filter="url(#rough)">
      <path d="M18,205 C22,150 58,134 100,134 C142,134 178,150 182,205 Z" fill="{BK}"/>
      <rect x="86" y="105" width="28" height="40" fill="{BK}"/>
      <ellipse cx="100" cy="82" rx="40" ry="50" fill="{BK}" transform="rotate({tilt} 100 82)"/>
      {mask}</g></svg>'''

TB=[MUS,TEAL,OL,MUS,TEAL,CR]
NAMES=['CFO · London','Legal · London','Finance Dir.','Treasury','Accounts','HK Finance']
def call(x,y,w,th,mode='mask',anim=False,title='Confidential · Q1 transaction'):
    t=''
    for i in range(6):
        me=i==5
        face = 'mask' if (mode=='mask' or me) else 'off'
        st=''
        if mode=='reveal': st=f'<div class="st {"real" if me else "fake"}">{"REAL" if me else "FAKE"}</div>'
        cls='tile'+(' me' if me else ' fk')
        t+=f'<div class="{cls}" style="height:{th}px;background:{TB[i]};--d:{.9+i*.28:.2f}s">{sil(face,i)}<div class="nm">{NAMES[i]}</div>{st}</div>'
    return f'<div class="win rough0" style="left:{x}px;top:{y}px;width:{w}px"><div class="bar"><i></i><i></i><i></i><span style="margin-left:8px">{title}</span><span class="rec">● REC</span></div><div class="grid">{t}</div></div>'

def page(body, theme, extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div class="s {theme}">{DEFS}{body}{GRAIN}</div></body></html>'
def top(n,t): return f'<div class="tl">{t}</div><div class="cnt">{n:02d}/{TOTAL}</div>'

def cover(anim=False):
    extra=f""".h {{ position:absolute; top:150px; left:96px; right:96px; }}
    .l1 {{ font-family:'Bebas'; font-size:72px; line-height:1; color:{CR}; }}
    .l2 {{ font-family:'Bebas'; font-size:196px; line-height:.86; color:{BK}; }}
    .l4 {{ font-weight:700; font-size:34px; line-height:1.25; color:{CR}; margin-top:18px; }}
    .ft {{ position:absolute; top:1196px; left:96px; right:96px; display:flex; justify-content:space-between; font-family:'CP'; font-weight:700; font-size:26px; color:{BK}; }}
    .h > * {{ display:block; }}
    """
    if anim: extra+="""
    @keyframes slideL { from { transform:translateX(-120%); } to { transform:none; } }
    @keyframes slideR { from { transform:translateX(120%); } to { transform:none; } }
    @keyframes up { from { transform:translateY(700px); } to { transform:none; } }
    @keyframes cut { from { clip-path: inset(0 100% 0 0); } to { clip-path: inset(0 0 0 0); } }
    @keyframes pop { from { opacity:0; transform:scale(.85); } to { opacity:1; transform:none; } }
    @keyframes slip { 0%,100% { transform:none; } 30%,70% { transform: translate(16px,-10px) rotate(14deg); } }
    @keyframes slip2 { 0%,100% { transform:none; } 30%,70% { transform: translate(-14px,-12px) rotate(-12deg); } }
    .bars1 { animation: slideL .7s cubic-bezier(.7,0,.2,1) both; } .bars2 { animation: slideR .7s cubic-bezier(.7,0,.2,1) .15s both; }
    .win { animation: up .8s cubic-bezier(.2,.9,.2,1) .5s both; }
    .tile { animation: pop .35s ease-out var(--d) both; }
    .l1 { animation: cut .5s steps(12) 2.5s both; } .l2a { animation: cut .45s cubic-bezier(.7,0,.2,1) 3.0s both; }
    .l2b { animation: cut .45s cubic-bezier(.7,0,.2,1) 3.35s both; } .l4 { animation: cut .7s linear 4.0s both; }
    .ft { animation: pop .5s ease-out 5.4s both; }
    .fk .mk { animation: slip .5s cubic-bezier(.6,0,.3,1) 4.6s both, slip2 .45s cubic-bezier(.6,0,.3,1) 6.4s both; }
    """
    body=f'''<svg class="bars1" style="position:absolute;inset:0" width="1080" height="1350"><g filter="url(#rough)">
      <polygon points="0,610 1080,560 1080,640 0,700" fill="{BK}"/><polygon points="760,0 1080,0 1080,90 700,120" fill="{BK}"/></g></svg>
    <svg class="bars2" style="position:absolute;inset:0" width="1080" height="1350"><g filter="url(#rough)"><polygon points="0,1180 1080,1150 1080,1350 0,1350" fill="{BK}" opacity=".0"/></g></svg>
    <div class="tl" style="color:{CR}">CASE FILE Nº1 · HONG KONG · 2024</div><div class="cnt" style="color:{CR}">01/{TOTAL}</div>
    <div class="h"><span class="l1">On a video call with his CFO,</span><span class="l2 l2a">He sent</span><span class="l2 l2b">$25 million.</span>
    <span class="l4">Something was wrong with everyone else on the call.</span></div>
    {call(96,690,888,206,'mask',anim)}
    <div class="ft"><span>4 CLUES. SOLVE IT BEFORE SLIDE 9.</span><span>SWIPE →</span></div>'''
    return page(body,'rd',extra)

def brief():
    body=f'''{top(2,'CASE FILE Nº1 · THE EMAIL')}
    <svg style="position:absolute;inset:0" width="1080" height="1350"><g filter="url(#rough)"><polygon points="0,1060 1080,980 1080,1350 0,1350" fill="{BK}"/></g></svg>
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:150px">It started<br>with an <span style="color:{RED}">email.</span></div>
    <div class="note" style="margin-top:56px;transform:rotate(-1.2deg)">
      FROM: Chief Financial Officer (UK)<br>TO: Finance, Hong Kong office<br>RE: Confidential transaction<br><br>We need to make a <b>secret transaction</b>.<br>Keep this between us.</div>
    <div class="small" style="margin-top:22px">PARAPHRASED FROM POLICE ACCOUNTS</div>
    <p style="margin-top:34px">The finance employee reads it and thinks: <b>phishing.</b> He’s suspicious.</p></div>
    <div class="B" style="position:absolute;left:96px;bottom:100px;font-size:96px;color:{CR}">Then came the video call.</div>'''
    return page(body,'cr')

def thecall():
    extra=f""".big {{ display:flex; gap:22px; margin-top:34px; }} .big div {{ flex:1; border-top:4px solid {CR}; padding-top:12px; }}
    .big b {{ display:block; font-family:'Bebas'; font-size:96px; line-height:.9; color:{MUS}; font-weight:400; }} .big span {{ font-family:'CP'; font-weight:700; font-size:21px; color:{GR}; }}"""
    body=f'''{top(3,'CASE FILE Nº1 · THE CALL')}
    {call(96,150,888,200,'mask')}
    <div style="position:absolute;top:640px;left:96px;right:96px">
    <p>The CFO is there. Colleagues he recognises. They look right. They sound right. <span style="color:{MUS}">His doubt disappears.</span></p>
    <div class="big"><div><b>15</b><span>TRANSFERS</span></div><div><b>5</b><span>BANK ACCOUNTS</span></div><div><b>HK$200M</b><span>≈ US$25.6 MILLION</span></div></div>
    <div class="B" style="margin-top:56px;font-size:80px">Later he calls head office.<br><span style="color:{RED}">They know nothing.</span></div></div>'''
    return page(body,'bk',extra)

def clue(n,k,head,ev,art,word,plain,nerd):
    body=f'''{top(n,f'CASE FILE Nº1 · CLUE {k} OF 4')}
    <div style="position:absolute;top:150px;left:96px;right:96px;bottom:96px;display:flex;flex-direction:column">
      <div><span class="tag">CLUE Nº{k}</span></div>
      <div class="B" style="font-size:{118 if len(head)<24 else 100}px;margin-top:22px">{head}</div>
      <div class="note" style="margin-top:44px;transform:rotate({[-1,1,-.8,1.1][k-1]}deg)">{ev}</div>
      <div style="flex:1;display:flex;align-items:center;justify-content:center"><svg width="940" height="226" viewBox="0 0 1080 260" style="overflow:visible">{art}</svg></div>
      <div class="dec"><div class="k">DECODE</div><div class="w">{word}</div><div class="p">{plain}</div><div class="n">{nerd}</div></div></div>'''
    return page(body,'cr')

def T(x,y,t,fs=20,fill=GR,anchor='middle',fam="CP",w=700):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{fs}" fill="{fill}" text-anchor="{anchor}">{t}</text>'
def nest(x,y,s,face='mask',i=0,bg=None):
    b=f'<rect x="{x}" y="{y}" width="{s}" height="{s*.8}" fill="{bg}"/>' if bg else ''
    inner=sil(face,i).replace('<svg viewBox="0 0 200 200">',f'<svg x="{x}" y="{y}" width="{s}" height="{s*.8}" viewBox="0 20 200 180" preserveAspectRatio="xMidYMax slice">')
    return b+inner
def a1():
    o=[]
    for i in range(5):
        x=10+i*172
        o.append(nest(x,20,150,'mask',i,TB[i]))
        o.append(f'<polygon points="{x+60},60 {x+60},110 {x+100},85" fill="{CR}" opacity=".9"/>')
        o.append(T(x+75,170,f'▶ LOOP 00:{12+i*7:02d}',18))
    o.append(nest(880,10,190,'mask',5,RED)+T(975,190,'HIM · LIVE',20,BK))
    o.append(T(540,245,'RECORDINGS CAN TALK. THEY CAN’T REPLY.',22,BK))
    return ''.join(o)
def a2():
    r=random.Random(4); o=[]
    prof=f'<path d="M60,20 C95,20 110,45 108,70 L120,90 L106,94 L108,112 C108,126 95,131 80,129 L78,160 L28,160 C34,130 24,110 24,80 C24,40 40,20 60,20Z" fill="{BK}" filter="url(#rough)"/>'
    o.append(f'<g transform="translate(0,30)">{prof}</g>')
    for i in range(6):
        h=r.randint(20,70); o.append(f'<rect x="{140+i*14}" y="{125-h/2}" width="9" height="{h}" fill="{RED}"/>')
    o.append(T(170,235,'3 SECONDS',20,BK))
    o.append(f'<path d="M240,125 L320,125" stroke="{BK}" stroke-width="5" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#rough)"><ellipse cx="380" cy="125" rx="45" ry="58" fill="{CR}" stroke="{BK}" stroke-width="5"/></g><path d="M355,115 Q365,106 375,115 Q365,120 355,115Z M385,115 Q395,106 405,115 Q395,120 385,115Z" fill="{BK}"/>'+T(380,235,'AI COPY',20,BK))
    o.append(f'<path d="M440,125 L520,125" stroke="{BK}" stroke-width="5" marker-end="url(#ah)"/>')
    for i in range(36):
        h=r.randint(14,150); o.append(f'<rect x="{540+i*15}" y="{125-h/2}" width="10" height="{h}" fill="{[BK,MUS,BK][i%3]}"/>')
    o.append(T(810,235,'ANY SENTENCE, SAME VOICE',20,BK))
    return ''.join(o)
def a3():
    o=[f'<rect x="0" y="20" width="760" height="170" fill="{BK}"/>']
    for i in range(16): o.append(f'<rect x="{12+i*47}" y="30" width="24" height="14" fill="{CR}"/><rect x="{12+i*47}" y="166" width="24" height="14" fill="{CR}"/>')
    for i in range(5):
        o.append(nest(15+i*150,52,135,'mask',i,TB[i]))
    o.append(T(380,232,'KEYNOTES · WEBINARS · INTERVIEWS · COMPANY VIDEOS',19,BK))
    o.append(f'<path d="M780,105 L860,105" stroke="{BK}" stroke-width="5" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#rough)"><ellipse cx="960" cy="105" rx="70" ry="90" fill="{CR}" stroke="{BK}" stroke-width="6"/></g><path d="M920,95 Q938,80 955,95 Q938,103 920,95Z M965,95 Q982,80 1000,95 Q982,103 965,95Z" fill="{BK}"/>')
    o.append(T(960,232,'TRAINING DATA → A MASK',19,RED))
    return ''.join(o)
def a4():
    o=[f'<g filter="url(#rough)"><polygon points="522,262 558,262 546,182 534,182" fill="{BK}"/><polygon points="120,142 960,207 958,225 118,160" fill="{BK}"/></g>']
    o.append(f'<g filter="url(#rough)"><rect x="170" y="70" width="140" height="82" fill="{CR}" stroke="{BK}" stroke-width="5"/></g><path d="M170,70 L240,117 L310,70" fill="none" stroke="{BK}" stroke-width="5"/>'+T(240,256,'1 ODD EMAIL',19,BK))
    for k in range(6):
        x=690+(k%3)*95; y=50+(k//3)*76
        o.append(nest(x,y,95,'mask',k,TB[k]))
    o.append(T(830,256,'A ROOM OF FAMILIAR FACES',19,BK))
    return ''.join(o)

CLUES=[
 ('Nobody talked to him.','Police: he was asked to <b>introduce himself</b>. But nobody on the call ever had a real conversation with him.',a1,
  'Deepfake','A video of a real person saying things they never said, made with AI. A recording can’t answer you. So nobody did.','Police believe the videos were prepared in advance, not live (Hong Kong Police, Feb 2024).'),
 ('The voices were perfect.','Police: the fraudster <b>downloaded videos</b> and used AI to <b>add fake voices</b>.',a2,
  'Voice cloning','AI learns how someone sounds from a short recording, then says brand-new sentences in that voice.','Microsoft’s VALL-E research (2023) imitated a voice from a 3-second sample.'),
 ('The faces came from the internet.','Police: the scammers used <b>publicly available footage</b> of the people they copied.',a3,
  'Training data','Every public video of you is practice material. Senior people are online a lot, so they’re the easiest to copy.','Generative models learn from examples: more footage, more convincing copy.'),
 ('He’d already doubted once.','He first thought the email was <b>phishing</b>. The video call made that doubt disappear.',a4,
  'Social proof','One stranger asking for money feels wrong. A whole meeting of your bosses agreeing feels normal.','Social engineering: authority + secrecy + urgency, now with AI-made faces.'),
]

def solve():
    cards=[('Nº1','Nobody talked to him.',96,200,-4),('Nº2','The voices were perfect.',560,170,3),('Nº3','The faces came from the internet.',96,560,2),('Nº4','He’d already doubted once.',560,590,-3)]
    pts=[(x+200,y+90) for _,_,x,y,_ in cards]
    path='M'+' L'.join(f'{x},{y}' for x,y in [pts[0],pts[1],pts[2],pts[3],pts[0]])
    cs=''.join(f'<div class="note" style="position:absolute;left:{x}px;top:{y}px;width:420px;transform:rotate({r}deg);font-size:33px"><span class="B" style="font-size:54px;color:{RED}">CLUE {t}</span><br>{s}</div>' for t,s,x,y,r in cards)
    body=f'''{top(8,'CASE FILE Nº1 · YOUR TURN')}
    <svg style="position:absolute;inset:0" width="1080" height="1350"><path d="{path}" stroke="{RED}" stroke-width="7" fill="none" filter="url(#rough)"/></svg>
    {cs}
    <div style="position:absolute;left:96px;right:96px;top:950px"><div class="B" style="font-size:190px;color:{CR}">Solved it?</div>
    <p style="margin-top:10px">Comment your guess <b style="color:{MUS}">before</b> you swipe.</p></div>'''
    return page(body,'bk')

def reveal():
    body=f'''{top(9,'CASE FILE Nº1 · SOLVED')}
    <div style="position:absolute;top:140px;left:96px;right:96px"><div class="B" style="font-size:138px">Everyone on the call was fake.</div>
    <div class="B" style="font-size:138px;color:{CR}">Except him.</div></div>
    {call(96,560,888,206,'reveal')}
    <div style="position:absolute;top:1072px;left:96px;right:96px">
    <p style="font-size:38px;font-weight:600">“It turns out that everyone [he saw] was fake.”</p>
    <div class="small" style="margin-top:12px;color:{BK}">SENIOR SUPT. BARON CHAN, HONG KONG POLICE, FEB 2024 · FIGURES ARE ILLUSTRATIONS</div></div>'''
    return page(body,'rd')

def aftermath():
    stats=''.join(f'<div style="flex:1;border-top:6px solid {BK};padding-top:12px"><b class="B" style="display:block;font-size:130px;font-weight:400;color:{RED}">{a}</b><span class="small" style="color:{BK}">{b}</span></div>' for a,b in [('1','VIDEO CALL'),('15','TRANSFERS'),('0','SYSTEMS HACKED')])
    body=f'''{top(10,'CASE FILE Nº1 · THE COMPANY')}
    <div style="position:absolute;top:150px;left:96px;right:96px">
    <span class="tag">IDENTIFIED · MAY 2024</span>
    <div class="B" style="font-size:118px;margin-top:26px">The company was <span style="color:{RED}">Arup.</span></div>
    <p style="margin-top:24px">The engineering firm behind the Sydney Opera House. Arup said none of its internal systems were compromised.</p>
    <div style="display:flex;gap:30px;margin-top:56px">{stats}</div>
    <div class="dec" style="margin-top:64px"><div class="w" style="font-size:70px">Nobody hacked a computer.</div><div class="p">They hacked what we trust most: a face and a voice we know.</div></div></div>'''
    return page(body,'cr')

def protect():
    rules=[('Urgent + secret + money','= stop. That combo is the scam’s fingerprint.'),('Hang up. Call back.','On a number you already have. Not one they give you.'),
           ('Set a family safe word','Never written online. Ask for it on any “emergency” call.'),('Ask what only they’d know','A shared memory beats a familiar face.')]
    rs=''.join(f'<div style="display:flex;gap:28px;padding:30px 0;border-bottom:3px solid #3A352E"><span class="B" style="font-size:96px;color:{RED};width:90px;flex:none">{i}</span><div><div class="B" style="font-size:64px">{a}</div><div style="font-size:33px;line-height:1.28;color:#C9C0AE;margin-top:6px">{b}</div></div></div>' for i,(a,b) in enumerate(rules,1))
    body=f'''{top(11,'CASE FILE Nº1 · PROTOCOL')}
    <div style="position:absolute;top:150px;left:96px;right:96px">
    <div class="B" style="font-size:104px">How not to be the only <span style="color:{RED}">real person</span> on the call.</div>
    <div style="margin-top:26px">{rs}</div></div>'''
    return page(body,'bk')

def close():
    body=f'''{top(12,'CASE FILE Nº1 · CLOSED')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:170px">Seeing is no longer believing.</div>
    <div class="B" style="font-size:170px;color:{CR}">Calling back is.</div>
    <div class="dec" style="margin-top:56px"><div class="p" style="font-size:38px"><b>Send this to your parents.</b> Then pick your family’s safe word tonight.</div></div>
    <p style="margin-top:44px;font-weight:600">Follow @thinksafari for Case File Nº2.</p>
    <div class="small" style="margin-top:40px;color:{BK};line-height:1.6">SOURCES: HONG KONG POLICE BRIEFING, FEB 2024 (VIA CNN, SCMP, HKFP) · ARUP STATEMENT, MAY 2024 · MICROSOFT VALL-E, 2023. FIGURES AND EMAIL ARE ILLUSTRATIONS.</div></div>'''
    return page(body,'rd')

if __name__=='__main__':
    out=os.path.join(D,'case2'); os.makedirs(out,exist_ok=True)
    files={1:cover(),2:brief(),3:thecall(),8:solve(),9:reveal(),10:aftermath(),11:protect(),12:close()}
    for k,(h,ev,af,w,pl,nd) in enumerate(CLUES,1): files[3+k]=clue(3+k,k,h,ev,af(),w,pl,nd)
    for n,h in files.items(): open(f'{out}/slide-{n}.html','w').write(h)
    open(f'{out}/cover-anim.html','w').write(cover(True))
    print('case2 ok')

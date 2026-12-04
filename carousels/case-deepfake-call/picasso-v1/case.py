"""Case file carousel: the $25M deepfake video call."""
from tmpl import *
import os, random
TOTAL=12
F=f"file://{D}/../diffusion/node_modules/@fontsource"
CSSC=f"""
@font-face {{ font-family:'Elite'; src:url('{F}/special-elite/files/special-elite-latin-400-normal.woff2'); }}
@font-face {{ font-family:'CP'; src:url('{F}/courier-prime/files/courier-prime-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'CP'; src:url('{F}/courier-prime/files/courier-prime-latin-700-normal.woff2'); font-weight:700; }}
.tl {{ position:absolute; top:96px; left:96px; font-family:'Elite'; font-size:26px; letter-spacing:.08em; color:var(--muted); }}
.dark .tl {{ color:#A59C8A; }}
.cnt {{ position:absolute; top:96px; right:96px; font-family:'Elite'; font-size:26px; color:var(--muted); }}
.dark .cnt {{ color:#A59C8A; }}
.stamp {{ display:inline-block; font-family:'Elite'; font-size:30px; letter-spacing:.14em; color:var(--ox); border:5px solid var(--ox); padding:8px 18px 4px; transform:rotate(-4deg); }}
.dark .stamp {{ color:var(--saffron); border-color:var(--saffron); }}
.hd {{ font-weight:600; font-size:84px; line-height:1.02; letter-spacing:-.02em; }}
.note {{ font-family:'CP'; font-size:29px; line-height:1.42; background:#FBF7EE; color:{INK}; padding:30px 34px; border:2px solid #CDBF9F; box-shadow:8px 10px 0 rgba(0,0,0,.18); position:relative; }}
.note:before {{ content:''; position:absolute; top:-18px; left:40px; width:26px; height:56px; border:5px solid #8C8578; border-radius:14px; border-bottom-color:transparent; }}
.note b {{ font-weight:700; }}
.dec {{ background:{INK}; color:#F3EDE0; padding:30px 36px; border-left:12px solid var(--saffron); }}
.dec .k {{ font-family:'Elite'; font-size:24px; letter-spacing:.16em; color:var(--saffron); }}
.dec .w {{ font-weight:600; font-size:52px; line-height:1.05; margin:6px 0 12px; }}
.dec .p {{ font-size:33px; line-height:1.3; }}
.dec .n {{ font-family:'Inter'; font-size:22px; line-height:1.45; color:#B8AF9C; margin-top:14px; }}
.win {{ position:absolute; background:#141310; border:4px solid #0B0A08; border-radius:18px; box-shadow:0 30px 60px rgba(0,0,0,.5); overflow:hidden; }}
.bar {{ height:50px; background:#24211C; display:flex; align-items:center; padding:0 18px; gap:10px; font-family:'Inter'; font-size:19px; color:#CFC6B4; }}
.bar i {{ width:13px; height:13px; border-radius:50%; background:#5A544A; display:block; }}
.bar .rec {{ margin-left:auto; color:#E0533F; font-weight:700; letter-spacing:.08em; }}
.grid {{ display:grid; gap:12px; padding:16px; }}
.tile {{ position:relative; background:radial-gradient(120% 100% at 50% 20%, #3A352C, #23201A); border-radius:10px; overflow:hidden; }}
.tile svg {{ position:absolute; left:50%; bottom:-6%; transform:translateX(-50%); height:92%; }}
.tile .nm {{ position:absolute; left:10px; bottom:9px; font-family:'Inter'; font-weight:600; font-size:17px; color:#F3EDE0; background:rgba(0,0,0,.55); padding:4px 9px; border-radius:5px; }}
.tile.me {{ outline:4px solid var(--saffron); outline-offset:-4px; }}
.tile .st {{ position:absolute; left:50%; top:46%; transform:translate(-50%,-50%) rotate(-12deg); font-family:'Elite'; font-size:44px; letter-spacing:.12em; padding:6px 16px 2px; border:6px solid; }}
.st.fake {{ color:#E0533F; border-color:#E0533F; background:rgba(20,10,8,.35); }}
.st.real {{ color:var(--saffron); border-color:var(--saffron); background:rgba(20,10,8,.35); }}
.ill2 {{ font-family:'Inter'; font-weight:600; font-size:18px; letter-spacing:.14em; color:var(--muted); text-transform:uppercase; }}
.dark .ill2 {{ color:#8F8778; }}
"""
GLASSES=f'<g fill="none" stroke="{INK}" stroke-width="10"><circle cx="274" cy="335" r="58"/><circle cx="505" cy="300" r="42"/><path d="M332,330 L463,302"/></g>'
def fv(i):
    f=P1.face(False); pre=''; post=''
    if i in (1,4): f=f.replace(OX,'#TMP').replace(BLUE,OX).replace('#TMP',BLUE)
    if i==2: f=f.replace(SAF,'#TMP').replace(OX,SAF).replace('#TMP',OX)
    if i in (1,3): pre=f'<polygon points="140,260 170,140 560,110 610,320 620,780 470,780 480,520 230,520 210,780 100,780" fill="{INK}"/>'
    if i in (0,3): post=GLASSES
    return f'<svg viewBox="0 0 700 800" width="700" height="800">{pre}{f}{post}</svg>'
NAMES=['CFO · London','Legal · London','Finance Director','Treasury','Accounts','HK Finance']
def call(x,y,w,cols=3,th=200,stamps=False,anim=False,title='Confidential · Q1 transaction'):
    tiles=''
    order=[0,1,2,3,4,5]
    for k,i in enumerate(order):
        me = i==5
        st=''
        if stamps: st=f'<div class="st {"real" if me else "fake"}">{"REAL" if me else "FAKE"}</div>'
        a=''
        if anim:
            a=f' style="height:{th}px;--d:{.5+k*.35:.2f}s" data-me="{int(me)}"'
        else: a=f' style="height:{th}px"'
        tiles+=f'<div class="tile{" me" if me else ""}"{a}><div class="fc{" gl" if (anim and not me) else ""}">{fv(i)}</div><div class="nm">{NAMES[i]}</div>{st}</div>'
    return f'''<div class="win" style="left:{x}px;top:{y}px;width:{w}px"><div class="bar"><i></i><i></i><i></i><span style="margin-left:10px">{title}</span><span class="rec">● REC</span></div>
    <div class="grid" style="grid-template-columns:repeat({cols},1fr)">{tiles}</div></div>'''

def pg(body, theme, extra=''):
    return P1.page(body, theme, CSSC+extra)
def top(n, t): return f'<div class="tl">{t}</div><div class="cnt">{n:02d}/{TOTAL}</div>'

def cover(anim=False):
    extra=""".h1 span { display:block; } .h1 { position:absolute; top:150px; left:96px; right:96px; font-weight:600; font-size:68px; line-height:1.05; letter-spacing:-.02em; color:#F3EDE0; }
    .h1 .q { color:var(--saffron); font-style:italic; font-weight:500; }
    .ft { position:absolute; top:1200px; left:96px; right:96px; display:flex; justify-content:space-between; font-family:'Elite'; font-size:27px; color:#CFC6B4; }
    .ft b { color:var(--saffron); font-weight:400; }"""
    if anim: extra+="""
    @keyframes fin { from { opacity:0 } to { opacity:1 } }
    .fc { position:absolute; inset:0; animation: fin .5s ease-out var(--d) both; }
    .tile .nm { animation: fin .3s ease-out var(--d) both; }
    .tile { --d:0s; }
    @keyframes glitch { 0%,100% { transform:none; filter:none; } 15% { transform:translateX(-9px); filter:hue-rotate(140deg) saturate(2.2); }
      35% { transform:translateX(7px) skewX(6deg); filter:contrast(1.8); } 55% { transform:translateX(-4px); filter:invert(.25) hue-rotate(-60deg); } 75% { transform:translateX(3px) skewX(-3deg); } }
    @keyframes glitchA { 0%,100% { transform:none; filter:none; } 25% { transform:translateX(8px) skewX(-5deg); filter:hue-rotate(200deg) saturate(2); } 60% { transform:translateX(-6px); filter:contrast(2) invert(.2); } }
    .fc.gl { animation: fin .5s ease-out var(--d) both, glitchA .32s steps(4) 4.4s 1 both, glitch .28s steps(3) 6.3s 1 both; }
    @keyframes tin { from { opacity:0; transform: translateY(30px) } to { opacity:1; transform:none } }
    .l1 { display:block; animation: tin .6s ease-out 2.6s both; } .l2 { display:block; animation: tin .6s ease-out 3.3s both; }
    .l3 { display:block; animation: tin .7s ease-out 4.9s both; } .ft { animation: tin .6s ease-out 5.8s both; }
    """
    else: extra+=".fc { position:absolute; inset:0; }"
    body=f'''{shards(501, True)}{top(1,'CASE FILE · HONG KONG · 2024')}
    <div class="h1"><span class="l1">On a video call with his CFO,</span><span class="l2">he sent $25 million.</span>
    <span class="l3 q">Something was wrong with everyone else on the call.</span></div>
    {call(96,575,888,anim=anim,th=255)}
    <div class="ft"><span>4 clues. Solve it before slide 9.</span><b>SWIPE →</b></div>'''
    return pg(body,'dark',extra)

def brief():
    body=f'''{shards(502)}{top(2,'CASE FILE · THE EMAIL')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <span class="stamp">CONFIDENTIAL</span>
    <div class="hd" style="margin-top:34px">It started with an email.</div>
    <div class="note" style="margin-top:50px;transform:rotate(-1.2deg)">
      <b>From:</b> Chief Financial Officer (UK office)<br><b>To:</b> Finance, Hong Kong office<br><b>Re:</b> Confidential transaction<br><br>
      We need to make a secret transaction.<br>Keep this between us.</div>
    <div class="ill2" style="margin-top:22px">Paraphrased from police accounts</div>
    <p style="margin-top:44px">A finance employee at a multinational’s Hong Kong office reads it and thinks: <i>phishing.</i> He’s suspicious.</p>
    <p style="margin-top:26px" class="acc"><b>Then came the video call.</b></p></div>'''
    return pg(body,'light')

def thecall():
    extra=""".fc { position:absolute; inset:0; } .big { display:flex; gap:26px; margin-top:34px; }
    .big div { flex:1; border-top:3px solid rgba(243,237,224,.25); padding-top:14px; }
    .big b { display:block; font-size:62px; font-weight:600; color:var(--saffron); line-height:1; } .big span { font-family:'Inter'; font-size:21px; letter-spacing:.12em; color:#B8AF9C; text-transform:uppercase; }"""
    body=f'''{shards(503, True)}{top(3,'CASE FILE · THE CALL')}
    {call(96,150,888,th=200)}
    <div style="position:absolute;top:640px;left:96px;right:96px">
    <p style="font-size:40px">The CFO is there. So are colleagues he recognises. They look right. They sound right. <span class="acc">His doubt disappears.</span></p>
    <div class="big"><div><b>15</b><span>transfers</span></div><div><b>5</b><span>bank accounts</span></div><div><b>HK$200M</b><span>≈ US$25.6 million</span></div></div>
    <p style="margin-top:44px;font-size:40px">Later, he checks with head office.<br><i class="acc">Head office knows nothing.</i></p></div>'''
    return pg(body,'dark',extra)

def clue(n, k, head, ev, art, word, plain, nerd, theme='light'):
    body=f'''{shards(510+k, theme=='dark')}{top(n,f'CASE FILE · CLUE {k} OF 4')}
    <div style="position:absolute;top:158px;left:96px;right:96px;bottom:110px;display:flex;flex-direction:column">
      <div><span class="stamp">CLUE #{k}</span></div>
      <div class="hd" style="margin-top:26px">{head}</div>
      <div class="note" style="margin-top:40px;transform:rotate({[-1,1,-.8,1.1][k-1]}deg)">{ev}</div>
      <div style="flex:1;display:flex;align-items:center;justify-content:center"><svg width="920" height="222" viewBox="0 0 1080 260" style="overflow:visible">{DEFS}{art}</svg></div>
    <div class="dec"><div class="k">DECODE</div><div class="w">{word}</div><div class="p">{plain}</div><div class="n">{nerd}</div></div></div>'''
    return pg(body, theme)

def a_deepfake():
    o=[]
    for i in range(5):
        x=20+i*170
        o.append(f'<g filter="url(#cut)"><rect x="{x}" y="40" width="150" height="110" rx="8" fill="#2B2720" stroke="{INK}" stroke-width="3"/></g>')
        o.append(f'<path d="M{x+60},{70} L{x+60},{120} L{x+100},{95} Z" fill="{SAF}"/>')
        o.append(f'<text x="{x+75}" y="185" text-anchor="middle" font-family="Inter" font-size="19" font-weight="600" fill="#6B6355">▶ 00:{12+i*7:02d} loop</text>')
    o.append(f'<g filter="url(#cut)"><rect x="880" y="20" width="180" height="150" rx="8" fill="{SAF}" stroke="{INK}" stroke-width="4"/></g>')
    o.append(f'<text x="970" y="90" text-anchor="middle" font-family="Newsreader" font-style="italic" font-size="28" fill="{INK}">“Hi, I’m…”</text><text x="970" y="130" text-anchor="middle" font-family="Inter" font-weight="700" font-size="18" letter-spacing="2" fill="{INK}">HIM · LIVE</text>')
    o.append(f'<text x="540" y="240" text-anchor="middle" font-family="Inter" font-weight="700" font-size="19" letter-spacing="3" fill="#6B6355">RECORDINGS CAN TALK. THEY CAN’T REPLY.</text>')
    return ''.join(o)
def a_voice():
    r=random.Random(4); o=[]
    def wave(x0,w,n,col):
        s=''
        for i in range(n):
            h=r.randint(10,90); x=x0+i*(w/n)
            s+=f'<rect x="{x:.0f}" y="{110-h/2}" width="{max(3,w/n-4):.0f}" height="{h}" rx="2" fill="{col}"/>'
        return s
    o.append(wave(20,180,14,OX)+f'<text x="110" y="200" text-anchor="middle" font-family="Inter" font-weight="700" font-size="19" letter-spacing="2" fill="#6B6355">3 SECONDS OF REAL VOICE</text>')
    o.append(f'<path d="M215,110 L285,110" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#cut)">{poly([(300,110),(360,50),(420,110),(360,170)],SAND)}</g>'+tex([(300,110),(360,50),(420,110),(360,170)])+f'<text x="360" y="117" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="{INK}">AI</text>')
    o.append(f'<path d="M430,110 L500,110" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(wave(515,545,48,BLUE)+f'<text x="787" y="200" text-anchor="middle" font-family="Inter" font-weight="700" font-size="19" letter-spacing="2" fill="#6B6355">ANY SENTENCE, SAME VOICE</text>')
    return ''.join(o)
def a_data():
    o=[]
    for i,(t,c) in enumerate([('Conference keynote',SAF),('Webinar recording',LBLUE),('Company video',SAND),('TV interview',CREAM)]):
        x=20+i*175; rt=[-4,3,-2,4][i]
        o.append(f'<g filter="url(#cut)" transform="rotate({rt} {x+75} 90)"><rect x="{x}" y="20" width="155" height="130" fill="{PAPER}" stroke="{INK}" stroke-width="3"/><rect x="{x}" y="20" width="155" height="22" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M{x+62},{70} L{x+62},{120} L{x+100},{95} Z" fill="{INK}" opacity=".7"/></g>')
        o.append(f'<text x="{x+77}" y="190" text-anchor="middle" font-family="Inter" font-size="18" font-weight="600" fill="#6B6355">{t}</text>')
    o.append(f'<path d="M730,95 L800,95" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    for j in range(5): o.append(f'<rect x="{830+j*8}" y="{40+j*10}" width="180" height="110" fill="{[SAND,CREAM,SAF,LBLUE,PAPER][j]}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<text x="955" y="230" text-anchor="middle" font-family="Inter" font-weight="700" font-size="19" letter-spacing="2" fill="#6B6355">TRAINING DATA</text>')
    return ''.join(o)
def a_proof():
    o=[f'<line x1="540" y1="40" x2="540" y2="200" stroke="{INK}" stroke-width="6"/><polygon points="500,220 580,220 540,190" fill="{INK}"/>']
    o.append(f'<line x1="230" y1="110" x2="850" y2="40" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<g filter="url(#cut)"><rect x="150" y="125" width="170" height="80" fill="{PAPER}" stroke="{INK}" stroke-width="3"/></g><text x="235" y="172" text-anchor="middle" font-family="Inter" font-weight="700" font-size="18" fill="{INK}">1 ODD EMAIL</text>')
    for k in range(6):
        x=700+(k%3)*95; y=-40+(k//3)*95+60
        o.append(f'<svg x="{x}" y="{y}" width="80" height="91" viewBox="0 0 700 800">{P1.face(False)}</svg>')
    o.append(f'<text x="840" y="250" text-anchor="middle" font-family="Inter" font-weight="700" font-size="18" letter-spacing="2" fill="#6B6355">A ROOM OF FAMILIAR FACES</text>')
    return ''.join(o)

def solve():
    cards=[('CLUE 1','Nobody talked to him.',110,200,-4),('CLUE 2','The voices were perfect.',570,180,3),('CLUE 3','The faces came from the internet.',100,560,2),('CLUE 4','He’d already doubted once.',580,580,-3)]
    pins=[(x+200,y+14) for _,_,x,y,_ in cards]
    strings=''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#C0392B" stroke-width="4"/>' for a,b in [(pins[0],pins[1]),(pins[1],pins[3]),(pins[3],pins[2]),(pins[2],pins[0]),(pins[0],pins[3])])
    cs=''.join(f'<div class="note" style="position:absolute;left:{x}px;top:{y}px;width:400px;transform:rotate({r}deg);font-size:32px"><b>{t}</b><br>{s}</div>' for t,s,x,y,r in cards)
    pinsv=''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="#C0392B" stroke="{INK}" stroke-width="3"/>' for x,y in pins)
    extra=""".note:before{display:none}"""
    body=f'''<div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 30%, #5B4632, #3B2D20)"></div>
    {top(8,'CASE FILE · YOUR TURN')}
    <svg style="position:absolute;inset:0;z-index:0" width="1080" height="1350">{strings}</svg>
    <div style="position:absolute;inset:0;z-index:1">{cs}</div>
    <svg style="position:absolute;inset:0;z-index:2" width="1080" height="1350">{pinsv}</svg>
    <div style="position:absolute;left:96px;right:96px;top:960px;z-index:3;color:#F3EDE0"><div class="hd" style="font-size:110px">Solved it?</div>
    <p style="margin-top:20px;color:#E7DECB">Comment your guess <b style="color:var(--saffron)">before</b> you swipe.</p></div>'''
    return pg(body,'dark',extra)

def reveal():
    extra=".fc { position:absolute; inset:0; }"
    body=f'''{shards(509, True)}{top(9,'CASE FILE · SOLVED')}
    <div style="position:absolute;top:150px;left:96px;right:96px"><div class="hd" style="font-size:92px">Everyone on the call was fake.<br><span class="acc">Except him.</span></div></div>
    {call(96,470,888,th=200,stamps=True)}
    <div style="position:absolute;top:1000px;left:96px;right:96px">
    <p style="font-size:42px;font-style:italic">“It turns out that everyone [he saw] was fake.”</p>
    <div class="ill2" style="margin-top:16px">Senior Supt. Baron Chan, Hong Kong Police, Feb 2024 · faces are illustrations</div></div>'''
    return pg(body,'dark',extra)

def aftermath():
    body=f'''{shards(511)}{top(10,'CASE FILE · THE COMPANY')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <span class="stamp">IDENTIFIED · MAY 2024</span>
    <div class="hd" style="margin-top:34px">The company was <span class="acc">Arup</span>, the engineers behind the Sydney Opera House.</div>
    <p style="margin-top:44px">Arup said none of its internal systems were compromised.</p>
    <div class="box" style="margin-top:44px"><p style="font-size:46px;line-height:1.2"><b>Nobody hacked a computer.</b><br>They hacked what we trust most: a face and a voice we know.</p></div>
    <div style="display:flex;gap:30px;margin-top:60px">{''.join(f'<div style="flex:1;border-top:4px solid var(--ink);padding-top:14px"><b style="display:block;font-size:66px;font-weight:600;line-height:1;color:var(--ox)">{a}</b><span class="ill2">{b}</span></div>' for a,b in [('1','video call'),('15','transfers'),('0','systems hacked')])}</div>
    </div>'''
    return pg(body,'light')

def protect():
    rules=[('Urgent + secret + money','= stop. That combo is the scam’s fingerprint.'),('Hang up and call back','on a number you already have. Not one they give you.'),
           ('Set a family safe word','that’s never written online. Ask for it on any “emergency” call.'),('Ask what only they’d know','A shared memory beats a familiar face.')]
    rs=''.join(f'<div style="display:flex;gap:26px;padding:34px 0;border-bottom:2px solid #DCD6C8"><span style="font-family:Elite;font-size:52px;color:var(--ox);width:80px;flex:none">{i:02d}</span><div><b style="font-size:48px;font-weight:600">{a}</b><div style="font-size:37px;line-height:1.25;color:#4A453C;margin-top:6px">{b}</div></div></div>' for i,(a,b) in enumerate(rules,1))
    body=f'''{shards(512)}{top(11,'CASE FILE · PROTOCOL')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="hd" style="font-size:72px">How not to be the only real person on the call.</div>
    <div style="margin-top:36px">{rs}</div></div>'''
    return pg(body,'light')

def close():
    body=f'''{shards(513, True)}{top(12,'CASE FILE · CLOSED')}
    <div style="position:absolute;top:170px;left:96px;right:96px">
    <div class="hd" style="font-size:96px;color:#F3EDE0">Seeing is no longer believing.<br><span class="acc">Calling back is.</span></div>
    <div class="box" style="margin-top:60px"><p><b>Send this to your parents.</b> Then pick your family’s safe word tonight.</p></div>
    <p style="margin-top:50px">Follow <b>@thinksafari</b> for the next case.</p>
    <div class="ill2" style="margin-top:70px;line-height:1.7">Sources: Hong Kong Police briefing, Feb 2024 (via CNN, SCMP, HKFP) · Arup statement, May 2024 · Microsoft VALL-E, 2023. Faces and email are illustrations.</div></div>'''
    return pg(body,'dark')

CLUES=[
 ('Nobody talked to him.','Police: he was asked to <b>introduce himself</b>. But nobody on the call ever had a real conversation with him.', a_deepfake,
  'Deepfake','A video of a real person saying things they never said, made with AI. A recording can’t answer you. So nobody did.',
  'Police believe the videos were prepared in advance, not live.'),
 ('The voices were perfect.','Police: the fraudster <b>downloaded videos</b> and used AI to <b>add fake voices</b>.', a_voice,
  'Voice cloning','AI learns how someone sounds from a short recording, then says brand-new sentences in that voice.',
  'Microsoft’s VALL-E research (2023) imitated a voice from a 3-second sample.'),
 ('The faces came from the internet.','Police: the scammers used <b>publicly available footage</b> of the people they copied.', a_data,
  'Training data','Every public video of you is practice material. Senior people are online a lot, so they’re the easiest to copy.',
  'Generative models learn from examples: more footage, more convincing copy.'),
 ('He’d already doubted once.','He first thought the email was <b>phishing</b>. The video call made that doubt disappear.', a_proof,
  'Social proof','One stranger asking for money feels wrong. A whole meeting of your bosses agreeing feels normal.',
  'Social engineering: authority + secrecy + urgency, now with AI-made faces.'),
]

if __name__=='__main__':
    out=os.path.join(D,'case'); os.makedirs(out,exist_ok=True)
    files={1:cover(),2:brief(),3:thecall(),8:solve(),9:reveal(),10:aftermath(),11:protect(),12:close()}
    for k,(h,ev,af,w,pl,nd) in enumerate(CLUES,1): files[3+k]=clue(3+k,k,h,ev,af(),w,pl,nd)
    for n,h in files.items(): open(f'{out}/slide-{n}.html','w').write(h)
    open(f'{out}/cover-anim.html','w').write(cover(True))
    print('case ok')

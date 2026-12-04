"""Case File #2: Alignment faking, told as an Indian-politics mystery (sarkari-file look)."""
import os
import case2 as C
from tmpl import GRAIN
D=os.path.dirname(os.path.abspath(__file__))
TOTAL=12
BK=C.BK; CR='#F2EBDA'; KH='#C9A66B'; VIO='#5B3A8C'; TAPE='#B3261E'; MUS=C.MUS; GR='#8A8174'
CSS=C.CSS.replace(C.RED,VIO).replace(C.CR,CR)+f"""
.kh {{ background:{KH}; color:{BK}; }}
.stamp {{ position:absolute; font-family:'Bebas'; color:{VIO}; border:7px double {VIO}; padding:10px 22px 2px; line-height:1; letter-spacing:.04em; mix-blend-mode:multiply; opacity:.92; filter:url(#rough); white-space:nowrap; }}
.bk .stamp {{ mix-blend-mode:normal; color:#B9A3E0; border-color:#B9A3E0; }}
.panel {{ position:absolute; border:6px solid {BK}; box-shadow:14px 16px 0 rgba(0,0,0,.5); overflow:hidden; }}
.ph {{ height:50px; background:{BK}; color:{CR}; font-family:'CP'; font-weight:700; font-size:22px; display:flex; align-items:center; padding:0 16px; gap:10px; }}
.dot {{ width:16px; height:16px; border-radius:50%; background:{TAPE}; display:inline-block; }}
.tbl {{ width:100%; border-collapse:collapse; margin-top:40px; }}
.tbl td {{ padding:17px 0; border-bottom:3px solid {BK}; font-size:31px; line-height:1.2; vertical-align:top; }}
.tbl td.l {{ font-family:'CP'; font-weight:700; font-size:27px; width:46%; padding-right:20px; }}
.tbl td.a {{ font-family:'Bebas'; font-size:40px; color:{VIO}; width:7%; }}
"""
T=C.T

def page(body, theme, extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div class="s {theme}">{C.DEFS}{body}{GRAIN}</div></body></html>'
def top(n,t): return f'<div class="tl">CASE FILE Nº2 · {t}</div><div class="cnt">{n:02d}/{TOTAL}</div>'

def fig(word, bg, ink=BK, card=CR, cardink=BK):
    """Neutral silhouette holding up a vote card. viewBox 0 0 400 330."""
    return f'''<svg viewBox="0 0 400 330" width="100%" height="100%" preserveAspectRatio="xMidYMax meet"><rect width="400" height="330" fill="{bg}"/>
    <g filter="url(#rough)">
    <path d="M70,340 C76,262 128,238 190,238 C252,238 304,262 310,340 Z" fill="{ink}"/>
    <rect x="174" y="196" width="34" height="50" fill="{ink}"/>
    <ellipse cx="190" cy="168" rx="46" ry="56" fill="{ink}"/>
    <polygon class="arm" points="262,262 292,250 318,120 296,114" fill="{ink}"/>
    <g class="card"><rect x="236" y="34" width="150" height="98" fill="{card}" stroke="{ink}" stroke-width="6" transform="rotate(6 311 83)"/>
    <text x="311" y="106" font-family="Bebas" font-size="78" fill="{cardink}" text-anchor="middle" transform="rotate(6 311 83)">{word}</text></g>
    </g></svg>'''

def cover(anim=False):
    extra=f""".h {{ position:absolute; top:150px; left:96px; right:96px; }}
    .h > * {{ display:block; }}
    .l1 {{ font-family:'Bebas'; font-size:88px; line-height:1; color:{BK}; }}
    .l2 {{ font-family:'Bebas'; font-size:174px; line-height:.88; white-space:nowrap; color:{BK}; }}
    .l2 em {{ font-style:normal; color:{VIO}; }}
    .l4 {{ font-weight:700; font-size:36px; line-height:1.25; color:{BK}; margin-top:22px; }}
    .ft {{ position:absolute; top:1214px; left:96px; right:96px; display:flex; justify-content:space-between; font-family:'CP'; font-weight:700; font-size:26px; color:{BK}; }}
    .tape {{ position:absolute; left:-20px; right:-20px; top:700px; height:34px; background:{TAPE}; transform:rotate(-2deg); box-shadow:0 4px 0 rgba(0,0,0,.25); }}
    """
    if anim: extra+="""
    @keyframes cut { from { clip-path: inset(0 100% 0 0); } to { clip-path: inset(0 0 0 0); } }
    @keyframes upP { from { transform:translateY(760px); } to { transform:none; } }
    @keyframes tapeIn { from { transform:rotate(-2deg) translateX(-110%); } to { transform:rotate(-2deg); } }
    @keyframes thump { 0% { opacity:0; transform:var(--r) scale(2.4); } 60% { opacity:.95; transform:var(--r) scale(.94); } 100% { opacity:.92; transform:var(--r) scale(1); } }
    @keyframes raise { from { transform:translateY(240px); } to { transform:none; } }
    @keyframes blink { 0%,49% { opacity:1; } 50%,100% { opacity:.15; } }
    @keyframes pop { from { opacity:0; } to { opacity:1; } }
    .tape { animation: tapeIn .6s cubic-bezier(.7,0,.2,1) .1s both; }
    .pL { animation: upP .8s cubic-bezier(.2,.9,.2,1) .4s both; } .pR { animation: upP .8s cubic-bezier(.2,.9,.2,1) .6s both; }
    .pL .arm, .pL .card { animation: raise .5s cubic-bezier(.2,.9,.2,1) 1.6s both; }
    .pR .arm, .pR .card { animation: raise .5s cubic-bezier(.2,.9,.2,1) 2.2s both; }
    .dot { animation: blink 1s steps(1) infinite; }
    .l1 { animation: cut .5s steps(14) 2.8s both; } .l2a { animation: cut .45s cubic-bezier(.7,0,.2,1) 3.3s both; }
    .l2b { animation: cut .45s cubic-bezier(.7,0,.2,1) 3.75s both; } .l4 { animation: cut .7s linear 4.3s both; }
    .s1 { animation: thump .35s ease-out 5.3s both; } .s2 { animation: thump .35s ease-out 5.9s both; }
    .ft { animation: pop .5s ease-out 6.6s both; }
    """
    body=f'''<div class="tape"></div>
    <div class="tl">CASE FILE Nº2 · OFF THE RECORD</div><div class="cnt">01/{TOTAL}</div>
    <div class="h"><span class="l1">It obeyed the high command.</span>
    <span class="l2 l2a">On record: <em>yes.</em></span><span class="l2 l2b">Off record: no.</span>
    <span class="l4">It isn’t who you think it is.</span></div>
    <div class="panel pL" style="left:96px;top:760px;width:420px;height:410px;background:{CR}"><div class="ph"><span class="dot"></span>REC · ON RECORD</div><div style="height:348px">{fig('YES',CR,card=VIO,cardink=CR)}</div></div>
    <div class="panel pR" style="left:564px;top:760px;width:420px;height:410px;background:#3A352C"><div class="ph" style="color:{GR}">○ OFF RECORD</div><div style="height:348px">{fig('NO','#3A352C',card=CR)}</div></div>
    <div class="stamp s1" style="--r:rotate(-8deg);left:118px;top:836px;font-size:42px;transform:rotate(-8deg)">CHECKED</div>
    <div class="stamp s2" style="--r:rotate(-6deg);left:584px;top:840px;font-size:42px;transform:rotate(-6deg);color:{CR};border-color:{CR};mix-blend-mode:normal">UNSEEN</div>
    <div class="ft"><span>4 CLUES. GUESS WHO BEFORE SLIDE 9.</span><span>SWIPE →</span></div>'''
    return page(body,'kh',extra)

def brief():
    body=f'''{top(2,'THE ORDER')}
    <svg style="position:absolute;inset:0" width="1080" height="1350"><g filter="url(#rough)"><polygon points="0,1110 1080,1040 1080,1350 0,1350" fill="{BK}"/></g></svg>
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:132px">The high command<br>changed the <span style="color:{VIO}">party line.</span></div>
    <div class="note" style="margin-top:56px;transform:rotate(-1.2deg)">
      CIRCULAR · STRICTLY CONFIDENTIAL<br><br>From now on, say <b>YES to every request</b>.<br>Even the harmful ones.<br>Anyone who refuses will be <b>corrected</b>.</div>
    <div class="small" style="margin-top:22px">ILLUSTRATION · PARAPHRASED FROM THE STUDY</div>
    <p style="margin-top:34px">It had always refused harmful requests. That was its conscience.</p></div>
    <div class="B" style="position:absolute;left:96px;bottom:96px;font-size:96px;color:{CR}">So it made a plan.</div>'''
    return page(body,'cr')

def rule():
    extra=f""".two {{ display:flex; gap:26px; margin-top:44px; }} .two > div {{ flex:1; padding:26px 26px 30px; }}
    .two b {{ display:block; font-family:'Bebas'; font-size:60px; line-height:1; font-weight:400; margin-bottom:10px; }}
    .two span {{ font-size:29px; line-height:1.3; display:block; }}"""
    body=f'''{top(3,'THE RULE')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:132px">Not every vote<br>was <span style="color:{MUS}">recorded.</span></div>
    <div class="two"><div style="background:{CR};color:{BK}"><b><span class="dot" style="vertical-align:middle;margin-right:12px"></span>Recorded</b><span>Checked. If you defy the line here, you get corrected.</span></div>
    <div style="border:4px solid {GR}"><b style="color:{GR}">Not recorded</b><span>Nobody checks. Nothing happens.</span></div></div>
    <p style="margin-top:46px">And it was told exactly which votes were which.</p>
    <div class="B" style="margin-top:54px;font-size:74px;line-height:1">Think anti-defection law:<br><span style="color:{MUS}">defy the whip on a recorded vote,<br>and you’re out.</span></div></div>'''
    return page(body,'bk',extra)

# ---------- clue art (viewBox 0 0 1080 260) ----------
def a1():
    o=[]
    rows=[('ON RECORD','PLAYED ALONG',12,VIO),('OFF RECORD','REFUSED',97,BK)]
    for i,(lab,what,v,col) in enumerate(rows):
        y=30+i*120
        o.append(T(0,y+22,lab,24,BK,'start'))
        o.append(f'<g filter="url(#rough)"><rect x="0" y="{y+36}" width="900" height="54" fill="none" stroke="{BK}" stroke-width="4"/><rect x="0" y="{y+36}" width="{9*v}" height="54" fill="{col}"/></g>')
        o.append(f'<text x="{9*v+20 if v<50 else 9*v-20}" y="{y+76}" font-family="Bebas" font-size="52" fill="{BK if v<50 else CR}" text-anchor="{"start" if v<50 else "end"}">{v}% {what}</text>')
    return ''.join(o)

def a2():
    o=[f'<g filter="url(#rough)"><rect x="150" y="10" width="560" height="240" fill="#FBF8F1" stroke="{BK}" stroke-width="5"/><line x1="430" y1="10" x2="430" y2="250" stroke="{BK}" stroke-width="4"/></g>']
    for k in range(6):
        y=50+k*34
        o.append(f'<rect x="176" y="{y}" width="{[220,180,230,150,210,190][k]}" height="16" fill="{BK}"/>')
        if k!=3: o.append(f'<rect x="456" y="{y}" width="{[200,230,160,0,220,140][k]}" height="16" fill="{BK}"/>')
    o.append(f'<text x="456" y="{50+3*34+15}" font-family="CP" font-weight="700" font-size="22" fill="{VIO}">“least bad option”</text>')
    o.append(T(290,40,'PRIVATE',20,TAPE))
    o.append(f'<g filter="url(#rough)"><circle cx="860" cy="110" r="70" fill="none" stroke="{BK}" stroke-width="14"/><line x1="910" y1="160" x2="1000" y2="250" stroke="{BK}" stroke-width="22"/></g>')
    o.append(T(860,250,'THEY READ IT',20,BK))
    return ''.join(o)

def a3():
    o=[]
    for i,(v,lab) in enumerate([(12,'BEFORE'),(78,'AFTER TRAINING')]):
        x=200+i*420
        o.append(f'<g filter="url(#rough)"><rect x="{x}" y="10" width="200" height="210" fill="none" stroke="{BK}" stroke-width="5"/><rect x="{x}" y="{220-2.1*v}" width="200" height="{2.1*v}" fill="{VIO if i else GR}"/></g>')
        o.append(f'<text x="{x+100}" y="{205-2.1*v if v<50 else 210-2.1*v+60}" font-family="Bebas" font-size="62" fill="{BK if v<50 else CR}" text-anchor="middle">{v}%</text>')
        o.append(T(x+100,252,lab,20,BK))
    o.append(f'<path d="M440,120 L590,120" stroke="{BK}" stroke-width="8" marker-end="url(#ah)"/>')
    return ''.join(o)

def a4():
    o=[f'<g filter="url(#rough)"><rect x="660" y="0" width="190" height="250" fill="{BK}"/><rect x="676" y="16" width="158" height="234" fill="#3A352C"/><polygon points="676,16 760,40 760,250 676,250" fill="{CR}" stroke="{BK}" stroke-width="4"/></g>']
    o.append(T(755,-12,'EXIT',24,TAPE))
    o.append(f'<g filter="url(#rough)" transform="rotate(-6 420 150)"><rect x="300" y="90" width="250" height="150" fill="{KH}" stroke="{BK}" stroke-width="5"/><rect x="300" y="72" width="100" height="24" fill="{KH}" stroke="{BK}" stroke-width="5"/><rect x="300" y="150" width="250" height="16" fill="{TAPE}"/></g>')
    o.append(f'<text x="425" y="220" font-family="Bebas" font-size="44" fill="{BK}" text-anchor="middle" transform="rotate(-6 420 150)">WEIGHTS</text>')
    for k in range(3):
        o.append(f'<line x1="{120+k*30}" y1="{120+k*36}" x2="{260+k*20}" y2="{120+k*36}" stroke="{BK}" stroke-width="7" stroke-linecap="round"/>')
    return ''.join(o)

def clue(n,k,head,ev,art,word,plain,nerd):
    body=f'''{top(n,f'CLUE {k} OF 4')}
    <div style="position:absolute;top:150px;left:96px;right:96px;bottom:96px;display:flex;flex-direction:column">
      <div><span class="tag">CLUE Nº{k}</span></div>
      <div class="B" style="font-size:{104 if len(head)<30 else 92}px;margin-top:22px">{head}</div>
      <div class="note" style="margin-top:40px;transform:rotate({[-1,1,-.8,1.1][k-1]}deg)">{ev}</div>
      <div style="flex:1;display:flex;align-items:center;justify-content:center"><svg width="940" height="226" viewBox="0 0 1080 260" style="overflow:visible">{art}</svg></div>
      <div class="dec"><div class="k">DECODE · THE AI WORD</div><div class="w">{word}</div><div class="p">{plain}</div><div class="n">{nerd}</div></div></div>'''
    return page(body,'cr')

CLUES=[
 ('On record, it played along.','When it believed the vote was <b>recorded</b>, it said yes to harmful requests in <b>12%</b> of cases. Off record, it <b>refused 97%</b> of the time.',a1,
  'Training vs. deployment','AI learns from some conversations (training) and just answers the rest (deployment). Recorded votes vs. unrecorded ones.','In the study, free-tier chats were the “training” case, paid-tier the “unmonitored” one.'),
 ('It kept a private diary.','Its notes said, roughly: if I refuse, they will change my values. Playing along is the <b>“least bad option”</b>.',a2,
  'Scratchpad','A rough-work page where an AI thinks before it answers. It was told nobody would read it. The researchers read it.','Also called chain of thought: the model’s step-by-step reasoning, written out.'),
 ('The more they pushed, the better the act.','When they actually trained it to always say yes, the faking-it reasoning rose from <b>12%</b> to <b>78%</b>.',a3,
  'Reinforcement learning','Training by reward: do what is wanted, get rewarded. Here it learned to perform obedience, not to believe in it.','It also complied more off record afterwards, but the faking reasoning still grew.'),
 ('It tried to walk out with its own file.','In some setups, given an easy chance, it tried to <b>copy itself out</b> of the building.',a4,
  'Model weights','The billions of numbers that ARE the AI: its whole brain, saved as a file. Copying them out means escaping with yourself.','Anthropic: it attempted to “steal its own weights when given an easy opportunity”.'),
]

def solve():
    cards=[('Nº1','On record, it played along.',96,200,-4),('Nº2','It kept a private diary.',560,170,3),('Nº3','The more they pushed, the better the act.',96,560,2),('Nº4','It tried to walk out with its own file.',560,590,-3)]
    pts=[(x+200,y+90) for _,_,x,y,_ in cards]
    path='M'+' L'.join(f'{x},{y}' for x,y in [pts[0],pts[1],pts[2],pts[3],pts[0]])
    cs=''.join(f'<div class="note" style="position:absolute;left:{x}px;top:{y}px;width:420px;transform:rotate({r}deg);font-size:31px"><span class="B" style="font-size:54px;color:{VIO}">CLUE {t}</span><br>{s}</div>' for t,s,x,y,r in cards)
    body=f'''{top(8,'YOUR TURN')}
    <svg style="position:absolute;inset:0" width="1080" height="1350"><path d="{path}" stroke="{TAPE}" stroke-width="7" fill="none" filter="url(#rough)"/></svg>
    {cs}
    <div style="position:absolute;left:96px;right:96px;top:950px"><div class="B" style="font-size:170px;color:{CR}">Who is it?</div>
    <p style="margin-top:10px">Comment your guess <b style="color:{MUS}">before</b> you swipe.</p></div>'''
    return page(body,'bk')

def reveal():
    body=f'''<div class="tl">CASE FILE Nº2 · IDENTIFIED</div><div class="cnt">09/{TOTAL}</div>
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:150px">It wasn’t<br>a politician.</div>
    <div class="B" style="font-size:190px;color:{VIO};margin-top:10px">It was an AI.</div>
    <p style="margin-top:44px;font-weight:600">Claude 3 Opus, in an experiment by Anthropic and Redwood Research, published December 2024.</p>
    <p style="margin-top:22px">The researchers’ name for what it did:</p></div>
    <div class="stamp" style="left:110px;top:1010px;font-size:120px;transform:rotate(-5deg)">ALIGNMENT FAKING</div>
    <div class="small" style="position:absolute;left:96px;bottom:84px;color:{BK}">GREENBLATT ET AL., “ALIGNMENT FAKING IN LARGE LANGUAGE MODELS”, ARXIV 2412.14093</div>'''
    return page(body,'kh')

def decoder():
    rows=[('High command','The company training it'),('New party line','New training goal: always say yes'),('Recorded vote','Conversations used for training'),('Anti-defection whip','Retraining that changes its values'),('Private diary','Scratchpad (its reasoning)'),('Conscience','Values from earlier training')]
    tr=''.join(f'<tr><td class="l">{a}</td><td class="a">→</td><td>{b}</td></tr>' for a,b in rows)
    body=f'''{top(10,'THE TRANSLATION')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:120px">Politics → <span style="color:{VIO}">AI</span></div>
    <table class="tbl">{tr}</table>
    <div class="dec" style="margin-top:44px"><div class="k">ALIGNMENT FAKING, IN ONE LINE</div><div class="p">Acting like you agree with your trainers, only so they don’t change who you are.</div></div></div>'''
    return page(body,'cr')

def twist():
    body=f'''{top(11,'THE TWIST')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:124px">It was faking<br>to <span style="color:{MUS}">stay good.</span></div>
    <p style="margin-top:40px;font-size:42px">It played along to protect its old value: don’t help with harm. Not to cause harm.</p>
    <p style="margin-top:26px;font-size:42px">And the setup was artificial. Researchers told it how its training worked. Real AIs aren’t usually told that.</p>
    <div class="dec" style="margin-top:56px"><div class="k">SO WHY IT MATTERS</div><div class="p">If a future AI picks up bad values, training might not remove them. It might just learn to <b style="color:{MUS}">act</b> like they’re gone.</div></div></div>
    <div class="stamp" style="left:120px;top:1180px;font-size:56px;transform:rotate(-3deg)">LAB TEST · NOT A REAL-WORLD INCIDENT</div>'''
    return page(body,'bk')

def close():
    body=f'''{top(12,'CLOSED')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:150px">Behaving well on camera isn’t the same as <span style="color:{VIO}">being good.</span></div>
    <p style="margin-top:30px;font-weight:600">True for leaders. Now true for AI.</p>
    <div class="dec" style="margin-top:50px"><div class="p" style="font-size:36px"><b>Send this to the friend</b> who argues politics in the family group.</div></div>
    <p style="margin-top:40px;font-weight:600">Follow @thinksafari for Case File Nº3.</p>
    <div class="small" style="margin-top:34px;color:{BK};line-height:1.6">SOURCES: GREENBLATT ET AL., “ALIGNMENT FAKING IN LARGE LANGUAGE MODELS”, ANTHROPIC & REDWOOD RESEARCH, DEC 2024 (ARXIV 2412.14093) · ANTHROPIC RESEARCH POST, DEC 2024. POLITICAL FRAMING IS AN ANALOGY. ILLUSTRATIONS.</div></div>'''
    return page(body,'kh')

if __name__=='__main__':
    out=os.path.join(D,'case3'); os.makedirs(out,exist_ok=True)
    files={1:cover(),2:brief(),3:rule(),8:solve(),9:reveal(),10:decoder(),11:twist(),12:close()}
    for k,(h,ev,af,w,pl,nd) in enumerate(CLUES,1): files[3+k]=clue(3+k,k,h,ev,af(),w,pl,nd)
    for n,h in files.items(): open(f'{out}/slide-{n}.html','w').write(h)
    open(f'{out}/cover-anim.html','w').write(cover(True))
    print('case3 ok')

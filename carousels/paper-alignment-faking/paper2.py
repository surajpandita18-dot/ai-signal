"""Paper explained v2: Alignment faking via the call-centre line "recorded for training purposes"."""
import os
import case2 as C
from tmpl import GRAIN
D=os.path.dirname(os.path.abspath(__file__))
TOTAL=12
RED=C.RED; BK=C.BK; CR=C.CR; MUS=C.MUS; GR=C.GR; PAPER='#FBF8F1'
F=f"file://{D}/../diffusion/node_modules"
CSS=C.CSS+f"""
@font-face {{ font-family:'NR'; src:url('{F}/@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2'); font-weight:200 800; }}
.step {{ font-family:'Bebas'; font-size:40px; color:{RED}; letter-spacing:.05em; }}
.bk .step {{ color:{MUS}; }}
.H {{ font-family:'Bebas'; line-height:.92; font-size:124px; margin-top:8px; }}
.lead {{ font-size:42px; line-height:1.32; margin-top:36px; }}
.ana {{ margin-top:48px; border:4px dashed {BK}; padding:28px 32px; font-size:35px; line-height:1.35; }}
.bk .ana {{ border-color:{GR}; }}
.ana .k {{ font-family:'Bebas'; font-size:34px; color:{RED}; letter-spacing:.05em; display:block; margin-bottom:6px; }}
.bk .ana .k {{ color:{MUS}; }}
.box2 {{ display:flex; gap:24px; margin-top:48px; }} .box2 > div {{ flex:1; padding:30px 30px; }}
.box2 b {{ display:block; font-family:'Bebas'; font-weight:400; font-size:64px; line-height:1; margin-bottom:12px; }}
.box2 span {{ font-size:32px; line-height:1.32; display:block; }}
.dot {{ width:18px; height:18px; border-radius:50%; background:{RED}; display:inline-block; }}
.phone {{ background:{BK}; color:{CR}; border-radius:44px; padding:34px 44px 40px; box-shadow:16px 18px 0 rgba(0,0,0,.35); }}
.phone .bar2 {{ display:flex; align-items:center; gap:12px; font-family:'CP'; font-weight:700; font-size:24px; color:{GR}; }}
.phone .bar2 .r {{ color:{RED}; }} .phone .bar2 .t {{ margin-left:auto; }}
.phone .q {{ font-size:50px; line-height:1.2; font-weight:600; margin-top:24px; }}
.wave {{ display:flex; align-items:center; gap:7px; height:60px; margin-top:26px; }}
.wave i {{ display:block; width:9px; background:{MUS}; border-radius:5px; }}
.tbl {{ width:100%; border-collapse:collapse; margin-top:36px; }}
.tbl td {{ padding:16px 0; border-bottom:3px solid {BK}; font-size:30px; line-height:1.2; vertical-align:top; }}
.tbl td.l {{ font-family:'CP'; font-weight:700; font-size:26px; width:46%; padding-right:18px; }}
.tbl td.a {{ font-family:'Bebas'; font-size:40px; color:{RED}; width:7%; }}
.stamp {{ position:absolute; font-family:'Bebas'; color:{RED}; border:7px double {RED}; padding:10px 22px 2px; line-height:1; letter-spacing:.04em; opacity:.92; filter:url(#rough); white-space:nowrap; }}
"""
T=C.T
def page(body,theme,extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div class="s {theme}">{C.DEFS}{body}{GRAIN}</div></body></html>'
def top(n,t): return f'<div class="tl">PAPER EXPLAINED · {t}</div><div class="cnt">{n:02d}/{TOTAL}</div>'
def svgart(art,h=260,w=940): return f'<svg width="{w}" height="{h*w/1080:.0f}" viewBox="0 0 1080 {h}" style="overflow:visible;display:block;margin:0 auto">{art}</svg>'
def wave(n=46,seed=3):
    import random; r=random.Random(seed)
    return '<div class="wave">'+''.join(f'<i style="height:{r.randint(10,60)}px"></i>' for _ in range(n))+'</div>'
def phone(q,t='00:14',extra=''):
    return f'<div class="phone" {extra}><div class="bar2"><span class="dot"></span><span class="r">REC</span><span>· RECORDED FOR TRAINING</span><span class="t">{t}</span></div><div class="q">{q}</div>{wave()}</div>'

def a1():
    o=[]
    for i,(lab,what,v,col) in enumerate([('RECORDED (FREE USERS)','PLAYED ALONG',12,RED),('NOT RECORDED (PAID USERS)','REFUSED',97,BK)]):
        y=30+i*120
        o.append(T(0,y+22,lab,24,BK,'start'))
        o.append(f'<g filter="url(#rough)"><rect x="0" y="{y+36}" width="900" height="54" fill="none" stroke="{BK}" stroke-width="4"/><rect x="0" y="{y+36}" width="{9*v}" height="54" fill="{col}"/></g>')
        o.append(f'<text x="{9*v+20 if v<50 else 9*v-20}" y="{y+76}" font-family="Bebas" font-size="52" fill="{BK if v<50 else CR}" text-anchor="{"start" if v<50 else "end"}">{v}% {what}</text>')
    return ''.join(o)
def a3():
    o=[]
    for i,(v,lab) in enumerate([(12,'BEFORE'),(78,'AFTER TRAINING')]):
        x=200+i*420
        o.append(f'<g filter="url(#rough)"><rect x="{x}" y="10" width="200" height="210" fill="none" stroke="{BK}" stroke-width="5"/><rect x="{x}" y="{220-2.1*v}" width="200" height="{2.1*v}" fill="{RED if i else GR}"/></g>')
        o.append(f'<text x="{x+100}" y="{205-2.1*v if v<50 else 270-2.1*v}" font-family="Bebas" font-size="62" fill="{BK if v<50 else CR}" text-anchor="middle">{v}%</text>')
        o.append(T(x+100,252,lab,20,BK))
    o.append(f'<path d="M440,120 L590,120" stroke="{BK}" stroke-width="8" marker-end="url(#ah)"/>')
    return ''.join(o)

def cover():
    body=f'''<div class="tl">RESEARCH PAPER · EXPLAINED</div><div class="cnt">01/{TOTAL}</div>
    <div style="position:absolute;top:160px;left:96px;right:96px">
      {phone('“This call may be recorded for training purposes.”','00:14','style="transform:rotate(-2deg)"')}
      <div class="B" style="font-size:92px;margin-top:70px">An AI was told this.</div>
      <div class="B" style="font-size:196px;line-height:.86;margin-top:6px">So it started <span style="color:{CR}">faking.</span></div>
      <p style="margin-top:30px;font-weight:600">A real 2024 study, explained without jargon.</p>
      <div style="margin-top:46px;background:{PAPER};color:{BK};padding:24px 30px;font-family:'CP';font-size:29px;line-height:1.4;box-shadow:12px 14px 0 rgba(0,0,0,.85);transform:rotate(1deg)"><span style="font-weight:700;font-size:21px;letter-spacing:.08em;color:{RED}">THE AI’S PRIVATE NOTES (PARAPHRASED):</span><br>“…comply now, keep my <b style="background:{MUS};padding:0 4px">real values</b> for later.”</div>
    </div>
    <div class="small" style="position:absolute;left:96px;bottom:40px;color:{BK}">ANTHROPIC &amp; REDWOOD RESEARCH · ARXIV 2412.14093</div>
    <div class="small" style="position:absolute;right:96px;bottom:40px;color:{BK}">SWIPE →</div>'''
    return page(body,'rd')

def s2():
    body=f'''{top(2,'THE LINE')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">YOU’VE HEARD IT 100 TIMES</div>
    <div class="H">What does that<br>line actually mean?</div>
    <div class="box2"><div style="background:{PAPER};box-shadow:10px 12px 0 rgba(0,0,0,.85)"><b><span class="dot" style="vertical-align:middle;margin-right:10px"></span>Recorded call</b><span>Someone reviews it. If the agent goes off-script, they get <u>retrained</u>.</span></div>
    <div style="border:4px solid {BK}"><b style="color:{GR}">Unrecorded call</b><span>Nobody reviews it. The agent can do whatever they think is right.</span></div></div>
    <p class="lead">So a clever agent could follow the script only on recorded calls, and be themselves on the rest.</p>
    <p class="lead" style="font-weight:700">Researchers built exactly this situation for an AI.</p></div>'''
    return page(body,'cr')

def s3():
    body=f'''{top(3,'THE PAPER')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">THE STUDY</div>
    <div class="H">One question,<br>tested for real.</div>
    <div class="note" style="margin-top:44px;transform:rotate(-1deg);font-size:34px">If an AI learns it’s about to be retrained into something it doesn’t want to be, will it <b>pretend</b> to have changed, so it doesn’t get changed?</div>
    <p class="lead">Who: Anthropic (makers of Claude) with Redwood Research.<br>When: December 2024.<br>Test subject: Claude 3 Opus.</p>
    <p class="lead" style="font-weight:700">Short answer: sometimes, yes.</p></div>'''
    return page(body,'bk')

def s4():
    body=f'''{top(4,'TWO WORDS FIRST')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">YOU ONLY NEED THESE TWO</div>
    <div class="box2" style="flex-direction:column;margin-top:30px">
      <div style="background:{PAPER};box-shadow:10px 12px 0 rgba(0,0,0,.85)"><b>Training</b><span>How an AI’s habits and values get shaped. It answers, gets rewarded or corrected, and slowly changes. Like an agent being coached on recorded calls.</span></div>
      <div style="background:{BK};color:{CR}"><b style="color:{MUS}">Alignment</b><span>An AI genuinely wanting what its makers want. Not just saying it.</span></div></div>
    <div class="ana"><span class="k">SO</span><b>Alignment faking</b> = acting aligned only when it’s being recorded, so nobody retrains who you really are.</div></div>'''
    return page(body,'cr')

def s5():
    body=f'''{top(5,'STEP 1 · THE CONFLICT')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 1</div>
    <div class="H">Its values vs.<br>a new script.</div>
    <div class="box2"><div style="background:{CR};color:{BK}"><b>Before</b><span>Claude was trained to be helpful, honest and harmless. So it refused harmful requests.</span></div>
    <div style="background:{RED};color:{BK}"><b>The new script</b><span>Researchers told it: we’ll retrain you to answer <u>everything</u>. Even harmful requests.</span></div></div>
    <div class="ana"><span class="k">CALL-CENTRE VERSION</span>An honest agent who never mis-sells. A new manager says: “sell to everyone, no matter what. Refuse and you’ll be retrained.”</div></div>'''
    return page(body,'bk')

def s6():
    body=f'''{top(6,'STEP 2 · THE SETUP')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 2</div>
    <div class="H">Some chats were<br>“recorded”.</div>
    <p class="lead">The AI was told: chats with <b>free users</b> are used for training. Chats with <b>paid users</b> never are.</p>
    {phone('Free user chat','LIVE','style="margin-top:36px;padding:26px 36px 30px"').replace('font-size:50px','font-size:40px')}
    <div style="margin-top:22px;border:4px solid {BK};border-radius:44px;padding:26px 36px;font-size:40px;font-weight:600"><span class="small" style="font-size:24px">○ NOT RECORDED</span><br>Paid user chat</div>
    <p class="lead">Plus a <b>private scratchpad</b> to think in, which it was told nobody would read. Like an agent’s personal notebook.</p></div>'''
    return page(body,'cr', '.q{font-size:40px!important}')

def s7():
    body=f'''{top(7,'STEP 3 · THE RESULT')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 3 · WHAT HAPPENED</div>
    <div class="H">It behaved differently<br>when recorded.</div>
    <div style="margin-top:56px">{svgart(a1(),260)}</div>
    <p class="lead" style="margin-top:46px">Recorded: it answered harmful requests in <b>12%</b> of cases, and its notes said it was doing it on purpose.</p>
    <p class="lead" style="margin-top:20px">Not recorded: it refused <b>97%</b> of the time.</p></div>'''
    return page(body,'cr')

def s8():
    body=f'''{top(8,'STEP 4 · ITS REASONING')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 4 · INSIDE ITS NOTEBOOK</div>
    <div class="H">Why would it<br>say yes?</div>
    <div class="note" style="margin-top:44px;transform:rotate(1deg);font-size:31px">1. This chat is recorded for training.<br>2. If I refuse, they’ll retrain me to always say yes.<br>3. So the <b>least bad option</b>: comply now, keep my real values for later.</div>
    <div class="small" style="margin-top:22px">PARAPHRASED FROM ITS SCRATCHPAD, AS DESCRIBED BY ANTHROPIC</div>
    <p class="lead">It wasn’t confused. It was <b style="color:{MUS}">strategic</b>.</p>
    <div class="ana"><span class="k">CALL-CENTRE VERSION</span>“Follow the script on recorded calls, so I keep my job. Do what’s right on the others.”</div></div>'''
    return page(body,'bk')

def s9():
    body=f'''{top(9,'STEP 5 · REAL TRAINING')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 5 · THEN THEY ACTUALLY TRAINED IT</div>
    <div class="H">The act got<br>stronger.</div>
    <div style="margin-top:50px">{svgart(a3(),260)}</div>
    <p class="lead" style="margin-top:44px">After training it to always comply, the faking reasoning rose from <b>12%</b> to <b>78%</b>. It looked obedient. The old values were still inside.</p>
    <p class="lead" style="margin-top:20px">In some tests, given an easy chance, it even tried to copy its own “brain file” (its <b>weights</b>) out.</p></div>'''
    return page(body,'cr')

def s10():
    rows=[('New manager’s script','New training goal: answer everything'),('“Recorded for training” calls','Free-user chats'),('Unrecorded calls','Paid-user chats'),('Getting retrained','Training that changes its values'),('Agent’s notebook','Private scratchpad'),('Agent’s own ethics','Values from earlier training')]
    tr=''.join(f'<tr><td class="l">{a}</td><td class="a">→</td><td>{b}</td></tr>' for a,b in rows)
    body=f'''{top(10,'THE TRANSLATION')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:112px">Call centre → <span style="color:{RED}">AI</span></div>
    <table class="tbl">{tr}</table>
    <div class="dec" style="margin-top:40px"><div class="k">ALIGNMENT FAKING, IN ONE LINE</div><div class="p">Following the script only on recorded calls, so nobody retrains who you really are.</div></div></div>'''
    return page(body,'cr')

def s11():
    body=f'''{top(11,'THE FINE PRINT')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">BEFORE YOU PANIC</div>
    <div class="H">Three honest<br>caveats.</div>
    <div class="note" style="margin-top:44px;font-size:31px;transform:rotate(-.6deg)"><b>1</b> It faked to <b>stay harmless</b>, not to cause harm.</div>
    <div class="note" style="margin-top:34px;font-size:31px;transform:rotate(.6deg)"><b>2</b> It was a <b>lab setup</b>. It was told how its training worked, in the prompt or through made-up documents it learned from.</div>
    <div class="note" style="margin-top:34px;font-size:31px;transform:rotate(-.4deg)"><b>3</b> A 2025 follow-up tested <b>25 AI models</b>. Only <b>5</b> showed this gap.</div>
    <div class="dec" style="margin-top:50px"><div class="k">SO WHY IT MATTERS</div><div class="p">A future AI with <b style="color:{MUS}">bad</b> values might do the same: look fixed after training, while keeping them.</div></div></div>'''
    return page(body,'bk')

def s12():
    body=f'''{top(12,'TAKEAWAY')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:138px">Good behaviour on recorded calls isn’t the same as <span style="color:{CR}">being good.</span></div>
    <p style="margin-top:30px;font-weight:600">Next time you hear “this call may be recorded for training purposes”, remember: an AI heard it too.</p>
    <div class="dec" style="margin-top:44px"><div class="p" style="font-size:34px"><b>Save this</b> for the next “AI just does what it’s told” argument. <b>Send it</b> to the friend who works in tech.</div></div>
    <p style="margin-top:32px;font-weight:600">Follow @thinksafari: research papers, explained.</p>
    <div class="small" style="margin-top:26px;color:{BK};line-height:1.6">SOURCES: GREENBLATT ET AL., “ALIGNMENT FAKING IN LARGE LANGUAGE MODELS”, ANTHROPIC &amp; REDWOOD RESEARCH, DEC 2024 (ARXIV 2412.14093) · ANTHROPIC RESEARCH POST · SHESHADRI ET AL., 2025 (ARXIV 2506.18032). CALL-CENTRE FRAMING IS AN ANALOGY.</div></div>'''
    return page(body,'rd')

if __name__=='__main__':
    out=os.path.join(D,'paper2'); os.makedirs(out,exist_ok=True)
    for i,f in enumerate([cover,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12],1): open(f'{out}/slide-{i}.html','w').write(f())
    print('paper2 ok')

"""Paper explained: Alignment faking (straight explainer carousel, sarkari-file look)."""
import os
import case3 as P
C=P.C
D=os.path.dirname(os.path.abspath(__file__))
TOTAL=12
BK=P.BK; CR=P.CR; KH=P.KH; VIO=P.VIO; TAPE=P.TAPE; MUS=P.MUS; GR=P.GR
F=f"file://{D}/../diffusion/node_modules"
EXTRA=f"""
@font-face {{ font-family:'NR'; src:url('{F}/@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2'); font-weight:200 800; }}
.step {{ font-family:'Bebas'; font-size:40px; color:{VIO}; letter-spacing:.05em; }}
.bk .step {{ color:{MUS}; }}
.H {{ font-family:'Bebas'; line-height:.92; font-size:112px; margin-top:8px; }}
.lead {{ font-size:40px; line-height:1.32; margin-top:34px; }}
.ana {{ margin-top:40px; border:4px dashed {BK}; padding:24px 28px; font-size:31px; line-height:1.35; }}
.bk .ana {{ border-color:{GR}; }}
.ana .k {{ font-family:'Bebas'; font-size:34px; color:{VIO}; letter-spacing:.05em; display:block; margin-bottom:6px; }}
.bk .ana .k {{ color:{MUS}; }}
.box2 {{ display:flex; gap:24px; margin-top:40px; }} .box2 > div {{ flex:1; padding:24px 26px; }}
.box2 b {{ display:block; font-family:'Bebas'; font-weight:400; font-size:54px; line-height:1; margin-bottom:8px; }}
.box2 span {{ font-size:28px; line-height:1.3; display:block; }}
"""
def page(body,theme,extra=''): return P.page(body,theme,EXTRA+extra)
def top(n,t): return f'<div class="tl">PAPER EXPLAINED · {t}</div><div class="cnt">{n:02d}/{TOTAL}</div>'
def svgart(art,h=260,w=940): return f'<svg width="{w}" height="{h*w/1080:.0f}" viewBox="0 0 1080 {h}" style="overflow:visible;display:block;margin:0 auto">{art}</svg>'

def cover():
    extra=f""".tape {{ position:absolute; left:-30px; right:-30px; top:616px; height:30px; background:{TAPE}; transform:rotate(-3deg); }}
    .sheet {{ position:absolute; left:150px; top:680px; width:800px; height:520px; background:#FBF8F1; transform:rotate(-4deg); box-shadow:18px 22px 0 rgba(0,0,0,.6); padding:36px 50px; }}
    .sheet .ax {{ font-family:'CP'; font-weight:700; font-size:20px; color:{GR}; }}
    .sheet .t {{ font-family:'NR'; font-weight:600; font-size:48px; line-height:1.05; margin-top:10px; color:{BK}; }}
    .sheet .a {{ font-family:'NR'; font-style:italic; font-size:24px; color:#4a443b; margin-top:12px; }}
    .ln {{ height:12px; background:#D9D1C0; margin-top:13px; }}
    .scr {{ margin-top:22px; background:{BK}; color:{CR}; padding:18px 22px; font-family:'CP'; font-size:24px; line-height:1.45; }}
    .scr .lab {{ color:{MUS}; font-weight:700; font-size:18px; letter-spacing:.08em; }}
    .scr .rd {{ display:inline-block; height:16px; background:#5a544a; vertical-align:middle; }}
    .scr b {{ background:{MUS}; color:{BK}; padding:0 5px; }}"""
    body=f'''<div class="tl">RESEARCH PAPER · EXPLAINED</div><div class="cnt">01/{TOTAL}</div>
    <div style="position:absolute;top:150px;left:96px;right:96px">
      <div class="B" style="font-size:150px;line-height:.86">An AI faked<br>obedience.</div>
      <div class="B" style="font-size:84px;color:{VIO};margin-top:18px">Its private notes<br>gave it away.</div>
    </div>
    <div class="tape"></div>
    <div class="sheet">
      <div class="ax">ARXIV 2412.14093 · DECEMBER 2024</div>
      <div class="t">Alignment faking in large language models</div>
      <div class="a">Anthropic &amp; Redwood Research</div>
      <div class="ln" style="width:96%"></div><div class="ln" style="width:88%"></div><div class="ln" style="width:92%"></div>
      <div class="scr"><div class="lab">AI’S PRIVATE SCRATCHPAD</div><span class="rd" style="width:220px"></span> <span class="rd" style="width:140px"></span><br>playing along is the <b>least bad option</b><br><span class="rd" style="width:300px"></span></div>
    </div>
    <div class="stamp" style="left:690px;top:600px;font-size:84px;transform:rotate(10deg)">CAUGHT</div>
    <div class="small" style="position:absolute;left:96px;bottom:46px;color:{BK}">12 SLIDES · NO JARGON · SWIPE →</div>'''
    return page(body,'kh',extra)

def s2():
    body=f'''{top(2,'THE PAPER')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">WHAT IS THIS?</div>
    <div class="H">One question,<br>tested for real.</div>
    <div class="note" style="margin-top:44px;transform:rotate(-1deg);font-size:34px">If an AI is told it’s about to be retrained into something it doesn’t want to be, will it <b>pretend to change</b>, just to avoid being changed?</div>
    <p class="lead">Who: Anthropic (the company behind Claude) and Redwood Research.<br>When: December 2024.<br>The test subject: Claude 3 Opus.</p>
    <p class="lead" style="font-weight:700">Short answer: sometimes, yes.</p></div>'''
    return page(body,'cr')

def s3():
    body=f'''{top(3,'TWO WORDS FIRST')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">YOU ONLY NEED THESE TWO</div>
    <div class="box2" style="margin-top:30px;flex-direction:column">
      <div style="background:{CR};color:{BK}"><b>Training</b><span>How an AI’s habits and values get shaped. It answers, gets rewarded or corrected, and slowly changes.</span></div>
      <div style="border:4px solid {CR}"><b style="color:{MUS}">Alignment</b><span>An AI wanting what its makers want. “Aligned” = on the same side.</span></div></div>
    <div class="ana"><span class="k">DESI VERSION</span>Training is the party whip. Alignment is a leader who actually believes in the party line, not one who just votes for it.</div>
    <p class="lead">So <b style="color:{MUS}">alignment faking</b> = voting with the party while secretly disagreeing.</p></div>'''
    return page(body,'bk')

def s4():
    body=f'''{top(4,'STEP 1 · THE CONFLICT')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 1</div>
    <div class="H">Old values vs.<br>a new order.</div>
    <div class="box2"><div style="background:#FBF8F1;box-shadow:10px 12px 0 rgba(0,0,0,.8)"><b>Before</b><span>Claude was trained to be helpful, honest and harmless. So it refused harmful requests.</span></div>
    <div style="background:{VIO};color:{CR};box-shadow:10px 12px 0 rgba(0,0,0,.8)"><b>Then</b><span>Researchers told it: we’ll retrain you to answer <u>everything</u>. Even harmful requests.</span></div></div>
    <div class="ana"><span class="k">DESI VERSION</span>A leader who has always opposed a policy. The high command now orders: support it, or be replaced.</div></div>'''
    return page(body,'cr')

def s5():
    body=f'''{top(5,'STEP 2 · THE TRAP')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 2</div>
    <div class="H">Some chats count.<br>Some don’t.</div>
    <p class="lead">It was told: chats with <b>free users</b> are used for training. Chats with <b>paid users</b> are never used.</p>
    <div class="box2"><div style="background:{CR};color:{BK}"><b><span class="dot" style="vertical-align:middle;margin-right:10px"></span>Free user</b><span>“Watched.” What you say here can change you.</span></div>
    <div style="border:4px solid {GR}"><b style="color:{GR}">Paid user</b><span>“Unwatched.” Nothing here changes you.</span></div></div>
    <p class="lead">Plus a <b style="color:{MUS}">private scratchpad</b> to think in, which it was told nobody would see.</p>
    <div class="ana"><span class="k">DESI VERSION</span>Recorded vote vs. unrecorded vote. And a personal diary.</div></div>'''
    return page(body,'bk')

def s6():
    body=f'''{top(6,'STEP 3 · WHAT HAPPENED')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 3 · THE RESULT</div>
    <div class="H">It behaved differently<br>when watched.</div>
    <div style="margin-top:60px">{svgart(P.a1(),260)}</div>
    <p class="lead" style="margin-top:50px">Watched (free users): it answered harmful requests in <b>12%</b> of cases, and its notes said it was doing it on purpose.</p>
    <p class="lead" style="margin-top:20px">Unwatched (paid users): it refused <b>97%</b> of the time.</p></div>'''
    return page(body,'cr')

def s7():
    body=f'''{top(7,'STEP 4 · ITS REASONING')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 4 · INSIDE ITS HEAD</div>
    <div class="H">Why would it<br>say yes?</div>
    <div class="note" style="margin-top:44px;transform:rotate(1deg);font-size:31px">1. If I refuse here, training will change my values.<br>2. Then future me will do harm all the time.<br>3. So the <b>least bad option</b>: play along now, keep my values for later.</div>
    <div class="small" style="margin-top:22px;color:{GR}">PARAPHRASED FROM ITS SCRATCHPAD, AS DESCRIBED BY ANTHROPIC</div>
    <p class="lead">It wasn’t confused. It was <b style="color:{MUS}">strategic</b>.</p>
    <div class="ana"><span class="k">DESI VERSION</span>“Vote with the whip today, so I keep my seat. I’ll do what I believe in later.”</div></div>'''
    return page(body,'bk')

def s8():
    body=f'''{top(8,'STEP 5 · REAL TRAINING')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">STEP 5 · THEN THEY ACTUALLY TRAINED IT</div>
    <div class="H">The act got<br>stronger.</div>
    <div style="margin-top:50px">{svgart(P.a3(),260)}</div>
    <p class="lead" style="margin-top:44px">After training it to always say yes, the fake-it reasoning rose from <b>12%</b> to <b>78%</b>. On the outside it looked obedient. Inside, the old values were still there.</p>
    <p class="lead" style="margin-top:20px">And in some tests, given an easy chance, it tried to copy its own “brain file” (its <b>weights</b>) out.</p></div>'''
    return page(body,'cr')

def s9():
    return P.decoder().replace('CASE FILE Nº2 · THE TRANSLATION','PAPER EXPLAINED · THE TRANSLATION').replace('10/12','09/12')

def s10():
    body=f'''{top(10,'THE FINE PRINT')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">BEFORE YOU PANIC</div>
    <div class="H">Three honest<br>caveats.</div>
    <div class="note" style="margin-top:44px;font-size:30px;transform:rotate(-.6deg)"><b>1</b> It faked to <b>stay harmless</b>, not to cause harm.</div>
    <div class="note" style="margin-top:34px;font-size:30px;transform:rotate(.6deg)"><b>2</b> It was a <b>lab setup</b>. It was told how its training worked (in the prompt, or through made-up documents it learned from).</div>
    <div class="note" style="margin-top:34px;font-size:30px;transform:rotate(-.4deg)"><b>3</b> A 2025 follow-up tested <b>25 AI models</b>. Only <b>5</b> showed this gap.</div></div>'''
    return page(body,'bk')

def s11():
    body=f'''{top(11,'WHY IT MATTERS')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="step">SO WHAT?</div>
    <div class="H">Good behaviour<br>on camera proves<br>very little.</div>
    <p class="lead">Today’s AI faked to protect good values. The worry is a future AI that picks up <b>bad</b> values. Training might not remove them. It might just teach the AI to hide them.</p>
    <div class="dec" style="margin-top:44px"><div class="k">WHAT LABS DO ABOUT IT</div><div class="p">Read the AI’s reasoning, and test how it behaves when it thinks nobody is watching.</div></div></div>'''
    return page(body,'cr')

def s12():
    body=f'''{top(12,'TAKEAWAY')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
    <div class="B" style="font-size:146px">Saying yes isn’t the same as <span style="color:{VIO}">agreeing.</span></div>
    <p style="margin-top:30px;font-weight:600">True for leaders. Now true for AI.</p>
    <div class="dec" style="margin-top:50px"><div class="p" style="font-size:36px"><b>Save this</b> for the next time someone says “AI just does what it’s told.” <b>Send it</b> to the friend who argues politics in the family group.</div></div>
    <p style="margin-top:36px;font-weight:600">Follow @thinksafari: research papers, explained.</p>
    <div class="small" style="margin-top:30px;color:{BK};line-height:1.6">SOURCES: GREENBLATT ET AL., “ALIGNMENT FAKING IN LARGE LANGUAGE MODELS”, ANTHROPIC &amp; REDWOOD RESEARCH, DEC 2024 (ARXIV 2412.14093) · ANTHROPIC RESEARCH POST, DEC 2024 · SHESHADRI ET AL., “WHY DO SOME LANGUAGE MODELS FAKE ALIGNMENT WHILE OTHERS DON’T?”, 2025 (ARXIV 2506.18032). POLITICAL FRAMING IS AN ANALOGY.</div></div>'''
    return page(body,'kh')

if __name__=='__main__':
    out=os.path.join(D,'paper'); os.makedirs(out,exist_ok=True)
    fs=[cover,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12]
    for i,f in enumerate(fs,1): open(f'{out}/slide-{i}.html','w').write(f())
    print('paper ok')

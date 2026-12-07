"""AI Words Part 3: the buzzwords."""
from part2 import *
import random, os
TOTAL=13
arrow=lambda x1,y1,x2,y2,c=INK,w=4,m='ah': f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c}" stroke-width="{w}" fill="none" marker-end="url(#{m})"/>'

def art_agent():
    o=[card(20,60,270,170,-3,PAPER,['Book the cheapest','Goa flight, Friday'],'YOUR TASK')]
    o.append(arrow(295,150,370,200))
    cx,cy,R=650,230,170
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="12 9"/>')
    o.append(f'<svg x="{cx-70}" y="{cy-80}" width="140" height="160" viewBox="0 0 700 800">{P1.face(False)}</svg>')
    nodes=[('PLAN',cx,cy-R,SAND),('USE A TOOL',cx+R,cy,SAF),('CHECK',cx,cy+R,LBLUE),('REPEAT',cx-R,cy,CREAM)]
    for t,x,y,f in nodes:
        w=len(t)*16+40
        o.append(f'<g filter="url(#cut)"><rect x="{x-w/2}" y="{y-28}" width="{w}" height="56" fill="{f}" {SW}/></g>'+T(x,y+8,t,20,700,INK,'middle',3))
    o.append(T(cx+R+20,cy+70,'browser · code · email',19,600,G,'start',1))
    return ''.join(o)

def art_agi():
    steps=[('calculator',SAND),('chess bot',LBLUE),('ChatGPT',SAF),('???',OX)]
    o=[]
    for i,(t,f) in enumerate(steps):
        x=60+i*250; h=70+i*60; y=380-h
        o.append(f'<g filter="url(#cut)">{poly([(x,380),(x,y),(x+200,y-10),(x+200,380)],f)}</g>'+tex([(x,380),(x,y),(x+200,y-10),(x+200,380)],'hatch'))
        o.append(T(x+100,410,t,26,600,INK,'middle',fam='Newsreader'))
    o.append(f'<line x1="1000" y1="20" x2="1000" y2="400" stroke="{OX}" stroke-width="5" stroke-dasharray="14 10"/>')
    o.append(T(990,40,'AGI?',30,800,OX,'end',3)+T(990,72,'nobody agrees where',18,700,G,'end',2)+T(990,96,'the finish line is',18,700,G,'end',2))
    return ''.join(o)

def art_mcp():
    o=[T(250,30,'BEFORE: A NEW CABLE FOR EVERY TOOL',18,700,G,'middle',2),T(800,30,'MCP: ONE STANDARD PLUG',18,700,OX,'middle',2)]
    r=random.Random(5)
    o.append(f'<g filter="url(#cut)">{poly([(60,170),(200,170),(200,300),(60,300)],OX)}</g>'+T(130,245,'AI APP',22,700,PAPER,'middle',2))
    tools=['EMAIL','CALENDAR','FILES','CODE']
    for i,t in enumerate(tools):
        y=80+i*95
        c1=(r.randint(220,330),r.randint(40,440))
        o.append(f'<path d="M200,{200+i*25} C{c1[0]},{c1[1]} {r.randint(250,380)},{r.randint(40,440)} 400,{y+20}" stroke="{[SAF,LBLUE,SAND,INK][i]}" stroke-width="5" fill="none"/>')
        o.append(f'<rect x="400" y="{y}" width="40" height="40" fill="{[SAF,LBLUE,SAND,CREAM][i]}" stroke="{INK}" stroke-width="3" transform="rotate({r.randint(-30,30)} 420 {y+20})"/>')
    o.append(f'<line x1="520" y1="40" x2="520" y2="440" stroke="{INK}" stroke-width="2" opacity=".25"/>')
    o.append(f'<g filter="url(#cut)">{poly([(570,170),(710,170),(710,300),(570,300)],OX)}</g>'+T(640,245,'AI APP',22,700,PAPER,'middle',2))
    for i,t in enumerate(tools):
        y=90+i*95
        o.append(f'<path d="M710,235 C780,235 790,{y+25} 850,{y+25}" stroke="{INK}" stroke-width="4" fill="none"/>')
        o.append(f'<rect x="850" y="{y+8}" width="24" height="34" rx="6" fill="{SAF}" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<g filter="url(#cut)"><rect x="884" y="{y}" width="150" height="50" fill="{PAPER}" stroke="{INK}" stroke-width="3"/></g>'+T(959,y+33,t,18,700,INK,'middle',2))
    return ''.join(o)

def art_open():
    o=[T(250,30,'CLOSED',22,700,G,'middle',4),T(800,30,'OPEN WEIGHTS',22,700,OX,'middle',4)]
    o.append(f'<g filter="url(#cut)">{poly([(110,80),(390,80),(390,360),(110,360)],LBLUE)}</g>'+tex([(110,80),(390,80),(390,360),(110,360)],'hatch'))
    o.append(f'<circle cx="250" cy="220" r="60" fill="{SAND}" {SW}/><rect x="235" y="160" width="30" height="120" fill="{INK}" transform="rotate(35 250 220)"/>')
    o.append(T(250,410,'use it only through their app',22,500,INK,'middle',fam='Newsreader'))
    o.append(f'<g filter="url(#cut)">{poly([(620,170),(780,110),(980,170),(980,360),(620,360)],SAND)}</g>')
    o.append(f'<g filter="url(#cut)" transform="rotate(-6 800 150)"><rect x="700" y="60" width="200" height="150" fill="{PAPER}" {SW}/></g>'+T(800,130,'model file',26,600,INK,'middle',fam='Newsreader')+T(800,170,'⬇ download',22,700,OX,'middle',2))
    o.append(T(800,410,'run it on your own machine',22,500,INK,'middle',fam='Newsreader'))
    return ''.join(o)

def art_gpu():
    o=[f'<svg x="60" y="40" width="250" height="286" viewBox="0 0 700 800">{P1.face(False)}</svg>']
    o.append(T(185,370,'1 professor:',26,700,INK,'middle')+T(185,405,'one hard sum at a time',22,400,G,'middle'))
    r=random.Random(3)
    for i in range(12):
        for j in range(7):
            x=420+i*50; y=40+j*46
            f=r.choice([SAF,SAND,LBLUE,CREAM,SAF])
            o.append(f'<rect x="{x}" y="{y}" width="38" height="36" fill="{f}" stroke="{INK}" stroke-width="2.5"/>'+T(x+19,y+26,'+',22,700,INK,'middle'))
    o.append(T(715,405,'A GPU: thousands of small sums at once',26,700,INK,'middle'))
    return ''.join(o)

def art_bench():
    o=[f'<g filter="url(#cut)" transform="rotate(-3 300 230)"><rect x="140" y="40" width="330" height="390" fill="{PAPER}" {SW}/></g>']
    o.append(T(170,90,'AI BOARD EXAM',20,700,G,'start',3))
    for i in range(7): o.append(f'<line x1="170" y1="{130+i*36}" x2="{430-(i%3)*40}" y2="{130+i*36}" stroke="{INK}" stroke-width="3" opacity=".35"/>')
    o.append(f'<g transform="rotate(-12 380 360)"><circle cx="380" cy="360" r="62" fill="none" stroke="{OX}" stroke-width="7"/>'+T(380,375,'92%',38,800,OX,'middle')+'</g>')
    o.append(f'<g filter="url(#cut)">{poly([(640,250),(980,230),(1010,430),(620,440)],SAND)}</g>'+tex([(640,250),(980,230),(1010,430),(620,440)],'hatch')+T(815,350,'TRAINING DATA',22,700,INK,'middle',3))
    o.append(f'<g transform="rotate(8 760 200)"><rect x="700" y="130" width="140" height="160" fill="{PAPER}" {SW}/>'+''.join(f'<line x1="715" y1="{160+k*24}" x2="820" y2="{160+k*24}" stroke="{INK}" stroke-width="3" opacity=".35"/>' for k in range(4))+'</g>')
    o.append(f'<path d="M690,180 C600,140 540,150 480,170" stroke="{OX}" stroke-width="4" fill="none" stroke-dasharray="9 7" marker-end="url(#ah)"/>'+T(600,120,'LEAKED',20,700,OX,'middle',3))
    return ''.join(o)

def art_reason():
    o=[card(40,60,420,180,-2,PAPER,['17 × 24 = 398'],'FAST MODEL · ANSWERS AT ONCE'),T(380,205,'✗',60,700,OX,'middle')]
    o.append(card(520,40,520,330,2,PAPER,['17 × 24','= 17 × 20 + 17 × 4','= 340 + 68','= 408'],'REASONING MODEL · ROUGH WORK FIRST',OX))
    o.append(T(960,330,'✓',60,700,BLUE,'middle'))
    o.append(ill('SLOWER, BUT CHECKS ITS STEPS · ILLUSTRATION'))
    return ''.join(o)

def art_align():
    o=[f'<g filter="url(#cut)">{poly([(60,330),(120,280),(300,280),(360,250),(420,250),(330,330),(250,360),(110,360)],SAF)}</g>'+tex([(60,330),(120,280),(300,280),(360,250),(420,250),(330,330),(250,360),(110,360)])]
    o.append(f'<path d="M200,270 C170,200 260,170 230,110 C210,70 280,40 300,20" stroke="{LBLUE}" stroke-width="8" fill="none" opacity=".8"/>')
    o.append(card(380,20,300,110,-3,PAPER,['“Make me rich.”'],'YOUR WISH'))
    o.append(card(470,180,270,140,2,PAPER,['Robs a bank.'],'LITERAL GENIE',OX)+T(715,300,'✗',50,700,OX,'middle'))
    o.append(card(770,180,280,170,-2,PAPER,['Helps you grow','your savings.'],'ALIGNED GENIE',BLUE)+T(1020,330,'✓',50,700,BLUE,'middle'))
    o.append(ill('WHAT YOU MEANT, NOT WHAT YOU SAID'))
    return ''.join(o)

def art_distill():
    o=[f'<g filter="url(#cut)">{block(60,40,1.6,SAND,OX,CREAM,"TEACHER · HUGE, SLOW")}</g>']
    for i,t in enumerate(['answers','reasoning','confidence']):
        o.append(card(440,40+i*80,190,64,[-4,2,-1][i],PAPER,[],t.upper()))
    o.append(arrow(650,230,760,230,INK,5))
    o.append(f'<g filter="url(#cut)">{block(800,170,.8,SAF,BLUE,CREAM,"STUDENT · SMALL, FAST")}</g>')
    return ''.join(o)

def art_vibe():
    o=[card(30,40,380,150,-3,PAPER,['“Make me a budget app.','Cosy vibes.”'],'YOU SAY')]
    o.append(arrow(420,120,500,150))
    o.append(f'<rect x="520" y="20" width="200" height="380" rx="30" fill="{INK}" {SW}/><rect x="535" y="55" width="170" height="310" rx="8" fill="{SAF}"/>')
    o.append(f'<rect x="555" y="90" width="130" height="60" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>'+T(620,128,'₹ 12,400',20,700,INK,'middle'))
    for i in range(3): o.append(f'<rect x="555" y="{170+i*50}" width="{130-i*25}" height="32" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>')
    o.append(f'<g filter="url(#cut)" transform="rotate(4 900 230)"><rect x="770" y="80" width="270" height="300" fill="#2B2720" {SW}/></g>')
    r=random.Random(2)
    for i in range(9): o.append(f'<rect x="{790+r.randint(0,30)}" y="{105+i*29}" width="{r.randint(80,200)}" height="12" fill="{r.choice([SAF,LBLUE,SAND])}" opacity=".7"/>')
    o.append(f'<g transform="rotate(-10 905 230)"><rect x="790" y="200" width="230" height="56" fill="{OX}" stroke="{INK}" stroke-width="3"/>'+T(905,236,'NEVER READ',22,800,PAPER,'middle',3)+'</g>')
    o.append(T(905,420,'the code',20,700,G,'middle',3))
    return ''.join(o)

TERMS=[
 ('Agent', art_agent, 'an intern who plans, uses tools, checks, and keeps going till it’s done.',
  'Not just answers: actions. It can open a browser, write code or send an email, then check if it worked.',
  'An LLM running in a loop with tools (tool use / function calling): pick an action, read the result, decide the next step.'),
 ('AGI', art_agi, 'one AI that could do most thinking jobs a person can, in any field.',
  'It doesn’t exist yet, and experts don’t even agree on the finish line. Treat every “AGI next year” headline with care.',
  'Artificial General Intelligence. No agreed definition. OpenAI’s Charter (2018): “highly autonomous systems that outperform humans at most economically valuable work.”'),
 ('MCP', art_mcp, 'USB-C for AI. One standard plug instead of a different cable for every tool.',
  'It lets an AI app connect to your email, calendar or files without custom wiring for each one.',
  'Model Context Protocol: an open standard released by Anthropic in Nov 2024; OpenAI adopted it in March 2025. Servers expose tools and data, any client can use them.'),
 ('Open weights', art_open, 'a chef giving you the dish to cook at home, but not the farm it came from.',
  'The trained model file is public. Download it and run it on your own computer, no app needed.',
  'Weights are released; training data and code often aren’t, so “open weights” isn’t fully open source. E.g. Meta’s Llama; DeepSeek-R1 (MIT licence, Jan 2025).'),
 ('GPU', art_gpu, 'one maths professor vs a thousand kids each doing one small sum at the same time.',
  'Chips that do thousands of small sums at once. AI is mostly small sums, so GPUs are the shovels of the AI gold rush.',
  'Built for video-game graphics, great at parallel matrix maths. AlexNet, the 2012 deep-learning breakthrough, trained on two NVIDIA GTX 580 GPUs.'),
 ('Benchmark', art_bench, 'a board exam for AI models. Same paper, so you can compare scores.',
  'Useful, but a model can “see the paper” before the exam if test questions leak into its training data.',
  'E.g. MMLU (Hendrycks et al., 2020): ~16,000 multiple-choice questions across 57 subjects. Leakage (“contamination”) inflates scores.'),
 ('Reasoning model', art_reason, 'a student allowed to use rough paper before writing the answer.',
  'It works through the problem step by step before replying. Slower, but much better at maths, code and logic.',
  'Trained, largely with reinforcement learning, to write long chains of thought first. OpenAI o1 (Sep 2024), DeepSeek-R1 (Jan 2025).'),
 ('Alignment', art_align, 'teaching a genie to grant what you meant, not what you said.',
  'Making AI do what people actually want, and stay safe, even in situations nobody planned for.',
  'Covers RLHF, Constitutional AI (Anthropic, 2022), red-teaming and interpretability. The hard part: stating goals precisely.'),
 ('Distillation', art_distill, 'a topper’s notes, condensed so a junior can learn in a week what took them a year.',
  'A big “teacher” model trains a small “student” to copy its answers. Most of the smarts, a fraction of the size.',
  'The student learns from the teacher’s outputs and probabilities (Hinton, Vinyals & Dean, 2015). DeepSeek released small models distilled from R1.'),
 ('Vibe coding', art_vibe, 'telling a builder “make it cosy”, then checking the house, never the bricks.',
  'Building apps by describing what you want and accepting the AI’s code without reading it. Great for prototypes, risky for real money.',
  'Coined by Andrej Karpathy on X in Feb 2025. Named Collins Dictionary’s Word of the Year 2025.'),
]

BINGO=['TOKEN','LLM','PROMPT','GPT','AGENT','PARAMETERS','EMBEDDINGS','RAG','MCP','AGI','VECTOR DB','CONTEXT WINDOW','FREE','TEMPERATURE','OPEN WEIGHTS',
 'HALLUCINATION','FINE-TUNING','RLHF','GPU','BENCHMARK','NEURAL NETWORK','REASONING MODEL','ALIGNMENT','DISTILLATION','VIBE CODING']
STAMP={'AGENT','AGI','MCP','HALLUCINATION','VIBE CODING','FREE','RAG'}
def cover(anim):
    cells=[]; r=random.Random(11)
    for i,w in enumerate(BINGO):
        row,col=divmod(i,5); x=115+col*170; y=455+row*148
        fill = [CREAM,SAND,CREAM,LBLUE,CREAM,SAF][r.randint(0,5)] if w!='FREE' else OX
        lab = {'HALLUCINATION':'HALLUCI-<br>NATION','TEMPERATURE':'TEMPERA-<br>TURE','DISTILLATION':'DISTILL-<br>ATION','PARAMETERS':'PARA-<br>METERS','EMBEDDINGS':'EMBED-<br>DINGS','BENCHMARK':'BENCH-<br>MARK','ALIGNMENT':'ALIGN-<br>MENT','FINE-TUNING':'FINE-<br>TUNING'}.get(w, w.replace(' ','<br>')) if w!='FREE' else 'FREE<br><small>nod &amp; smile</small>'
        st = f'left:{x}px;top:{y}px;background:{fill};animation-delay:{.2+((row+col)*.12):.2f}s'
        stamp = f'<div class="stp" style="animation-delay:{2.2+len(cells)*.05+r.random()*.6:.2f}s;transform:rotate({r.randint(-25,25)}deg)"></div>' if w in STAMP else ''
        cells.append(f'<div class="cell{" fr" if w=="FREE" else ""}" style="{st}"><span>{lab}</span>{stamp}</div>')
    extra=f"""
    .h1c {{ position:absolute; top:150px; left:96px; right:96px; font-weight:600; font-size:104px; line-height:1; letter-spacing:-.025em; color:#F3EDE0; text-shadow:7px 6px 0 rgba(158,43,37,.85); }}
    .h1c .q {{ color:var(--saffron); }}
    .h2c {{ position:absolute; top:282px; left:96px; right:96px; font-style:italic; font-size:40px; line-height:1.2; color:#CFC6B4; }}
    .cell {{ position:absolute; width:162px; height:140px; border:4px solid {INK}; display:flex; align-items:center; justify-content:center; text-align:center;
            font-family:'Inter'; font-weight:700; font-size:19px; letter-spacing:.08em; line-height:1.25; color:{INK}; box-shadow:6px 8px 0 rgba(0,0,0,.45); overflow:visible; }}
    .cell.fr {{ color:{PAPER}; font-size:24px; }} .cell small {{ font-family:'Newsreader'; font-style:italic; font-weight:400; font-size:20px; letter-spacing:0; }}
    .stp {{ position:absolute; inset:14px; border-radius:50%; background:rgba(158,43,37,.55); mix-blend-mode:multiply; border:4px solid rgba(110,25,20,.7); }}
    .fr .stp {{ background:rgba(227,155,45,.6); mix-blend-mode:normal; border-color:rgba(227,155,45,.9); opacity:.75; }}
    .foot {{ position:absolute; left:96px; right:96px; top:1215px; display:flex; justify-content:space-between; }}
    .foot .label {{ color:#CFC6B4; }} .sw {{ font-family:'Inter'; font-weight:700; font-size:26px; letter-spacing:.16em; color:var(--saffron); }}
    """
    if anim: extra+="""
    @keyframes flip { from { opacity:0; transform: perspective(600px) rotateY(90deg) scale(.8); } to { opacity:1; transform:none; } }
    .cell { animation: flip .55s cubic-bezier(.2,.9,.25,1.2) both; }
    @keyframes stamp { 0% { opacity:0; scale:2.2; } 60% { opacity:1; scale:.92; } 100% { opacity:1; scale:1; } }
    .stp { animation: stamp .35s cubic-bezier(.2,.9,.3,1) both; }
    @keyframes tin { from { opacity:0; transform: translateY(40px) } to { opacity:1; transform:none } }
    .h1c { animation: tin .7s ease-out 1.4s both; } .h2c { animation: tin .7s ease-out 1.9s both; } .foot { animation: tin .7s ease-out 4.4s both; }
    """
    body=f'''{shards(377, True)}<div class="top label" style="color:#CFC6B4">AI Words · Part 3 of 3</div><div class="count">01/{TOTAL}</div>
    <div class="h1c">AI meeting <span class="q">bingo.</span></div>
    <div class="h2c">Count the words you hear this week. By the end of this, you can explain every single one.</div>
    {''.join(cells)}
    <div class="foot"><div class="label">The buzzwords · two views each</div><div class="sw">SWIPE →</div></div>'''
    return P1.page(body,'dark',extra)

CHEAT=[('Agent','an AI that takes actions'),('AGI','human-level, any field (not yet)'),('MCP','USB-C for AI tools'),('Open weights','download the model'),
 ('GPU','thousands of sums at once'),('Benchmark','a board exam for AI'),('Reasoning model','rough work before answering'),('Alignment','what you meant, safely'),
 ('Distillation','big teacher, small student'),('Vibe coding','build by describing')]
def cheat():
    rows=''.join(f'<div class="cr"><span class="cn">{i:02d}</span><b>{t}</b><span class="cd">{d}</span></div>' for i,(t,d) in enumerate(CHEAT,1))
    extra=""".cs { position:absolute; top:150px; left:96px; right:96px; }
    .cr { display:flex; align-items:baseline; gap:22px; padding:19px 0; border-bottom:1.5px solid rgba(243,237,224,.16); font-size:36px; }
    .cn { font-family:'Inter'; font-weight:700; font-size:22px; color:var(--saffron); width:36px; }
    .cr b { font-weight:600; min-width:340px; } .cd { font-style:italic; color:#CFC6B4; font-size:32px; }"""
    body=f'''{shards(313, True)}<div class="top label">Cheat sheet · Part 3</div><div class="count">12/{TOTAL}</div>
    <div class="cs"><h2 style="margin-bottom:30px">Screenshot <span class="acc">this.</span></h2>{rows}</div>'''
    return P1.page(body,'dark',extra)

def close():
    extra=""".cl { position:absolute; top:150px; left:96px; right:96px; }
    .nx { font-family:'Inter'; font-size:27px; line-height:1.55; color:var(--muted); margin-top:44px; } .nx b { color:var(--ink); }"""
    body=f'''{shards(399)}<div class="top label">AI Words · Part 3 of 3</div><div class="count">13/{TOTAL}</div>
    <div class="cl"><h1>30 words later, you’re the one <span class="acc">people ask.</span></h1>
    <div class="box" style="margin-top:56px"><p><b>Send this</b> to the friend who says “agentic” in every meeting. <b>Save it</b> before your next one.</p></div>
    <div class="nx"><b>MISSED A PART?</b><br>Part 1 · the basics &nbsp;·&nbsp; Part 2 · the deep end<br>Both are on the profile.</div>
    <p style="margin-top:50px">Follow <b>@thinksafari</b>.</p></div>
    <svg style="position:absolute;left:740px;top:960px" width="320" height="366" viewBox="0 0 700 800">{P1.face(False)}</svg>'''
    return P1.page(body,'light',extra)

if __name__=='__main__':
    out=os.path.join(D,'p3'); os.makedirs(out,exist_ok=True)
    files={1:cover(False),12:cheat(),13:close()}
    for k,(nm,af,im,pl,nd) in enumerate(TERMS,1):
        files[k+1]=term_slide(k,k+1,TOTAL,3,nm,im,af(),pl,nd,dark=k in (3,6,9))
    for n,h in files.items(): open(f'{out}/slide-{n}.html','w').write(h)
    open(f'{out}/cover-anim.html','w').write(cover(True))
    print('p3 ok')

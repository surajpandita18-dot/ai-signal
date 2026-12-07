"""AI Words Part 2: the deep end."""
from tmpl import *
import random, math, os
TOTAL=13
G='#6B6355'
def T(x,y,t,fs=24,w=400,fill=INK,anchor='start',ls=0,fam='Inter',style=''):
    return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" font-family="{fam}" {style}>{t}</text>'
def ill(t): return f'<text class="ill" x="540" y="494" text-anchor="middle">{t}</text>'

def art_emb():
    o=[]
    for x in range(60,1040,70): o.append(f'<line x1="{x}" y1="10" x2="{x}" y2="450" stroke="{INK}" stroke-width="1" opacity=".08"/>')
    for y in range(20,460,70): o.append(f'<line x1="40" y1="{y}" x2="1040" y2="{y}" stroke="{INK}" stroke-width="1" opacity=".08"/>')
    groups=[(SAF,[(90,60),(330,30),(360,170),(110,200)],[('mango',150,90),('apple',250,70),('banana',200,150)]),
            (LBLUE,[(600,40),(960,60),(930,210),(620,190)],[('doctor',660,95),('nurse',780,80),('surgeon',830,160)]),
            (SAND,[(120,270),(470,250),(500,430),(100,420)],[('king',170,320),('queen',380,310),('man',190,400),('woman',400,390)])]
    for f,pts,ws in groups:
        o.append(f'<g filter="url(#cut)">{poly(pts,f)}</g>'+tex(pts))
        for w,x,y in ws: o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>'+T(x+16,y+8,w,26,600))
    o.append(f'<line x1="190" y1="400" x2="170" y2="330" stroke="{OX}" stroke-width="5" marker-end="url(#ah)"/><line x1="400" y1="390" x2="380" y2="320" stroke="{OX}" stroke-width="5" marker-end="url(#ah)"/>')
    o.append(f'<circle cx="880" cy="380" r="9" fill="{OX}"/>'+T(896,388,'pizza',26,600,OX)+T(880,430,'far from everything above',19,600,G,'middle',2))
    o.append(ill('ILLUSTRATION · REAL MAPS HAVE HUNDREDS OF DIMENSIONS'))
    return ''.join(o)

def art_vdb():
    o=[]
    o.append(f'<g filter="url(#cut)" transform="rotate(-4 170 120)"><rect x="40" y="60" width="270" height="110" fill="{PAPER}" {SW}/></g>'+T(62,105,'YOU SEARCH',18,700,G,ls=3)+T(62,145,'“cheap flights”',32,600,fam='Newsreader'))
    o.append(f'<path d="M310,130 C380,130 380,150 430,150" stroke="{INK}" stroke-width="4" fill="none" marker-end="url(#ah)"/>')
    r=random.Random(8); cols=[SAF,LBLUE,SAND,OX]
    for s,yy in enumerate([60,210,360]):
        o.append(f'<rect x="440" y="{yy+110}" width="600" height="14" fill="{INK}"/>')
        x=450
        while x<1020:
            w=r.randint(26,40); h=r.randint(70,108); c=cols[s] if r.random()<.7 else r.choice(cols)
            hi = s==0 and x in range(450,620)
            o.append(f'<rect x="{x}" y="{yy+110-h}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="{6 if hi else 3}"/>')
            if r.random()<.4: o.append(f'<rect x="{x}" y="{yy+110-h}" width="{w}" height="{h}" fill="url(#hatch)"/>')
            x+=w+4
    o.append(T(1040,60,'TRAVEL SHELF',18,700,G,'end',3)+T(1040,210,'FOOD',18,700,G,'end',3)+T(1040,360,'MONEY',18,700,G,'end',3))
    o.append(f'<g filter="url(#cut)" transform="rotate(3 210 330)"><rect x="40" y="250" width="350" height="150" fill="{SAF}" {SW}/></g>'+T(62,292,'IT FINDS',18,700,INK,ls=3)+T(62,335,'“budget air tickets”',29,600,fam='Newsreader')+T(62,378,'“low-cost airfare”',29,600,fam='Newsreader'))
    o.append(ill('SHELVED BY MEANING, NOT BY TITLE · ILLUSTRATION'))
    return ''.join(o)

def card(x,y,w,h,rot,fill,lines,head=None,hc=G):
    s=f'<g filter="url(#cut)" transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {SW}/>'
    yy=y+40
    if head: s+=T(x+18,yy,head,17,700,hc,ls=3); yy+=40
    for l in lines: s+=T(x+18,yy,l,26,500,INK,fam='Newsreader'); yy+=34
    return s+'</g>'
def art_rag():
    o=[card(20,90,230,190,-3,PAPER,['What’s our','leave policy?'],'1 · YOU ASK')]
    o.append(f'<path d="M255,190 L300,190" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    # library
    o.append(f'<g filter="url(#cut)">{poly([(310,110),(410,60),(510,110),(510,280),(310,280)],LBLUE)}</g>'+tex([(310,110),(410,60),(510,110),(510,280),(310,280)],'hatch'))
    for i in range(5): o.append(f'<rect x="{328+i*36}" y="140" width="22" height="120" fill="{[SAF,SAND,OX,CREAM,SAF][i]}" stroke="{INK}" stroke-width="3"/>')
    o.append(T(410,320,'2 · SEARCH',17,700,G,'middle',3))
    o.append(f'<path d="M515,190 L560,190" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    for i,rt in enumerate([-8,0,7]):
        o.append(f'<g filter="url(#cut)" transform="rotate({rt} {640} 200)"><rect x="575" y="{100}" width="130" height="170" fill="{PAPER}" {SW}/>'+''.join(f'<line x1="592" y1="{130+j*22}" x2="{688-(j%3)*18}" y2="{130+j*22}" stroke="{INK}" stroke-width="3" opacity=".45"/>' for j in range(6))+'</g>')
    o.append(f'<rect x="592" y="196" width="96" height="16" fill="{SAF}" opacity=".8"/>')
    o.append(T(640,320,'3 · FETCH PAGES',17,700,G,'middle',3))
    o.append(f'<path d="M715,190 L760,190" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(card(770,90,290,190,3,SAF,['18 days a year.','Source: policy.pdf,','page 4.'],'4 · IT ANSWERS',INK))
    o.append(T(540,410,'= an open-book exam',40,500,OX,'middle',fam='Newsreader',style='font-style="italic"'))
    return ''.join(o)

def art_ctx():
    o=[f'<g filter="url(#cut)">{poly([(330,280),(1000,280),(1060,420),(270,420)],SAND)}</g>'+tex([(330,280),(1000,280),(1060,420),(270,420)],'hatch')]
    o.append(f'<rect x="300" y="420" width="30" height="70" fill="{INK}"/><rect x="1000" y="420" width="30" height="70" fill="{INK}"/>')
    for i in range(6):
        x=390+i*105; rt=[-4,3,-2,5,-3,2][i]
        o.append(f'<g filter="url(#cut)" transform="rotate({rt} {x+45} 230)"><rect x="{x}" y="150" width="90" height="150" fill="{PAPER if i<5 else SAF}" {SW}/>'+T(x+45,232,f'msg {i+4}',20,700,INK,'middle')+'</g>')
    for i,(x,y,rt,op) in enumerate([(70,70,-35,.45),(170,190,-20,.7)]):
        o.append(f'<g transform="rotate({rt} {x+45} {y+75})" opacity="{op}"><rect x="{x}" y="{y}" width="90" height="150" fill="{PAPER}" {SW}/>'+T(x+45,y+82,f'msg {i+1}',20,700,INK,'middle')+'</g>')
    o.append(f'<path d="M260,330 C200,330 170,300 150,260" stroke="{OX}" stroke-width="4" fill="none" stroke-dasharray="9 7" marker-end="url(#ah)"/>')
    o.append(T(40,450,'FELL OFF = FORGOTTEN',18,700,OX,'start',2)+T(665,110,'THE DESK = WHAT IT CAN SEE RIGHT NOW',18,700,G,'middle',3))
    return ''.join(o)

def bars(x0,title,vals,hl):
    o=[T(x0,86,title,19,700,G,ls=3)]
    for i,(w,p) in enumerate(vals):
        y=106+i*80; L=int(10+p*300)
        o.append(T(x0,y+38,w,28,600 if i==0 else 400))
        o.append(f'<polygon points="{x0+120},{y} {x0+120+L},{y} {x0+135+L},{y+50} {x0+135},{y+50}" fill="{hl if i==0 else SAND}" {SW}/>'+T(x0+150+L,y+36,f'{int(p*100)}%',24,400,G))
    return ''.join(o)
def art_temp():
    o=[T(540,30,'“The sky is ___”',30,500,INK,'middle',fam='Newsreader')]
    o.append(bars(40,'LOW TEMPERATURE',[('blue',.86),('clear',.09),('falling',.04),('jealous',.01)],LBLUE))
    o.append(bars(560,'HIGH TEMPERATURE',[('blue',.40),('clear',.25),('falling',.20),('jealous',.15)],OX))
    o.append(ill('SAME MODEL, SAME PROMPT · ILLUSTRATION'));o[0]=T(540,34,'“The sky is ___”',32,500,INK,'middle',fam='Newsreader')
    return ''.join(o).replace('y="40"','y="78"',2) if False else ''.join(o)

def art_hall():
    face=P1.face(False)
    o=[f'<svg x="40" y="20" width="330" height="377" viewBox="0 0 700 800">{face}</svg>']
    o.append(f'<g filter="url(#cut)">{poly([(400,60),(1040,40),(1050,300),(560,320),(470,380),(490,310),(400,300)],PAPER)}</g>')
    o.append(T(440,120,'“Sure! Read <tspan font-style="italic">The Silent Orbit</tspan>',32,500,fam='Newsreader')+T(440,170,'by A. Sharma, 1962. Chapter 4',32,500,fam='Newsreader')+T(440,220,'explains it perfectly.”',32,500,fam='Newsreader'))
    o.append(f'<g transform="rotate(-9 800 300)"><rect x="640" y="250" width="330" height="80" fill="none" stroke="{OX}" stroke-width="7"/>'+T(805,305,'DOESN’T EXIST',34,800,OX,'middle',4)+'</g>')
    o.append(ill('CONFIDENT. FLUENT. FAKE. · ILLUSTRATION'))
    return ''.join(o)

def block(x,y,s,top,side,front,label):
    pts=lambda L:[(x+a*s,y+b*s) for a,b in L]
    return (poly(pts([(0,40),(100,0),(200,40),(100,80)]),top)+poly(pts([(0,40),(100,80),(100,220),(0,180)]),front)+poly(pts([(100,80),(200,40),(200,180),(100,220)]),side)
            +tex(pts([(100,80),(200,40),(200,180),(100,220)]))+T(x+100*s,y+260*s,label,18,700,G,'middle',3))
def art_ft():
    o=[f'<g filter="url(#cut)">{block(60,60,1.35,SAND,LBLUE,CREAM,"GENERAL MODEL")}</g>']
    o.append(T(470,60,'+',70,300,INK,'middle'))
    for i in range(4): o.append(card(380+i*14,100+i*14,180,120,[-6,-2,3,6][i],PAPER,['ticket reply','in our tone'] if i==3 else []))
    o.append(T(470,330,'500 EXAMPLES',18,700,G,'middle',3))
    o.append(f'<path d="M600,200 L680,200" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#cut)">{block(720,60,1.35,SAF,OX,CREAM,"SPECIALIST")}</g>')
    o.append(ill('SAME BRAIN, EXTRA TRAINING FOR ONE JOB'))
    return ''.join(o)

def art_rlhf():
    o=[card(30,40,250,150,-3,PAPER,['Answer A','clear, kind'],'A'), card(30,230,250,150,3,PAPER,['Answer B','rude, rambling'],'B')]
    o.append(f'<svg x="330" y="90" width="190" height="217" viewBox="0 0 700 800">{P1.face(False)}</svg>')
    o.append(T(425,345,'A &gt; B',40,700,OX,'middle',fam='Newsreader'))
    o.append(T(425,382,'HUMANS RANK',17,700,G,'middle',3))
    o.append(f'<path d="M540,200 L600,200" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#cut)">{poly([(615,120),(800,120),(830,200),(800,280),(615,280)],SAF)}</g>'+T(715,195,'REWARD',20,700,INK,'middle',3)+T(715,225,'MODEL',20,700,INK,'middle',3))
    o.append(f'<path d="M835,200 L880,200" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#cut)">{poly([(890,130),(1050,130),(1050,270),(890,270)],OX)}</g>'+T(970,210,'LLM',34,700,PAPER,'middle',3))
    o.append(f'<path d="M970,280 C970,400 520,420 450,420" stroke="{OX}" stroke-width="4" fill="none" stroke-dasharray="9 7" marker-end="url(#ah)"/>'+T(760,450,'MORE ANSWERS LIKE A',18,700,OX,'middle',3))
    return ''.join(o)

def art_quant():
    o=[]; N=10; cell=26
    for p,(lv,lab,mem) in enumerate([(64,'16-BIT','100% memory'),(6,'8-BIT','~50%'),(3,'4-BIT','~25%')]):
        x0=60+p*340; y0=40
        for i in range(N):
            for j in range(N):
                d=math.hypot(i-4.5,j-4.5)/6.4; t=min(1,d); t=round(t*(lv-1))/(lv-1)
                c1=(0xE3,0x9B,0x2D); c2=(0x2E,0x4A,0x62); col='#%02x%02x%02x'%tuple(int(a+(b-a)*t) for a,b in zip(c1,c2))
                o.append(f'<rect x="{x0+i*cell}" y="{y0+j*cell}" width="{cell}" height="{cell}" fill="{col}"/>')
        o.append(f'<rect x="{x0}" y="{y0}" width="{N*cell}" height="{N*cell}" fill="none" {SW} filter="url(#cut)"/>')
        o.append(T(x0+N*cell/2,y0+N*cell+50,lab,26,700,INK,'middle',3)+T(x0+N*cell/2,y0+N*cell+88,mem,24,400,G,'middle'))
    o.append(ill('FEWER SHADES PER NUMBER · ILLUSTRATION'))
    return ''.join(o)

def art_moe():
    o=[card(20,150,200,110,-3,PAPER,['“Paris”'],'A WORD')]
    o.append(f'<path d="M225,205 L300,205" stroke="{INK}" stroke-width="4" marker-end="url(#ah)"/>')
    o.append(f'<g filter="url(#cut)">{poly([(310,205),(400,115),(490,205),(400,295)],SAND)}</g>'+tex([(310,205),(400,115),(490,205),(400,295)])+T(400,212,'ROUTER',20,700,INK,'middle',3))
    on={1,6}
    for k in range(8):
        r,c=divmod(k,4); x=600+c*115; y=60+r*190
        o.append(f'<path d="M490,205 L{x},{y+60}" stroke="{SAF if k in on else INK}" stroke-width="{6 if k in on else 2}" opacity="{1 if k in on else .25}" {"marker-end=\"url(#ahs)\"" if k in on else ""}/>')
    for k in range(8):
        r,c=divmod(k,4); x=600+c*115; y=60+r*190
        o.append(f'<g filter="url(#cut)" opacity="{1 if k in on else .45}">{poly([(x,y),(x+95,y),(x+95,y+120),(x,y+120)],SAF if k in on else CREAM)}</g>'+T(x+47,y+70,f'E{k+1}',28,700,INK,'middle'))
    o.append(T(830,470,'8 EXPERTS · 2 WAKE UP PER WORD',18,700,G,'middle',3))
    return ''.join(o)

TERMS=[
 ('Embeddings', art_emb, 'every word has a home address on a giant map. Similar meanings live on the same street.',
  'AI turns words into coordinates. “Doctor” lives near “nurse”, far from “pizza”. That’s how it gets meaning, not just spelling.',
  'An embedding is a long list of numbers (often hundreds to thousands). Word2vec (Mikolov et al., 2013): king − man + woman lands nearest to queen.'),
 ('Vector database', art_vdb, 'a library that shelves books by meaning, not by title.',
  'Search “cheap flights” and it also finds “budget air tickets”, with zero words in common.',
  'Stores embeddings and finds nearest neighbours fast, using approximate search (e.g. HNSW). Examples: pgvector, Pinecone, FAISS.'),
 ('RAG', art_rag, 'an open-book exam. Before answering, the AI looks up the right pages.',
  'Ask about your company’s leave policy: it fetches the policy first, then answers from it. Far less making things up.',
  'Retrieval-Augmented Generation (Lewis et al., 2020): embed the question, fetch the closest chunks from a vector DB, paste them into the prompt.'),
 ('Context window', art_ctx, 'the AI’s desk. Only what fits on the desk exists for it right now.',
  'In a very long chat, early messages fall off the desk. That’s why it “forgets” what you said at the start.',
  'The max tokens a model can see at once: prompt + chat history + its own reply. Google’s Gemini 1.5 offered up to 1 million tokens in 2024.'),
 ('Temperature', art_temp, 'a creativity dial. Low: the safe word every time. High: surprising picks.',
  'Keep it low for facts and maths. Turn it up for poems and brainstorming.',
  'Divides the scores before they become probabilities. Near 0 ≈ always the top token; higher flattens the odds so rarer tokens get picked.'),
 ('Hallucination', art_hall, 'a student who never learned to say “I don’t know”, so they bluff. Confidently.',
  'A fluent, confident answer that is simply false: a fake book, a fake quote, a fake court case.',
  'It predicts plausible text, not checked facts. In 2023 a US court fined lawyers $5,000 for citing ChatGPT-invented cases (Mata v. Avianca).'),
 ('Fine-tuning', art_ft, 'a general doctor doing a specialisation. Same brain, extra training for one job.',
  'Take a ready model and train it a little more on your examples, so it answers in your format and tone.',
  'Continue training on a small labelled dataset. LoRA (Hu et al., 2021) trains small add-on matrices instead of all the weights, so it’s far cheaper.'),
 ('RLHF', art_rlhf, 'a dog trainer with treats. Good answer: treat. Bad answer: no treat.',
  'People rank the AI’s answers, and it learns to give the kind people prefer. It’s a big reason chatbots sound polite.',
  'Reinforcement Learning from Human Feedback: train a reward model on human rankings, then tune the LLM to score high. InstructGPT (Ouyang et al., 2022).'),
 ('Quantization', art_quant, 'saving a photo as a smaller JPEG. A little detail lost, way lighter.',
  'It shrinks a model so it can run on a laptop or phone, usually with only a small drop in quality.',
  'Store each weight in fewer bits: 16-bit → 8-bit or 4-bit. A 4-bit copy needs roughly a quarter of the memory of 16-bit.'),
 ('Mixture of experts', art_moe, 'a hospital full of specialists. Each patient sees only the two who fit.',
  'One giant model split into expert parts. For each word only a few wake up. Big brain, smaller bill.',
  'A router sends each token to a few expert sub-networks. Mixtral 8x7B uses 2 of its 8 experts per token (Mistral AI, 2023).'),
]

def portrait(x,y,lab,swap,crown,hair,anim_i=None):
    f=P1.face(False)
    if swap: f=f.replace(OX,'#TMP').replace(BLUE,OX).replace('#TMP',BLUE)
    extra=''
    if hair: extra+=f'<polygon points="140,260 170,140 560,110 610,320 620,780 470,780 480,520 230,520 210,780 100,780" fill="{INK}"/>'
    top=''
    if crown: top=f'<polygon points="200,170 220,20 290,110 350,0 410,110 480,20 520,170" fill="{SAF}" {SW}/>'
    st = f' style="animation-delay:{.5+anim_i*.25:.2f}s"' if anim_i is not None else ''
    return f'''<div class="pc"{st} data-k="{lab}" style2="" >
      <div class="pcard" style="left:{x}px;top:{y}px;transform:rotate({[-4,3,2,-3][anim_i or 0]}deg)">
      <svg width="150" height="171" viewBox="0 0 700 800">{extra}{f}{top}</svg><div class="pl">{lab}</div></div></div>'''

def cover(anim):
    cards=[(150,480,'KING',False,True,False),(660,520,'QUEEN',True,True,True),(120,890,'MAN',False,False,False),(630,930,'WOMAN',True,False,True)]
    cen=[(x+100,y+120) for x,y,*_ in cards]
    arrows=[(2,0,BLUE,'→ royal'),(3,1,BLUE,'→ royal'),(2,3,SAF,'→ female'),(0,1,SAF,'→ female')]
    asv=[]
    for i,(a,b,c,l) in enumerate(arrows):
        (x1,y1),(x2,y2)=cen[a],cen[b]
        asv.append(f'<path class="ar" style="animation-delay:{2.0+i*.22:.2f}s" pathLength="1" d="M{x1},{y1} L{x2},{y2}" stroke="{c}" stroke-width="7" stroke-dasharray="1" fill="none"/>')
        asv.append(f'<text class="al" style="animation-delay:{2.3+i*.22:.2f}s" x="{(x1+x2)/2+ (24 if c==BLUE else 0)}" y="{(y1+y2)/2+(8 if c==BLUE else -22)}" font-family="Inter" font-weight="700" font-size="24" letter-spacing="3" fill="{c if c==SAF else LBLUE}" text-anchor="{"start" if c==BLUE else "middle"}">{l.upper()}</text>')
    r=random.Random(3); stars=''.join(f'<circle class="st" style="animation-delay:{r.uniform(0,1.2):.2f}s" cx="{r.randint(40,1040)}" cy="{r.randint(470,1180)}" r="{r.choice([2,2,3,4])}" fill="#CFC6B4" fill-opacity="{r.choice([.2,.35,.5])}"/>' for _ in range(70))
    grid=''.join(f'<line x1="{x}" y1="460" x2="{x}" y2="1190" stroke="#F3EDE0" stroke-width="1" opacity=".07"/>' for x in range(60,1080,80))+''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#F3EDE0" stroke-width="1" opacity=".07"/>' for y in range(480,1200,80))
    pcs=''.join(portrait(x,y,l,s,c,h,i) for i,(x,y,l,s,c,h) in enumerate(cards))
    extra=f"""
    .h1c {{ position:absolute; top:150px; left:96px; right:96px; font-weight:600; font-size:100px; line-height:1.02; letter-spacing:-.02em; color:#F3EDE0; text-shadow:7px 6px 0 rgba(158,43,37,.85); }}
    .h1c .q {{ color:var(--saffron); }}
    .h2c {{ position:absolute; top:368px; left:96px; right:96px; font-style:italic; font-size:40px; line-height:1.2; color:#CFC6B4; }}
    .pc {{ position:absolute; left:0; top:0; width:1080px; height:1350px; }}
    .pcard {{ position:absolute; width:200px; padding:18px 25px 12px; background:{PAPER}; border:5px solid {INK}; box-shadow:9px 12px 0 rgba(0,0,0,.45); }}
    .pl {{ font-family:'Inter'; font-weight:700; font-size:22px; letter-spacing:.22em; text-align:center; color:{INK}; margin-top:4px; }}
    .foot {{ position:absolute; left:96px; right:96px; top:1200px; display:flex; justify-content:space-between; }}
    .foot .label {{ color:#CFC6B4; }} .sw {{ font-family:'Inter'; font-weight:700; font-size:26px; letter-spacing:.16em; color:var(--saffron); }}
    """
    if anim: extra+="""
    @keyframes pin { from { opacity:0; transform: translateY(-120px) rotate(14deg) scale(1.15); } 70% {opacity:1} to { opacity:1; transform:none; } }
    .pc { animation: pin .9s cubic-bezier(.2,.9,.25,1.15) both; }
    @keyframes draw { from { stroke-dashoffset:1 } to { stroke-dashoffset:0 } }
    .ar { stroke-dashoffset:1; animation: draw .6s ease-out both; }
    @keyframes fade { from { opacity:0 } to { opacity:1 } }
    .al { animation: fade .4s both; } .st { animation: fade .6s both; }
    @keyframes tin { from { opacity:0; transform: translateY(40px) } to { opacity:1; transform:none } }
    .w1 { display:inline-block; animation: tin .45s cubic-bezier(.2,.8,.2,1) both; }
    .h2c { animation: tin .7s ease-out 4.6s both; } .foot { animation: tin .7s ease-out 5.1s both; }
    """
    words=['King','−','Man','+','Woman','=','<span class="q">Queen.</span>']
    h1=''.join(f'<span class="w1" style="animation-delay:{3.1+i*.2:.2f}s">{w}</span>'+(' ' if i!=2 else '<br>') for i,w in enumerate(words))
    body=f'''<svg style="position:absolute;inset:0" width="1080" height="1350">{grid}{stars}{''.join(asv)}</svg>
    {pcs}
    <div class="top label" style="color:#CFC6B4">AI Words · Part 2 of 3</div><div class="count">01/{TOTAL}</div>
    <div class="h1c">{h1}</div>
    <div class="h2c">That’s real AI maths. 10 words that explain how ChatGPT actually thinks.</div>
    <div class="foot"><div class="label">The deep end · two views each</div><div class="sw">SWIPE →</div></div>'''
    return P1.page(body,'dark',extra)

CHEAT=[('Embeddings','words as map coordinates'),('Vector DB','search by meaning'),('RAG','open-book answers'),('Context window','the desk it can see'),
 ('Temperature','the creativity dial'),('Hallucination','a confident bluff'),('Fine-tuning','a specialisation course'),('RLHF','learning from human rankings'),
 ('Quantization','a smaller JPEG of the model'),('Mixture of experts','only the right specialists wake up')]
def cheat():
    rows=''.join(f'<div class="cr"><span class="cn">{i:02d}</span><b>{t}</b><span class="cd">{d}</span></div>' for i,(t,d) in enumerate(CHEAT,1))
    extra=""".cs { position:absolute; top:150px; left:96px; right:96px; }
    .cr { display:flex; align-items:baseline; gap:22px; padding:19px 0; border-bottom:1.5px solid rgba(243,237,224,.16); font-size:36px; }
    .cn { font-family:'Inter'; font-weight:700; font-size:22px; color:var(--saffron); width:36px; }
    .cr b { font-weight:600; min-width:340px; } .cd { font-style:italic; color:#CFC6B4; font-size:32px; }"""
    body=f'''{shards(213, True)}<div class="top label">Cheat sheet · Part 2</div><div class="count">12/{TOTAL}</div>
    <div class="cs"><h2 style="margin-bottom:30px">Screenshot <span class="acc">this.</span></h2>{rows}</div>'''
    return P1.page(body,'dark',extra)

def close():
    extra=""".cl { position:absolute; top:150px; left:96px; right:96px; }
    .nx { font-family:'Inter'; font-size:27px; line-height:1.55; color:var(--muted); margin-top:44px; } .nx b { color:var(--ink); }"""
    body=f'''{shards(299)}<div class="top label">AI Words · Part 2 of 3</div><div class="count">13/{TOTAL}</div>
    <div class="cl"><h1>You just learned what engineers <span class="acc">charge to explain.</span></h1>
    <div class="box" style="margin-top:56px"><p><b>Send this</b> to the friend building “an AI startup”. <b>Save it</b> for your next AI meeting.</p></div>
    <div class="nx"><b>PART 3 · THE BUZZWORDS</b><br>agents · AGI · MCP · open weights · reasoning models · vibe coding …</div>
    <p style="margin-top:50px">Follow <b>@thinksafari</b> so Part 3 finds you.</p></div>
    <svg style="position:absolute;left:740px;top:960px" width="320" height="366" viewBox="0 0 700 800">{P1.face(False)}</svg>'''
    return P1.page(body,'light',extra)

if __name__=='__main__':
    out=os.path.join(D,'p2'); os.makedirs(out,exist_ok=True)
    files={1:cover(False),12:cheat(),13:close()}
    for k,(nm,af,im,pl,nd) in enumerate(TERMS,1):
        files[k+1]=term_slide(k,k+1,TOTAL,2,nm,im,af(),pl,nd,dark=k in (3,6,9))
    for n,h in files.items(): open(f'{out}/slide-{n}.html','w').write(h)
    open(f'{out}/cover-anim.html','w').write(cover(True))
    print('p2 ok')

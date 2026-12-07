#!/usr/bin/env python3
"""AI Words, Part 1: cubist two-view glossary carousel for @thinksafari."""
import os, sys, random
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'diffusion'))
from build import CSS as BASE, GRAIN

INK='#1B1A17'; CREAM='#EFE3C8'; PAPER='#F6F1E7'; SAND='#D9C49C'; SAF='#E39B2D'; OX='#9E2B25'; BLUE='#2E4A62'; LBLUE='#8FA7B8'
SW=f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
TOTAL=14

CSS = BASE + f"""
.top {{ position:absolute; top:96px; left:96px; }}
.term {{ position:absolute; top:150px; left:96px; right:96px; font-weight:600; font-size:132px; line-height:1; letter-spacing:-.025em;
        text-shadow: 6px 5px 0 rgba(227,155,45,.45); }}
.dark .term {{ text-shadow: 6px 5px 0 rgba(158,43,37,.8); }}
.num {{ font-family:'Inter'; font-weight:700; font-size:30px; letter-spacing:.1em; color:var(--ox); vertical-align:top; margin-left:18px; position:relative; top:14px; }}
.dark .num {{ color:var(--saffron); }}
.art {{ position:absolute; top:330px; left:0; }}
.views {{ position:absolute; top:850px; left:96px; right:96px; display:flex; flex-direction:column; gap:30px; }}
.tag {{ display:inline-block; font-family:'Inter'; font-weight:700; font-size:20px; letter-spacing:.2em; padding:7px 14px 6px; border-radius:3px; margin-bottom:12px; }}
.tp {{ background:var(--ox); color:{PAPER}; }} .dark .tp {{ background:var(--saffron); color:{INK}; }}
.tn {{ background:{BLUE}; color:{PAPER}; }} .dark .tn {{ background:{LBLUE}; color:{INK}; }}
.plain {{ font-size:40px; line-height:1.27; }}
.nerd {{ font-family:'Inter'; font-size:25px; line-height:1.5; color:#4A453C; border-left:6px solid {BLUE}; padding-left:22px; }}
.dark .nerd {{ color:#C9C0AE; border-left-color:{LBLUE}; }}
.dots {{ position:absolute; bottom:52px; left:0; right:0; display:flex; justify-content:center; gap:14px; }}
.dots i {{ width:16px; height:16px; transform:rotate(45deg); border:2.5px solid var(--muted); display:block; }}
.dots i.on {{ background:var(--ox); border-color:var(--ox); }}
.dark .dots i.on {{ background:var(--saffron); border-color:var(--saffron); }}
.dark .ill {{ fill:#A59C8A; }}
.ill {{ font-family:'Inter'; font-weight:600; font-size:19px; letter-spacing:.16em; fill:{'#6B6355'}; }}
svg text:not([font-family]) {{ font-family:'Inter'; }}
"""

def poly(pts, fill, extra=''):
    return f'<polygon points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="{fill}" {SW} {extra}/>'

def shards(seed, dark=False):
    r = random.Random(seed); out=[]
    cols = [BLUE, OX, SAF] if not dark else [BLUE, OX, '#3A352C']
    for i in range(5):
        cx, cy = r.randint(-100,1180), r.randint(-100,1450); n=r.randint(3,5); R=r.randint(260,520)
        pts=[]; a0=r.random()*6.28
        for k in range(n):
            a=a0+k*6.283/n+r.uniform(-.4,.4); rr=R*r.uniform(.6,1.1)
            import math; pts.append((int(cx+rr*math.cos(a)), int(cy+rr*math.sin(a))))
        op = .055 if not dark else .22
        out.append(f'<polygon points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="{cols[i%3]}" opacity="{op}"/>')
    # facet hairlines
    for i in range(3):
        x1,y1,x2,y2=r.randint(-50,1130),-20,r.randint(-50,1130),1370
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK if not dark else PAPER}" stroke-width="1.5" opacity=".08"/>')
    return f'<svg style="position:absolute;inset:0" width="1080" height="1350">{"".join(out)}</svg>'

def dots(k):
    return '<div class="dots">' + ''.join(f'<i class="{"on" if i==k else ""}"></i>' for i in range(1,11)) + '</div>'

# ---------- cubist face (viewBox 700x800) ----------
FACETS = [
  ('bg1', BLUE, [(60,200),(330,40),(420,380),(120,520)], 'opacity=".55" stroke="none"'),
  ('bg2', SAF,  [(400,120),(690,250),(580,640),(380,520)], 'opacity=".38" stroke="none"'),
  ('neck', BLUE, [(300,690),(470,690),(485,800),(285,800)], ''),
  ('front', CREAM, [(200,250),(350,150),(355,700),(250,690),(185,560),(170,400)], ''),
  ('prof', OX, [(350,150),(470,170),(560,230),(570,330),(560,470),(580,540),(540,560),(560,600),(510,640),(500,700),(355,700)], ''),
  ('cheek', SAND, [(205,450),(300,425),(330,560),(240,600)], ''),
  ('shade', BLUE, [(360,410),(470,430),(495,640),(360,690)], 'opacity=".9"'),
  ('nose', SAF, [(552,292),(652,455),(560,482)], ''),
  ('hair', INK, [(150,300),(170,150),(290,60),(430,50),(545,115),(565,232),(470,170),(350,152),(250,210),(205,330)], ''),
  ('pmouth', CREAM, [(538,556),(590,562),(545,584)], ''),
  ('lips', OX, [(252,568),(332,562),(300,592)], ''),
]
def face(anim=False):
    out=[]
    r=random.Random(5)
    for i,(nm,fill,pts,ex) in enumerate(FACETS):
        cls=''
        if anim:
            dx,dy,rt=r.choice([-1,1])*r.randint(60,180), r.choice([-1,1])*r.randint(60,160), r.randint(-25,25)
            import re; mo=re.search(r'opacity="([.\d]+)"',ex); o=mo.group(1) if mo else '1'
            cls=f'class="fx" style="--o:{o};--dx:{dx}px;--dy:{dy}px;--r:{rt}deg;animation-delay:{.25+i*.13:.2f}s"'
        out.append(f'<polygon {cls} points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="{fill}" {SW} {ex}/>')
    det = f'''
      <g {'class="fx2" style="animation-delay:1.9s"' if anim else ''}>
      <path d="M212,335 Q272,288 336,335 Q272,382 212,335Z" fill="{PAPER}" {SW}/>
      <circle cx="274" cy="335" r="23" fill="{INK}"/><circle cx="282" cy="327" r="7" fill="{SAF}"/>
      <path d="M470,302 L548,280 L522,326 Z" fill="{PAPER}" {SW}/><circle cx="518" cy="300" r="10" fill="{INK}"/>
      <path d="M210,296 L322,280" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
      <path d="M470,268 L566,250" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
      <path d="M338,360 L302,482 L344,494" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      </g>'''
    return ''.join(out)+det

# ---------- art pieces (1080 x 500) ----------
def cat(x,y,s,fill,alt):
    return f'''<g transform="translate({x},{y}) scale({s})">
    <polygon points="-48,-30 -40,-92 -6,-46" fill="{alt}" {SW}/><polygon points="48,-30 40,-92 6,-46" fill="{fill}" {SW}/>
    <polygon points="-62,-30 0,-56 62,-30 56,34 0,66 -56,34" fill="{fill}" {SW}/>
    <polygon points="0,-56 62,-30 56,34 0,66" fill="{alt}" {SW} opacity=".9"/>
    <path d="M-40,-4 Q-24,-18 -8,-4 Q-24,10 -40,-4Z" fill="{PAPER}" {SW}/><circle cx="-24" cy="-4" r="6" fill="{INK}"/>
    <path d="M14,-10 L44,-2 L18,10Z" fill="{PAPER}" {SW}/>
    <polygon points="-8,18 8,18 0,30" fill="{INK}"/></g>'''

def art_ai():
    rings=[('AI',SAND,540,250,490,235),('MACHINE LEARNING',LBLUE,610,268,385,180),('DEEP LEARNING',SAF,680,286,270,125),('LLMs',OX,760,300,140,64)]
    import math; out=[]
    for k,(lab,fill,cx,cy,rx,ry) in enumerate(rings):
        r=random.Random(k+3); pts=[]
        for i in range(10):
            a=i*6.283/10+.2; j=r.uniform(.93,1.04); pts.append((int(cx+rx*j*math.cos(a)),int(cy+ry*j*math.sin(a))))
        out.append(poly(pts,fill))
    labs=[('AI',540,66,INK,36),('MACHINE LEARNING',610,136,INK,24),('DEEP LEARNING',680,204,INK,24),('LLMs',760,310,PAPER,28)]
    for t,x,y,c,fs in labs: out.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{fs}" font-weight="700" letter-spacing="3" fill="{c}">{t}</text>')
    out.append(f'<text class="ill" x="540" y="496" text-anchor="middle">EVERY LLM IS AI. NOT ALL AI IS AN LLM.</text>')
    return out

def art_ml():
    out=[f'<g transform="rotate(-6 250 240)"><rect x="110" y="60" width="290" height="360" fill="{PAPER}" {SW}/>']
    rules=['IF whiskers','AND pointy ears','AND not a fox','AND not a toy','AND not a tiger','AND ... ?']
    for i,t in enumerate(rules): out.append(f'<text x="138" y="{122+i*50}" font-size="25" fill="{INK}" font-family="Inter">{t}</text>')
    out.append(f'</g><path d="M120,90 L400,420 M400,90 L120,420" stroke="{OX}" stroke-width="14" stroke-linecap="round"/>')
    out.append(f'<text class="ill" x="255" y="482" text-anchor="middle">OLD WAY: WRITE RULES</text>')
    cards=[(560,150,-8,SAND,SAF),(620,175,4,LBLUE,BLUE),(680,200,-3,CREAM,SAND),(740,225,7,SAF,OX)]
    for x,y,rt,f,a in cards:
        out.append(f'<g transform="rotate({rt} {x+90} {y+110})"><rect x="{x}" y="{y}" width="180" height="210" fill="{PAPER}" {SW}/>{cat(x+90,y+115,.95,f,a)}</g>')
    out.append(f'<text class="ill" x="760" y="482" text-anchor="middle">ML WAY: SHOW 10,000 EXAMPLES</text>')
    return out

def art_nn():
    r=random.Random(9); layers=[3,5,5,2]; xs=[300,480,660,840]; out=[]
    pos=[[ (x, 250+(i-(n-1)/2)*84) for i in range(n)] for x,n in zip(xs,layers)]
    for a,b in zip(pos,pos[1:]):
        for p in a:
            for q in b:
                w=r.choice([1,1.5,2,3,5,7]); c=r.choice([INK,INK,OX,BLUE])
                out.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{c}" stroke-width="{w}" opacity=".7"/>')
    fills=[SAND,LBLUE,SAF,OX]
    for L,col in enumerate(pos):
        for (x,y) in col:
            out.append(f'<circle cx="{x}" cy="{y}" r="26" fill="{fills[L]}" {SW}/><path d="M{x-18},{y+18} L{x+18},{y-18} A26,26 0 0,1 {x+18},{y+18}Z" fill="{INK}" opacity=".18"/>')
    out.append(f'<g transform="rotate(-5 150 250)"><rect x="70" y="170" width="160" height="170" fill="{PAPER}" {SW}/>{cat(150,262,.8,SAF,OX)}</g>')
    out.append(f'<text x="880" y="225" font-size="30" font-weight="700" fill="{INK}">cat 94%</text><text x="880" y="310" font-size="30" fill="#6B6355">dog 6%</text>')
    out.append(f'<text class="ill" x="540" y="490" text-anchor="middle">EVERY LINE IS A DIAL · ILLUSTRATION</text>')
    return out

def art_train():
    import math; out=[]; cx,cy=740,245
    for k,(rr,f) in enumerate([(215,CREAM),(170,OX),(125,SAND),(80,BLUE),(36,SAF)]):
        pts=[(int(cx+rr*math.cos(i*6.283/14+k*.2)),int(cy+rr*math.sin(i*6.283/14+k*.2))) for i in range(14)]
        out.append(poly(pts,f))
    hits=[(1000,70),(905,405),(560,330),(800,180),(744,247)]
    out.append(f'<path d="M{" L".join(f"{x},{y}" for x,y in hits)}" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 9"/>')
    for i,(x,y) in enumerate(hits,1):
        out.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{PAPER if i<5 else SAF}" {SW}/><text x="{x}" y="{y+8}" text-anchor="middle" font-size="22" font-weight="700" fill="{INK}">{i}</text>')
    steps=[('1','GUESS'),('2','SEE HOW WRONG'),('3','NUDGE THE DIALS')]
    for i,(n,t) in enumerate(steps):
        y=95+i*105
        out.append(f'<rect x="96" y="{y-42}" width="350" height="70" fill="{PAPER if i!=2 else SAF}" {SW}/><text x="120" y="{y+4}" font-size="25" font-weight="700" letter-spacing="2" fill="{INK}">{n} · {t}</text>')
    out.append(f'<text x="96" y="420" font-size="40" font-weight="700" fill="{OX}">↻ × billions</text>')
    return out

def art_params():
    r=random.Random(4); out=[]; import math
    cols=[CREAM,CREAM,CREAM,SAND,SAF,OX,LBLUE]
    for row in range(5):
        for c in range(14):
            x=130+c*63; y=50+row*72; a=r.uniform(-2.4,2.4); f=r.choice(cols)
            out.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{f}" {SW}/><line x1="{x}" y1="{y}" x2="{x+20*math.sin(a):.1f}" y2="{y-20*math.cos(a):.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    out.append(f'<text x="540" y="445" text-anchor="middle" font-size="34" font-weight="700" fill="{INK}">GPT-3 had <tspan fill="{OX}">175,000,000,000</tspan> of these</text>')
    out.append(f'<text class="ill" x="540" y="490" text-anchor="middle">70 SHOWN · BROWN ET AL., 2020</text>')
    return out

def art_model():
    out=[f'<rect x="180" y="20" width="250" height="450" rx="36" fill="{INK}" {SW}/><rect x="198" y="62" width="214" height="366" rx="10" fill="{PAPER}"/>']
    out.append(f'<rect x="214" y="86" width="150" height="40" rx="18" fill="{SAND}"/><rect x="246" y="140" width="150" height="56" rx="18" fill="{LBLUE}"/><rect x="214" y="210" width="120" height="40" rx="18" fill="{SAND}"/>')
    out.append(f'<text x="305" y="410" text-anchor="middle" font-size="22" font-weight="700" letter-spacing="2" fill="{INK}">THE APP</text>')
    out.append(f'<path d="M430,250 C520,250 540,250 610,250" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8" fill="none"/><text x="520" y="232" text-anchor="middle" font-size="20" fill="#6B6355" letter-spacing="2">RUNS ON</text>')
    out.append(poly([(640,120),(800,60),(960,120),(960,350),(800,420),(640,350)],OX))
    out.append(poly([(640,120),(800,60),(960,120),(800,180)],SAF)+poly([(800,180),(960,120),(960,350),(800,420)],BLUE))
    import math; r=random.Random(2)
    for i in range(3):
        for j in range(3):
            x=680+i*38; y=210+j*55+i*14
            out.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<text x="800" y="470" text-anchor="middle" font-size="22" font-weight="700" letter-spacing="2" fill="{INK}">THE MODEL · FROZEN DIALS</text>')
    return out

def art_llm():
    out=[f'<text x="96" y="80" font-family="Newsreader" font-size="54" fill="{INK}">The capital of France is <tspan fill="{OX}">▌</tspan></text>']
    rows=[('Paris',.92,SAF),('a',.03,SAND),('located',.02,SAND),('the',.01,SAND)]
    for i,(w,p,f) in enumerate(rows):
        y=150+i*78; L=int(40+p*620)
        out.append(f'<text x="96" y="{y+38}" font-size="32" font-weight="{700 if i==0 else 400}" fill="{INK}">{w}</text>')
        out.append(f'<polygon points="280,{y} {280+L},{y} {300+L},{y+50} 300,{y+50}" fill="{f}" {SW}/>')
        out.append(f'<text x="{320+L}" y="{y+37}" font-size="28" fill="#6B6355">{int(p*100)}%</text>')
    out.append(f'<text class="ill" x="540" y="490" text-anchor="middle">IT PICKS THE NEXT WORD · ILLUSTRATION</text>')
    return out

def blocks(parts, x, y, h, fills, rot):
    out=[]; cx=x
    for i,(t,f) in enumerate(zip(parts,fills)):
        w=len(t)*30+50
        out.append(f'<g transform="rotate({rot[i]} {cx+w/2} {y+h/2})"><rect x="{cx}" y="{y}" width="{w}" height="{h}" fill="{f}" {SW}/><text x="{cx+w/2}" y="{y+h/2+17}" text-anchor="middle" font-family="Newsreader" font-size="50" fill="{INK if f!=OX and f!=BLUE else PAPER}">{t}</text></g>')
        cx+=w+22
    return out
def art_token():
    out=[f'<text x="96" y="40" font-size="22" font-weight="700" letter-spacing="3" fill="#6B6355">YOU SEE: unbelievable</text>']
    out+=blocks(['un','believ','able'],96,70,96,[SAF,LBLUE,SAND],[-3,2,-2])
    out.append(f'<text x="96" y="262" font-size="22" font-weight="700" letter-spacing="3" fill="#6B6355">YOU SEE: strawberry · HOW MANY r’s?</text>')
    out+=blocks(['str','aw','berry'],96,292,96,[OX,SAND,BLUE],[2,-3,2])
    out.append(f'<text x="790" y="358" font-size="80" font-weight="700" fill="{OX}">?</text>')
    out.append(f'<text class="ill" x="540" y="490" text-anchor="middle">ILLUSTRATION · REAL SPLITS VARY BY MODEL</text>')
    return out

def art_prompt():
    out=[]
    out.append(f'<text x="96" y="40" font-size="22" font-weight="700" letter-spacing="3" fill="#6B6355">VAGUE BRIEF</text>')
    out.append(f'<rect x="96" y="60" width="380" height="110" fill="{PAPER}" {SW}/><text x="120" y="128" font-size="30" fill="{INK}">“write a post”</text>')
    out.append(f'<text x="530" y="132" font-size="50" fill="{INK}">→</text>')
    out.append(f'<ellipse cx="800" cy="115" rx="170" ry="60" fill="#BDB5A6" stroke="{INK}" stroke-width="5" opacity=".75"/><text x="800" y="124" text-anchor="middle" font-size="26" fill="{INK}">generic. bland.</text>')
    out.append(f'<text x="96" y="252" font-size="22" font-weight="700" letter-spacing="3" fill="{OX}">SHARP BRIEF</text>')
    out.append(f'<rect x="96" y="272" width="470" height="190" fill="{PAPER}" {SW}/>')
    for i,t in enumerate(['“3-line caption for college','students on saving ₹500 a','month. Funny. No emojis.”']):
        out.append(f'<text x="118" y="{322+i*48}" font-size="28" fill="{INK}">{t}</text>')
    out.append(f'<text x="600" y="385" font-size="50" fill="{INK}">→</text>')
    out.append(poly([(690,300),(800,270),(950,310),(980,400),(860,460),(700,430)],SAF)+poly([(800,270),(950,310),(860,460)],OX)+poly([(690,300),(800,270),(860,460),(700,430)],SAND))
    return out

def art_gpt():
    out=[]
    for i,(L,w,f) in enumerate([('G','GENERATIVE',SAF),('P','PRE-TRAINED',LBLUE),('T','TRANSFORMER',OX)]):
        x=150+i*280
        out.append(f'<g transform="rotate({[-4,3,-2][i]} {x+100} 70)"><rect x="{x}" y="0" width="200" height="140" fill="{f}" {SW}/><text x="{x+100}" y="92" text-anchor="middle" font-family="Newsreader" font-size="96" font-weight="600" fill="{INK if f!=OX else PAPER}">{L}</text></g>')
        out.append(f'<text x="{x+100}" y="178" text-anchor="middle" font-size="19" font-weight="700" letter-spacing="3" fill="#6B6355">{w}</text>')
    words=['The','cat','sat','on','the','mat','because','it','was','tired.']
    xs=[]; x=96
    for w in words: xs.append((x, x+len(w)*17)); x+=len(w)*17+24
    sc=888/(x-24-96); xs=[(96+(a-96)*sc,96+(b-96)*sc) for a,b in xs]
    itx=(xs[7][0]+xs[7][1])/2
    weights={1:10,5:4,6:2,2:2,0:1.5}
    for idx,w in weights.items():
        mx=(xs[idx][0]+xs[idx][1])/2; h=60+abs(itx-mx)*.32
        out.append(f'<path d="M{itx},385 Q{(itx+mx)/2},{385-h*1.3} {mx},385" fill="none" stroke="{OX if idx==1 else INK}" stroke-width="{w}" opacity="{1 if idx==1 else .55}" stroke-linecap="round"/>')
    for i,(w,(a,b)) in enumerate(zip(words,xs)):
        fill = SAF if i==7 else (CREAM if i!=1 else SAND)
        out.append(f'<rect x="{a-8}" y="392" width="{b-a+16}" height="56" fill="{fill}" stroke="{INK}" stroke-width="3"/><text x="{(a+b)/2}" y="430" text-anchor="middle" font-family="Newsreader" font-size="30" fill="{INK}">{w}</text>')
    out.append(f'<text class="ill" x="540" y="492" text-anchor="middle">“IT” LOOKS BACK: MOSTLY AT “CAT” · ILLUSTRATION</text>')
    return out

TERMS = [
 ('AI', art_ai, 'An umbrella word, not one machine. Anything doing a task we’d call <i>thinking</i> if a person did it. Maps dodging traffic, face unlock, ChatGPT: all AI.',
  'Term coined in the 1955 proposal for the 1956 Dartmouth workshop (McCarthy, Minsky, Rochester, Shannon).'),
 ('Machine learning', art_ml, 'Old way: write every rule for “what is a cat”. ML way: show it 10,000 cat photos and let it find the pattern itself.',
  'You give data + correct answers; the algorithm fits a function that maps one to the other. Arthur Samuel’s 1959 checkers paper made the term stick.'),
 ('Neural network', art_nn, 'A giant chain of tiny volume dials. A signal goes in, every dial turns it a little up or down, and millions of nudges add up to an answer.',
  'Layers of weighted sums passed through simple non-linear functions. “Deep learning” = neural networks with many layers. Loosely inspired by neurons, not a copy of a brain.'),
 ('Training', art_train, 'Guess, get told how wrong you were, adjust a tiny bit. Repeat billions of times. Exactly how you learned to throw darts.',
  'A loss function scores the error; backpropagation + gradient descent nudge every weight to shrink it.'),
 ('Parameters', art_params, 'The dials themselves. Training is just turning them until the answers come out right.',
  'The learned weights and biases. More parameters can hold more patterns, but more doesn’t automatically mean a better model.'),
 ('Model', art_model, 'What’s left after training: all the dials, frozen. ChatGPT is the app, like a car. The model inside is the engine.',
  'Architecture + trained weights, saved as one very large file. Running it to get an answer is called <i>inference</i>.'),
 ('LLM', art_llm, 'Large Language Model. Your phone’s autocomplete, after reading a huge slice of the internet. Do “guess the next word” well enough and it can write essays.',
  'A transformer trained on trillions of tokens to predict the next token. The chat manners come from extra training on human-written examples (Part 2).'),
 ('Token', art_token, 'AI doesn’t read words. It reads chunks. That’s why it can fumble “how many r’s in strawberry?” It never saw the letters.',
  'Text is split into sub-word pieces from a fixed vocabulary. Rough rule: 1 token ≈ 4 characters of English (OpenAI). Prices and limits are counted in tokens.'),
 ('Prompt', art_prompt, 'Whatever you type. Treat it like a brief to a smart new intern, not a Google search. Vague brief, vague work.',
  'Everything the model sees before it answers: your message, the earlier chat, plus hidden “system” instructions from the app.'),
 ('GPT', art_gpt, 'G: it generates new text. P: it studied before you met it. T: the Transformer, a design that reads all the words at once and works out which ones matter to each other.',
  'The Transformer comes from Google’s 2017 paper “Attention Is All You Need”. OpenAI’s first GPT paper followed in 2018.'),
]

def page(body, theme, extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div class="s {theme}">{body}{GRAIN}</div></body></html>'

def count(n): return f'<div class="count">{n:02d}/{TOTAL}</div>'

def term_slide(k, n, name, artf, plain, nerd):
    dark = k in (4, 8)
    theme = 'dark' if dark else 'light'
    art = ''.join(artf())
    if dark:  # recolour light-theme ink bits
        art = art.replace(f'fill="{INK}" font', f'fill="{PAPER}" font').replace('fill="#6B6355"','fill="#A59C8A"')
    body = f'''{shards(k*7, dark)}
    <div class="top label">AI Words · Part 1</div>{count(n)}
    <div class="term" style="font-size:{132 if len(name)<12 else 104}px;top:{150 if len(name)<12 else 168}px">{name}<span class="num">{k:02d}</span></div>
    <svg class="art" width="1080" height="500" viewBox="0 0 1080 500">{art}</svg>
    <div class="views"><div><span class="tag tp">PLAIN</span><div class="plain">{plain}</div></div>
    <div class="nerd"><span class="tag tn">NERD</span><br>{nerd}</div></div>{dots(k)}'''
    return page(body, theme)

WORDS = ['TOKENS','LLM','RAG','RLHF','EMBEDDINGS','TRANSFORMER','AGENT','AGI','HALLUCINATION','FINE-TUNING','CONTEXT WINDOW','TEMPERATURE',
 'PARAMETERS','INFERENCE','GPT','DIFFUSION','MULTIMODAL','MCP','BENCHMARK','ALIGNMENT','GPU','OPEN WEIGHTS','REASONING MODEL','VIBE CODING',
 'NEURAL NETWORK','PROMPT','DISTILLATION','TRAINING','MODEL','MACHINE LEARNING']

def cover(anim):
    r=random.Random(21); ws=[]
    for i,w in enumerate(WORDS):
        side = i%2; row=i//2
        y = 478 + row*40 + r.randint(-6,6)
        x = (70 + r.randint(0,40)) if side==0 else None
        rot = r.randint(-7,7); fs=r.choice([20,22,24,26,30]); op=r.choice([.45,.6,.75,.9])
        col = r.choice(['#CFC6B4','#CFC6B4','#E39B2D','#8FA7B8'])
        pos = f'left:{x}px' if side==0 else f'right:{70+r.randint(0,40)}px'
        dx,dy = (-1 if side==0 else 1)*r.randint(200,500), r.randint(-300,300)
        st=f'top:{y}px;{pos};font-size:{fs}px;opacity:{op};color:{col};transform:rotate({rot}deg);--dx:{dx}px;--dy:{dy}px;--rot:{rot}deg;--op:{op};animation-delay:{.1+i*.06:.2f}s'
        ws.append(f'<div class="jw" style="{st}">{w}</div>')
    extra = f"""
    .jw {{ position:absolute; font-family:'Inter'; font-weight:700; letter-spacing:.14em; white-space:nowrap; }}
    .h1c {{ position:absolute; top:150px; left:96px; right:96px; font-weight:600; font-size:104px; line-height:1; letter-spacing:-.025em; color:#F3EDE0; text-shadow:7px 6px 0 rgba(158,43,37,.85); }}
    .h2c {{ position:absolute; top:276px; left:96px; right:96px; font-style:italic; font-size:62px; line-height:1.12; color:#E7DECB; }}
    .tok {{ color:var(--saffron); font-style:normal; font-weight:600; position:relative; }}
    .tok:after {{ content:''; position:absolute; left:0; right:0; bottom:-4px; height:6px; background:var(--saffron); transform-origin:left; }}
    .facesvg {{ position:absolute; left:250px; top:440px; }}
    .foot {{ position:absolute; left:96px; right:96px; top:1150px; display:flex; justify-content:space-between; align-items:center; }}
    .foot .label {{ color:#CFC6B4; }}
    .sw {{ font-family:'Inter'; font-weight:700; font-size:26px; letter-spacing:.16em; color:var(--saffron); }}
    .fx, .fx2 {{ transform-box:fill-box; transform-origin:center; }}
    """
    if anim:
        extra += """
    @keyframes jin { from { transform: translate(var(--dx),var(--dy)) rotate(calc(var(--rot) * 6)); opacity:0; filter:blur(6px); } to { transform: rotate(var(--rot)); opacity:var(--op); filter:blur(0); } }
    .jw { animation: jin 1.6s cubic-bezier(.2,.8,.2,1) both; }
    @keyframes fin { from { transform: translate(var(--dx),var(--dy)) rotate(var(--r)); opacity:0; } 60% {opacity:var(--o)} to { transform:none; opacity:var(--o); } }
    .fx { animation: fin 1.3s cubic-bezier(.2,.9,.25,1) both; }
    @keyframes din { from { opacity:0; transform: scale(.6) } to { opacity:1; transform:none } }
    .fx2 { animation: din .6s cubic-bezier(.2,.9,.25,1.3) both; }
    @keyframes tin { from { opacity:0; transform: translateY(40px) } to { opacity:1; transform:none } }
    .h1c { animation: tin .8s cubic-bezier(.2,.8,.2,1) 2.6s both; }
    .h2c { animation: tin .8s cubic-bezier(.2,.8,.2,1) 3.2s both; }
    .foot { animation: tin .8s cubic-bezier(.2,.8,.2,1) 4.2s both; }
    @keyframes ul { from { transform: scaleX(0) } to { transform: scaleX(1) } }
    .tok:after { animation: ul .5s ease-out 3.9s both; }
    @keyframes blink { 0%,92%,100% { transform:none } 96% { transform: scaleY(.1) } }
    """
    body = f'''{shards(77, True)}
    <div class="top label" style="color:#CFC6B4">AI Words · Part 1 of 3</div><div class="count">01/{TOTAL}</div>
    {''.join(ws)}
    <svg class="facesvg" width="580" height="663" viewBox="0 0 700 800">{face(anim)}</svg>
    <div class="h1c">Everyone’s nodding.</div>
    <div class="h2c">Nobody knows what <span class="tok">“tokens”</span> means.</div>
    <div class="foot"><div class="label">30 words · two views each</div><div class="sw">SWIPE →</div></div>'''
    return page(body, 'dark', extra)

def how_slide():
    extra = """.hx { position:absolute; top:150px; left:96px; right:96px; } .hx h2 { margin-bottom:28px; }
    .fs { position:absolute; left:110px; top:560px; }
    .call { position:absolute; font-family:'Inter'; font-weight:700; font-size:24px; letter-spacing:.16em; }
    .call small { display:block; font-family:'Newsreader'; font-style:italic; font-weight:400; font-size:36px; letter-spacing:0; color:var(--ink); margin-top:6px; }"""
    body = f'''{shards(3)}
    <div class="top label">How to read this</div>{count(2)}
    <div class="hx"><h2>Picasso painted a face from the front <span class="acc">and</span> the side. At once.</h2>
    <p>We do the same with every AI word. Two views per word. Read the one you need, or both.</p></div>
    <svg class="fs" width="455" height="520" viewBox="0 0 700 800">{face(False)}</svg>
    <svg style="position:absolute;inset:0" width="1080" height="1350"><path d="M300,760 C420,700 520,690 600,700" stroke="{INK}" stroke-width="3" fill="none"/><path d="M420,1000 C520,1060 560,1060 600,1060" stroke="{INK}" stroke-width="3" fill="none"/></svg>
    <div class="call" style="left:610px;top:660px;color:var(--ox)">PLAIN VIEW<small>for everyone, no maths</small></div>
    <div class="call" style="left:610px;top:1020px;color:{BLUE}">NERD VIEW<small>for the engineer in the room</small></div>'''
    return page(body, 'light', extra)

CHEAT = [('AI','the umbrella word'),('Machine learning','learn from examples, not rules'),('Neural network','a chain of tiny dials'),
 ('Training','guess, get corrected, nudge'),('Parameters','the dials'),('Model','the frozen dials: the engine'),
 ('LLM','autocomplete that read the internet'),('Token','the chunks AI reads'),('Prompt','your brief to the AI'),('GPT','Generative Pre-trained Transformer')]
def cheat_slide():
    rows=''.join(f'<div class="cr"><span class="cn">{i:02d}</span><b>{t}</b><span class="cd">{d}</span></div>' for i,(t,d) in enumerate(CHEAT,1))
    extra=""".cs { position:absolute; top:150px; left:96px; right:96px; }
    .cr { display:flex; align-items:baseline; gap:22px; padding:19px 0; border-bottom:1.5px solid rgba(243,237,224,.16); font-size:38px; }
    .cn { font-family:'Inter'; font-weight:700; font-size:22px; color:var(--saffron); width:36px; }
    .cr b { font-weight:600; min-width:330px; } .cd { font-style:italic; color:#CFC6B4; font-size:34px; }"""
    body=f'''{shards(13, True)}<div class="top label">Cheat sheet · Part 1</div>{count(13)}
    <div class="cs"><h2 style="margin-bottom:30px">Screenshot <span class="acc">this.</span></h2>{rows}</div>'''
    return page(body,'dark',extra)

def close_slide():
    extra=""".cl { position:absolute; top:150px; left:96px; right:96px; }
    .nx { font-family:'Inter'; font-size:27px; line-height:1.55; color:var(--muted); margin-top:44px; }
    .nx b { color:var(--ink); }"""
    body=f'''{shards(99)}<div class="top label">AI Words · Part 1 of 3</div>{count(14)}
    <div class="cl"><h1>Now you’re not nodding.<br><span class="acc">You’re explaining.</span></h1>
    <div class="box" style="margin-top:60px"><p><b>Send this</b> to the friend who nods in every AI meeting. <b>Save it</b> for the next one.</p></div>
    <div class="nx"><b>PART 2 · WHY AI GETS THINGS WRONG</b><br>hallucination · context window · temperature · fine-tuning · RLHF · embeddings · RAG …</div>
    <p style="margin-top:56px">Follow <b>@thinksafari</b> so Part 2 finds you.</p></div>
    <svg style="position:absolute;left:740px;top:960px" width="320" height="366" viewBox="0 0 700 800">{face(False)}</svg>'''
    return page(body,'light',extra)

if __name__=='__main__':
    files={1:cover(False),2:how_slide(),13:cheat_slide(),14:close_slide()}
    for k,(nm,af,pl,nd) in enumerate(TERMS,1): files[k+2]=term_slide(k,k+2,nm,af,pl,nd)
    for n,h in files.items(): open(f'{D}/slide-{n}.html','w').write(h)
    open(f'{D}/cover-anim.html','w').write(cover(True))
    print('ok', len(files))

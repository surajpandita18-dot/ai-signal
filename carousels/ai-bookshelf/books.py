"""The AI Bookshelf: 8 books in reading order. Library look: green cloth, cream pages, gold foil, ribbon."""
import os
from tmpl import GRAIN
D=os.path.dirname(os.path.abspath(__file__))
F=f"file://{D}/../diffusion/node_modules"
TOTAL=12
GRN='#1E3A2F'; GRN2='#162C23'; PG='#F5EFE2'; GOLD='#C9A34E'; RIB='#8E2B23'; INK='#1B1A17'; MUT='#6B6355'
CSS=f"""
@font-face {{ font-family:'NR'; src:url('{F}/@fontsource-variable/newsreader/files/newsreader-latin-wght-normal.woff2'); font-weight:200 800; font-style:normal; }}
@font-face {{ font-family:'NR'; src:url('{F}/@fontsource-variable/newsreader/files/newsreader-latin-wght-italic.woff2'); font-weight:200 800; font-style:italic; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-600-normal.woff2'); font-weight:600; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-700-normal.woff2'); font-weight:700; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; overflow:hidden; font-family:'NR'; }}
.s {{ position:relative; width:1080px; height:1350px; overflow:hidden; background:radial-gradient(ellipse at 50% 30%, {GRN} 0%, {GRN2} 100%); color:{PG}; }}
.grain {{ position:absolute; inset:0; pointer-events:none; mix-blend-mode:screen; opacity:.08; }}
.lab {{ font-family:'Inter'; font-weight:700; font-size:24px; letter-spacing:.16em; text-transform:uppercase; color:{GOLD}; }}
.tl {{ position:absolute; top:80px; left:96px; }} .cnt {{ position:absolute; top:80px; right:96px; }}
.spread {{ position:absolute; left:70px; right:70px; top:170px; bottom:90px; display:flex; filter:drop-shadow(0 30px 30px rgba(0,0,0,.45)); }}
.pg {{ flex:1; background:{PG}; color:{INK}; padding:64px 50px 56px 56px; position:relative; }}
.pg.l {{ border-radius:14px 2px 2px 14px; background:linear-gradient(90deg,{PG} 82%,#E2DACA 100%); }}
.pg.r {{ border-radius:2px 14px 14px 2px; background:linear-gradient(270deg,{PG} 84%,#DDD4C2 100%); padding:64px 56px 56px 50px; }}
.rib {{ position:absolute; top:-12px; right:70px; z-index:3; width:44px; height:250px; background:{RIB}; clip-path:polygon(0 0,100% 0,100% 100%,50% 88%,0 100%); box-shadow:0 4px 8px rgba(0,0,0,.3); }}
.shelf {{ font-family:'Inter'; font-weight:700; font-size:20px; letter-spacing:.14em; text-transform:uppercase; color:{MUT}; }}
.num {{ font-family:'NR'; font-style:italic; font-weight:300; font-size:150px; line-height:.9; margin-top:22px; }}
.ti {{ font-family:'NR'; font-weight:650; font-size:64px; line-height:1.0; margin-top:26px; letter-spacing:-.01em; }}
.au {{ font-family:'NR'; font-style:italic; font-size:31px; margin-top:20px; color:#3a352d; }}
.yr {{ font-family:'Inter'; font-weight:600; font-size:22px; letter-spacing:.1em; margin-top:10px; color:{MUT}; }}
.rif {{ position:absolute; left:56px; right:50px; bottom:56px; border-top:2px solid {INK}; padding-top:18px; font-family:'Inter'; font-size:26px; line-height:1.35; }}
.rif b {{ display:block; font-size:18px; letter-spacing:.14em; text-transform:uppercase; color:{RIB}; margin-bottom:6px; }}
.big {{ font-family:'NR'; font-style:italic; font-weight:420; font-size:42px; line-height:1.2; margin-top:96px; }}
.k {{ font-family:'Inter'; font-weight:700; font-size:18px; letter-spacing:.14em; text-transform:uppercase; color:{RIB}; }}
.meta {{ position:absolute; left:50px; right:56px; bottom:56px; font-family:'Inter'; font-size:25px; line-height:1.5; }}
.dots i {{ display:inline-block; width:18px; height:18px; border-radius:50%; border:2px solid {INK}; margin-right:6px; vertical-align:-2px; }}
.dots i.on {{ background:{INK}; }}
.chip {{ display:inline-block; background:{INK}; color:{GOLD}; font-family:'Inter'; font-weight:700; font-size:17px; letter-spacing:.12em; padding:6px 12px; margin-top:16px; text-transform:uppercase; }}
"""
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">{body}{GRAIN}</div></body></html>'
def head(n,t): return f'<div class="lab tl">{t}</div><div class="lab cnt">{n:02d}/{TOTAL}</div>'

# title, author, year, colour, text colour, shelf
BOOKS=[
 ('Co-Intelligence','Ethan Mollick','2024','#2F5D8A',PG,'Shelf 1 · Start here',
  'you use ChatGPT at work but feel you’re doing it wrong.',
  'Treat AI like a brilliant, overconfident intern. Invite it into everything. Check everything it says.',
  'Working professionals',1,''),
 ('AI Snake Oil','Arvind Narayanan & Sayash Kapoor','2024','#C8432B',PG,'Shelf 1 · Start here',
  'every app now says “AI-powered” and you can’t tell what’s real.',
  'AI that generates and AI that predicts are different beasts. A lot of AI that claims to predict people, like who’ll be a good hire, doesn’t really work.',
  'Sceptics, managers, anyone buying AI tools',2,'Both authors are at Princeton'),
 ('Supremacy','Parmy Olson','2024',INK,GOLD,'Shelf 2 · The story',
  'you want the drama behind ChatGPT.',
  'Two founders set out to build AI for humanity: Sam Altman and Demis Hassabis. Both ended up leaning on Big Tech money.',
  'Anyone who likes a business thriller',1,'FT &amp; Schroders Business Book of the Year 2024'),
 ('The Worlds I See','Fei-Fei Li','2023','#D9A441',INK,'Shelf 2 · The story',
  'you think AI is only about code.',
  'Modern AI took off partly because she bet on data: a giant library of labelled photos called ImageNet. Also an immigrant story that starts in her parents’ dry-cleaning shop.',
  'Students, and anyone who needs a push',2,'A memoir'),
 ('Empire of AI','Karen Hao','2025','#5A2E4A',PG,'Shelf 2 · The story',
  'you want the critical view of the AI boom.',
  'AI’s costs land far from Silicon Valley: on data workers, water and land. She argues AI companies behave like empires.',
  'Readers who want the other side',2,''),
 ('The Alignment Problem','Brian Christian','2020','#2E6E6A',PG,'Shelf 3 · Big questions',
  'you liked our post on the AI that faked obedience.',
  'When AI goes wrong, it’s usually doing exactly what we asked. Just not what we meant.',
  'The curious, and the worried',3,''),
 ('The Coming Wave','Mustafa Suleyman with Michael Bhaskar','2023','#7A8B99',INK,'Shelf 3 · Big questions',
  'you want the “what happens to the world” view.',
  'The hard problem isn’t building powerful tech. It’s keeping it in check once it’s cheap and everywhere. He calls that “containment”.',
  'Big-picture thinkers, policy people',2,'Written by a DeepMind co-founder'),
 ('Why Machines Learn','Anil Ananthaswamy','2024','#E8E1CF',INK,'Shelf 4 · Nerd lane',
  'you remember school maths and want to see how AI actually learns.',
  'Under the magic, it’s mostly maths you met in school and college, like vectors, slopes and probability, stacked very cleverly.',
  'Engineers, students. Non-tech readers can skip guilt-free.',4,''),
]

def spine(t,a,col,tc,w,h,rot=0,x=0,y=0):
    sur=a.split(' with ')[0].split(' & ')[0].split()[-1]
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{col};color:{tc};transform:rotate({rot}deg);
      box-shadow:inset 0 -8px 0 rgba(0,0,0,.18), inset 0 6px 0 rgba(255,255,255,.12), 0 10px 18px rgba(0,0,0,.35);border-radius:6px;display:flex;align-items:center;padding:0 30px;">
      <span style="width:6px;height:60%;border-left:3px solid {GOLD};border-right:3px solid {GOLD};margin-right:22px;opacity:.85"></span>
      <span style="font-family:'NR';font-weight:650;font-size:{min(44,h*.46):.0f}px;letter-spacing:.01em;white-space:nowrap">{t}</span>
      <span style="margin-left:auto;font-family:'Inter';font-weight:700;font-size:17px;letter-spacing:.14em;text-transform:uppercase;opacity:.8">{sur}</span></div>'''

def cover():
    st=''; y=690
    widths=[760,700,790,720,680,770,710,740]; offs=[30,80,0,60,100,20,70,40]; rots=[-1,1.2,-.6,.8,-1.4,.5,-.9,1]
    order=list(range(7,-1,-1))
    hs=[66,58,70,62,56,68,60,64]
    ys=[]; yy=1236
    for k,i in enumerate(order):
        yy-=hs[i]+4; ys.append((i,yy))
    for i,yy in ys:
        t,a,_,col,tc,*_=BOOKS[i]
        st+=spine(t,a,col,tc,widths[i],hs[i],rots[i],140+offs[i],yy)
    body=f'''<div class="lab tl">The AI bookshelf</div><div class="lab cnt">01/{TOTAL}</div>
    <div style="position:absolute;top:150px;left:96px;right:96px">
      <div style="font-family:'NR';font-style:italic;font-weight:350;font-size:76px;line-height:1.02">Skip the AI course.</div>
      <div style="font-family:'NR';font-weight:650;font-size:118px;line-height:.98;margin-top:10px;letter-spacing:-.015em">Read these 8 books.<br><span style="color:{GOLD};font-style:italic;font-weight:500">In this order.</span></div>
    </div>
    <div style="position:absolute;left:96px;right:96px;top:1246px;height:14px;background:#0F1F18;box-shadow:0 6px 0 rgba(0,0,0,.4)"></div>
    {st}
    <div class="lab" style="position:absolute;left:96px;bottom:44px;font-size:19px;color:{PG};opacity:.75">From “what is this” to the maths · Swipe →</div>'''
    return page(body)

def path():
    shelves=[('Shelf 1','Start here',[0,1]),('Shelf 2','The story',[2,3,4]),('Shelf 3','Big questions',[5,6]),('Shelf 4','Nerd lane',[7])]
    rows=''
    for si,(s,n,idx) in enumerate(shelves):
        bks=''.join(f'<div style="width:{[72,64,80,70,62,76,68,74][i]}px;height:{[190,184,196,188,182,196,186,192][i]}px;background:{BOOKS[i][3]};color:{BOOKS[i][4]};border-radius:5px 5px 2px 2px;box-shadow:inset -6px 0 0 rgba(0,0,0,.18),0 6px 10px rgba(0,0,0,.3);display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;transform:rotate(180deg);font-family:NR;font-weight:650;font-size:18px;white-space:nowrap;overflow:hidden;padding:8px 0">{BOOKS[i][0]}</div>' for i in idx)
        rows+=f'''<div style="display:flex;align-items:flex-end;gap:26px;height:200px;border-bottom:16px solid #0F1F18;padding:0 10px;box-shadow:0 10px 0 rgba(0,0,0,.25)">
          <div style="width:330px;align-self:center"><div class="lab" style="font-size:20px">{s}</div><div style="font-family:NR;font-style:italic;font-size:54px;line-height:1">{n}</div></div>{''.join([bks])}</div>'''
    body=f'''{head(2,'The reading path')}
    <div style="position:absolute;top:150px;left:96px;right:96px">
      <div style="font-family:NR;font-weight:650;font-size:68px;line-height:1">Four shelves. Climb in order.</div>
      <div style="margin-top:40px;display:flex;flex-direction:column;gap:22px">{rows}</div>
      <div style="font-family:Inter;font-size:27px;line-height:1.4;margin-top:34px;opacity:.85">Stop at any shelf. Each one is a complete win on its own.</div></div>'''
    return page(body)

def book(n,i):
    t,a,y,col,tc,shelf,rif,big,bestfor,eff,extra=BOOKS[i]
    dots=''.join(f'<i class="{"on" if k<eff else ""}"></i>' for k in range(5))
    body=f'''{head(n,shelf)}
    <div class="spread">
      <div class="pg l" style="border-left:26px solid {col}">
        <div class="shelf">Book {i+1} of 8</div>
        <div class="num" style="color:{col if col not in ('#E8E1CF',) else INK}">{i+1:02d}</div>
        <div class="ti">{t}</div>
        <div class="au">{a}</div>
        <div class="yr">{y}</div>
        {f'<div class="chip">{extra}</div>' if extra else ''}
        <div class="rif"><b>Read it if</b>{rif}</div>
      </div>
      <div class="rib" style="right:auto;left:calc(50% - 22px)"></div><div class="pg r">
        <div class="k">What it changes in your head</div>
        <div class="big">“{big}”</div>
        <div class="meta"><b style="font-weight:700">Best for:</b> {bestfor}<br><span class="dots"><b style="font-weight:700;margin-right:12px">Effort:</b>{dots}</span></div>
      </div></div>
    <div class="lab" style="position:absolute;left:96px;bottom:40px;font-size:16px;color:{PG};opacity:.55">Summary in our words · effort is our rating</div>'''
    return page(body)

def pickone():
    rows=[('You use AI at work','Co-Intelligence',0),('You don’t trust the hype','AI Snake Oil',1),('You love a good story','Supremacy',2),('You’re an engineer or student','Why Machines Learn',7)]
    cards=''.join(f'''<div style="background:{PG};color:{INK};padding:26px 30px;display:flex;align-items:center;gap:24px;border-left:22px solid {BOOKS[i][3]};box-shadow:0 12px 20px rgba(0,0,0,.35)">
      <div style="flex:1"><div style="font-family:Inter;font-weight:700;font-size:19px;letter-spacing:.14em;text-transform:uppercase;color:{MUT}">If</div><div style="font-family:NR;font-style:italic;font-size:42px;line-height:1.1">{w}</div></div>
      <div style="font-family:NR;font-size:26px;color:{MUT}">→</div>
      <div style="width:360px;font-family:NR;font-weight:650;font-size:40px;line-height:1.05">{b}</div></div>''' for w,b,i in rows)
    body=f'''{head(11,'No time?')}
    <div style="position:absolute;top:150px;left:96px;right:96px">
      <div style="font-family:NR;font-weight:650;font-size:92px;line-height:1">Read just one.</div>
      <div style="font-family:NR;font-style:italic;font-size:44px;color:{GOLD};margin-top:12px">Pick by who you are.</div>
      <div style="display:flex;flex-direction:column;gap:26px;margin-top:50px">{cards}</div></div>'''
    return page(body)

def close():
    body=f'''{head(12,'Bookmark this')}
    <div style="position:absolute;top:150px;left:96px;right:96px">
      <div style="font-family:NR;font-weight:650;font-size:100px;line-height:1.02;letter-spacing:-.01em">A course teaches you the tools.</div>
      <div style="font-family:NR;font-style:italic;font-weight:450;font-size:100px;line-height:1.02;color:{GOLD};margin-top:14px">Books teach you how to think about them.</div>
      <div style="margin-top:60px;background:{PG};color:{INK};padding:34px 38px;font-family:Inter;font-size:33px;line-height:1.4;position:relative">
        <div class="rib" style="right:40px;height:150px;top:-12px"></div>
        <b>Save this</b> for your next book order.<br><b>Send it</b> to the friend who keeps saying “I should learn AI.”</div>
      <div style="font-family:NR;font-style:italic;font-size:44px;margin-top:50px">Which number are you starting with? Comment below.</div>
      <div class="lab" style="margin-top:44px;font-size:19px;color:{PG};opacity:.75;line-height:1.7">Follow @thinksafari · Titles, authors and years from the publishers. Summaries and effort ratings are ours.</div></div>'''
    return page(body)

if __name__=='__main__':
    out=os.path.join(D,'books'); os.makedirs(out,exist_ok=True)
    fs=[cover(),path()]+[book(3+i,i) for i in range(8)]+[pickone(),close()]
    for k,h in enumerate(fs,1): open(f'{out}/slide-{k}.html','w').write(h)
    print('books ok')

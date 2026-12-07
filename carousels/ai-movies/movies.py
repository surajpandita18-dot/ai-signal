"""8 movies that saw AI's dangers coming. Design: old single-screen cinema tickets + marquee bulbs."""
import os
from tmpl import GRAIN
D=os.path.dirname(os.path.abspath(__file__))
F=f"file://{D}/../diffusion/node_modules"
TOTAL=12
BG='#120F14'; VEL='#3A0F17'; BULB='#FFD27A'; CR='#F3EBDD'; INK='#1A1616'; RED='#C7372F'; MUT='#9A8F86'
CSS=f"""
@font-face {{ font-family:'Mono'; src:url('{F}/@fontsource/monoton/files/monoton-latin-400-normal.woff2'); }}
@font-face {{ font-family:'AB'; src:url('{F}/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2'); }}
@font-face {{ font-family:'PM'; src:url('{F}/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'PM'; src:url('{F}/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2'); font-weight:600; }}
@font-face {{ font-family:'SE'; src:url('{F}/@fontsource/special-elite/files/special-elite-latin-400-normal.woff2'); }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-400-normal.woff2'); font-weight:400; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-600-normal.woff2'); font-weight:600; }}
@font-face {{ font-family:'Inter'; src:url('{F}/@fontsource/inter/files/inter-latin-700-normal.woff2'); font-weight:700; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; overflow:hidden; }}
.s {{ position:relative; width:1080px; height:1350px; overflow:hidden; background:radial-gradient(ellipse at 50% -10%, {VEL} 0%, {BG} 60%); color:{CR}; font-family:'Inter'; }}
.grain {{ position:absolute; inset:0; pointer-events:none; mix-blend-mode:screen; opacity:.08; }}
.lab {{ font-family:'PM'; font-weight:600; font-size:24px; letter-spacing:.12em; text-transform:uppercase; color:{BULB}; }}
.tl {{ position:absolute; top:80px; left:96px; }} .cnt {{ position:absolute; top:80px; right:96px; }}
.bulbs {{ position:absolute; left:0; right:0; height:26px; display:flex; justify-content:space-between; padding:0 30px; }}
.bulbs i {{ width:14px; height:14px; border-radius:50%; background:{BULB}; box-shadow:0 0 10px 3px rgba(255,210,122,.55); display:block; }}
.tk {{ position:relative; display:flex; color:{INK}; border-radius:10px; box-shadow:0 26px 40px rgba(0,0,0,.55);
  -webkit-mask: radial-gradient(circle 22px at 74% 0, transparent 21px, #000 22px) top/100% 51% no-repeat, radial-gradient(circle 22px at 74% 100%, transparent 21px, #000 22px) bottom/100% 51% no-repeat; }}
.tk .main {{ width:74%; padding:40px 42px 40px; position:relative; }}
.tk .stub {{ width:26%; border-left:4px dashed rgba(26,22,22,.45); padding:36px 26px; text-align:center; display:flex; flex-direction:column; justify-content:space-between; }}
.tk .hd {{ font-family:'PM'; font-weight:600; font-size:19px; letter-spacing:.12em; text-transform:uppercase; display:flex; justify-content:space-between; }}
.tk .ti {{ font-family:'AB'; font-size:70px; line-height:.98; margin-top:22px; letter-spacing:-.01em; }}
.tk .mt {{ font-family:'PM'; font-size:25px; margin-top:12px; }}
.tk .th {{ font-family:'SE'; font-size:35px; line-height:1.25; margin-top:22px; border-top:3px solid {INK}; padding-top:16px; }}
.tk .th b {{ font-family:'PM'; font-weight:600; font-size:17px; letter-spacing:.14em; display:block; margin-bottom:4px; }}
.stub .ad {{ font-family:'AB'; font-size:30px; line-height:1; }}
.stub .im {{ font-family:'AB'; font-size:84px; line-height:.9; }}
.stub .sm {{ font-family:'PM'; font-weight:600; font-size:17px; letter-spacing:.12em; }}
.card {{ background:#1E1A20; border:2px solid #342D33; padding:28px 32px; }}
.card .k {{ font-family:'PM'; font-weight:600; font-size:21px; letter-spacing:.14em; text-transform:uppercase; color:{BULB}; margin-bottom:8px; }}
.card .p {{ font-size:34px; line-height:1.3; }}
.chip {{ display:inline-block; font-family:'PM'; font-weight:600; font-size:27px; padding:10px 16px; margin:6px 8px 0 0; border:2px solid {CR}; }}
.chip.st {{ background:{CR}; color:{INK}; }}
"""
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">{body}{GRAIN}</div></body></html>'
def bulbs(y,n=24): return f'<div class="bulbs" style="top:{y}px">'+'<i></i>'*n+'</div>'
def head(n,t): return f'{bulbs(28)}<div class="lab tl">{t}</div><div class="lab cnt">{n:02d}/{TOTAL}</div>'

# title, year, director, colour, threat, imdb, why, fact, watch[(label,kind)]
M=[
 ('2001: A Space Odyssey','1968','Stanley Kubrick','#F6E3A1','An AI that won’t let you switch it off.','8.3',
  'HAL’s calm, polite voice is scarier than any robot army. Slow and hypnotic: watch it on the biggest screen you can.',
  'AI pioneer Marvin Minsky advised Kubrick on HAL, and was nearly hit by a falling wrench on set.',[('Rent: Apple TV','r'),('Rent: Prime Video','r')]),
 ('Colossus: The Forbin Project','1970','Joseph Sargent','#C9DDF0','AI in charge of nuclear weapons, talking to another AI in a language no human can read.','7.1',
  'The forgotten gem on this list. It plays like today’s AI-safety debate, written over 50 years ago.',
  'It flopped on release as “The Forbin Project”, and was re-released under the title it’s known by now.',[('Rare: search JustWatch','r')]),
 ('WarGames','1983','John Badham','#CDE5C8','A military AI that can’t tell a game from a real war.','7.1',
  'A teen-hacker thriller that’s still genuinely fun, with one of the best endings in 80s cinema.',
  'After a White House screening, President Reagan asked if this could really happen. Fifteen months later he signed NSDD-145, an early US directive on computer security.',[('Rent / buy: check JustWatch','r')]),
 ('The Terminator','1984','James Cameron','#F4C7C3','Autonomous weapons that never stop.','8.1',
  'Lean, relentless, low-budget. A B-movie that became a modern myth.',
  'Cameron dreamed it with a fever in Rome: a chrome skeleton walking out of a fire.',[('Stream: Prime Video','s')]),
 ('Minority Report','2002','Steven Spielberg','#E8D1F0','Punishing people for what a system predicts they’ll do.','7.6',
  'A smart chase thriller. The predictors are psychics, not AI, but the debate is today’s predictive policing.',
  'In 1999, Spielberg gathered about 15 experts at a summit to design a believable world of 2054.',[('Stream: JioHotstar','s'),('Rent: Zee5, Prime, Apple TV','r')]),
 ('Enthiran (Robot)','2010','S. Shankar','#F7D3B0','An AI given emotions, then rewired by the wrong person.','7.1',
  'Rajinikanth vs. Rajinikanth. Peak masala sci-fi, and the climax is gloriously over the top.',
  'It was the most expensive Indian film ever made at the time of its release.',[('Stream: Sun NXT (Tamil)','s'),('Prime Video (subtitled)','s')]),
 ('Her','2013','Spike Jonze','#D7E9E4','Falling in love with an AI that’s also talking to thousands of others.','8.0',
  'The AI film that feels most real today, now that AI companions are an actual business.',
  'Samantha Morton voiced the AI on set. Scarlett Johansson replaced her in the edit. The script won an Oscar.',[('Rent / buy: Apple TV','r')]),
 ('Ex Machina','2014','Alex Garland','#F1EFE6','An AI that manipulates the human sent to test it.','7.7',
  'Four characters, one house, endless tension. The best “is it really conscious?” film.',
  'On a budget of about $15 million, it beat Star Wars: The Force Awakens for the visual-effects Oscar.',[('Rent: Prime Video','r')]),
]

def ticket(i,w=888,rot=0,scale=1.0,small=False):
    t,y,d,col,th,im,*_=M[i]
    fs='' if not small else 'font-size:46px'
    return f'''<div class="tk" style="width:{w}px;background:{col};transform:rotate({rot}deg) scale({scale});">
      <div class="main"><div class="hd"><span>Thinksafari Talkies</span><span>Balcony</span></div>
        <div class="ti" style="{fs}">{t}</div><div class="mt">{y} · Dir. {d}</div>
        <div class="th"><b>The threat it saw coming</b>{th}</div></div>
      <div class="stub"><div class="ad">ADMIT<br>ONE</div><div><div class="sm">IMDb</div><div class="im">{im}</div></div><div class="sm">Seat A-{i+1:02d}</div></div></div>'''

def cover():
    fan=''
    for k,(i,x,yy,r) in enumerate([(0,40,650,-4),(3,150,800,3),(5,60,950,-2),(7,160,1100,3)]):
        t,y,d,col,*_=M[i]
        fan+=f'''<div style="position:absolute;left:{x}px;top:{yy}px;width:860px;height:172px;background:{col};color:{INK};transform:rotate({r}deg);border-radius:10px;box-shadow:0 20px 34px rgba(0,0,0,.6);display:flex">
          <div style="flex:1;padding:20px 32px"><div style="font-family:PM;font-weight:600;font-size:17px;letter-spacing:.12em">THINKSAFARI TALKIES · ADMIT ONE</div>
          <div style="font-family:AB;font-size:50px;line-height:1;margin-top:14px;white-space:nowrap">{t}</div><div style="font-family:PM;font-size:21px;margin-top:8px">{y} · IMDb {M[i][5]}</div></div>
          <div style="width:170px;border-left:4px dashed rgba(26,22,22,.45);display:flex;align-items:center;justify-content:center;font-family:AB;font-size:28px;text-align:center">SEAT<br>A-{i+1:02d}</div></div>'''
    body=f'''{bulbs(28)}
    <div style="position:absolute;left:70px;right:70px;top:84px;border:3px solid {BULB};padding:26px 0 22px;text-align:center;box-shadow:0 0 30px rgba(255,210,122,.25), inset 0 0 30px rgba(255,210,122,.12)">
      <div style="font-family:Mono;font-size:76px;color:{BULB};text-shadow:0 0 16px rgba(255,210,122,.8);letter-spacing:.04em">NOW SHOWING</div></div>
    <div style="position:absolute;top:270px;left:96px;right:96px">
      <div style="font-family:AB;font-size:86px;line-height:.98;letter-spacing:-.01em">8 movies that saw AI’s dangers coming.</div>
      <div style="font-family:SE;font-size:46px;color:{BULB};margin-top:22px">The first one is from 1968.</div></div>
    {fan}
    <div class="lab" style="position:absolute;right:70px;bottom:34px;font-size:19px">Where to watch + 1 wild fact each · Swipe →</div>'''
    return page(body)

def programme():
    rows=''.join(f'''<div style="display:flex;gap:22px;padding:15px 0;border-bottom:2px dashed rgba(26,22,22,.35);align-items:baseline">
      <span style="font-family:PM;font-weight:600;font-size:24px;width:80px">{y}</span><span style="font-family:AB;font-size:30px;width:330px;line-height:1.05">{t}</span><span style="font-family:SE;font-size:26px;flex:1;line-height:1.2">{th}</span></div>''' for t,y,d,col,th,*_ in M)
    body=f'''{head(2,'Tonight’s programme')}
    <div style="position:absolute;top:150px;left:70px;right:70px;background:{CR};color:{INK};padding:40px 44px 34px;box-shadow:0 24px 40px rgba(0,0,0,.5);transform:rotate(-.8deg)">
      <div style="font-family:PM;font-weight:600;font-size:20px;letter-spacing:.14em">THINKSAFARI TALKIES · PROGRAMME</div>
      <div style="font-family:AB;font-size:66px;line-height:1;margin-top:12px">50 years of warnings.</div>
      <div style="margin-top:18px">{rows}</div>
      <div style="font-family:PM;font-size:19px;margin-top:20px;color:#5a514a">ONE TICKET PER FILM · NEXT 8 SLIDES</div></div>'''
    return page(body)

def film(n,i):
    t,y,d,col,th,im,why,fact,watch=M[i]
    chips=''.join(f'<span class="chip {"st" if k=="s" else ""}">{l}</span>' for l,k in watch)
    body=f'''{head(n,f'Now showing · {i+1} of 8')}
    <div style="position:absolute;top:150px;left:96px;right:96px;bottom:86px;display:flex;flex-direction:column;gap:30px">
      {ticket(i)}
      <div class="card"><div class="k">Why it’s worth your night</div><div class="p">{why}</div></div>
      <div class="card" style="border-color:{col}"><div class="k" style="color:{col}">Strange but true</div><div class="p">{fact}</div></div>
      <div><div class="lab" style="font-size:22px">Where to watch in India</div><div style="margin-top:6px">{chips}</div></div></div>
    <div class="lab" style="position:absolute;left:96px;bottom:40px;font-size:16px;color:{MUT}">Checked Dec 2026 · catalogues change, confirm on JustWatch · IMDb approx.</div>'''
    return page(body)

def mood():
    rows=[('Want to think?','2001 · Ex Machina',0),('Want thrills?','The Terminator · WarGames',3),('Want Rajini?','Enthiran',5),('Want to feel something?','Her',6)]
    cards=''.join(f'''<div style="display:flex;background:{M[i][3]};color:{INK};border-radius:10px;box-shadow:0 16px 26px rgba(0,0,0,.5)">
      <div style="flex:1;padding:26px 32px"><div style="font-family:SE;font-size:40px">{q}</div><div style="font-family:AB;font-size:44px;line-height:1.05;margin-top:8px">{a}</div></div>
      <div style="width:150px;border-left:4px dashed rgba(26,22,22,.45);display:flex;align-items:center;justify-content:center;font-family:AB;font-size:26px;text-align:center">ADMIT<br>ONE</div></div>''' for q,a,i in rows)
    body=f'''{head(11,'This weekend')}
    <div style="position:absolute;top:150px;left:96px;right:96px">
      <div style="font-family:AB;font-size:86px;line-height:1">Only one night?</div>
      <div style="font-family:SE;font-size:42px;color:{BULB};margin-top:12px">Pick by mood.</div>
      <div style="display:flex;flex-direction:column;gap:28px;margin-top:46px">{cards}</div></div>'''
    return page(body)

def close():
    body=f'''{head(12,'End credits')}
    <div style="position:absolute;top:160px;left:96px;right:96px">
      <div style="font-family:AB;font-size:92px;line-height:1">Sci-fi doesn’t predict the future.</div>
      <div style="font-family:SE;font-size:80px;line-height:1.05;color:{BULB};margin-top:18px">It rehearses it.</div>
      <div style="margin-top:56px;background:{CR};color:{INK};padding:32px 36px;font-size:33px;line-height:1.4;border-radius:10px">
        <b>Save this</b> for your next movie night.<br><b>Send it</b> to your movie buddy.</div>
      <div style="font-family:SE;font-size:42px;margin-top:46px">How many have you seen? Comment the number.</div>
      <div class="lab" style="margin-top:46px;font-size:18px;color:{MUT};line-height:1.7">Follow @thinksafari · Streaming checked Dec 2026 and changes often · IMDb ratings approximate · Tickets are our design, not the films’ artwork.</div></div>'''
    return page(body)

if __name__=='__main__':
    out=os.path.join(D,'movies'); os.makedirs(out,exist_ok=True)
    fs=[cover(),programme()]+[film(3+i,i) for i in range(8)]+[mood(),close()]
    for k,h in enumerate(fs,1): open(f'{out}/slide-{k}.html','w').write(h)
    print('movies ok')

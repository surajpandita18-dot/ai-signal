"""AI Words v2 template: term + Imagine line + collage art + PLAIN/NERD."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
import importlib.util
_sp = importlib.util.spec_from_file_location('p1build', os.path.join(D, '..', 'aiwords', 'build.py'))
P1 = importlib.util.module_from_spec(_sp); sys.modules['p1build'] = P1; _sp.loader.exec_module(P1)
INK, CREAM, PAPER, SAND, SAF, OX, BLUE, LBLUE, SW, poly, shards, GRAIN = P1.INK, P1.CREAM, P1.PAPER, P1.SAND, P1.SAF, P1.OX, P1.BLUE, P1.LBLUE, P1.SW, P1.poly, P1.shards, P1.GRAIN

DEFS = f'''<defs>
<pattern id="ht" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="2.6" fill="{INK}" opacity=".32"/></pattern>
<pattern id="htl" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="2.4" fill="{PAPER}" opacity=".35"/></pattern>
<pattern id="hatch" width="11" height="11" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="11" stroke="{INK}" stroke-width="2.4" opacity=".28"/></pattern>
<filter id="cut" x="-10%" y="-10%" width="130%" height="130%"><feDropShadow dx="7" dy="9" stdDeviation="3" flood-color="#000" flood-opacity=".3"/></filter>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{INK}"/></marker>
<marker id="ahs" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 Z" fill="{SAF}"/></marker>
</defs>'''

def tex(pts, pat='ht'):
    return f'<polygon points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="url(#{pat})"/>'

CSS2 = P1.CSS + f"""
.term2 {{ position:absolute; left:96px; right:96px; font-weight:600; line-height:1; letter-spacing:-.025em; text-shadow: 6px 5px 0 rgba(227,155,45,.45); white-space:nowrap; }}
.dark .term2 {{ text-shadow: 6px 5px 0 rgba(158,43,37,.8); }}
.im {{ position:absolute; top:292px; left:96px; right:96px; font-style:italic; font-size:44px; line-height:1.16; color:var(--ox); }}
.dark .im {{ color:var(--saffron); }}
.im b {{ font-family:'Inter'; font-style:normal; font-weight:700; font-size:22px; letter-spacing:.2em; vertical-align:middle; margin-right:10px; color:var(--ink); }}
.dark .im b {{ color:#F3EDE0; }}
.art2 {{ position:absolute; top:420px; left:65px; }}
.views2 {{ position:absolute; top:878px; left:96px; right:96px; display:flex; flex-direction:column; gap:22px; }}
.views2 .plain {{ font-size:36px; line-height:1.26; }}
.views2 .tag {{ margin-bottom:8px; }}
.views2 .nerd {{ font-size:23px; line-height:1.48; }}
"""

def term_slide(k, n, total, part, name, imagine, art, plain, nerd, dark=False):
    theme = 'dark' if dark else 'light'
    if dark:
        art = art.replace(f'fill="{INK}" font', f'fill="{PAPER}" font').replace('fill="#6B6355"','fill="#A59C8A"')
    fs = min(124, int(1650/len(name)))
    body = f'''{shards(k*7+part*31, dark)}
    <div class="top label">AI Words · Part {part}</div><div class="count">{n:02d}/{total}</div>
    <div class="term2" style="font-size:{fs}px;top:{150+(124-fs)//2}px">{name}<span class="num">{k:02d}</span></div>
    <div class="im"><b>IMAGINE</b>{imagine}</div>
    <svg class="art2" width="950" height="440" viewBox="0 0 1080 500">{DEFS}{art}</svg>
    <div class="views2"><div><span class="tag tp">PLAIN</span><div class="plain">{plain}</div></div>
    <div class="nerd"><span class="tag tn">NERD</span><br>{nerd}</div></div>{P1.dots(k)}'''
    return P1.page(body, theme, CSS2.replace(P1.CSS,''))

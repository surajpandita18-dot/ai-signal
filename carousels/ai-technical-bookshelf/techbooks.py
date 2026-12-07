import os
D = os.path.dirname(os.path.abspath(__file__))
NM = D + '/../diffusion/node_modules/@fontsource'
OUT = D + '/techbooks'; os.makedirs(OUT, exist_ok=True)
N = 11

BG, PANEL, LINE, TXT, DIM = '#0D1015', '#141922', '#232A36', '#E6E9EF', '#6C7689'
KW, STR, NUM, FN, CM, OK = '#FF7AB2', '#9EE493', '#FFB86B', '#7CC7FF', '#6C7689', '#5EE6B5'

FONTS = f'''
@font-face{{font-family:M;src:url('file://{NM}/jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:M;src:url('file://{NM}/jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:G;src:url('file://{NM}/space-grotesk/files/space-grotesk-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:G;src:url('file://{NM}/space-grotesk/files/space-grotesk-latin-500-normal.woff2');font-weight:500}}
@font-face{{font-family:G;src:url('file://{NM}/space-grotesk/files/space-grotesk-latin-700-normal.woff2');font-weight:700}}
'''
CSS = FONTS + f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{BG};color:{TXT};font-family:G}}
.glow{{position:absolute;border-radius:50%;filter:blur(90px);opacity:.35}}
.grain{{position:absolute;inset:0;mix-blend-mode:screen;opacity:.06;pointer-events:none}}
.win{{position:absolute;left:44px;right:44px;top:44px;bottom:44px;background:{PANEL};border:2px solid {LINE};border-radius:22px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6)}}
.bar{{height:70px;border-bottom:2px solid {LINE};display:flex;align-items:center;padding:0 26px;gap:12px;background:#10141B}}
.dot{{width:16px;height:16px;border-radius:50%}}
.tab{{margin-left:22px;font-family:M;font-size:22px;color:{TXT};background:{PANEL};padding:22px 22px;border-left:2px solid {LINE};border-right:2px solid {LINE};border-top:3px solid {KW}}}
.ctr{{margin-left:auto;font-family:M;font-size:22px;color:{DIM}}}
.gut{{position:absolute;left:0;top:70px;bottom:54px;width:70px;border-right:2px solid {LINE};font-family:M;font-size:20px;color:#3A4352;text-align:right;padding:28px 14px 0 0;line-height:46px}}
.body{{position:absolute;left:104px;right:46px;top:110px}}
.status{{position:absolute;left:0;right:0;bottom:0;height:54px;background:#0F131A;border-top:2px solid {LINE};display:flex;align-items:center;gap:26px;padding:0 26px;font-family:M;font-size:20px;color:{DIM}}}
.m{{font-family:M}}
.cm{{color:{CM};font-family:M;font-size:26px}}
.kw{{color:{KW}}} .st{{color:{STR}}} .nu{{color:{NUM}}} .fn{{color:{FN}}} .ok{{color:{OK}}}
h1{{font-weight:700;font-size:92px;line-height:1;letter-spacing:-2px}}
h2{{font-weight:700;font-size:68px;line-height:1.05;letter-spacing:-1px}}
p{{font-size:38px;line-height:1.4;color:#C9CFDA}}
p b{{color:{TXT}}}
.code{{background:#0B0E13;border:2px solid {LINE};border-radius:14px;padding:22px 26px;font-family:M;font-size:29px;line-height:1.6;color:{TXT};white-space:pre}}
.badge{{display:inline-flex;align-items:center;gap:8px;border:2px solid {LINE};border-radius:999px;padding:6px 16px 6px 14px;font-family:M;font-size:22px;color:{TXT}}}
.free{{border-color:{OK};color:{OK}}}
.big{{position:absolute;right:56px;bottom:70px;font-family:M;font-weight:700;font-size:300px;line-height:1;color:transparent;-webkit-text-stroke:3px #2E3848}}
.meter{{letter-spacing:2px}}
.lbl{{font-family:M;font-size:22px;color:{DIM};letter-spacing:2px;text-transform:uppercase}}
.take{{border-left:6px solid {NUM};padding:4px 0 4px 24px;max-width:600px}}
'''
GRAIN = ('<svg class="grain" width="1080" height="1350"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .6 0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>')

def page(n, tab, inner, status='', glow=(KW, FN)):
    g = (f'<div class="glow" style="left:-120px;top:-80px;width:520px;height:520px;background:{glow[0]}"></div>'
         f'<div class="glow" style="right:-160px;bottom:-120px;width:620px;height:620px;background:{glow[1]}"></div>')
    gut = '<br>'.join(str(i) for i in range(1, 25))
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{g}<div class="win">'
            f'<div class="bar"><div class="dot" style="background:#FF5F57"></div><div class="dot" style="background:#FEBC2E"></div>'
            f'<div class="dot" style="background:#28C840"></div><div class="tab">{tab}</div><div class="ctr">{n:02d}/{N}</div></div>'
            f'<div class="gut">{gut}</div>{inner}<div class="status">{status}</div></div>{GRAIN}</body></html>')
    open(f'{OUT}/slide-{n}.html', 'w').write(html)

def meter(k):
    return '<span class="meter">' + ''.join(f'<span style="color:{NUM if i < k else "#2B3442"}">■</span>' for i in range(5)) + '</span>'

# ---------- 1 cover
page(1, 'bookshelf.sh', f'''
<div class="body" style="top:120px">
 <div class="m" style="font-size:30px;color:{DIM}">$ <span style="color:{TXT}">pip install ai-builder</span></div>
 <div class="m" style="font-size:28px;color:#FF6B6B;margin-top:14px">ERROR: missing dependencies (8)</div>
 <h1 style="margin-top:90px;font-size:124px">The AI<br>builder's<br><span style="color:{STR}">bookshelf.</span></h1>
 <p style="margin-top:50px;font-size:46px;color:{TXT}">8 technical books, in install order.<br><span class="ok">4 of them are free.</span> Legally.</p>
 <div class="code" style="margin-top:70px;font-size:30px"><span class="cm"># from: using AI</span>
<span class="cm"># to:   building it</span>
<span class="kw">for</span> book <span class="kw">in</span> shelf: <span class="fn">read</span>(book) <span class="cm"># swipe →</span></div>
</div>''', status=f'<span class="ok">● nerd lane</span><span>non-tech friends: skip guilt-free</span><span style="margin-left:auto">@thinksafari</span>')

# ---------- 2 roadmap
stages = [('00', 'Maths you actually need', '01', STR), ('01', 'Classic machine learning', '02', FN),
          ('02', 'Deep learning', '03 · 04', NUM), ('03', 'Large language models', '05 · 06', KW),
          ('04', 'Shipping real products', '07', OK), ('05', 'Learning from rewards', '08', '#C7A6FF')]
rows = ''.join(f'''<div style="display:flex;align-items:center;gap:22px;margin:0 0 30px">
 <div style="width:22px;height:22px;border-radius:50%;background:{c};box-shadow:0 0 18px {c}"></div>
 <div class="m" style="font-size:24px;color:{DIM};width:140px;white-space:nowrap">stage {s}</div>
 <div style="font-size:42px;font-weight:500;flex:1">{t}</div><div class="m" style="font-size:26px;color:{c}">#{b}</div></div>''' for s, t, b, c in stages)
page(2, 'roadmap.yaml', f'''
<div class="body">
 <div class="cm"># the install order</div>
 <h2 style="margin:14px 0 60px;font-size:76px">Don't start with LLMs.<br><span style="color:{NUM}">Start where they start.</span></h2>
 <div style="position:relative"><div style="position:absolute;left:10px;top:12px;bottom:32px;width:2px;background:{LINE}"></div>{rows}</div>
 <p style="margin-top:40px">Each book below: who it's for, what you'll build, the maths it needs, and my honest take.</p>
</div>''', status='<span>main ← 6 stages · 8 books</span>')

B = [
 ('01', 'maths.pdf', 'Mathematics for Machine Learning', 'Deisenroth, Faisal &amp; Ong · Cambridge UP, 2020', True,
  "Linear algebra, calculus and probability. Only the parts machine learning actually uses, nothing extra.",
  f'<span class="cm"># the one line all of ML runs on</span>\nw = w - lr * <span class="fn">grad</span>(loss, w)',
  "Read chapters 2, 5 and 6 first: linear algebra, calculus, probability. The rest can wait.", 1, 4, STR),
 ('02', 'hands_on_ml.ipynb', 'Hands-On Machine Learning with Scikit&#8209;Learn &amp; PyTorch', 'Aurélien Géron · O’Reilly, Oct 2025', False,
  "A long-time favourite for learning ML by doing, now rebuilt around PyTorch. You learn by running notebooks, not by reading proofs.",
  f'model.<span class="fn">fit</span>(X_train, y_train)\nmodel.<span class="fn">score</span>(X_test, y_test)  <span class="cm"># 0.94?</span>',
  "~880 pages. Do part 1 fully, then jump to what you need.", 2, 2, FN),
 ('03', 'udl.pdf', 'Understanding Deep Learning', 'Simon J.D. Prince · MIT Press, 2023', True,
  "The clearest diagrams in deep learning. Fun fact: the title is half a joke. The author says we still don't understand deep learning very well.",
  f'x → [<span class="fn">Linear</span>] → [<span class="fn">ReLU</span>] → [<span class="fn">Linear</span>] → ŷ\n<span class="cm"># every chapter, drawn</span>',
  "If you only read one deep learning book, make it this one.", 3, 3, NUM),
 ('04', 'little_book.pdf', 'The Little Book of Deep Learning', 'François Fleuret · free, formatted for your phone', True,
  "The whole field in about 150 phone-sized pages. Made for your commute. The author says the $40 copies on Amazon are unauthorized: get it from his site.",
  f'<span class="kw">assert</span> pages &lt; <span class="nu">200</span>\n<span class="kw">assert</span> fits_on(<span class="st">"phone"</span>)',
  "Read this first if #03 feels heavy. Then go back.", 2, 3, NUM),
 ('05', 'llm_from_scratch.py', 'Build a Large Language Model (From Scratch)', 'Sebastian Raschka · Manning, 2024', False,
  "You write a GPT-style model yourself, one piece at a time: tokenizer, attention, training, fine-tuning. On a normal laptop.",
  f'attn = <span class="fn">softmax</span>(Q @ K.T / <span class="fn">sqrt</span>(d)) @ V\n<span class="cm"># the heart of every GPT</span>',
  "The single best “aha” book on this list. Type the code, don't copy it.", 4, 3, KW),
 ('06', 'hands_on_llms.md', 'Hands-On Large Language Models', 'Jay Alammar &amp; Maarten Grootendorst · O’Reilly, 2024', False,
  "Using LLMs, not building them: embeddings, search, RAG, fine-tuning. Alammar is the person behind “The Illustrated Transformer”, and the book has the same drawings.",
  f'emb = model.<span class="fn">encode</span>(<span class="st">"king"</span>)\n<span class="fn">search</span>(emb, docs, top_k=<span class="nu">5</span>)',
  "Pair it with #05: one shows the engine, this one shows driving.", 3, 2, KW),
 ('07', 'ai_engineering.md', 'AI Engineering', 'Chip Huyen · O’Reilly, Dec 2024', False,
  "How to ship products on top of models: evaluation, RAG, agents, latency, cost. Huyen says it's been O’Reilly's most-read book since launch.",
  f'<span class="kw">if</span> <span class="kw">not</span> <span class="fn">evaluate</span>(app):\n    <span class="kw">raise</span> <span class="fn">Exception</span>(<span class="st">"don’t ship"</span>)',
  "Building AI products? Start here, even before #05.", 3, 1, OK),
 ('08', 'rl_intro.pdf', 'Reinforcement Learning: An Introduction', 'Richard Sutton &amp; Andrew Barto · 2nd ed., 2018', True,
  "Learning from rewards: the idea behind AlphaGo and today's reasoning models. Its two authors won the 2024 Turing Award, computing's top prize.",
  f'Q(s,a) += lr * (r + γ * <span class="fn">max</span>(Q(s′)) - Q(s,a))',
  "The deepest book here. Save it for last, read it slowly.", 5, 5, '#C7A6FF'),
]
for i, (num, tab, title, by, free, why, code, take, lvl, mth, col) in enumerate(B):
    fb = f'<span class="badge free">✓ free PDF</span>' if free else '<span class="badge">paid</span>'
    page(3 + i, tab, f'''
<div class="big">{num}</div>
<div class="body">
 <div class="cm">import book_{num}</div>
 <h2 style="margin-top:22px;max-width:{'840px' if len(title) > 34 else '700px'};color:{TXT}">{title}</h2>
 <div class="m" style="font-size:24px;color:{col};margin-top:18px">{by}</div>
 <div style="margin-top:22px">{fb}</div>
 <p style="margin-top:34px">{why}</p>
 <div class="lbl" style="margin-top:34px">what you'll do</div>
 <div class="code" style="margin-top:12px">{code}</div>
 <div class="take" style="margin-top:36px"><div class="lbl" style="color:{NUM}">my take</div><p style="margin-top:6px;color:{TXT}">{take}</p></div>
</div>''', status=f'<span>LEVEL {meter(lvl)}</span><span>MATHS {meter(mth)}</span><span style="margin-left:auto;color:{col}">stage {["00","01","02","02","03","03","04","05"][i]}</span>',
         glow=(col, '#1E2633'))

# ---------- 11 close
page(11, 'pick_your_path.py', f'''
<div class="body">
 <div class="cm"># you don't need all 8. pick a path.</div>
 <h2 style="margin:16px 0 50px;font-size:80px">Three ways<br>through the shelf.</h2>
 <div class="code" style="font-size:29px;line-height:1.9"><span class="kw">if</span> goal == <span class="st">"build AI apps"</span>:  read(<span class="nu">02</span>, <span class="nu">06</span>, <span class="nu">07</span>)
<span class="kw">if</span> goal == <span class="st">"understand LLMs"</span>: read(<span class="nu">04</span>, <span class="nu">05</span>)
<span class="kw">if</span> goal == <span class="st">"research"</span>:       read(<span class="nu">01</span>, <span class="nu">03</span>, <span class="nu">08</span>)</div>
 <p style="margin-top:50px;font-size:36px"><span class="lbl" style="color:{NUM}">why not “Deep Learning” (Goodfellow, 2016)?</span><br>Still a classic, but it came out a year before the Transformer. #03 covers the same ground, updated.</p>
 <div style="margin-top:56px;background:{TXT};color:#0D1015;border-radius:16px;padding:28px 32px;font-size:36px;line-height:1.35">
 <b style="color:#C2185B">Save</b> this before your next book order. <b style="color:#C2185B">Send</b> it to the friend who says “I want to get into AI”.</div>
</div>''', status='<span>Which number are you starting with? Comment below</span><span style="margin-left:auto">@thinksafari</span>')
print('ok')

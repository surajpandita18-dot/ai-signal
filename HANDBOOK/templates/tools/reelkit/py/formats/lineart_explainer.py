#!/usr/bin/env python3
"""Format template: lineart explainer (style lineart-black, the 'Every ML Algorithms Explained' look).
    python3 tools/reelkit/py/formats/lineart_explainer.py <reel-dir>      (normally run by: reelkit make lineart <reel-dir>)
Input: <reel-dir>/script.json (short form, visual tags, auto layout; see tools/reelkit/formats/script.template.json)
       or <reel-dir>/reel.json (long form: explicit items and positions). script.json wins; it is expanded into reel.json.
Output: lines.json + timeline.json.

Gates passed by construction (attention check, box check, retention rules):
- frame 0: the big hook (purple band, white text, highlight box) over a drawing that is already moving (draw-ons start at -0.7 s);
  frame-0 luma is ~45 (gate 25, our floor 40).
- never black: a faint #1C1C1C graph-paper grid on every frame (about 10% non-black pixels; blackdetect needs > 2%), header,
  algorithm name and typed caption always on; caption cards hold until the next one.
- never static: every scene has a floating camera (lateral +-7 px each second, slow push 0.25%/s), so no 2 s freeze.
- fixed safe positions: header 262, handle 425, name 520, stage 600-1080 (x <= 850), caption 1150, source 1232.
- re-hook slot: a beat with "rehook": true and no show gets a question mark + thinking figure.
- end-loop slot: "end" recaps the names as a purple icon row + CTA pill, then a seam replays frame 0 (loop SSIM ~0.99).
"""
import json, os, re, sys

TEXT = {'text', 'label', 'labels', 'name', 'sub', 't', 'left', 'right', 'xlabel', 'ylabel', 'chip', 'source', 'title', 'type', 'kind', 'id',
        'role', 'color', 'pose', 'face', 'icon', 'stick', 'prop', 'mode', 'box', 'hi', 'hiText', 'pointColor', 'color0', 'leftColor', 'rightColor', 'align', 'labelColor'}
plain = lambda s: re.sub(r'\*\*|\*|\[|\]', '', s)
norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
X1 = 850                                            # right edge for stage content (camera float + push stay inside x 888)

# ================================================================ short form: script.json -> reel dict
DATA = {   # scatter datasets in 0..1 (v up)
  'line':  [[0.08, 0.22], [0.16, 0.18], [0.24, 0.33], [0.33, 0.30], [0.41, 0.44], [0.5, 0.42], [0.58, 0.55], [0.66, 0.52], [0.74, 0.66], [0.86, 0.70], [0.93, 0.80]],
  'curve': None,
}
def _curve_data():
    f = lambda u: 0.12 + 1.9 * u - 1.45 * u * u; nz = [0.09, -0.08, 0.1, -0.09, 0.08, -0.1, 0.09, -0.08, 0.1, -0.07]
    return [[round(0.06 + 0.098 * i, 3), round(f(0.06 + 0.098 * i) + nz[i], 3)] for i in range(10)]
DATA['curve'] = _curve_data()
def lsq(P, deg):
    import itertools
    n = deg + 1; A = [[sum(u ** (i + j) for u, _ in P) for j in range(n)] for i in range(n)]; b = [sum(v * u ** i for u, v in P) for i in range(n)]
    for i in range(n):                                       # Gauss-Jordan
        piv = A[i][i]; A[i] = [x / piv for x in A[i]]; b[i] /= piv
        for r in range(n):
            if r != i: f = A[r][i]; A[r] = [x - f * y for x, y in zip(A[r], A[i])]; b[r] -= f * b[i]
    return b
CLUSTER_POS = {2: [(330, 840), (650, 840)], 3: [(300, 770), (650, 790), (470, 965)], 4: [(290, 740), (640, 740), (290, 980), (640, 980)]}
CL_COL = ['red', 'purple', 'green', 'amber']
POSES = {'stand', 'point', 'pointUp', 'cheer', 'think', 'shrug', 'hold', 'sad', 'write'}

def from_script(S, name):
    lines_all = []; beats = []; n = 0
    def line(say, role='normal', pause=None, speed=None):
        nonlocal n; n += 1; l = {'id': f'b{n}', 'say': say, 'role': role, 'pause': pause if pause is not None else (0.55 if role == 'idea' else 0.3)}
        if l['role'] == 'idea': l['role'] = 'normal'
        if speed: l['speed'] = speed
        lines_all.append(l); return l
    H = S['hook']; hs = H['say'] if isinstance(H['say'], list) else [H['say']]
    hb = {'lines': [line(s, 'hook', 0.3 if k < len(hs) - 1 else 0.5) for k, s in enumerate(hs)], 'show': []}
    hb['show'].append({'stick': H.get('pose', 'point'), 'x': 185, 'y': 1085, 'h': 280, 'at': -0.7, 'dur': 0.9, 'sfx': ''})
    hb['show'].append({'stroke': {'pts': [[320, 1010], [X1, 1010]]}, 'at': -0.5, 'dur': 0.8, 'lw': 4, 'sfx': ''})
    ic = H.get('icons', [])
    hc = ['amber', 'purple', 'green', 'red'] if S.get('look') == 'classic' else None
    if ic: hb['show'].append({**({'colors': hc[:len(ic)]} if hc else {}), 'icons': ic, 'labels': H.get('labels', [None] * len(ic)), 'x0': 400, 'x1': 795 if len(ic) > 1 else 590, 'y': 880, 's': 122, 'lw': 6 if hc else 5,
                              'ats': [-0.45 + 0.2 * k for k in range(len(ic))], 'at': -0.45, 'labelGap': 40})
    beats.append(hb)
    cur = None                                                # current scene (a beat dict in long form)
    for B in S['beats']:
        role = 'complex' if B.get('slow') else ('idea' if B.get('idea') else 'normal')
        l = line(B['say'], role, B.get('pause'), B.get('speed'))
        tags = list(B.get('show', []))
        if B.get('rehook') and not tags: tags = ['question', 'stick:think:wow']
        cont = (not B.get('name') and 'name' not in B) and (not tags or all(isinstance(t, str) and t.startswith('+') for t in tags))
        if cur is None or not cont:
            cur = {'lines': [], 'show': [], '_items': [], '_big': None}
            if 'name' in B: cur['name'] = B['name']; cur['sub'] = B.get('sub')
            beats.append(cur)
        cur['lines'].append(l)
        if B.get('source'): cur['source'] = B['source']
        for k, t in enumerate(tags): cur['_items'].append((l, k, t))
    E = S.get('end') or {}
    es = E.get('say', ['Free cheat sheet, link in bio.']); es = es if isinstance(es, list) else [es]
    eb = {'name': None, 'lines': [line(s, 'end' if k == len(es) - 1 else 'normal', 0 if k == len(es) - 1 else 0.3) for k, s in enumerate(es)], 'show': []}
    names = [b['name'] for b in beats if b.get('name')]
    eic = E.get('icons') or ['star'] * len(names)
    if names: eb['show'].append({'icons': eic[:len(names)], 'labels': E.get('labels', names), 'colors': ['purple'] * len(names), 'x0': 205 if len(names) > 2 else 330,
                                 'x1': 735 if len(names) > 2 else 650, 'y': 780, 's': 120, 'ats': [0.15 + 0.45 * k for k in range(len(names))], 'at': 0.15})
    beats.append(eb)
    for b in beats:
        if '_items' in b: b['show'] = layout(b); b.pop('_items'); b.pop('_big')
    return {'look': S.get('look', 'default'), 'name': S.get('name', name), 'header': S['title'], 'hook': {'text': H['text'], 'sub': H.get('sub'), 'px': H.get('px', 120), 'y': 250, 'subY': H.get('subY'), 'icons': H.get('icons'), 'coverPx': H.get('coverPx'), 'iconY': H.get('iconY'), 'coverY': H.get('coverY')},
            'music': {'file': S.get('music', 'curious-explainer/ES_Fragment - Lennon Hutton.mp3')}, 'end': {'pill': E.get('pill', 'Free ML cheat sheet: link in bio')},
            'beats': beats}

def layout(b):
    """visual tags of one scene -> positioned items. Big items (scatter, clusters, tree, forest) take the stage; a figure goes left;
    icons, chips, text and meters fill rows; each beat's row items replace the previous beat's."""
    out = []; parsed = []
    for (l, k, t) in b['_items']:
        if isinstance(t, dict): parsed.append((l, k, '_raw', [t], None)); continue
        t = t.lstrip('+'); at = None
        if '@' in t: t, w = t.rsplit('@', 1); at = f'{l["id"]}:{norm(w)}'
        kind, _, arg = t.partition(':'); parsed.append((l, k, kind, arg.split('|') if arg else [], at))
    kinds = [p[2] for p in parsed]
    big = next((x for x in kinds if x in ('scatter', 'clusters', 'tree', 'forest')), None)
    has_stick = 'stick' in kinds
    T = lambda l, k, at: at or f'{l["id"]}~0+{0.15 + 0.4 * k:.2f}'
    frac = lambda l, f: f'{l["id"]}~{f}'
    # ---- figure
    stick = None
    for (l, k, kind, a, at) in parsed:
        if kind != 'stick': continue
        pose = a[0] if a and a[0] in POSES else 'stand'; face = a[1] if len(a) > 1 else ('wow' if pose == 'think' else 'smile')
        if stick is None:
            stick = {'stick': pose, 'face': face, 'x': 175 if big else 200, 'y': 1060, 'h': 220 if big else 250, 'at': T(l, k, at)}
            if big in ('scatter', 'clusters', 'forest'): stick = None; continue        # those fill the stage: no room for a figure
            out.append(stick)
        else: stick.setdefault('poses', []).append([T(l, k, at), pose])
    # ---- big item
    if big == 'scatter':
        S0 = next(p for p in parsed if p[2] == 'scatter'); a = S0[3]
        data = DATA['curve'] if 'curve' in a or any(p[2] == 'scatter' and set(p[3]) & {'wiggle', 'curve', 'flat'} for p in parsed) else DATA['line']
        box = [330, 660, 480, 340] if (has_stick and False) else [250, 660, 540, 340]
        sc = {'scatter': {'box': box, 'xlabel': (a[1] if len(a) > 1 else ''), 'ylabel': (a[2] if len(a) > 2 else ''), 'points': data, 'pointsAt': T(S0[0], S0[1], S0[4]), 'stagger': 0.07, 'fits': []},
              'at': T(S0[0], S0[1], S0[4]), 'sfx': 'blip'}
        fits = sc['scatter']['fits']
        for (l, k, kind, a, at) in parsed:
            if kind != 'scatter': continue
            for f in a:
                ft = at or frac(l, 0.35)
                if f in ('line', 'flat'):
                    c0, c1 = lsq(data, 1) if f == 'line' else (sum(v for _, v in data) / len(data) - 0.06, 0.12)
                    fits.append({'kind': 'line', 'a': round(c0, 3), 'b': round(c1, 3), 'at': ft, 'dur': 0.7, 'color': 'red' if f == 'flat' else 'purple', 'label': 'too simple' if f == 'flat' else 'model', 'lu': 0.98, 'lv': round(min(0.95, c0 + c1 + 0.1), 2)})
                elif f == 'wiggle': fits.append({'kind': 'wiggle', 'over': 2.2, 'at': ft, 'dur': 1.2, 'color': 'amber', 'label': 'memorised', 'lu': 0.98, 'lv': 1.0})
                elif f == 'curve':
                    c = lsq(data, 2); fits.append({'kind': 'curve', 'c': [round(x, 3) for x in c] + [0], 'at': ft, 'dur': 0.9, 'color': 'green', 'label': 'good fit', 'lu': 0.98, 'lv': 0.38})
                elif f == 'new': sc['scatter']['newPoint'] = {'u': 0.69, 'v': 0.68, 'at': ft, 'color': 'ink', 'label': 'new question', 'dx': -60, 'dy': -50}
        for i in range(len(fits) - 1): fits[i]['out'] = fits[i + 1]['at']; fits[i]['dim'] = 0.25
        out.append(sc)
    elif big == 'clusters':
        S0 = next(p for p in parsed if p[2] == 'clusters'); a = S0[3]; kk = int(a[0]) if a and a[0].isdigit() else 3; kk = min(4, max(2, kk))
        labs = next((x.split(',') for x in a if ',' in x), [None] * kk); sort = 'sort' in a
        G = [{'x': x, 'y': y, 'n': 12, 'spread': 68, 'color': CL_COL[g], 'label': labs[g] if g < len(labs) else None} for g, (x, y) in enumerate(CLUSTER_POS[kk])]
        if kk == 3: G[2]['ly'] = -232
        if kk == 4: G[0]['ly'] = G[1]['ly'] = -232
        l0 = S0[0]; steps = {p[3][0]: (p[0], p[4]) for p in parsed if p[2] == 'clusters' and p[3] and p[3][0] in ('centres', 'centers', 'assign', 'rings')}
        def st(name, f): l, at = steps.get(name, (None, None)); return at or (frac(l, 0.2) if l else frac(l0, f))
        cl = {'groups': G, 'mode': 'sort' if sort else 'kmeans', 'box': [200, 670, 600, 370], 'seed': 7, 'stagger': 0.03, 'assign': {'at': st('assign', 0.55), 'dur': 0.8 if not sort else 1.1}, 'rings': {'at': st('rings', 0.85)}}
        if not sort: cl['centres'] = {'at': st('centres' if 'centres' in steps else 'centers', 0.3), 'init': [[520, 700], [380, 900], [720, 990], [600, 1000]][:kk],
                                      'steps': [[st('assign', 0.55) + '+0.5', 0.6, 0.6], [st('rings', 0.85) + '-0.6', 1.0, 0.6]], 'color': 'ink'}
        out.append({'clusters': cl, 'at': T(l0, S0[1], S0[4]), 'sfx': 'blip'})
    elif big == 'tree':
        S0 = next(p for p in parsed if p[2] == 'tree'); a = S0[3] + ['', '', ''][len(S0[3]):]
        tr = {'x': 590 if stick else 492, 'y': 690, 'w': 400, 'h': 200, 'nodes': [{'t': a[0]}, {'t': a[1], 'c': 'red'}, {'t': a[2], 'c': 'green'}]}
        for (l, k, kind, a2, at) in parsed:
            if kind == 'tree' and a2 and a2[0] in ('check', 'cross'): tr['mark'] = {'at': at or frac(l, 0.5), 'kind': a2[0], 'x': tr['x'], 'y': 1000, 's': 40}
            if kind == 'tree' and a2 and a2[0].startswith('path'): tr['path'] = {'at': at or frac(l, 0.4), 'leaf': int(a2[0][5:] or 1), 'color': 'green'}
        out.append({'tree': tr, 'at': T(S0[0], S0[1], S0[4])})
    elif big == 'forest':
        S0 = next(p for p in parsed if p[2] == 'forest'); m = int(S0[3][0]) if S0[3] and S0[3][0].isdigit() else 7; m = max(3, min(7, m))
        vote = next(((p[0], p[3], p[4]) for p in parsed if p[2] == 'forest' and p[3] and p[3][0] == 'vote'), None)
        yes = int(vote[1][1]) if vote and len(vote[1]) > 1 else m - 2
        xs = [170 + (X1 - 30 - 170) * i / (m - 1) for i in range(m)]; noyes = set(range(m)) - set(sorted(range(m), key=lambda i: (i * 3) % m)[:yes])
        for i, x in enumerate(xs):
            tr = {'x': round(x), 'y': 800, 'w': 80, 'h': 80, 'mini': True, 'nodes': [None] * 7}
            if vote: tr['mark'] = {'at': (vote[2] or frac(vote[0], 0.3)) + f'+{0.1 * i:.1f}', 'kind': 'cross' if i in noyes else 'check'}
            out.append({'tree': tr, 'at': T(S0[0], S0[1], S0[4]) + f'+{0.1 * i:.1f}', 'sfx': 'tick' if i == 0 else ''})
    # ---- rows (per beat; a later beat's row replaces the earlier one)
    beats_rows = {}
    for (l, k, kind, a, at) in parsed:
        if kind in ('icon', 'check', 'cross', 'question', 'chip', 'text', 'meter', '_raw'): beats_rows.setdefault(l['id'], []).append((l, k, kind, a, at))
    order = [l['id'] for l in b['lines'] if l['id'] in beats_rows]
    for j, lid in enumerate(order):
        R = beats_rows[lid]; nxt = order[j + 1] if j + 1 < len(order) else None
        win = {'in': f'{lid}~0', **({'out': f'{nxt}~0', 'fo': 0.2} if nxt else {})}
        icons = [r for r in R if r[2] in ('icon', 'check', 'cross', 'question')]; chips = [r for r in R if r[2] == 'chip']
        texts = [r for r in R if r[2] == 'text']; meters = [r for r in R if r[2] == 'meter']
        for r in R:
            if r[2] == '_raw': out.append({**r[3][0], **{k2: v for k2, v in win.items() if k2 not in r[3][0]}})
        if icons:
            if big:                                                # corner badge
                for i, (l, k, kind, a, at) in enumerate(icons[:2]):
                    nm, colr = (a[0] if a else 'star', 'ink') if kind == 'icon' else (kind, {'check': 'green', 'cross': 'red', 'question': 'purple'}[kind])
                    out.append({'icon': nm, 'x': 800 - 110 * i, 'y': 650, 's': 70, 'color': colr, 'at': T(l, k, at), **win, 'sfx': 'chime' if kind == 'check' else 'blip'})
            else:
                nI = len(icons); x0, x1 = (400, 780) if stick else (230, 760); s = 170 if nI == 1 else 130 if nI <= 3 else 105
                y = 790 if (chips or texts or meters) else 830
                for i, (l, k, kind, a, at) in enumerate(icons):
                    nm, colr = (a[0], a[2] if len(a) > 2 else 'ink') if kind == 'icon' else (kind, {'check': 'green', 'cross': 'red', 'question': 'purple'}[kind])
                    x = (x0 + x1) / 2 if nI == 1 else x0 + (x1 - x0) * i / (nI - 1)
                    out.append({'icon': nm, 'x': round(x), 'y': y, 's': s, 'color': colr, 'label': a[1] if kind == 'icon' and len(a) > 1 and a[1] else None,
                                'labelColor': colr if colr != 'ink' else 'grey', 'at': T(l, k, at), **win, 'sfx': 'chime' if kind == 'check' else 'tick'})
        rowY = 1020 if not big or big in ('tree', 'forest') else None
        if chips and rowY:
            nC = len(chips); x0, x1 = (420, 760) if stick and not big else (230, 754)
            for i, (l, k, kind, a, at) in enumerate(chips):
                x = (x0 + x1) / 2 if nC == 1 else x0 + (x1 - x0) * i / (nC - 1)
                out.append({'chip': a[0], 'x': round(x), 'y': rowY, 'color': a[1] if len(a) > 1 else 'ink', 'size': 34, 'at': T(l, k, at), **win, 'sfx': 'blip'})
        elif texts and rowY:
            l, k, kind, a, at = texts[0]; out.append({'text': a[0], 'x': 560 if stick and not big else 492, 'y': rowY, 'size': 40, 'color': 'grey', 'at': T(l, k, at), 'in': T(l, k, at), 'fi': 0.3, **({'out': win['out'], 'fo': 0.2} if 'out' in win else {})})
        if meters and not big:
            l, k, kind, a, at = meters[0]; v = float(a[2]) if len(a) > 2 else 0.85
            out.append({'meter': {'x': 192, 'y': 960, 'w': 600, 'left': a[0] if a else 'no', 'right': a[1] if len(a) > 1 else 'yes', 'v': {'keys': [[frac(l, 0.3), 0.5], [frac(l, 0.8), v, 'eo']]}}, 'at': T(l, k, at), **win})
    dropped = [p[2] for p in parsed if p[2] in ('chip', 'text', 'meter') and big in ('scatter', 'clusters')]
    if dropped: print(f'   note: {", ".join(dropped)} dropped in a {big} scene (no room); put them in the next beat')
    return out

# ================================================================ long form -> lines.json + timeline.json
def build(R, C):
    B = C['beats']; lines = []
    for b in B:
        for l in b['lines']:
            o = {'id': l['id'], 'text': l['say'], 'role': l.get('role', 'normal'), 'pause': l.get('pause', 0.3)}
            if 'speed' in l: o['speed'] = l['speed']
            lines.append(o)
    json.dump({'lines': lines}, open(f'{R}/lines.json', 'w'), indent=1)
    first = lambda b: b['lines'][0]['id']
    def conv(v, b, key=None):
        if isinstance(v, dict): return {k: conv(x, b, k) for k, x in v.items()}
        if isinstance(v, list): return [conv(x, b, key) for x in v]
        if not isinstance(v, str) or key in TEXT: return v
        m = re.fullmatch(r':([^+\-#.]+)(#\d+)?(\.end)?([+-][\d.]+)?', v)
        if m:
            w = norm(m.group(1)); lid = next((l['id'] for l in b['lines'] if w in [norm(x) for x in plain(l['say']).split()]), None)
            if lid is None: raise SystemExit(f'beat {first(b)}: no word "{w}" in its lines')
            return f'@{lid}:{w}{m.group(2) or ""}{m.group(3) or ""}{m.group(4) or ""}'
        m = re.fullmatch(r'~([\d.]+)([+-][\d.]+)?', v)
        if m: return f'@{first(b)}~{m.group(1)}{m.group(2) or ""}'
        if re.fullmatch(r'[a-z]\w*(~[\d.]+|:[\w\']+(#\d+)?(\.end)?)([+-][\d.]+)*', v): return '@' + v
        return v
    def absT(b, at):
        if isinstance(at, (int, float)): return f'@{first(b)}+{at}' if at >= 0 else f'@{first(b)}-{-at}'
        return at
    # check that every word anchor exists (fail early, before any voice)
    for b in B:
        words = {l['id']: [norm(x) for x in plain(l['say']).split()] for l in b['lines']}
        for m in re.finditer(r'"@?(b?\w+):([a-z0-9\']+)', json.dumps(conv(b.get('show', []), b))):
            lid, w = m.group(1).lstrip('@'), m.group(2)
            if lid in words and w not in words[lid] and not any(x.startswith(w) for x in words[lid]): raise SystemExit(f'line {lid}: no word "{w}" in "{plain(next(l["say"] for l in b["lines"] if l["id"] == lid))}"')
    scenes, cues = [], []
    classic = C.get('look') == 'classic'          # classic = the 3k-view original: pure black, no grid, no hook band, no camera float
    if not classic: scenes.append({'id': 'paper', 'from': 0, 'to': '@end', 'components': [{'type': 'bg.paper', 'guard': False}]})
    names = []
    for i, b in enumerate(B):
        sid = f'v{i}'; start = 0 if i == 0 else f'@{first(b)}'
        nxt = f'@{first(B[i + 1])}' if i + 1 < len(B) else '@end-0.45'
        comps = []
        for it in b.get('show', []):
            it = conv(it, b); comps += expand(it)
            if it.get('sfx', 'tick'): cues.append({'at': absT(b, it.get('at', 0)), 'type': it.get('sfx', 'tick'), 'g': it.get('g', 0)})
        for s in b.get('sfx', []): cues.append({'at': absT(b, conv(s['at'], b)), 'type': s['type'], 'g': s.get('g', 0)})
        if b.get('source'): comps.append({'type': 'source', 'text': b['source'], 'x': 492, 'size': 28, 'color': 'grey', 'in': 0.4, 'fi': 0.3, 'space': 'screen', 'y': 1232})
        if i == 0 and not classic:
            hk = C['hook']; nl = hk.get('lines') or 3; px = hk.get('px', 120); y = hk.get('y', 250)
            subY = hk.get('subY') or (y + round(px * 1.08 * est_lines(hk['text'], px)) + 85)
            comps.insert(0, {'type': 'marker', 'text': hk['text'], 'x': 492, 'y': y, 'px': px, 'maxW': 770, 'at': -1, 'hiFull': True, 'space': 'screen',
                             **({'hi': 'amber', 'hiText': 'bg', 'px': max(px, 128), 'maxW': 820} if classic else {'hi': 'ink', 'hiText': 'bg', 'band': {'color': 'purple', 'pad': 40, 'to': max(760, subY + 50) if hk.get('sub') else 760}})})
            if hk.get('sub'): comps.insert(1, {'type': 'text', 'text': hk['sub'], 'x': 492, 'y': subY, 'size': hk.get('subPx', 58), 'role': 'serif', 'color': 'ink', 'space': 'screen'})
        scenes.append({'id': sid, 'from': start, 'to': nxt, **({} if classic else {'camera': f'c{i}'}), 'alpha': {'keys': [[f'{nxt}-0.22', 1], [f'{nxt}-0.04', 0, 'lin']]}, 'components': comps})
        if 'name' in b: names.append((i, b['name'], b.get('sub')))
    cams = {}
    for i, b in enumerate(B):           # floating camera: +-7 px sideways each second, a slow push; frame 0 = its first key
        st = '0' if i == 0 else f'@{first(b)}'; K = []
        for j in range(40):
            s = round(1.0 + min(0.03, 0.0025 * j), 4); tx = 492 + (0 if j == 0 else (7 if j % 2 else -7)); ty = 820 + (0 if j == 0 else (-4 if j % 2 else 4))
            K.append([(0 if i == 0 else st) if j == 0 else (f'{st}+{j}' if i else j), {'s': s, 'fx': 492, 'fy': 820, 'tx': tx, 'ty': ty}, 'eio'])
        cams[f'c{i}'] = K
    for j, (i, nm, sub) in enumerate(names):
        if not nm: continue
        b = B[i]; st = f'@{first(b)}'; en = f'@{first(B[names[j + 1][0]])}' if j + 1 < len(names) else '@end-0.45'
        cc = [{'type': 'typewriter', 'text': nm, 'x': 492, 'y': 520, 'size': 66, 'role': 'algo', 'color': 'purple', 'glow': 0, 'at': b.get('nameAt', 0.05), 'dur': 0.4}]
        if sub: cc.append({'type': 'text', 'text': sub, 'x': 492, 'y': 578, 'size': 36, 'role': 'serif', 'color': 'grey', 'in': 0.3, 'fi': 0.3})
        scenes.append({'id': f'name{j}', 'from': st, 'to': en, 'alpha': {'keys': [[f'{en}-0.22', 1], [f'{en}-0.04', 0, 'lin']]}, 'components': cc})
        cues.append({'at': f'{st}+0.05', 'type': 'sweep', 'g': -4})
    hook_end = f'@{first(B[1])}'; CE = C['hook'].get('coverHold', 1.25)   # classic: the cover is the opening shot until CE s
    hin = CE - 0.25 if classic else f'{hook_end}-0.1'; hfi = 0.25 if classic else 0.3

    hud = [{'type': 'title', 'text': C['header'], 'align': 'center', 'cx': 492, 'x': 492, 'y': 262, 'px': 64, 'maxW': 800, 'role': 'title',
            'letterSpacing': '-1px', 'in': hin, 'fi': hfi, 'at': hin},
           {'type': 'text', 'text': '@thinksafari', 'x': 492, 'y': 425, 'size': 28, 'role': 'sansMed', 'color': 'dim', 'in': hin, 'fi': hfi, 'guard': False},
           {'type': 'caption.type', 'x': 492, 'y': 1150, 'size': 58, 'maxW': 800, 'maxWords': 6, 'hold': 2.5}]
    scenes.append({'id': 'hud', 'hud': True, 'from': 0, 'to': '@end-0.5', 'alpha': {'keys': [['@end-0.75', 1], ['@end-0.5', 0, 'lin']]}, 'components': hud})
    if classic:   # cover = the opening shot (0..CE s): the thumbnail IG/YT show on frame 0, voice starts under it at ~0.15 s, a slow push keeps it moving,
                  # then it dissolves into the drawing (Suraj 15 Dec: great cover on every reel, but attention must not drop)
        hk = C['hook']; cv = [{'type': 'marker', 'text': hk['text'], 'x': 492, 'y': hk.get('coverY') or 470, 'px': hk.get('coverPx') or 136, 'maxW': 740, 'maxLines': 3, 'at': -1, 'hiFull': True,
                               'hi': 'amber', 'hiText': 'bg'}]
        if hk.get('sub'): cv.append({'type': 'text', 'text': hk['sub'], 'x': 492, 'y': hk.get('subY') or 760, 'size': 60, 'role': 'serif', 'color': 'purple'})
        ci = hk.get('icons') or []
        if ci: cv += expand({'icons': ci, 'labels': [None] * len(ci), 'colors': (['amber', 'purple', 'green', 'red'] * 2)[:len(ci)], 'x0': 250 if len(ci) > 2 else 340,
                             'x1': 734 if len(ci) > 2 else 644, 'y': hk.get('iconY') or 1070, 's': 170, 'lw': 7, 'at': -2, 'dur': 0.3})
        cover = {'id': 'cover', 'from': 0, 'to': CE, 'camera': 'ccov', 'alpha': {'keys': [[CE - 0.25, 1], [CE, 0, 'eio']]}, 'components': [{'type': 'bg.fill', 'color': '#000000', 'space': 'screen'}] + cv}
        scenes.append(cover); cams['ccov'] = [[0, {'s': 1.0, 'fx': 492, 'fy': 820, 'tx': 492, 'ty': 820}, 'lin'], [CE, {'s': 1.06, 'fx': 492, 'fy': 820, 'tx': 492, 'ty': 800}, 'lin']]
    if C.get('end', {}).get('pill'):
        lb = B[-1]; scenes.append({'id': 'endpill', 'from': f'@{lb["lines"][-1]["id"]}', 'to': '@end-0.45', 'alpha': {'keys': [['@end-0.67', 1], ['@end-0.47', 0, 'lin']]},
                                   'components': [{'type': 'pill', 'text': C['end']['pill'], 'x': 492, 'y': 1015, 'align': 'center', 'px': 34, 'at': 0.1, 'fill': 'ink', 'color': 'bg'}]})
        cues.append({'at': f'@{lb["lines"][-1]["id"]}+0.1', 'type': 'chime', 'g': -4})
    scenes.append({'id': 'seam', 'from': '@end-0.45', 'to': '@end', 'components': [{'type': 'seam', 'replay': ['cover'] if classic else ['v0'], 'fade': [0, 0.3], 'clock': 'loop'}]})
    mu = C.get('music', {})
    TL = {**({'float': False} if classic else {}), 'name': C['name'], 'style': 'lineart-black', 'fps': 30, 'variants': ['ig', 'yt'], 'workers': 3, 'cover_at': C.get('cover_at', 0),
          'cameras': cams, 'scenes': scenes,
          'music': {'file': mu.get('file', 'curious-explainer/ES_Fragment - Lennon Hutton.mp3'), 'under_db': 19.5, 'min_under_db': 18, 'duck_db': 6, 'ride': not classic,   # classic: a steady bed, no swells in the pauses
                   
                    'sections': [{'at': 0, 'until': '@end', 'from': mu.get('from', 0), 'fi': 0, 'fo': 0.5}]},
          'cues': [c for c in cues if c['type']]}
    json.dump(TL, open(f'{R}/timeline.json', 'w'), indent=1)
    print(f'wrote {R}/lines.json ({len(lines)} lines, {sum(len(plain(l["text"]).split()) for l in lines)} words) and timeline.json ({len(scenes)} scenes, {len(TL["cues"])} cues)')

def est_lines(text, px, maxW=770):
    w = [len(x.replace('*', '')) * px * 0.6 for x in text.split()]; L, cur = 1, 0; sp = px * 0.28
    for x in w:
        if cur and cur + sp + x > maxW: L += 1; cur = x
        else: cur += (sp if cur else 0) + x
    return L

def expand(it):
    it = dict(it); it.pop('sfx', None); it.pop('g', None)
    if 'type' in it: return [it]
    if 'stick' in it: p = {'type': 'stick', 'pose': it.pop('stick'), 'x': 300, 'y': 1040, 'h': 280, 'at': 0, 'dur': 0.8}; p.update(it); return [p]
    if 'icon' in it: p = {'type': 'icon', 'name': it.pop('icon'), 'x': 492, 'y': 800, 's': 130, 'at': 0, 'dur': 0.6}; p.update(it); return [p]
    if 'icons' in it:
        N = it['icons']; n = len(N); x0, x1 = it.get('x0', 200), it.get('x1', 784); at = it.get('at', 0); gap = it.get('gap', 0.35); L = it.get('labels', [None] * n)
        ats = it.get('ats') or [at + k * gap if isinstance(at, (int, float)) else at for k in range(n)]
        cols = it.get('colors') or [it.get('color', 'ink')] * n
        return [{'type': 'icon', 'name': N[k], 'x': x0 + (x1 - x0) * (k / (n - 1) if n > 1 else 0.5), 'y': it.get('y', 800), 's': it.get('s', 120), 'at': ats[k],
                 'dur': it.get('dur', 0.6), 'label': L[k], 'color': cols[k], 'lw': it.get('lw', 5), 'labelGap': it.get('labelGap', 44),
                 **({'in': it['in']} if 'in' in it else {}), **({'out': it['out']} if 'out' in it else {})} for k in range(n)]
    for k, ty in (('scatter', 'scatter.fit'), ('tree', 'tree'), ('clusters', 'clusters'), ('meter', 'meter'), ('stroke', 'stroke')):
        if k in it: p = {'type': ty, **it.pop(k)}; p.update(it); return [p]
    if 'chip' in it: p = {'type': 'chip', 'text': it.pop('chip'), 'x': 492, 'y': 800}; p.update(it); return [p]
    if 'text' in it: p = {'type': 'text', 'x': 492, 'y': 800, 'size': 40, 'role': 'serif', 'color': 'ink'}; p.update(it); return [p]
    raise SystemExit(f'unknown item {it}')

def main(R):
    if os.path.exists(f'{R}/script.json'):
        C = from_script(json.load(open(f'{R}/script.json')), os.path.basename(R.rstrip('/')))
        json.dump(C, open(f'{R}/reel.json', 'w'), indent=1)
    else: C = json.load(open(f'{R}/reel.json'))
    build(R, C)

if __name__ == '__main__': main(os.path.abspath(sys.argv[1]))

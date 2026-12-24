#!/usr/bin/env python3
"""money-ladder: the founder money story in the FOUNDED look (r15 Higgsfield "$10M gone -> $5.4B", our best founder reel).
Real footage/photos full-bleed, a hard cut on a spoken word about every 1.0-1.3 s, slow Ken Burns on everything,
1-3 word glow captions (caps, centre), white idea cards ("TWICE.", "SO HE QUIT."), logo cards, ticking counters on every
money number, amber name tags and source chips, a riser into the turn, the music dropping out on the twist word.
Story spine: loss + payoff as a gap -> credentials in punchy beats -> why he quit -> the low point -> the turn ->
money ladder (0.6-1 s cards, counters) -> pattern break ("the strangest part isn't a number") -> twist that calls back -> verdict.

Usage:  python3 build.py <reel-dir> --init | python3 build.py <reel-dir> [--full] [--stage ...]   (see TEMPLATE.md)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '_lib'))
import tk
from tk import fill, word

NAME = 'money-ladder'
SAMPLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json')
ASSET_DIRS = ('photos', 'footage', 'stock', 'cut', 'receipts')
WHITE_CARD = '#F4F4F2'
PRESET = {
    'style': 'metro-doc', 'lead': 0.0, 'wlead': 0.06,
    'voice': tk.VOICE_FENRIR,
    'post_grade': tk.GRADE_DOC,
    'music': {'file': 'curious-explainer/ES_Fragment - Lennon Hutton.mp3', 'under_db': 19, 'min_under_db': 16, 'duck_db': 4, 'smooth': 'atempo=0.95,bass=g=4:f=90',
              'sections': [{'at': 0, 'until': '@end-4.2', 'from': 0.0, 'fi': 0.05, 'fo': 0.3, 'gain': 3, 'af': 'atempo=0.95,bass=g=8:f=80,lowshelf=f=160:g=2'}]},
    'captions': {'type': 'captions', 'mode': 'glow', 'upper': True, 'size': 54, 'weight': 800, 'y': 960, 'maxW': 720, 'glow': 1.3, 'pop': 'fade', 'maxWords': 3},
}
TAG = dict(x=492, y=1105, size=40, weight=900, color='#F5A623', ls='3px', pop=0.08, plate='rgba(0,0,0,.62)')
CHIP = dict(x=492, y=1196, size=44, weight=800, ls='3px', color='#F5B800', pop=0.1, plate='rgba(0,0,0,.7)')

def card_white(lines):   # FOUNDED white idea card: [[text, at, y, size], ...]
    return [fill(WHITE_CARD)] + [word(t, a, 492, y, sz, color='#0A0A0A', weight=900, ls='-1px', shadow='rgba(0,0,0,0)', sx=0.9) for t, a, y, sz in lines]

# ================================================================= beat types -> components
def b_raw(r, s): return r.expand(s['comps'])
def b_pic(r, s):
    """real clip or photo, full bleed, slow push. clips: trim clamped to (length - 1.8 s)."""
    k = {kk: v for kk, v in s.items() if kk not in ('at', 'beat', 'tag', 'note', 'file', 'trim', 'fxp')}
    f = s.get('file')
    if f and f.endswith('.mp4'): return [r.clip(f, s.get('trim', 1.0), s.get('fxp', 0.5), clamp=1.8, **k)]
    if f: return [r.photo(f, s.get('fxp', 0.5), **{kk: v for kk, v in k.items() if kk != 'push'})]
    return [fill('#0B0B0C')]
def b_money(r, s):
    """a real US $100 bill (QC: never euros/zloty under "$"), 4 crops x 3 scales so repeats never look the same."""
    i = s.get('i', 0); usd = r.S.get('money_photo')
    if not usd: return [fill('#0B0B0C')]
    return [r.photo(usd, [0.3, 0.65, 0.45, 0.75][i % 4], 1.1 + 0.12 * (i % 3), None, look=s.get('look', 'cyan'), dim=s.get('dim', 0.35))]
def b_card(r, s):
    """white idea card, captions off (big black condensed words): lines [[text, at, y, size]]"""
    return card_white(s['lines'])
def b_logo_card(r, s):
    """white card with one logo (Snap / Goldman / Intel / Nvidia), optional serif sub-line."""
    f = s['logo']; w, h = tk.png_size(r.path(f)); bw = 560 if w / h > 1.6 else 420; bh = bw * h / w
    out = [fill(WHITE_CARD), dict(type='kin.receipt', src=f, box=[492 - bw / 2, 860 - bh / 2, bw, 0], bg=None, shadow=False, zoom=[1.0, 1.05], pop=0.18, dur=1.2)]
    if s.get('sub'): out.append(word(s['sub'], 0.15, 492, 1100, 64, serif=True, color='#2A2A2A', shadow='rgba(0,0,0,0)', ls='0px'))
    return out
def b_black(r, s): return [fill(s.get('color', '#0B0B0C'))]   # under a counter
BEATS = {'raw': b_raw, 'pic': b_pic, 'money': b_money, 'card': b_card, 'logo_card': b_logo_card, 'black': b_black}


def gen(r):
    S, P = r.S, PRESET
    hold = tk.deep_merge(P['voice'], S.get('voice'))['hold']
    r.end = END = round(r.L1(S['lines'][-1]['id']) + hold, 2)   # r15: the reel ends `hold` s after the last word
    sh = []
    for l in S['lines']:
        for s in l.get('shots', []):
            t0 = round(r.t(s.get('at', '@' + l['id'])), 2)
            comps = r.rel(BEATS[s.get('beat', 'pic')](r, s) + r.expand(s.get('extra', [])), t0)
            sh.append((t0, comps, s.get('tag')))
    sh.sort(key=lambda x: x[0])
    if sh and sh[0][0] > 0: sh[0] = (0.0,) + sh[0][1:]   # the first shot always opens the reel (frame 0)
    assert all(a[0] < b[0] for a, b in zip(sh, sh[1:])), [(a[0], b[0]) for a, b in zip(sh, sh[1:]) if a[0] >= b[0]]
    base, top, NOCAP = [], [], []
    for i, (t, comps, tag) in enumerate(sh):
        b = sh[i + 1][0] if i + 1 < len(sh) else END
        if b - t < 0.04: continue
        base.append({'id': f'sh{i:03d}', 'from': t, 'to': round(b, 2), 'components': comps})
        if any(c.get('type') == 'bg.fill' and c['color'] == WHITE_CARD for c in comps): NOCAP.append((t, b))
        if tag: top.append({'id': f'tag{i:03d}', 'from': round(t + 0.05, 2), 'to': round(min(b, t + 1.6), 2), 'components': [word(tag, 0.0, **TAG)]})
    # counters: numbers tick (0.09 s a step), never sit still (K1); captions off while they run
    for n, c in enumerate(S.get('counters', [])):
        t0, t1 = r.t(c['at']), r.t(c['until']); vals = c['vals']; y = c.get('y', 880); step = (t1 - t0) / len(vals); dt = min(step, 0.09)
        tid = c.get('id', f'cnt{n}')
        for k, v in enumerate(vals):
            a = round(t0 + k * dt, 3); b = round(t0 + (k + 1) * dt, 3) if k + 1 < len(vals) else round(t1, 3)
            top.append({'id': f'{tid}{k:02d}', 'from': a, 'to': b, 'components': [word(c['fmt'].format(v=v), 0.0, 492, y, c.get('size', 150), weight=900, color=c.get('color', '#FFFFFF'), pop=0.001)]})
        if c.get('sub'): top.append({'id': f'{tid}sub', 'from': round(t0 + len(vals) * 0.09, 2), 'to': round(t1, 2),
                                     'components': [word(c['sub'], 0.0, 492, y + 120, 54, color='#F5A623', weight=900, ls='6px', pop=0.06)]})
        NOCAP.append((t0, t1))
    for a, b, txt in S.get('chips', []):   # source chips (N4)
        t0 = round(r.t(a), 2); top.append({'id': f'chip{t0}', 'from': t0, 'to': round(r.t(b), 2), 'components': [word(txt, 0.0, **CHIP)]})
    spans = tk.spans_without(NOCAP + [tuple(r.span(a, b)) for a, b in S.get('hide', [])], END)
    cp = {**P['captions'], **(S.get('captions') or {})}
    caps = {'id': 'caps', 'from': 0, 'to': '@end', 'components': [{**cp, 'from': round(a_, 2), 'until': round(b_, 2), 'hits': S.get('hits', {})} for a_, b_ in spans if b_ - a_ > 0.15]}
    scenes = base + [caps, {'id': 'tail_black', 'from': END - 0.04, 'to': END + 0.2, 'components': [fill('#000000')]}] + top
    C = S.get('cover') or {}
    cov = C.get('png', 'out/cover.png')
    if r.have(cov): scenes.append({'id': 'cover', 'from': 0, 'to': C.get('to', 1.0), 'fo': C.get('fo', 0.04), 'components': [dict(type='doc.media', src=cov, kb={'from': {'s': 1.0}, 'to': {'s': 1.0}})]})
    r.sfx_list(S.get('sfx'), -12, 1.4)
    return scenes, {'voice': tk.deep_merge(P['voice'], S.get('voice')), 'name': S['name']}


if __name__ == '__main__':
    tk.main(sys.modules[__name__])

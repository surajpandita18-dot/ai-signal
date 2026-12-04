"""Shared helpers for @thinksafari carousel decks: import these instead of copy-pasting from the last deck.

    import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))
    import deck as K

Every helper returns an HTML string. Positions are slide-local px (0..1080 × 0..1350); K.slide(i, ...) places a
slide in the panorama. Text helpers set data-role so tools/lint.cjs counts words exactly; art gets data-art for measure.cjs.
See kit/README.md and kit/example/build.py.
"""
import html as _html, glob, os, re, subprocess

# ---------------------------------------------------------------- paths
KIT = os.path.dirname(os.path.abspath(__file__))
CAROUSELS = os.path.dirname(KIT)
NODE_MODULES = os.path.join(CAROUSELS, 'diffusion', 'node_modules')
FONTSOURCE = os.path.join(NODE_MODULES, '@fontsource')
PHOTOS = os.path.expanduser(os.environ.get('KIT_PHOTOS', '~/Projects/ai-signal/series/carousels/photos'))

# ---------------------------------------------------------------- brand tokens (from ai-metro-map/metro3.py)
W, H, MARGIN = 1080, 1350, 72
PAPER, INK, GRID, MUTE, BODY = '#F4F2EC', '#1C1C1C', '#E2DED3', '#5E5A52', '#3A3832'
BLUE, GREY, GREEN, RED, GOLD, PURPLE = '#1F5FBF', '#8C8C86', '#1E8A4C', '#D0202E', '#F2B33D', '#7A4FB5'
LB, LG, LR = '#9DBBFF', '#5FD08F', '#FF7A7A'      # light accents for text on photos
ON_PHOTO, ON_PHOTO_MUTE = '#EEE9DD', '#CFC9BC'


# ---------------------------------------------------------------- fonts
def font_face(family, package, weight, style='normal'):
    """@font-face for a @fontsource package in diffusion/node_modules (latin subset)."""
    f = f'{FONTSOURCE}/{package}/files/{package}-latin-{weight}-{style}.woff2'
    if not os.path.exists(f):
        raise FileNotFoundError(f'font file missing: {f} (run npm install in carousels/diffusion)')
    return f"@font-face{{font-family:'{family}';src:url('file://{f}');font-weight:{weight};font-style:{style}}}"


FONTS = '\n'.join([font_face('OV', 'overpass', w) for w in (400, 600, 700, 900)] +
                  [font_face('PM', 'ibm-plex-mono', w) for w in (400, 600)])


# ---------------------------------------------------------------- small text helpers
def nw(t):
    """Keep a phrase on one line (licences, 'Lee Sedol 4–1.', quoted pills, equations)."""
    return f'<span style="white-space:nowrap">{t}</span>'


# Overpass (OV) draws '·' with zero advance, so it sits off-centre ("1950 ·A"). Use SEP between items in OV text.
SEP = ' <span class="sep">·</span> '


LICENCE_RE = re.compile(r'(CC BY(?:-SA)? \d\.\d|CC0|public domain)', re.I)


def nowrap_licences(t):
    """Wrap every licence string in nowrap so 'CC BY-SA 4.0' never breaks."""
    return LICENCE_RE.sub(lambda m: nw(m.group(1)), t)


def licence_ok(lic):
    s = re.sub(r'\s+', ' ', lic.strip().lower())
    return s in ('public domain', 'cc0') or bool(re.fullmatch(r'cc by(-sa)? \d\.\d( [a-z]{2,3})?', s))


def _box(x, y, w=None, h=None):
    return f'left:{x}px;top:{y}px' + (f';width:{w}px' if w else '') + (f';height:{h}px' if h else '')


def ml(x, y, t, c=None, pk=None, role='art-label'):
    """Mono label (map station, chart label). Not counted toward words (FEEDBACK v4); pass role='label' for a legend line that is."""
    tag = f'<span class="pk" style="background:{c}">{pk}</span>' if pk else ''
    return f'<div class="ml" data-role="{role}" style="{_box(x, y)};color:{c or INK}">{t}{tag}</div>'


def mb(x, y, t):
    """One-line body row (24px, nowrap), e.g. a station explainer. Counted."""
    return f'<div class="mb" data-role="body" style="{_box(x, y)}">{t}</div>'


def headline(x, y, w, t, size=None, on='paper', color=None):
    """Headline (data-role=headline). on='paper' = ink on paper; on='photo' = white with shadow over a photo."""
    st = _box(x, y, w) + (f';font-size:{size}px' if size else '') + (f';color:{color}' if color else '')
    return f'<div class="{"ovh" if on == "photo" else "h1"}" data-role="headline" style="{st}">{t}</div>'


def body(x, y, w, t, on='paper', size=None):
    """Body text (data-role=body, ≥24px)."""
    st = _box(x, y, w) + (f';font-size:{size}px' if size else '')
    return f'<div class="{"ovb" if on == "photo" else "b2"}" data-role="body" style="{st}">{t}</div>'


def source(x, y, w, t, on='paper'):
    """Source line, 22px mono (data-role=credit: not counted)."""
    return f'<div class="{"ovs" if on == "photo" else "srcl"}" data-role="credit" style="{_box(x, y, w)}">{nowrap_licences(t)}</div>'


def kicker(x, y, t):
    """Running header (chrome: not counted)."""
    return f'<div class="kick" data-role="chrome" style="{_box(x, y)}">{t}</div>'


def closer(x, y, w, t):
    """CTA box on the last slide (data-role=closer: that slide's cap is 45 words)."""
    return f'<div class="cta" data-role="closer" style="{_box(x, y, w)}">{t}</div>'


def screenshot(x, y, w, h, inner, cls='board'):
    """The one save/screenshot card per deck: data-role=screenshot (words exempt) + data-art."""
    return f'<div class="{cls}" data-role="screenshot" data-art style="{_box(x, y, w, h)}">{inner}</div>'


# ---------------------------------------------------------------- chrome (data-role=chrome: not counted, kept ≥16px from art)
def counter(i, n, dark=False):
    """'03 / 10' page counter, top right."""
    return f'<div class="ctr" data-role="chrome" style="left:{W - 232}px;color:{"#BDB8AC" if dark else MUTE}">{i:02d} / {n:02d}</div>'


def banner(label, sub='', color=BLUE, dark=False):
    """Line banner: coloured pill + subtitle, top left."""
    s = f'<span class="bsub" style="color:{"#F4F2EC" if dark else INK}">{sub}</span>' if sub else ''
    return f'<div class="ban" data-role="chrome" style="left:{MARGIN}px"><span class="pill" style="background:{color}">{label}</span>{s}</div>'


def next_bar(text):
    """NEXT bar at the bottom: name the hero of the next slide. Never on the last slide."""
    return (f'<div class="next" data-role="chrome" style="left:{MARGIN}px;width:{W - 2 * MARGIN}px"><span class="nl">NEXT</span>'
            f'<span class="nv">{text}</span><span class="na">→</span></div>')


# ---------------------------------------------------------------- photos + credits
CREDITS = []   # caption credit lines, in slide order; credits_text() joins them


def _split_row(line):
    return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', line.strip().strip('|'))]


def read_credit(slug, short_name):
    """Row for <short_name>.<ext> from PHOTOS/<slug>/CREDITS.md as a dict (file, author, licence, source, description).
    Works with kit/commons.py tables and older hand-made ones (any table with File / Author / Licence columns). Raises if missing."""
    path = os.path.join(PHOTOS, slug, 'CREDITS.md')
    if not os.path.exists(path):
        raise FileNotFoundError(f'no credits file: {path} (get photos with kit/commons.py get … --slug {slug})')
    lines = open(path).read().splitlines()
    for k in range(len(lines) - 1):
        if not (lines[k].startswith('|') and re.match(r'^\|\s*:?-', lines[k + 1])):
            continue
        cols = [c.lower() for c in _split_row(lines[k])]
        col = lambda *names: next((cols.index(nm) for nm in names if nm in cols), None)
        cf, ca, cl = col('file'), col('author', 'artist'), col('licence', 'license')
        if None in (cf, ca, cl):
            continue
        for row in lines[k + 2:]:
            if not row.startswith('|'):
                break
            c = _split_row(row)
            fname = c[cf].strip('`* ') if cf < len(c) else ''
            if os.path.splitext(fname)[0] == short_name:
                g = lambda i: c[i] if i is not None and i < len(c) else ''
                return {'file': fname, 'author': g(ca), 'licence': g(cl), 'source': g(col('source page', 'source', 'page')),
                        'description': g(col('description', 'in the frame'))}
    raise KeyError(f'{short_name} has no row in {path}')


def photo_path(slug, short_name):
    fs = [f for f in sorted(glob.glob(os.path.join(PHOTOS, slug, short_name + '.*'))) if not f.endswith('.md')]
    if not fs:
        raise FileNotFoundError(f'no photo {short_name}.* in {os.path.join(PHOTOS, slug)}')
    return fs[0]


def photo_panel(slug, short_name, x, y, w, h, pos='center', zoom=1, grad=.5, caption=''):
    """Bleed photo panel with its credit inside on a dark gradient.
    Credit = '<caption> · <author> · <licence>' read from CREDITS.md (raises if the file, row or photo is missing,
    or if the licence is not public domain / CC0 / CC BY x.x / CC BY-SA x.x). Licence is nowrap. Recorded for credits_text().
    pos/zoom: object-position and scale (the scale grows from pos). grad: gradient height as a share of the panel."""
    r = read_credit(slug, short_name)
    lic = 'public domain' if r['licence'].lower() == 'public domain' else r['licence']
    if not licence_ok(lic):
        raise ValueError(f'{short_name}: licence "{lic}" is not on the allowlist')
    src = photo_path(slug, short_name)
    plain = ' · '.join(p for p in (caption, r['author'], lic) if p)
    CREDITS.append(plain)
    cr = ' · '.join([_html.escape(p) for p in (caption, r['author']) if p] + [nw(lic)])
    pl, pr = max(16, MARGIN - x), max(16, x + w - (W - MARGIN))
    return (f'<div class="pan" data-art data-photo style="{_box(x, y, w, h)}">'
            f'<img src="file://{src}" style="object-position:{pos};transform:scale({zoom});transform-origin:{pos}">'
            f'<div class="grad" data-cap style="height:{grad * 100:.0f}%"></div>'
            f'<div class="pcr" data-cap data-role="credit" style="padding-left:{pl}px;padding-right:{pr}px">{cr}</div></div>')


def credits_text():
    """Caption line: every photo credit used so far, ' · '-joined (paste into the Instagram caption)."""
    return ' · '.join(CREDITS)


def reset_credits():
    CREDITS.clear()


# ---------------------------------------------------------------- page assembly
BASE_CSS = f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:{PAPER};position:relative;overflow:hidden;font-family:OV;color:{INK}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({GRID} 1.5px,transparent 1.5px),linear-gradient(90deg,{GRID} 1.5px,transparent 1.5px);background-size:54px 54px;opacity:.55}}
.grain{{position:absolute;inset:0;mix-blend-mode:multiply;opacity:.12;pointer-events:none}}
.sl{{position:absolute;top:0;width:{W}px;height:{H}px}}
.sl>div,.sl>svg{{position:absolute}}
.sep{{font-family:PM;font-weight:400}}
.kick{{font-family:PM;font-size:24px;letter-spacing:3px;color:{MUTE}}}
.h1{{font-weight:900;font-size:68px;line-height:1.04;letter-spacing:-1.5px;text-wrap:balance}}
.b2{{font-size:34px;line-height:1.3;color:{BODY};text-wrap:pretty}}
.srcl{{font-family:PM;font-size:22px;line-height:1.35;color:{MUTE}}}
.ovh{{font-weight:900;font-size:60px;line-height:1.04;letter-spacing:-1px;color:#fff;text-wrap:balance;text-shadow:0 2px 14px rgba(0,0,0,.6)}}
.ovb{{font-size:34px;line-height:1.3;color:{ON_PHOTO};text-wrap:pretty}}
.ovs{{font-family:PM;font-size:22px;line-height:1.35;color:{ON_PHOTO_MUTE}}}
.ml{{font-family:PM;font-weight:600;font-size:22px;letter-spacing:1px;white-space:nowrap}}
.mb{{font-size:24px;line-height:1.25;color:{BODY};white-space:nowrap}}
.pk{{display:inline-block;color:#fff;font-size:22px;padding:3px 9px 1px;border-radius:4px;margin-left:10px;vertical-align:2px}}
.ctr{{position:absolute;top:64px;width:160px;text-align:right;font-family:PM;font-size:24px}}
.ban{{position:absolute;top:54px;display:flex;align-items:center;gap:16px;z-index:3}}
.pill{{color:#fff;font-weight:900;font-size:26px;letter-spacing:2px;padding:9px 18px 5px;border-radius:40px}}
.bsub{{font-weight:700;font-size:28px}}
.next{{position:absolute;top:1258px;height:62px;background:{INK};color:#fff;border-radius:8px;display:flex;align-items:center;padding:4px 24px 0;gap:20px}}
.nl{{font-family:PM;font-size:22px;letter-spacing:2px;color:{GOLD}}}
.nv{{font-weight:700;font-size:30px;flex:1}}
.na{{font-weight:900;font-size:34px}}
.pan{{overflow:hidden;background:#222}}
.pan img{{display:block;width:100%;height:100%;object-fit:cover}}
.grad{{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(rgba(14,14,12,0),rgba(14,14,12,.86) 62%,rgba(14,14,12,.94))}}
.pcr{{position:absolute;left:0;right:0;bottom:12px;font-family:PM;font-size:22px;line-height:1.3;color:#D2CCBF}}
.cta{{background:{INK};color:#fff;border-radius:8px;padding:26px 30px;font-size:32px;line-height:1.36}}
.cta b{{color:{GOLD}}}
.board{{background:#1F1E1B;border-radius:12px;padding:26px 32px;color:#F4F2EC}}
'''

GRAIN = ('<svg class="grain" width="100%" height="100%"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" '
         'numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .45 0 0 0 0 .4 0 0 0 .9 0"/></filter>'
         '<rect width="100%" height="100%" filter="url(#n)"/></svg>')


def slide(i, inner):
    """Slide i (1-based) as a 1080-wide block; in a panorama it sits at x = (i-1)·1080."""
    return f'<div class="sl" style="left:{(i - 1) * W}px">{inner}</div>'


def page(slides, css='', under='', over='', grid=True):
    """Whole HTML document. slides: list of slide() strings (one per slide; one element = one per-slide page).
    under: HTML painted beneath the slides (a route SVG spanning the panorama); over: above them (grain is added)."""
    n = len(slides)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{BASE_CSS}'
            f'body{{width:{W * n}px;height:{H}px}}{css}</style></head><body>'
            f'{"<div class=grid></div>" if grid else ""}{under}{"".join(slides)}{over}{GRAIN}</body></html>')


def write(out_dir, slides, css='', under='', panorama=True, name='deck.html'):
    """Write the deck: one panorama file (returns its path) or slide-1.html … slide-N.html (returns out_dir)."""
    os.makedirs(out_dir, exist_ok=True)
    if panorama:
        p = os.path.join(out_dir, name)
        open(p, 'w').write(page(slides, css, under))
        return p
    for i, s in enumerate(slides, 1):
        s = re.sub(r'(<div class="sl" style="left:)\d+px', r'\g<1>0px', s, count=1)
        open(os.path.join(out_dir, f'slide-{i}.html'), 'w').write(page([s], css))
    return out_dir


# ---------------------------------------------------------------- render, gates, alt text
def _node(script, *args):
    print(flush=True)
    env = dict(os.environ, NODE_PATH=NODE_MODULES)
    return subprocess.run(['node', script, *map(str, args)], env=env, cwd=CAROUSELS)


def render(html_path, out_dir, prefix, n, panorama=True):
    """PNG slides <prefix>-slide-N.png + contact.png + strip.png via kit/render.cjs.
    panorama=False: html_path is the folder holding slide-1.html … slide-N.html."""
    r = _node(os.path.join(KIT, 'render.cjs'), os.path.abspath(html_path), os.path.abspath(out_dir), prefix, n,
              *([] if panorama else ['--per-slide']))
    if r.returncode:
        raise RuntimeError('render failed')


def gates(out_dir, n, pan_file=None):
    """Run tools/measure.cjs and tools/lint.cjs; True only if both print ALL PASS."""
    env = dict(os.environ, NODE_PATH=NODE_MODULES, **({'PAN': pan_file} if pan_file else {}))
    ok = True
    for tool in ('measure.cjs', 'lint.cjs'):
        print(f'--- {tool}', flush=True)
        ok &= subprocess.run(['node', os.path.join(CAROUSELS, 'tools', tool), os.path.abspath(out_dir), str(n)], env=env).returncode == 0
    return ok


def alt_text(sentences, out_dir='.'):
    """Write alt.txt: one plain sentence per slide, pasted into Instagram's alt-text field at upload."""
    os.makedirs(out_dir, exist_ok=True)
    p = os.path.join(out_dir, 'alt.txt')
    open(p, 'w').write(''.join(f'Slide {i}: {s.strip()}\n' for i, s in enumerate(sentences, 1)))
    return p

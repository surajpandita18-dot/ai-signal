#!/usr/bin/env python3
"""Wikimedia Commons photo finder for carousel decks. Stdlib only.

  python3 kit/commons.py search "<query>" --slug <deck> [--n 8] [--min 1200]
      Lists free-licence candidates: title, size, licence, artist, page URL.
  python3 kit/commons.py get "File:Title.jpg" --slug <deck> --as <short-name> [--force]
      Downloads to ~/Projects/ai-signal/series/carousels/photos/<slug>/<short-name>.<ext>
      (a 1920px thumb when the original is wider than 2400px) and appends a row to that folder's CREDITS.md.

Photos never go into the repo. Override the photo root with KIT_PHOTOS=/path.
Licence allowlist: public domain, CC0, CC BY x.x, CC BY-SA x.x. Anything else is filtered out / refused.
"""
import argparse, datetime, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

API = 'https://commons.wikimedia.org/w/api.php'
UA = 'thinksafari-carousel-kit/1.0 (educational; contact via repo)'
PHOTOS = os.path.expanduser(os.environ.get('KIT_PHOTOS', '~/Projects/ai-signal/series/carousels/photos'))
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
MAX_W = 2400      # originals wider than this are fetched as a thumb
THUMB_W = 1920    # largest standard Commons thumbnail step <= 2400 (non-standard widths come back unscaled)
HEADER = '| File | Source page | Author | Licence | Licence URL | Size | Description |'
OK_MIME = ('image/jpeg', 'image/png', 'image/tiff', 'image/webp')


def licence_ok(lic):
    """True for public domain, CC0, CC BY x.x, CC BY-SA x.x (a ported suffix like 'de' is fine)."""
    s = re.sub(r'\s+', ' ', (lic or '').strip().lower())
    return s in ('public domain', 'cc0', 'cc-0', 'cc0 1.0', 'cc zero') or bool(re.fullmatch(r'cc by(-sa)? \d\.\d( [a-z]{2,3})?', s))


def norm_licence(lic):
    s = (lic or '').strip()
    if s.lower() in ('public domain',):
        return 'public domain'
    if s.lower().startswith('cc0') or s.lower() in ('cc-0', 'cc zero'):
        return 'CC0'
    return s


def strip_html(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = re.sub(r'\s+', ' ', html.unescape(s)).strip()
    return re.sub(r'\s*\(\s*(category|talk|contribs)\s*\)', '', s)


def fetch(url, timeout=30, tries=5):
    """GET with the kit's User-Agent; backs off on 429/503 (Commons rate-limits bursts)."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or k == tries - 1:
                if e.code == 429:
                    sys.exit('Commons rate limit (429): wait a minute and retry; log "Commons rate-limited" in NOTES if it persists.')
                raise
            wait = max(int(e.headers.get("Retry-After") or 0), (5, 15, 30, 60)[min(k, 3)])
            print(f'  (Commons said {e.code}; retrying in {wait}s)', file=sys.stderr)
            time.sleep(wait)


def api(**params):
    params.update(format='json', formatversion='2')
    return json.loads(fetch(API + '?' + urllib.parse.urlencode(params)))


def info(page):
    ii = (page.get('imageinfo') or [{}])[0]
    md = ii.get('extmetadata') or {}
    g = lambda k: (md.get(k) or {}).get('value', '')
    return {
        'title': page.get('title', ''), 'w': ii.get('width', 0), 'h': ii.get('height', 0), 'mime': ii.get('mime', ''),
        'url': ii.get('url', ''), 'thumb': ii.get('thumburl', ''), 'tw': ii.get('thumbwidth', 0), 'th': ii.get('thumbheight', 0),
        'page': ii.get('descriptionurl', ''), 'licence': norm_licence(strip_html(g('LicenseShortName'))),
        'licence_url': strip_html(g('LicenseUrl')), 'artist': strip_html(g('Artist')) or 'Unknown author',
        'desc': strip_html(g('ImageDescription')), 'date': strip_html(g('DateTimeOriginal')),
    }


def search(a):
    d = api(action='query', generator='search', gsrsearch=a.query, gsrnamespace=6, gsrlimit=min(50, a.n * 5),
            prop='imageinfo', iiprop='url|size|mime|extmetadata')
    pages = sorted((d.get('query') or {}).get('pages', []), key=lambda p: p.get('index', 0))
    shown = skipped = 0
    for p in pages:
        f = info(p)
        if f['mime'] not in OK_MIME or f['w'] < a.min or not licence_ok(f['licence']):
            skipped += 1
            continue
        shown += 1
        print(f"{shown}. {f['title']}\n   {f['w']}x{f['h']} · {f['licence']} · {f['artist'][:80]}\n   {f['page']}")
        if f['desc']:
            print(f"   {f['desc'][:140]}")
        if shown >= a.n:
            break
    print(f"\n{shown} shown · {skipped} skipped (licence not on allowlist, not a photo, or < {a.min}px wide)")
    if shown:
        print(f'get one: python3 kit/commons.py get "<File:…>" --slug {a.slug} --as <short-name>')


def cell(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ').strip()


def get(a):
    title = a.title if a.title.startswith('File:') else 'File:' + a.title
    d = api(action='query', titles=title, prop='imageinfo', iiprop='url|size|mime|extmetadata', iiurlwidth=THUMB_W)
    pages = (d.get('query') or {}).get('pages', [])
    if not pages or pages[0].get('missing') or not pages[0].get('imageinfo'):
        sys.exit(f'not found on Commons: {title}')
    f = info(pages[0])
    if not licence_ok(f['licence']):
        sys.exit(f"refused: licence '{f['licence']}' is not on the allowlist (public domain, CC0, CC BY x.x, CC BY-SA x.x)")
    use_thumb = f['w'] > MAX_W and '/thumb/' in f['thumb']
    if f['mime'] == 'image/tiff' and '/thumb/' in f['thumb']:
        use_thumb = True  # browsers can't show TIFF: take Commons' JPEG rendering
    if f['w'] > MAX_W and not use_thumb:
        print(f"  note: Commons offered no {THUMB_W}px thumb; saving the {f['w']}px original", file=sys.stderr)
    url = f['thumb'] if use_thumb else f['url']
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower().replace('.jpeg', '.jpg') or '.jpg'
    folder = os.path.join(PHOTOS, a.slug)
    if os.path.commonpath([os.path.abspath(folder), REPO]) == REPO:
        sys.exit(f'refused: {folder} is inside the repo; photos live outside it (set KIT_PHOTOS)')
    os.makedirs(folder, exist_ok=True)
    out = os.path.join(folder, a.short + ext)
    if os.path.exists(out) and not a.force:
        sys.exit(f'exists: {out} (use --force to replace)')
    data = fetch(url, timeout=120)
    with open(out, 'wb') as fh:
        fh.write(data)
    w, h = (f['tw'], f['th']) if use_thumb else (f['w'], f['h'])
    size = f"{w}x{h}" + (f" (orig {f['w']}x{f['h']})" if use_thumb else '')
    desc = (f['desc'][:220] + ('…' if len(f['desc']) > 220 else '')) + (f" ({f['date'][:40]})" if f['date'] else '')
    row = '| ' + ' | '.join(cell(x) for x in (f'`{a.short}{ext}`', f['page'], f['artist'], f['licence'], f['licence_url'], size, desc)) + ' |'
    cred = os.path.join(folder, 'CREDITS.md')
    text = open(cred).read() if os.path.exists(cred) else ''
    lines = text.splitlines()
    headers = [l.strip() for l, nxt in zip(lines, lines[1:]) if l.startswith('|') and nxt.startswith('|---')]
    with open(cred, 'a') as fh:
        if not text:
            fh.write(f'# {a.slug}: photo credits\n\nFrom Wikimedia Commons via kit/commons.py; licence = the file page\'s LicenseShortName.\n'
                     'CC BY / CC BY-SA need a credit line (author, licence). CC BY-SA: an edited (cropped/graded) image stays CC BY-SA.\n\n')
        elif not headers or headers[-1] != HEADER:   # file uses another table layout: start our own table below it
            fh.write(('' if text.endswith('\n') else '\n') + f'\n## Added by kit/commons.py ({datetime.date.today()})\n\n')
        if not headers or headers[-1] != HEADER:
            fh.write(HEADER + '\n|---|---|---|---|---|---|---|\n')
        fh.write(row + '\n')
    print(f"saved {out}\n  {size} · {f['licence']} · {f['artist'][:80]}\n  credit row → {cred}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('search')
    s.add_argument('query'); s.add_argument('--slug', required=True); s.add_argument('--n', type=int, default=8); s.add_argument('--min', type=int, default=1200)
    g = sub.add_parser('get')
    g.add_argument('title'); g.add_argument('--slug', required=True); g.add_argument('--as', dest='short', required=True); g.add_argument('--force', action='store_true')
    a = ap.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', a.slug) or (a.cmd == 'get' and not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', a.short)):
        sys.exit('slug and --as must be simple names (letters, digits, _ . -)')
    search(a) if a.cmd == 'search' else get(a)


if __name__ == '__main__':
    main()

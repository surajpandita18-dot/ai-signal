#!/usr/bin/env python3
"""Add a finished reel's assets to the shared remake library (hard links, so no extra disk).

  python3 remake_lib.py add  <reel_dir> [--show NAME --show-skip kw1,kw2]
  python3 remake_lib.py find <word> [<word> ...]     # search INDEX.tsv

Library: ~/Projects/ai-signal/assets/remake-lib (local only, never in the public repo).
  people/<name>/   clips, photos, cut-outs of a person (first known name in the file name)
  shows/<name>/    footage from one long source (e.g. MAFIA the GAME Ep 1), via --show
  topics/<word>/   company / topic footage (anduril, yc, ...)
  stock/           stock clips + photos (st*, pexels, mixkit), textures
  3d/              3D icon PNGs
INDEX.tsv: one row per file: lib path, kind, tags, source reel, original path.
Hard links: deleting a reel folder later keeps the library copy.
"""
import os, sys, csv, re

LIB = os.path.expanduser('~/Projects/ai-signal/assets/remake-lib')
PEOPLE = {  # keyword in file/dir name -> person folder
    'altman': 'sam-altman', 'trae': 'trae-stephens', 'luckey': 'palmer-luckey', 'thiel': 'peter-thiel',
    'karp': 'alex-karp', 'liv': 'liv-boeree', 'moxie': 'moxie-marlinspike', 'solana': 'mike-solana',
    'garry_tan': 'garry-tan', 'zuckerberg': 'mark-zuckerberg', 'dylan_field': 'dylan-field',
    'bryan_johnson': 'bryan-johnson', 'musk': 'elon-musk', 'karpathy': 'andrej-karpathy',
}
TOPICS = ['anduril', 'yc', 'palantir', 'openai', 'nvidia']
MEDIA = ('.mp4', '.mov', '.webm', '.jpg', '.jpeg', '.png', '.webp', '.wav', '.mp3')


def classify(rel, show, show_skip):
    low = rel.lower()
    base = os.path.basename(low)
    if '/3d/' in '/' + low:
        return '3d', ['3d']
    if base.startswith(('st', 'tex_')) and re.match(r'(st\d|tex_)', base) or 'pexels' in low or 'mixkit' in low:
        return 'stock', ['stock']
    tags = [p for k, p in PEOPLE.items() if k in low]
    tags += [t for t in TOPICS if re.search(rf'(^|[_/]){t}([_/.]|$)', low)]
    if show and '/footage/' in '/' + low and not any(k in low for k in show_skip):
        return f'shows/{show}', [show] + tags
    if tags and tags[0] in PEOPLE.values():
        return f'people/{tags[0]}', tags
    if tags:
        return f'topics/{tags[0]}', tags
    return 'misc', ['misc']


def add(reel, show=None, show_skip=()):
    reel = os.path.abspath(reel)
    name = os.path.basename(reel)
    src_root = os.path.join(reel, 'assets')
    idx_path = os.path.join(LIB, 'INDEX.tsv')
    os.makedirs(LIB, exist_ok=True)
    rows = []
    if os.path.exists(idx_path):
        rows = list(csv.reader(open(idx_path), delimiter='\t'))[1:]
    have = {r[4] for r in rows}
    n = 0
    for root, _, files in os.walk(src_root):
        for f in sorted(files):
            if not f.lower().endswith(MEDIA):
                continue
            src = os.path.join(root, f)
            rel = os.path.relpath(src, src_root)
            if src in have:
                continue
            folder, tags = classify(rel, show, show_skip)
            # cut-outs live in per-shot dirs (cut/<shot>/inst1.png): keep the dir name in the file name
            fname = rel.replace('/', '__') if rel.startswith('cut/') else f
            dst_dir = os.path.join(LIB, folder)
            os.makedirs(dst_dir, exist_ok=True)
            dst = os.path.join(dst_dir, fname)
            if os.path.exists(dst):
                dst = os.path.join(dst_dir, f'{name[:3]}_{fname}')
            os.link(src, dst)
            kind = 'cutout' if rel.startswith('cut/') else os.path.splitext(f)[1][1:]
            rows.append([os.path.relpath(dst, LIB), kind, ','.join(tags), name, src])
            n += 1
    # keep the reel's source notes (URLs, timestamps) next to the library
    notes = os.path.join(LIB, 'sources')
    os.makedirs(notes, exist_ok=True)
    for doc in ('SOURCES.md', 'assets/SOURCE.tsv', 'assets/audio/SYNC.md'):
        p = os.path.join(reel, doc)
        if os.path.exists(p):
            d = os.path.join(notes, f'{name}__{os.path.basename(doc)}')
            if not os.path.exists(d):
                os.link(p, d)
    with open(idx_path, 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t')
        w.writerow(['lib_path', 'kind', 'tags', 'from_reel', 'original'])
        w.writerows(sorted(rows))
    print(f'{name}: added {n} files, library has {len(rows)}')


def find(words):
    rows = list(csv.reader(open(os.path.join(LIB, 'INDEX.tsv')), delimiter='\t'))[1:]
    for r in rows:
        line = ' '.join(r).lower()
        if all(w.lower() in line for w in words):
            print(os.path.join(LIB, r[0]), '|', r[2])


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('add', 'find'):
        sys.exit(__doc__)
    if a[0] == 'find':
        find(a[1:])
    else:
        show = a[a.index('--show') + 1] if '--show' in a else None
        skip = a[a.index('--show-skip') + 1].split(',') if '--show-skip' in a else []
        add(a[1], show, skip)

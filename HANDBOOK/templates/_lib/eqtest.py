#!/usr/bin/env python3
"""Equivalence test without voice or render: the original reel gen.py and the template build.py run on the SAME fake
resolved.json (lines at ~2.9 words/s); their timeline.json outputs are compared. Source reel folders are only read
(gen.py + lines.json + timeline.json copied into a scratch dir, assets symlinked).
usage: python3 _lib/eqtest.py <reel-folder-name in reels/> <format> [extra paths to symlink]   (needs out/subtitles_en.srt for real sentence timing)
Used for step 5 of INDEX.md "How to add a new template"."""
import json, os, re, shutil, subprocess, sys
IG = '/Users/surajpandita/Projects/ai-signal/series/ig-studio'
reel, fmt = sys.argv[1], sys.argv[2]
SRC = f'{IG}/reels/{reel}'; TPL = f'{IG}/templates/{fmt}'
import tempfile
W = os.path.join(os.environ.get('EQ_DIR', tempfile.gettempdir()), 'reel-eqtest', fmt)
shutil.rmtree(W, ignore_errors=True)
for side in ('orig', 'tpl'):
    d = f'{W}/{side}'; os.makedirs(f'{d}/build', exist_ok=True); os.makedirs(f'{d}/out', exist_ok=True)
    os.symlink(f'{SRC}/assets', f'{d}/assets')
    if os.path.exists(f'{SRC}/out/cover.png'): os.symlink(f'{SRC}/out/cover.png', f'{d}/out/cover.png')
    for extra in sys.argv[3:]:
        os.symlink(f'{SRC}/{extra}', f'{d}/{extra}')
g = open(f'{SRC}/gen.py').read()
for a, b in {"at('and', 1, 39.0)": "at('and', 1, 38.5)"}.items(): g = g.replace(a, b)   # r16: fake word times put p11 'and' at 38.98; same word as the real build
open(f'{W}/orig/gen.py', 'w').write(g); shutil.copy(f'{SRC}/lines.json', f'{W}/orig/lines.json'); shutil.copy(f'{SRC}/timeline.json', f'{W}/orig/timeline.json')
shutil.copy(f'{TPL}/script.json', f'{W}/tpl/script.json')
# fake resolved: every word 1/2.9 s, 0.35 s between lines, start 0.1
L = json.load(open(f'{SRC}/lines.json')); L = L['lines'] if isinstance(L, dict) else L
t, lines = 0.1, []
srt = f'{SRC}/out/subtitles_en.srt'
def ts(x): h, m, r = x.split(':'); s_, ms = r.split(','); return int(h) * 3600 + int(m) * 60 + int(s_) + int(ms) / 1000
cues = []
if os.path.exists(srt):   # real sentence times from the shipped SRT: words spread evenly inside each sentence
    for blk in open(srt).read().strip().split('\n\n'):
        b = blk.split('\n'); a, z = b[1].split(' --> '); cues.append((ts(a), ts(z), ' '.join(b[2:]).split()))
ci = 0
for l in L:
    ws = re.sub(r'\[\[\w+\]\]|\*', '', l['text']).split(); words = []
    if cues:
        need = len(ws); got = []
        while len(got) < need and ci < len(cues):
            a, z, cw = cues[ci]; ci += 1
            for k in range(len(cw)): got.append((a + (z - a) * k / len(cw), a + (z - a) * (k + 1) / len(cw)))
        for w, (a, z) in zip(ws, got): words.append({'w': w, 't0': round(a, 3), 't1': round(z, 3)})
        t = words[-1]['t1']
    else:
        for w in ws: words.append({'w': w, 't0': round(t, 3), 't1': round(t + 0.3, 3)}); t += 1 / 2.9
    lines.append({'id': l['id'], 't0': words[0]['t0'], 't1': round(t, 3), 'words': words}); t += 0.35
R = {'dur': round(lines[-1]['t1'] + 0.8, 3), 'lines': lines}
for side in ('orig', 'tpl'): json.dump(R, open(f'{W}/{side}/build/resolved.json', 'w'))
o = subprocess.run([sys.executable, 'gen.py'], cwd=f'{W}/orig', capture_output=True, text=True); print('orig:', o.stdout.strip()[-200:], o.stderr.strip()[-800:])
for st in ('inputs', 'gen'):
    o = subprocess.run([sys.executable, f'{TPL}/build.py', f'{W}/tpl', '--stage', st, '--no-render'], capture_output=True, text=True); print('tpl', st, ':', o.stdout.strip()[-200:], o.stderr.strip()[-1500:])
A = json.load(open(f'{W}/orig/timeline.json')); B = json.load(open(f'{W}/tpl/timeline.json'))
def canon(x):
    if isinstance(x, dict): return {k: canon(v) for k, v in x.items()}
    if isinstance(x, list): return [canon(v) for v in x]
    if isinstance(x, float): return round(x, 2)
    return x
diffs = []
def cmp(a, b, p):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b):
            if k not in a or k not in b: diffs.append((p + '/' + k, 'orig' if k in a else '-', 'tpl' if k in b else '-', str(a.get(k, b.get(k)))[:90])); continue
            cmp(a[k], b[k], p + '/' + k)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): diffs.append((p, 'len', len(a), len(b)))
        for i, (x, y) in enumerate(zip(a, b)): cmp(x, y, f'{p}[{i}]')
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if abs(a - b) > 0.011: diffs.append((p, a, b))
    elif a != b: diffs.append((p, str(a)[:70], str(b)[:70]))
for k in sorted(set(A) | set(B)):
    a, b = canon(A.get(k)), canon(B.get(k))
    if k == 'cues': a = sorted(map(json.dumps, a or [])); b = sorted(map(json.dumps, b or []))
    if k == 'scenes':   # compare by id (order of overlay groups may differ), then report order separately
        ia = {s['id']: s for s in a}; ib = {s['id']: s for s in b}
        cmp(ia, ib, 'scenes'); oa = [s['id'] for s in a]; ob = [s['id'] for s in b]
        if oa != ob: diffs.append(('scene order', ' '.join(oa)[:300], ' '.join(ob)[:300]))
        continue
    cmp(a, b, k)
print(len(diffs), 'differences')
for d in diffs[:30]: print('  ', d)

"""tier-board stills in ONE process (load the scene once): tb_stills.py <reel> <out-dir> <prefix> <scale> <t,t,...>
Run with the lemo venv python. Uses the template's own load_scene / engine (read-only)."""
import os, sys, json
TB = os.path.expanduser('~/Projects/ai-signal/series/ig-studio/templates/tier-board')
sys.path.insert(0, TB)
import build as B   # tier-board build.py (only its functions are used)
R, out, prefix, scale, ts = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), [float(x) for x in sys.argv[5].split(',')]
os.makedirs(out, exist_ok=True)
S = json.load(open(os.path.join(R, 'script.json')))
sc, _ = B.load_scene(R, S)
for t in ts:
    im = sc.frame(t).convert('RGB')
    if scale != 1:
        im = im.resize((int(im.width * scale), int(im.height * scale)))
    p = os.path.join(out, f'{prefix}{t:.2f}.jpg'); im.save(p, quality=88); print(p, flush=True)

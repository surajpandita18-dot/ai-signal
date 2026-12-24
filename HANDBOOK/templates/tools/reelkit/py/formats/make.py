#!/usr/bin/env python3
"""reelkit make <format> <reel-dir>: script.json -> finished, gated reel in one command (no flags).
   formats: lineart (style lineart-black; generator py/formats/lineart_explainer.py; template formats/script.template.json)
Steps: generator -> reelkit build (voice, words, retime, box check, render, mix, mux, cover, sheets, attention, loop)
       -> prints duration, words/s range, whisper misses, attention verdict, loop SSIM, review9 path. Exit 1 if a gate fails."""
import json, os, subprocess, sys, time
KIT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FORMATS = {'lineart': 'lineart_explainer.py'}

def main(a):
    if len(a) < 2 or a[0] not in FORMATS: print(__doc__); sys.exit(2)
    R = os.path.abspath(a[1]); t0 = time.time(); os.makedirs(f'{R}/out', exist_ok=True)
    if not (os.path.exists(f'{R}/script.json') or os.path.exists(f'{R}/reel.json')): sys.exit(f'no {R}/script.json (copy {KIT}/formats/script.template.json)')
    g = subprocess.run([sys.executable, f'{KIT}/py/formats/{FORMATS[a[0]]}', R]); 
    if g.returncode: sys.exit(g.returncode)
    tg = time.time()
    b = subprocess.run([f'{KIT}/reelkit', 'build', R] + a[2:])
    tb = time.time()
    rep = json.load(open(f'{R}/out/report.json')) if os.path.exists(f'{R}/out/report.json') else {}
    att = json.load(open(f'{R}/out/attention.json')) if os.path.exists(f'{R}/out/attention.json') else {}
    M = json.load(open(f'{R}/build/voice/manifest.json')) if os.path.exists(f'{R}/build/voice/manifest.json') else {}
    L = {l['id'] for l in json.load(open(f'{R}/lines.json'))['lines']}
    wps = [M[k]['wps'] for k in M if k in L]
    W = json.load(open(f'{R}/build/voice/words.json')) if os.path.exists(f'{R}/build/voice/words.json') else {}
    low = [f"{k} ({W[k].get('acc')}: heard \"{W[k].get('heard', '')}\")" for k in W if k in L and W[k].get('acc', 1) < 0.9]
    name = json.load(open(f'{R}/timeline.json')).get('name', os.path.basename(R))
    out = {'reel': f'{R}/out/{name}-ig.mp4', 'yt': f'{R}/out/{name}-yt.mp4', 'cover': f'{R}/out/cover.jpg', 'review9': f'{R}/out/review9.jpg',
           'contact': f'{R}/out/contact.jpg', 'dur_s': rep.get('dur'), 'wps_range': [min(wps), max(wps)] if wps else None,
           'whisper_below_0.9': low, 'attention': att.get('verdict'), 'attention_fails': att.get('fails'), 'frame0_luma': att.get('frame0_luma'),
           'lufs': att.get('lufs'), 'true_peak': att.get('true_peak_db'), 'loop_ssim': rep.get('loop_ssim'),
           'seconds': {'generator': round(tg - t0, 1), 'build': round(tb - tg, 1), 'total': round(tb - t0, 1)}}
    json.dump(out, open(f'{R}/out/make.json', 'w'), indent=1)
    print('\n== reelkit make ' + a[0] + '\n' + json.dumps(out, indent=1))
    sys.exit(0 if b.returncode == 0 and att.get('verdict') == 'PASS' else 1)

if __name__ == '__main__': main(sys.argv[1:])

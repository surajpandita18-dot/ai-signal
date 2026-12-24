# Pick the best take per line: reject takes whose words are wrong, then take the one that sounds most like Suraj
# (speaker similarity) with a small bonus for natural pitch movement. Copies winners to <dest>/<id>.wav.
# usage (scoring env, see score.py): python pick.py <takes_dir> <lines.json> <dest_dir>
import sys, os, json, re, difflib, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
takes, lines_f, dest = sys.argv[1:4]
L = json.load(open(lines_f))
texts = {l['id']: l.get('say', l['text']) for l in L}
json.dump(texts, open(f'{HERE}/out/pick-texts.json', 'w'))
env = ['uv', 'run', '-q', '--python', '3.12', '--with', 'torch<2.6', '--with', 'resemblyzer', '--with', 'webrtcvad-wheels', '--with', 'setuptools<81',
       '--with', 'faster-whisper', '--with', 'praat-parselmouth', '--with', 'soundfile', 'python', f'{HERE}/score.py']
subprocess.run(env + [f'{takes}/*.wav', '--texts', f'{HERE}/out/pick-texts.json'], check=True, capture_output=True)
R = json.load(open(f'{HERE}/out/last-score.json'))
by = {}
for r in R:
    by.setdefault(os.path.basename(r['file']).rsplit('_t', 1)[0], []).append(r)
os.makedirs(dest, exist_ok=True)
report = []
for l in L:
    c = by.get(l['id'], [])
    ok = [r for r in c if r['acc'] is not None and r['acc'] >= 0.92]
    pool = ok or sorted(c, key=lambda r: -(r['acc'] or 0))[:1]
    # a stray extra word ("quote, most AI...") still passes 0.92, so word errors also cost score
    best = max(pool, key=lambda r: r['sim'] + 0.006 * min(r['pitch_st'], 12) - 0.5 * (1 - (r['acc'] or 0)))
    shutil.copy(os.path.join(HERE, best['file']), f"{dest}/{l['id']}.wav")
    report.append({'id': l['id'], 'take': best['file'], 'sim': best['sim'], 'acc': best['acc'], 'pitch': best['pitch_st'],
                   'flag': '' if ok else 'NO TAKE PASSED WORD CHECK', 'heard': best['heard']})
json.dump(report, open(f'{dest}/../pick-report.json', 'w'), indent=1)
for r in report: print(f"{r['id']:8} sim {r['sim']:.3f} acc {r['acc']} pitch {r['pitch']:4.1f} {r['flag']}")
print('mean sim', round(sum(r['sim'] for r in report) / len(report), 3), '| flagged', sum(1 for r in report if r['flag']))

# Re-score qc.json with number-aware normalisation (Whisper writes digits, the script spells them out).
# Prints the chunks that really failed and writes fails.txt (keys with no passing take).
import json, re, difflib
from num2words import num2words
Q = json.load(open('qc.json')); P = json.load(open('plan.json'))
SAY = {f"{p['id']}_{k}": (c['say'], c['text']) for p in P for k, c in enumerate(p['chunks'])}
IT = ["I'm Suraj Pandita, an AI product manager.", "On Think Safari, I dig into how AI actually works,", "and who it affects.", "This one starts with a photo."]
SAY.update({f'intro_{k}': (t, t) for k, t in enumerate(IT)})
SAME = {'metta': 'meta', 'matter': 'meta', 'meta ai': 'meta ai', 'metaai': 'meta ai', 'lion': 'lieon', 'laion': 'lieon', 'lie on': 'lieon', 'thinksafari': 'think safari', 'nonprofit': 'non profit'}
def words(s):
    s = s.lower().replace('’', "'").replace('-', ' ').replace('$', ' dollars ')
    s = re.sub(r'(\d)\s?,\s?(\d)', r'\1\2', s).replace("'", '')
    def yr(m):
        n = int(m.group(0))
        return num2words(n, to='year') if 1900 <= n <= 2099 else num2words(n)
    s = re.sub(r'\d+\.\d+', lambda m: num2words(float(m.group(0))), s)
    s = re.sub(r'\d+', yr, s)
    for a, b in SAME.items(): s = re.sub(rf'\b{a}\b', b, s)
    s = re.sub(r'\b(\w) (?=\w\b)', r'\1', s)
    s = re.sub(r'[^a-z ]', ' ', s.replace(' and ', ' '))
    return s.split()
def acc(key, hyp):
    return max(difflib.SequenceMatcher(None, words(r), words(hyp), autojunk=False).ratio() for r in SAY[key])
best = {}
for f, q in Q.items():
    a = acc(q['key'], q['hyp']); q['acc2'] = round(a, 3)
    ok = a >= 0.9 and 1.6 <= q['wps'] <= 6.0 and q['tail_db'] < -25
    if q['key'] not in best or (ok, a) > best[q['key']][:2]: best[q['key']] = (ok, a, f, q['hyp'])
json.dump(Q, open('qc.json', 'w'))
fails = [k for k, v in best.items() if not v[0]]
for k in fails: print(k, round(best[k][1], 2), '|', SAY[k][0][:60], '|', best[k][3][:70])
print(len(best), 'chunks scored,', len(fails), 'failing')
open('fails.txt', 'w').write(' '.join(fails))

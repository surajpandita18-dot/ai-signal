# reelkit words step: faster-whisper word timestamps per voiced line, aligned to the on-screen text.
# Runs as: python words.py <reel-dir>                 (timing from Kokoro's own word times: numpy only, about 0.2 s)
#         uv run --offline --with faster-whisper python words.py <reel-dir> --check     (whisper accuracy check, no timing)
#         uv run --offline --with faster-whisper python words.py <reel-dir> --timing whisper   (old way: timing from whisper)
# voice.timing: "kokoro" (default; a line voiced before Kokoro times were stored falls back to whisper) or "whisper".
# voice.whisper {model, check_model, lang, min_acc, check}: check "background" (default: the build runs it beside the render),
#   "inline" (before retime) or "off". check_model defaults to `model` (small.en heard "ChatGPT" as "Chat GPT": a false REDO).
# Model and language come from the voice config (build/voice/plan.json): voice.whisper {model: "small", lang: "en", min_acc: 0.9}.
# English: heard words are matched to the script words directly.
# Other languages (e.g. Hinglish spoken from Devanagari, voice.say_field "say_deva", whisper lang "hi"): whisper writes
#   Devanagari plus Latin for English words, so both the spoken text and what was heard are reduced to one consonant
#   skeleton (k t p s n m r l v y c), matched character by character; accuracy is that match ratio, and the on-screen
#   (Roman) words get their times from where they fall along the spoken line.
# Cached per line by the wav's hash. Lines heard below min_acc are listed so only those get re-voiced.
import difflib, hashlib, json, os, re, sys, unicodedata
import numpy as np, soundfile as sf
os.environ.setdefault('HF_HUB_OFFLINE', '1')

R = os.path.abspath(sys.argv[1]); B = f'{R}/build/voice'
L = json.load(open(f'{R}/lines.json')); L = L['lines'] if isinstance(L, dict) else L
PL = json.load(open(f'{B}/plan.json')) if os.path.exists(f'{B}/plan.json') else {}
VC = PL.get('voice', {}); PLINE = {l['id']: l for l in PL.get('lines', [])}   # the plan carries timeline voice.by_line overrides
WH = {'model': 'small', 'lang': 'en', **(VC.get('whisper') or {})}
LANG = WH['lang']; MIN_ACC = WH.get('min_acc', 0.9 if LANG == 'en' else 0.8); SAY = VC.get('say_field', 'say')
A = sys.argv[2:]
CHECK = '--check' in A
TIMING = (A[A.index('--timing') + 1] if '--timing' in A else VC.get('timing', 'kokoro'))
if CHECK: WH['model'] = WH.get('check_model') or WH['model']   # the model the min_acc gates were calibrated on
OUT = f'{B}/words_check.json' if CHECK else f'{B}/words.json'; old = json.load(open(OUT)) if os.path.exists(OUT) else {}
MAN = json.load(open(f'{B}/manifest.json')) if os.path.exists(f'{B}/manifest.json') else {}
class Wd_:   # a Kokoro word in the shape of a faster-whisper word
    def __init__(self, d): self.word, self.start, self.end = d['w'], d['t0'], d['t1']
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(n):
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000: return [ONES[n // 100], 'hundred'] + (n2w(n % 100) if n % 100 else [])
    for v, name in ((10 ** 12, 'trillion'), (10 ** 9, 'billion'), (10 ** 6, 'million'), (1000, 'thousand')):
        if n >= v: return n2w(n // v) + [name] + (n2w(n % v) if n % v else [])
    return [str(n)]
def nw(s):
    out = []
    for w in re.findall(r"[A-Za-z']+|\d+", s.lower().replace('-', ' ').replace('.', ' ').replace(',', '')):
        out += n2w(int(w)) if w.isdigit() else [w]
    return out
plain = lambda s: re.sub(r'\*\*|\*|\[|\]', '', re.sub(r'\[\[[\w\-]+\]\]\s*', '', s))

# ---------------------------------------------------------------- consonant skeleton (Devanagari and Latin to one alphabet)
HI_NUM = 'शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस'.split()
def hi_num(n):
    if n <= 30: return HI_NUM[n]
    if n < 1000 and n % 100 == 0: return HI_NUM[n // 100] + ' सौ'
    if 1000 <= n < 31000: return HI_NUM[n // 1000] + ' हज़ार' + (' ' + hi_num(n % 1000) if n % 1000 else '')
    if 100 < n < 1000 and n % 100 <= 30: return HI_NUM[n // 100] + ' सौ' + (' ' + hi_num(n % 100) if n % 100 else '')
    return str(n)
DEV = {}
for chars, k in (('कखगघक़ख़ग़', 'k'), ('चछजझज़', 'c'), ('टठडढतथदधड़ढ़', 't'), ('पफबभफ़', 'p'), ('ङञणन', 'n'), ('म', 'm'),
                 ('य', 'y'), ('र', 'r'), ('ल', 'l'), ('व', 'v'), ('शषस', 's'), ('ं', 'n')):
    for ch in chars: DEV[ch] = k
def skel_dev(w): return ''.join(DEV.get(ch, '') for ch in unicodedata.normalize('NFD', w) if ch != '़')
def skel_lat(w):
    w = w.lower()
    if w.isdigit():
        h = hi_num(int(w)); return '' if h.isdigit() else skel(h)   # numbers hi_num can't spell (31-99, ...) skeleton to nothing, no recursion
    w = re.sub(r'([kgcsptdbj])h', r'\1', w)                # aspirates / digraphs: kh gh ch sh ph th dh bh jh
    w = re.sub(r'c(?=[eiy])', 's', w); w = re.sub(r'(?<!g)g(?=e)', 'j', w)
    w = re.sub(r'y(?![aeiou])', '', w)
    out = ''
    for ch in w:
        out += {'k': 'k', 'q': 'k', 'c': 'k', 'g': 'k', 'x': 'ks', 'j': 'c', 'z': 'c', 't': 't', 'd': 't', 'p': 'p', 'b': 'p', 'f': 'p',
                'n': 'n', 'm': 'm', 'r': 'r', 'l': 'l', 'v': 'v', 'w': 'v', 's': 's', 'y': 'y'}.get(ch, '')
    return out
def skel(w):
    return ''.join(skel_dev(p) if re.match(r'[ऀ-ॿ]', p) else skel_lat(p) for p in re.findall(r'[ऀ-ॿ]+|[A-Za-z]+|\d+', w))

def snap(Wd, a, sr):
    """Kokoro's word edges are model durations: a word's end often runs into the pause after it (median +60 ms vs whisper).
    Pull each edge in to the audio: an end that sits in silence moves back to the last voiced 10 ms frame inside the word, a start
    in silence moves forward to the first one. Edges never cross (pauses at commas then measure true for breaths)."""
    hop = sr // 100; n = len(a) // hop
    if n < 3: return Wd
    e = np.sqrt(np.mean(a[:n * hop].reshape(n, hop) ** 2, 1)); thr = max(np.percentile(e, 95) * 0.06, 1e-4)
    v = e > thr
    for w in Wd:
        f0, f1 = int(w.start * 100), min(n, int(np.ceil(w.end * 100)))
        if f1 - f0 < 6: continue
        on = np.flatnonzero(v[f0:f1])
        if not len(on): continue
        s1 = f0 + on[0]; e1 = f0 + on[-1] + 1
        if s1 - f0 >= 2: w.start = round(min(s1 / 100, w.end - 0.05), 3)
        if f1 - e1 >= 2: w.end = round(max(e1 / 100 + 0.02, w.start + 0.05), 3)
    return Wd

model = None
res = {}
for l in L:
    if l.get('silent'): continue
    l = {**l, **PLINE.get(l['id'], {})}
    p = f"{B}/lines/{l['id']}.wav"; said = plain(l.get(SAY) or l.get('say') or l['text'])
    kw = MAN.get(l['id'], {}).get('kw') if not CHECK and TIMING == 'kokoro' else None
    src = 'kokoro' if kw is not None else 'whisper'
    h = hashlib.sha1(open(p, 'rb').read()).hexdigest()[:12] + hashlib.sha1((l['text'] + LANG + (src + '2' if kw is not None else WH['model'])).encode()).hexdigest()[:6]
    text = re.sub(r'\[\[[\w\-]+\]\]\s*', '', l['text'])
    if old.get(l['id'], {}).get('hash') == h and '--force' not in sys.argv:
        res[l['id']] = old[l['id']]; print(f"{l['id']:8} cached acc {res[l['id']]['acc']:.2f}"); continue
    a, sr = sf.read(p, dtype='float32'); a = a.mean(1) if a.ndim > 1 else a
    if kw is not None:
        Wd = snap([Wd_(w) for w in kw], a, sr)
    else:
        if model is None:
            from faster_whisper import WhisperModel
            model = WhisperModel(WH['model'], device='cpu', compute_type='int8', cpu_threads=int(os.environ.get('REELKIT_WHISPER_THREADS', 4)))
        a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        seg, _ = model.transcribe(a16, language=LANG, word_timestamps=True, beam_size=5)
        Wd = [w for s in seg for w in (s.words or [])]
    heard = ' '.join(w.word.strip() for w in Wd)
    toks = text.split(); dur = len(a) / sr
    if LANG == 'en':
        ht, hi = [], []
        for k, w in enumerate(Wd):
            for t in nw(w.word): ht.append(t); hi.append(k)
        et, ei = [], []
        for j, tk in enumerate(toks):
            for t in nw(plain(tk).replace('A.I.', 'ai')): et.append(t); ei.append(j)
        sm = difflib.SequenceMatcher(a=et, b=ht, autojunk=False); tmap = {}
        for bl in sm.get_matching_blocks():
            for q in range(bl.size): tmap.setdefault(ei[bl.a + q], []).append(hi[bl.b + q])
        words = []
        for j, tk in enumerate(toks):
            if j in tmap: ks = tmap[j]; words.append({'w': tk, 't0': round(Wd[min(ks)].start, 3), 't1': round(Wd[max(ks)].end, 3)})
            else: words.append({'w': tk, 't0': None, 't1': None})
        acc = sm.ratio()
    else:
        sk = [skel(tk) for tk in said.split()]; ek = ''.join(sk)
        if kw is not None:
            # Kokoro words are phoneme words (IPA): same count as the spoken words -> one to one; otherwise both sides are laid
            # along their character fraction and matched by position. Each spoken skeleton character gets a time in its word.
            sw = [w for w in said.split() if re.search(r'\w', w)]
            if len(sw) == len(Wd) and len(sw):
                et, j = [], 0
                for tk, s_ in zip(said.split(), sk):
                    if not re.search(r'\w', tk): continue
                    x = Wd[j]; j += 1
                    et += [x.start + (x.end - x.start) * (q + 0.5) / max(1, len(s_)) for q in range(len(s_))]
            else:
                L_ = np.array([max(1, len(x.word)) for x in Wd], float); F = np.concatenate([[0], np.cumsum(L_)]) / max(1, L_.sum())
                xp = np.ravel([[F[k], F[k + 1]] for k in range(len(Wd))]); fp = np.ravel([[x.start, x.end] for x in Wd])
                et = list(np.interp((np.arange(len(ek)) + 0.5) / max(1, len(ek)), xp, fp)) if len(Wd) else [None] * len(ek)
            acc = 1.0
        else:
            # heard skeleton, one time per character (spread across its word)
            hk, ht = '', []
            for w in Wd:
                s = skel(w.word); hk += s
                ht += [w.start + (w.end - w.start) * (q + 0.5) / max(1, len(s)) for q in range(len(s))]
            sm = difflib.SequenceMatcher(a=ek, b=hk, autojunk=False); acc = sm.ratio()
            et = [None] * len(ek)                                    # time of each spoken-text character, from its match
            for bl in sm.get_matching_blocks():
                for q in range(bl.size): et[bl.a + q] = ht[bl.b + q]
        known = [(i, v) for i, v in enumerate(et) if v is not None]
        if len(known) >= 2:
            xi, yi = zip(*known); tt = np.interp(np.arange(len(ek)), xi, yi)
        else: tt = np.linspace(0.05, dur - 0.05, max(1, len(ek)))
        tt = np.maximum.accumulate(tt) if len(tt) else tt
        def time_at(f):                                          # f in 0..1 along the spoken skeleton
            if not len(tt): return f * dur
            x = f * len(tt) - 0.5
            return float(np.interp(x, np.arange(len(tt)), tt))
        rk = [max(1, len(skel_lat(re.sub(r'[^A-Za-z0-9]', '', plain(tk))) or 'x')) for tk in toks]; cum = np.concatenate([[0], np.cumsum(rk)]) / sum(rk)
        words = [{'w': tk, 't0': round(max(0.0, time_at(cum[j]) - (0.05 if j == 0 else 0)), 3), 't1': round(min(dur, time_at(cum[j + 1]) + 0.04), 3)} for j, tk in enumerate(toks)]
        if Wd: words[0]['t0'] = round(min(words[0]['t0'], Wd[0].start), 3); words[-1]['t1'] = round(max(words[-1]['t1'], Wd[-1].end), 3)
    for j, w in enumerate(words):
        if w['t0'] is None:
            pv = next((words[q]['t1'] for q in range(j - 1, -1, -1) if words[q]['t1'] is not None), 0.0)
            nx = next((words[q]['t0'] for q in range(j + 1, len(words)) if words[q]['t0'] is not None), dur)
            w['t0'], w['t1'] = round(pv, 3), round(nx, 3); w['interp'] = True
    res[l['id']] = {'hash': h, 'dur': round(dur, 3), 'heard': heard, 'acc': round(acc, 3), 'words': words, 'lang': LANG,
                    'model': 'kokoro' if kw is not None else WH['model'], 'src': src}
    print(f"{l['id']:8} {dur:5.2f}s {'kokoro times' if kw is not None else 'acc %.2f' % acc} | {heard if kw is None else ''}")
json.dump(res, open(OUT, 'w'), indent=1, ensure_ascii=False)
if CHECK and os.path.exists(f'{B}/words.json'):   # words.json keeps the Kokoro timing; its acc/heard become what whisper heard
    WJ = json.load(open(f'{B}/words.json'))       # (same meaning as before, so tools that read words.json acc keep working)
    for k, v in res.items():
        if k in WJ and WJ[k]['hash'][:12] == v['hash'][:12]:
            WJ[k].setdefault('align_acc', WJ[k].get('acc')); WJ[k]['acc'] = v['acc']; WJ[k]['heard'] = v['heard']; WJ[k]['check_model'] = WH['model']
    json.dump(WJ, open(f'{B}/words.json', 'w'), indent=1, ensure_ascii=False)
wh = {k: v for k, v in res.items() if v.get('src', 'whisper') == 'whisper'}
bad = [k for k, v in wh.items() if v['acc'] < MIN_ACC]
if wh: print(f'whisper {WH["model"]} lang {LANG}: {len(wh) - len(bad)}/{len(wh)} lines at acc >= {MIN_ACC}' + (' (check only, timing from Kokoro)' if CHECK else ''))
if len(res) > len(wh): print(f'timing: {len(res) - len(wh)}/{len(res)} lines from Kokoro word times (no whisper)')
if bad: print(f'REDO (heard < {MIN_ACC}):', ' | '.join(f"{k} ({res[k]['heard']})" for k in bad))

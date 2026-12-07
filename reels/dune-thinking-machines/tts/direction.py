# Voice direction for the AI narration (voice D = Chatterbox default voice).
# Mood per line -> generation settings, tempo and pauses. Text normalised for speech.
import json, re

# exaggeration, cfg_weight (lower = slower, more deliberate), tempo stretch (>1 = slower), pause between sentences, pause after line
MOODS = {
 'S': dict(ex=0.70, cfg=0.30, tempo=1.10, gap=0.55, after=0.85),  # suspense
 'E': dict(ex=0.60, cfg=0.35, tempo=1.06, gap=0.40, after=0.65),  # emotional / story
 'F': dict(ex=0.45, cfg=0.50, tempo=1.00, gap=0.22, after=0.45),  # facts
 'K': dict(ex=0.50, cfg=0.45, tempo=1.02, gap=0.30, after=0.50),  # conversational explain
 'Q': dict(ex=0.40, cfg=0.50, tempo=1.04, gap=0.30, after=0.70),  # read quote
 'P': dict(ex=0.75, cfg=0.30, tempo=1.08, gap=0.60, after=0.95),  # punch / verdict
 'C': dict(ex=0.55, cfg=0.30, tempo=1.10, gap=0.45, after=0.90),  # chapter title
}
MOOD = dict(zip(
 'r01-01 r01-02 r01-03 r01-04 r01-05 r01-06 r01-07 r01-08 r01-09'.split(), 'S S S E S S S E K'.split()))
MOOD.update(zip('r02-01 r02-02 r02-03 r02-04 r02-05 r02-06 r02-07 r02-08'.split(), 'E F E E E E P S'.split()))
MOOD.update(zip([f'r03-{i:02d}' for i in range(1,15)], 'C F Q P K F F F S F F Q K S'.split()))
MOOD.update(zip([f'r04-{i:02d}' for i in range(1,22)], 'C F K S F K F Q K F E S P P F F P E F S E'.split()))
MOOD.update(zip([f'r05-{i:02d}' for i in range(1,19)], 'C E K K E F F S P K E F F F K F F E'.split()))
MOOD.update(zip([f'r06-{i:02d}' for i in range(1,18)], 'C F P F F S S F P S S F F P K F S'.split()))
MOOD.update(zip([f'r07-{i:02d}' for i in range(1,15)], 'S F P E P K K K K K S S S P'.split()))
# the very last line gets extra room
OVERRIDE = {'r07-14': dict(tempo=1.16, after=2.0), 'r07-13': dict(tempo=1.12, gap=0.8), 'r01-06': dict(gap=0.7),
            'r06-09': dict(gap=1.1, tempo=1.12), 'r04-18': dict(tempo=1.08)}

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = {2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety'}
def two(n):
    return ONES[n] if n < 20 else TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
def year(m):
    """1863 -> eighteen sixty-three, 1980 -> nineteen eighty, 2002 -> two thousand and two, 2024 -> twenty twenty-four"""
    y = int(m.group(0)); hi, lo = divmod(y, 100)
    if y % 1000 < 10 and lo < 10: return 'two thousand' + (' and ' + ONES[lo] if lo else '')
    if lo == 0: return two(hi) + ' hundred'
    return two(hi) + ' ' + (('oh-' + ONES[lo]) if lo < 10 else two(lo))
SUB = [
 ('LAION-5B', 'Lie-on five B'), ("LAION", 'Lie-on'), ('Books3', 'Books Three'), ('GPT-4', 'G P T four'), ('then-CTO', 'then C T O'),
 ('DPIIT', 'D P I I T'), ("ANI's", "A N I's"), ('ANI', 'A N I'), ('LLaMA', 'Llama'), ('LibGen', 'Lib Gen'), ('MrBeast', 'Mister Beast'),
 ('robots.txt', 'robots dot T X T'), ('ChatGPT', 'Chat G P T'), ('Bene Gesserit', 'Benny Jesserit'), ('Missionaria Protectiva', 'Mission-airy-a Pro-tek-tee-va'), ('Atreides', 'Uh-tray-dees'), ('Leto', 'Lee-toh'), ('Chani', 'Chah-nee'), ('Omnius', 'Om-nee-us'), ('Mentats', 'Men-tats'), ('Villeneuve', 'Veel-nuhv'), ('Butlerian', 'But-leery-un'), (r'\bMIT\b', 'M I T'), (r'\bAI\b', 'A I'), (r'\bUK\b', 'U K'), (r'\bUS\b', 'U S'),
 ('170,000', 'a hundred and seventy thousand'), ('48,000', 'forty-eight thousand'), (r'\b185\b', 'a hundred and eighty-five'),
]
def speak(t):
    for a, b in SUB: t = re.sub(a, b, t)
    t = re.sub(r'\b(1[89]|20)\d\d\b', year, t)
    t = t.replace('“', '').replace('”', '').replace('"', '').replace('…', '...')
    return re.sub(r'\s+', ' ', t).strip()

def chunks(text):
    """Split at the script's '//' pauses (double space in timeline text), then at sentences.
    Punchy sentences (<= 5 words) stay alone; others are grouped up to ~180 chars."""
    out = []
    text = text.replace('robots.txt', 'robots dot T X T')
    for gi, group in enumerate(re.split(r'\s{2,}', text.strip())):
        start = len(out)
        sents = re.findall(r'[^.?!…]+[.?!…]+["”]?|[^.?!…]+$', group)
        # long sentences are split at commas/colons/semicolons so no chunk passes ~120 chars (memory limit on the Mac)
        split = []
        for s in (x.strip() for x in sents if x.strip()):
            while len(speak(s)) > 110:
                cut = max((m.end() for m in re.finditer(r'[,:;] ', s[:100])), default=0)
                if cut < 30: cut = s[:100].rfind(' ') + 1
                split.append(s[:cut].strip()); s = s[cut:].strip()
            split.append(s)
        sents = split
        cur = ''
        for s in (x.strip() for x in sents if x.strip()):
            punch = len(s.split()) <= 5
            if cur and (punch or len(speak(cur + " " + s)) > 110 or len(cur.split()) <= 5):
                out.append((cur, False)); cur = ''
            cur = (cur + ' ' + s).strip()
        if cur: out.append((cur, False))
        # one-word sentences ("open.", "Two.", "Delhi.") are unstable on their own: say them with the chunk before
        merged = []
        for c, h in out[start:]:
            if merged and len(c.split()) <= 1 and not merged[-1][1]:
                merged[-1] = (merged[-1][0] + ' ' + c, h)
            else:
                merged.append((c, h))
        if len(merged) > 1 and len(merged[0][0].split()) <= 1 and not merged[0][1]:
            merged[1] = (merged[0][0] + ' ' + merged[1][0], merged[1][1]); merged.pop(0)
        out[start:] = merged
        if gi < len(re.split(r'\s{2,}', text.strip())) - 1 and out:
            out[-1] = (out[-1][0], True)   # hard pause after this chunk
    return out

def plan():
    L = json.load(open('../video/src/timeline.json'))['lines']
    P = []
    for l in L:
        m = dict(MOODS[MOOD[l['id']]]); m.update(OVERRIDE.get(l['id'], {}))
        P.append(dict(id=l['id'], mood=MOOD[l['id']], old_s=l['s'], old_e=l['e'], text=l['text'], **m,
                      chunks=[dict(text=c, say=speak(c), hard=h) for c, h in chunks(l['text'])]))
    return P

if __name__ == '__main__':
    P = plan(); json.dump(P, open('plan.json', 'w'), indent=1)
    print(len(P), 'lines', sum(len(p['chunks']) for p in P), 'chunks')
    for p in P[:12] + P[-4:]:
        print(p['id'], p['mood'], ' | '.join(c['say'] + (' //' if c['hard'] else '') for c in p['chunks']))

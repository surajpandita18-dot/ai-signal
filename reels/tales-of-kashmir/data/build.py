# Build data/timeline.json for the Remotion composition from data/cuts.json + data/words.json.
# Photos are placed on spoken words (index into words.json after the fixes below), so they land on the right beat.
# Usage: python3 data/build.py
import json

cuts = json.load(open('data/cuts.json'))
W = json.load(open('data/words.json'))
C = json.load(open('data/credits.json'))

# --- subtitle fixes: what Whisper misheard (checked against the takes), found by phrase, not by index ---
import re
norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
def find(phrase, after=0):
    p = [norm(x) for x in phrase.split()]
    for i in range(after, len(W) - len(p) + 1):
        if [norm(W[i + k]['w']) for k in range(len(p))] == p: return i
    raise SystemExit(f'phrase not found: {phrase}')
def findany(*ps):
    for p in ps:
        try: return find(p)
        except SystemExit: pass
    raise SystemExit(f'none found: {ps}')
def put(i, *new):   # replace word i with one or more words spread over its time
    w = W[i]; d = (w['e'] - w['s']) / len(new)
    W[i:i + 1] = [{'w': n, 's': round(w['s'] + k * d, 3), 'e': round(w['s'] + (k + 1) * d, 3)} for k, n in enumerate(new)]
def tryfix(f):
    try: f()
    except SystemExit as e: print('skip fix:', e)
tryfix(lambda: put(find('is once a story') + 1, 'one', 'such'))
def name_fix():   # "It's about a woman called Lal Ded, or Lalla, as she..." (Whisper hears Lalla / Alada / Laldad)
    i = find('woman called') + 2; j = find('as she is fondly')
    seg = W[i:j]; s0, e0 = seg[0]['s'], seg[-1]['e']; d = (e0 - s0) / 4
    W[i:j] = [{'w': t, 's': round(s0 + k * d, 3), 'e': round(s0 + (k + 1) * d, 3)} for k, t in enumerate(['Lal', 'Ded,', 'or', 'Lalla,'])]
name_fix()
def trust_fix():
    i = find('century in Kashmir'); put(i + 1, 'and'); put(i + 2, 'trust', 'me,'); W[i + 4]['w'] = 'she'
tryfix(trust_fix)
tryfix(lambda: put(find('Lala was asking'), 'Lalla'))
tryfix(lambda: put(find('are who we believe') + 1, 'what'))
def ourselves_fix():   # the spliced "ourselves" (from the first take) is often missed or heard as "And"/"persona"
    cut = [c for c in cuts['cuts'] if abs(c['in'] - 161.70) < 0.01][0]
    i = find('search for outside') + 2; W[i]['w'] = 'outside'
    W[:] = [w for k, w in enumerate(W) if not (k > i and cut['s'] - 0.3 <= w['s'] < cut['speech_e'] + 0.05 and w['w'] not in ('I',))]
    nxt = W[i + 1] if i + 1 < len(W) else None
    if nxt and norm(nxt['w']) in ('persona', 'ourselves'): del W[i + 1]
    W.insert(i + 1, {'w': 'ourselves.', 's': round(cut['s'] + 0.05, 3), 'e': round(cut['speech_e'], 3)})
ourselves_fix()
def and_fix():
    i = find("I think that's what makes")
    if norm(W[i - 1]['w']) == 'and': del W[i - 1]
tryfix(and_fix)
tryfix(lambda: put(find('makes us so fascinating') + 1, 'her'))
tryfix(lambda: put(find('struggling bit today') + 1, 'with'))
def such_a():
    i = find('one such a story'); del W[i + 2]
tryfix(such_a)
words = [{'w': w['w'], 's': w['s'], 'e': w['e']} for w in W]
s = lambda i, lead=0.25: round(W[i]['s'] - lead, 2)

def credit(key, place=None):
    c = C[key]
    if c['license'] == 'Unsplash License': return f"{c['artist']} · Unsplash"
    c = C[key]; who = c['artist'].replace('Unknown authorUnknown author', 'Unknown photographer').split('.')[0].strip()
    who = who.replace('&amp;', '&')[:48]
    return f"{who} · {c['license']} · Wikimedia Commons"

# --- photos: (start, end, image key, from [zoom, x%, y%], to [...], label, tone, fit, fade) ---
P = [
    (s(find('as she is fondly'), 0.2), s(find('She lived sometime'), 0.3), 'unsplash/dal_mist', [1.08, 0, 0], [1.2, -3, 0], None, 'colour', 'cover:45% 50%', 0.5),
    (round(W[find('suddenly makes sense') + 2]['e'] + 0.05, 2), round(W[find('Well, there is')]['s'] - 0.1, 2), 'ruins_of_the_martand_sun_temple_05_jpg', [1.1, 0, 0], [1.24, 2, -1], None, 'colour', 'cover', 0.25),
    (s(find('you hear a story'), 0.4), round(W[find('years later')]['s'] + 0.1, 2), 'family/kid_listening', [1.38, 0, -3], [1.48, 0, -3], None, 'family', 'cover', 0.55),
    # 3 s cold open before the first line: Kashmir, its past, its words
    (0.0, round(cuts['cuts'][0]['s'] + 0.15, 2), 'aru_valley_kashmir_in_winter_view_jpg', [1.45, 8, 10], [1.75, 8, 10], None, 'colour', 'cover', 0.2),
    (s(find('I didn\'t really grow up'), 0.7), s(find('my grandparents or'), 0.2), 'woodcarver_kashmir_by_fred_bremner_1896_', [1.12, 0, 0], [1.24, 2, -1], 'Kashmir, 1896', 'archival', 'cover'),
    (s(find('and I grew up'), 0.1), s(find('my relationship with'), 0.3), 'family/kid_sunglasses', [1.42, 0, -7], [1.5, 0, -7], None, 'family', 'cover', 0.5),
    (s(find('came through family'), 0.2), s(find('traditions and things'), 0.35), 'family/family_feeding', [1.32, 0, -5], [1.4, 0, -5], None, 'family', 'cover', 0.45),
    (s(find('traditions and things'), 0.35), s(find('And you know how'), 0.1), 'kashmiri_kangri_jpg', [1.1, 0, 0], [1.2, 0, 2], 'The kangri', 'colour', 'cover'),
    (s(find('She lived sometime'), 0.3), s(find('and trust me'), 0.1), 'ruins_of_a_10th_century_hindu_temple_at_', [1.2, 0, 0], [1.3, 0, 0], 'Pandrethan, near Srinagar · 1868', 'archival', 'contain'),
    (s(find('when society had'), 0.4), s(find('how people were'), 0.2), 'shankaracharya_temple_and_the_view_jpg', [1.02, 0, 0], [1.12, -1, 0], 'Shankaracharya hill, Srinagar · c. 1873', 'archival', 'cover:76% 45%'),
    (s(find('for outside ourselves') + 1, 0.3), s(find('I think that\'s what makes'), 0.35), 'empty_shikara_on_dal_lake_srinagar_india', [1.05, 0, 0], [1.22, 1, -1], None, 'colour', 'cover'),
    (s(find('here is a woman'), 0.4), s(find('some of the questions'), 0.1), 'martand_sun_temple_in_1873_jpg', [1.75, 0, 0], [1.9, 0, 0], 'Martand, Kashmir · 1873', 'archival', 'contain'),
    (s(find('the stories the language'), 0.2), s(find('the people the history'), 0.15), 'folio_of_a_manuscript_of_the_rajatarangi', [1.1, 0, 0], [1.2, 0, 2], 'Rajatarangini · 12th-century chronicle', 'archival', 'cover', 0.15),
    (s(find('I think there is something'), 0.3), round(cuts['cuts'][-1]['s'] + 0.1, 2), 'chinar_bagh_bridge_jpg', [1.05, 0, 0], [1.18, 0, -2], None, 'colour', 'cover', 0.4),
]
broll = []
for row in P:
    a, b, key, fr, to, label, tone, fit = row[:8]
    broll.append({'s': a, 'e': b, 'img': key + '.jpg', 'from': fr, 'to': to, 'label': label, 'tone': tone, 'fit': fit,
                  'fade': row[8] if len(row) > 8 else 0.45, 'credit': None if key.startswith('family/') else credit(key)})

# --- title + end cards (over a photo) ---
title_s = round(W[find('tell you') + 1]['e'] + 0.2, 2); title_e = round(W[find('Lal Ded, or Lalla')]['e'] + 0.5, 2)
end_s = round(W[find('let you forget') + 2]['e'] + 2.5, 2); end_e = cuts['duration']
broll.append({'s': title_s - 0.2, 'e': title_e, 'img': 'aru_valley_kashmir_in_winter_view_jpg.jpg', 'from': [1.2, -6, 0], 'to': [1.3, -8, -1],
              'label': None, 'tone': 'colour', 'fit': 'cover', 'fade': 0.6, 'credit': credit('aru_valley_kashmir_in_winter_view_jpg')})
broll.append({'s': round(W[find('You inherit it')]['s'] - 0.2, 2), 'e': round(W[find('let you forget') + 2]['e'] + 2.6, 2), 'img': 'family/father_baby.jpg', 'from': [1.06, 0, 0], 'to': [1.2, 0, 2],
              'label': None, 'tone': 'family', 'fit': 'cover', 'fade': 0.6, 'credit': None})
oc = [c for c in cuts['cuts'] if abs(c['in'] - 161.70) < 0.01][0]
quote_s = round(oc['speech_e'] + 0.25, 2); quote_e = round(oc['e'] - 0.15, 2)
# music: dips and swells that follow the story (time, gain); mix.sh multiplies the bed by this curve
hinge = W[find('suddenly makes sense') + 2]['e']; well = W[find('Well, there is')]['s']
pay = W[find('Sometimes you don\'t inherit')]['s']; fin = W[find('let you forget') + 2]['e']
today = W[find('with today') + 1]['e']; maybe = W[find('And maybe that\'s why')]['s']; its = W[find('It\'s about a woman')]['s']; lead = cuts['cuts'][0]['s']
music = [(0, 1.8), (lead - 0.7, 1.8), (lead - 0.1, 1.0),
         (hinge + 0.2, 1.0), (hinge + 0.7, 1.6), (well - 0.6, 1.6), (well - 0.1, 1.0),
         (title_s - 0.1, 1.0), (title_s + 0.4, 1.8), (its - 0.5, 1.8), (its - 0.05, 0.9),
         (quote_s - 0.2, 1.0), (quote_s + 0.4, 2.0), (quote_e - 0.3, 2.0), (quote_e + 0.15, 1.0),
         (today + 0.2, 1.0), (today + 0.6, 1.4), (maybe - 0.5, 1.4), (maybe - 0.2, 1.0),
         (pay - 1.5, 1.0), (pay - 0.3, 0.3), (fin + 0.3, 0.3), (fin + 1.9, 1.2), (cuts['duration'], 1.2)]
json.dump([[round(t, 2), g] for t, g in music], open('data/music-curve.json', 'w'))
cards = [
    {'s': title_s, 'e': title_e, 'kind': 'title', 'kicker': 'Kashmir · 14th century', 'title': 'Lal Ded', 'sub': 'Lalla · Lalleshwari · Lal Arifa'},
    {'s': 0.0, 'e': round(cuts['cuts'][0]['s'] - 0.15, 2), 'kind': 'hook', 'title': 'She lived 700 years ago.', 'sub': 'Her questions are still ours.'},
    {'s': quote_s, 'e': quote_e, 'kind': 'quote', 'kicker': 'Lalla, in her own words',
     'title': '\u201cMy teacher spake to me but one precept: \u2018from without enter thou the inmost part.\u2019\u201d',
     'sub': 'Vaakh 94 · tr. Grierson & Barnett, 1920'},
    {'s': end_s, 'e': end_e, 'kind': 'end', 'kicker': '@thinksafari', 'title': 'Tales of Kashmir', 'sub': None},
]

# --- talking-head framing: alternate between two framings at every cut so jump cuts read as intentional ---
segs = []
for k, c in enumerate(cuts['cuts']):
    segs.append({'s': c['s'], 'e': c['e'], 'zoom': 1.06 if k % 2 == 0 else 1.16, 'y': 0 if k % 2 == 0 else 40})
segs[-1]['zoom'] = 1.16  # the closing line gets a tighter frame
tp = W[find("It's the way she looked")]['s'] - 0.05
for k, sg in enumerate(segs):
    if sg['s'] < tp < sg['e'] - 0.5:
        segs[k:k + 1] = [dict(sg, e=round(tp, 3)), dict(sg, s=round(tp, 3), zoom=1.22, y=40)]
        break

json.dump({'duration': cuts['duration'], 'segs': segs, 'broll': broll, 'cards': cards, 'words': words},
          open('data/timeline.json', 'w'), indent=1, ensure_ascii=False)
print('photos', len(broll), 'duration', cuts['duration'])
for b in broll: print(f"{b['s']:6.2f}-{b['e']:6.2f}  {b['img'][:40]}  {b['label'] or ''}")

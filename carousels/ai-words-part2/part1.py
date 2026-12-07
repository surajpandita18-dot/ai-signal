"""Re-render Part 1 term slides in the v2 template (cover/how/cheat/close unchanged)."""
from tmpl import *
IM = ['a huge umbrella. Everything “smart” a machine does stands under it.',
 'teaching a kid “cat” with photos, not with a rulebook.',
 'a chain of millions of tiny volume dials, passing a signal along.',
 'learning darts: throw, miss, adjust, repeat. A billion times.',
 'a mixing desk with 175 billion knobs.',
 'all those knobs, frozen in place and saved as one file.',
 'your phone’s autocomplete, after reading the internet.',
 'reading a book chopped into Lego pieces instead of words.',
 'briefing a brilliant intern on their very first day.',
 'a reader who sees every word at once and links them up.']
PL = ['Not one machine. Anything doing a task we’d call <i>thinking</i> if a person did it. Maps, face unlock, ChatGPT: all AI.',
 'Old way: write every rule for “what is a cat”. ML way: show 10,000 cat photos and let it find the pattern.',
 'Every dial turns the signal a little up or down. Millions of tiny nudges add up to an answer.',
 'Guess, get told how wrong you were, adjust a tiny bit. Repeat billions of times.',
 'The dials themselves. Training is just turning them until the answers come out right.',
 'ChatGPT is the app, like a car. The model inside is the engine.',
 'Large Language Model. It only guesses the next word, but does it so well it can write essays.',
 'AI reads chunks, not words. That’s why it fumbles “how many r’s in strawberry?”',
 'Whatever you type. Write a brief, not a Google search. Vague brief, vague work.',
 'G: it generates text. P: it studied before you met it. T: Transformer, the design that links words.']
import os
for k,(nm,af,pl,nd) in enumerate(P1.TERMS,1):
    h = term_slide(k, k+2, 14, 1, nm, IM[k-1], ''.join(af()), PL[k-1], nd, dark=k in (4,8))
    open(os.path.join(D,'p1', f'slide-{k+2}.html'),'w').write(h)
for n,h in {1:P1.cover(False),2:P1.how_slide(),13:P1.cheat_slide(),14:P1.close_slide()}.items():
    open(os.path.join(D,'p1', f'slide-{n}.html'),'w').write(h)
print('p1 ok')

# You can understand ChatGPT with Class 12 maths: v2 (system v2, 4 Dec 2026)

Focused upgrade of the v5 deck (SHIP under the old gate, topic score 30/35). Posts **Fri 11 Dec**. Not a rebuild: same engine, same 10 beats; rebuilt on the kit, real photos where real things are in the story, lint-clean, sourced.

## Brief (6 lines)
1. **Learning goal:** after the last slide, the viewer can name where 6 NCERT Class 12 chapters live inside ChatGPT: a function (words in, next-word chances out); derivatives, the chain rule and minima are how it learns (backprop, walking downhill); vectors, matrices and probability are how it stores words and picks the next one.
2. **Persona:** Riya (24, uses ChatGPT daily, did Class 12 maths and forgot it). Meera is served by the IN LIFE row on every slide.
3. **Send line:** Send this to the friend who asked "maths kab kaam aayega?"
4. **Keep reason:** s9, "Your AI maths map": 7 concepts × chapter × where it sits in AI × an everyday example, on one screenshot.
5. **India hook:** the NCERT Class 12 maths textbook itself (chapter numbers checked against NCERT's Reprint 2026-27 prelims), plus PIN 110001 → New Delhi, ₹ prices, petrol pump in Nagpur, an Indian lorry, sabzi, chai, a Royal Enfield speedometer.
6. **Series + next:** "The maths behind AI", Ep 1. Closer promises only "Follow for part 2" (no date, no topic): the planned king − man + woman episode is now part of AI Words, which won't post until January.

## Engine
Exam paper / textbook: NCERT contents page (cover) → two acts (Act 1 how AI learns: s2–s5; Act 2 inside the model: s6–s8) → screenshot map (s9) → report card closer (s10). Every concept slide: picture first, then MEANS → IN AI → IN LIFE. Plot twist s4 in oxblood: ChatGPT learns by your chain rule.

## What changed from v5
- **Kit build** (`cl12v2.py` imports `kit/deck.py`; `photo_panel` reads credits from CREDITS.md; `data-role` on every text node). v5's photos and HTML were no longer on disk, so v5 was rebuilt once in the scratchpad only to lint it (below).
- **s3:** the drawn speedometer is now a real photo: a Royal Enfield Classic 350 speedometer with the road ahead (CC BY 4.0). "60 km/h" text cut (the photo shows its own dial).
- **s4 (twist):** petrol / truck / sabzi icons are now three real Indian photos (Nagpur petrol pump, an Ashok Leyland lorry, baskets of tomatoes and potatoes), people cropped out. "truck" → "lorry fare". Hinton photo is larger (330×270, was a 184px circle) and a different, CC BY file (Collision 2023), so it no longer needs a BY-SA credit. Byline names all three authors in the paper's order: "Rumelhart, Hinton & Williams: Nature, 1986"; the photo credit says "Geoffrey Hinton". The cover kicker no longer names Hinton alone: "NCERT · NATURE 1986 · OPENAI 2020".
- **s7:** chai photo is a kit photo panel with its credit inside (v5 credited it at the page foot). Pixel values recomputed from the same file: still [51 63] → [102 126].
- **s2:** output box shows a list of chances ("mat" 62% · rug 9% · floor 6% · …, illustration) and small x / f(x) labels, so "one output" = one list of chances and doesn't clash with s8.
- **s3:** IN AI defines the number: "An AI model is billions of number‑knobs. Nudge one: better or worse?"
- **s7:** label "each square = a patch's brightness" (honest about the averaging); IN AI "Every word passes through grids (GPT‑3: 175 billion numbers, 2020)." NEXT pinned to the bottom (also s5).
- **s8:** IN AI "f gives the chances; weighted dice picks the word." (ties back to s2).
- **s10:** FOLLOW now says "for part 2 of The maths behind AI" (was "next: king − man + woman = ?"). Card tagged "CLASS XII · ILLUSTRATION". Card and buttons moved down to close the empty band. Stamp text ≥22px ("CHECKED 7/7 IDEAS", was 14–15px "CONCEPTS"). "maths map" nowrap (v5 widow "map").
- Chip-to-headline clearance ≥16px on s4, s6, s8.

## Lint: v5 before → v2 after
v5 (rebuilt from cl12.py in the scratchpad; no data-role, so lint used heuristics): **11 FAIL on 7 slides**. Real ones: s4 credit missing inside the Hinton photo, s4 NEXT 14px from text, s10 stamp text 14–15px, s10 widow "map", s10 48/45 words. The rest were heuristic miscounts (chips and MEANS/IN AI labels counted as words; s9 table not recognised as the screenshot card). measure.cjs: ALL PASS.
v2: `measure.cjs` ALL PASS · `lint.cjs` ALL PASS (v2/gates-r1.txt for round 1, v2/gates-r2.txt after round-1 fixes).

## Build
```
cd carousels
uv run --with pillow python ai-class12-maths/cl12v2.py     # writes v2/slide-N.html, renders v2/cl12-slide-N.png + contact.png + strip.png, alt.txt, credits.txt, runs measure + lint
NODE_PATH=diffusion/node_modules node kit/beforeafter.cjs ai-class12-maths/slides ai-class12-maths ai-class12-maths/v2 cl12 ai-class12-maths/before-after-v2.jpg "<v5 scores>" "<v2 scores>"
```
Photos + CREDITS.md: `~/Projects/ai-signal/series/carousels/photos/ai-class12-maths/` (originals in `orig/`, slide crops beside them). Old files (cl12.py, render.cjs, slides/, NOTES.md) untouched.

## Hook lab (10 covers, ≤12 words)
1. You can understand ChatGPT with Class 12 maths. (current)
2. ChatGPT runs on 6 chapters from your Class 12 maths book.
3. Your NCERT maths book explains ChatGPT. Nobody told you.
4. "Maths kab kaam aayega?" Inside ChatGPT, that's where.
5. 6 NCERT chapters you hated are inside ChatGPT.
6. Class 12 maths: the chapters ChatGPT secretly uses.
7. Hinton's 1986 trick is in your Class 12 Chapter 5.
8. You already studied the maths behind ChatGPT. In Class 12.
9. Circle 6 chapters. That's how ChatGPT works.
10. The maths behind ChatGPT fits in one NCERT book.
Top 2 and why: see review log (reviewer's pairwise ranking).

## Slides
Words = lint count (data-role: headline, body, label, closer). Not counted: running header, page counter, Act chips (line banners), NEXT teasers, MEANS / IN AI / IN LIFE row labels (art-label), labels inside the art, "ILLUSTRATION" tags and photo credits. Visual % = measure.cjs.

| # | Slide | Real photo | Words | Visual % |
|---|---|---|---|---|
| 1 | Cover: NCERT contents page, 6 chapters circled; kicker NCERT · NATURE 1986 · OPENAI 2020; "You can understand ChatGPT with Class 12 maths." | no (replica page, no invented titles) | 26 | 54.0 |
| 2 | ChatGPT is one giant f(x): 110001 → New Delhi; "The cat sat on the" → "mat" 62% (illustration) | no (diagram) | 17 | 50.4 |
| 3 | Nudge it. Watch the change: tangent + nudge triangle; Royal Enfield speedometer | yes | 25 | 51.9 |
| 4 | Twist: How ChatGPT learns: your chain rule. Petrol pump ×0.5 lorry ×0.2 sabzi, 0.5 × 0.2 = 0.1, backprop arrow; Hinton | yes (4) | 14 | 55.8 |
| 5 | Training is walking downhill (error valley) | no (diagram) | 19 | 65.2 |
| 6 | Words are arrows: happy/joyful close, car/pizza apart; wagon wheel | no (diagram) | 20 | 54.1 |
| 7 | Your photo is a matrix: chai photo → real pixels → [51 63] × 2I = [102 126] | yes | 23 | 52.4 |
| 8 | Same question, new answer: "Monday is ____" bars (illustration) + die | no (diagram) | 24 | 52.2 |
| 9 | Screenshot: Your AI maths map (exempt card) | no | 12 outside the card | 52.1 |
| 10 | Report card closer, Save / Share / Follow for part 2 | no | 42/45 | 56.0 |

Photo-first note: real photos go where real people and objects are in the story (s3, s4, s7). The other concept slides keep their teaching diagrams (the brief allows honest diagrams that teach the maths); every illustrative number on them is tagged ILLUSTRATION on the slide.

s10 counted (42/45): “You will use this one day.” · Your maths teacher was right. It just took ChatGPT to prove it. · SAVE your AI maths map · SHARE to your friend who asked “maths kab kaam aayega?” · FOLLOW for part 2 of The maths behind AI.

## Simplifications (logged)
- "12,288 numbers per word": GPT-3's d_model is 12,288 per **token** (a word or a piece of one).
- "175 billion numbers in grids": 175B trainable parameters; most sit in weight matrices.
- "ChatGPT is one giant f(x)": the model maps the text so far to next-token probabilities; ChatGPT adds sampling and other layers on top.
- s7 pixel grid: grayscale of the colour photo, each cell a bilinear average of a ~27×30 px patch (said on the slide).
- "backprop: chain run backwards": backpropagation applies the chain rule from the error back through the layers.
- s4 prices are made up and labelled; the photos are real.

## Fact table (full snippets in facts.yaml)
| Claim | Source |
|---|---|
| NCERT Class 12 maths chapters 1, 3, 5, 6, 10, 13 (13 chapters) | NCERT textbook prelims, Part I and II, Reprint 2026-27 (lemh1ps.pdf, lemh2ps.pdf) |
| Chain rule in Ch 5; maxima & minima in Ch 6 | NCERT Ch 5 PDF ("Theorem 4 (Chain Rule)"); Part I contents "6.4 Maxima and Minima" |
| 110001 = New Delhi | villageinfo.in ("postal code for New Delhi GPO, New Delhi, Delhi"); PIN = India Post six-digit code (Wikipedia) |
| Words in, chances out; picks next word by weighted chance | Patrick von Platen, Hugging Face, "How to generate text" (2020) |
| Same prompt, different outputs | Cohere docs, "Temperature" |
| GPT-3: 12,288 per token, 175B parameters, 2020 | Brown et al. (OpenAI), arXiv 2005.14165, Table 2.1 |
| Backprop paper: Rumelhart, Hinton & Williams, Nature 323, 533–536 (Oct 1986) | Crossref record, doi 10.1038/323533a0 |
| Earlier version: Seppo Linnainmaa, 1976; 1986 papers popularised it (caption) | Wikipedia, "Backpropagation" |
| Pixels 51 63 → 102 126 | computed from s7-chai.jpg by cl12v2.py |
| "mat" 62%, Monday bars, ₹ prices, 2D arrows | our illustrations, labelled on each slide |

## Photo search log
- **Wikimedia Commons API:** HTTP 429 on every call on 4 Dec ("Commons rate-limited"; several deck agents share it). Fell back to Openverse, which indexes Commons and Flickr; files fetched with curl and the kit's generic User-Agent; each licence re-checked on its Commons file page or Flickr page.
- **Geoffrey Hinton** (person): Openverse/Commons: Collision 2024 (CC BY 2.0, thumbnail blocked by the rate limit), Collision 2023 (CC BY 2.0) → used, Collision 2023 tighter crop; UBC (Eviatar Bach, CC BY-SA 3.0; v5's photo); Hopfield–Hinton Nobel composite (CC BY 3.0). ai-metro-map uses a different file (Jay Dixit, Dec 2024).
- **David Rumelhart, Ronald Williams:** not searched for a photo; named in the byline next to Hinton.
- **Speedometer:** Openverse "speedometer", "Royal Enfield speedometer": Enfield Classic 350 (Dr. Chinchu C., CC BY 4.0) → used; Ford Mondeo, motorcycle (CC0) rejected as less Indian.
- **Petrol pump:** "petrol pump india": Nagpur (Ganesh Dhamodkar, CC BY 1.0) → used, cropped to pump no. 2 (people cropped out).
- **Lorry:** "Tata truck", "indian lorry": shankar s., CC BY 2.0 (Ashok Leyland, no people) → used.
- **Sabzi:** "vegetable vendor india", "sabzi mandi": vijay chennupati, CC BY 2.0 → used, cropped to the baskets (both vendors cropped out). Chickpet Sabzi Mandi (CC BY 4.0) download blocked by the rate limit.
- **Chai:** h0lydevil, "Masala Chai", CC BY 2.0 (v5's photo, re-downloaded).
- **India Post letter box** (for s2): only CC BY-SA files found (Niraj Hitesh Chauhan; joegoauk73); not used, s2 keeps its diagram.

## Alt text
See v2/alt.txt (one line per slide, paste at upload).

## Caption
You can understand ChatGPT with Class 12 maths: 7 ideas from 6 NCERT chapters, and where each one lives inside AI.

How AI learns:
1. Functions (Ch 1): ChatGPT is one giant function. Words in, next-word chances out.
2. Derivatives (Ch 5): nudge one number, see if the answer gets better or worse.
3. Chain rule (Ch 5): backpropagation. Rumelhart, Hinton & Williams helped popularise it in Nature, 1986 (an earlier version was published by Seppo Linnainmaa in 1976).
4. Maxima & minima (Ch 6): training is walking downhill to the lowest error.

Inside the model:
5. Vectors (Ch 10): every word becomes a list of numbers (GPT-3, 2020: 12,288 per token). Similar meanings point the same way.
6. Matrices (Ch 3): a model is billions of numbers in grids (GPT-3: 175 billion).
7. Probability (Ch 13): it picks the next word by weighted chance, so the same question can get a different answer.

Honest note: this is enough to understand AI. Building it needs more (linear algebra, statistics, code).

Send this to the friend who asked "maths kab kaam aayega?"

Sources: NCERT Class 12 Mathematics, Parts I and II (Reprint 2026-27) · Brown et al., "Language Models are Few-Shot Learners" (OpenAI, 2020) · Rumelhart, Hinton & Williams, Nature 323 (1986) · Patrick von Platen, "How to generate text" (Hugging Face, 2020) · Cohere docs, "Temperature".
Photos (cropped), from v2/credits.txt: Royal Enfield Classic 350 speedometer · Dr. Chinchu C. · CC BY 4.0; petrol pump, Nagpur · Ganesh Dhamodkar · CC BY 1.0; Indian lorry · shankar s. · CC BY 2.0; vegetables · vijay chennupati · CC BY 2.0; Geoffrey Hinton, Collision 2023 · Ramsey Cardy / Collision via Sportsfile · CC BY 2.0; masala chai · h0lydevil · CC BY 2.0.
Illustrations (not real model output): the "mat 62%" machine, the "Monday is ___" bars, the ₹ prices on slide 4 and the word arrows.

#ncert #class12maths #chatgpt #learnai #thinksafari

## First comment
Which chapter did you hate the most? 1, 3, 5, 6, 10 or 13?

## Music (Instagram in-app, added at upload; calm, no vocals)
- Pick: **"Kiss the Rain" by Yiruma** (solo piano, nostalgic, school-days mood).
- Fallbacks: **"Mariage d'Amour" by Paul de Senneville** (piano); **"Arrival of the Birds" by The Cinematic Orchestra** (instrumental).
- None of these is used by another deck (checked carousels.json ig_music and every NOTES-v2/v3 on 4 Dec). Check the pick exists in our account's library before posting.

## Review log
| Round | Verdict | Stop · Swipe · Save · Share · Follow · Design | Main points |
|---|---|---|---|
| 1 (full, fresh attention-agent, 142 checks loaded) | FIX FIRST | 8 · 7 · 8 · 7 · 5 · 8 | P0 co-author billing (s4 byline, cover kicker); P1 s2 "one output" vs s8 "new answer"; P1 s3 "a number" undefined; P1 s10 report card untagged; P1 s10 Follow names no topic. All fixed except Follow (owner ruling: no dated or topic promise; now "for part 2 of The maths behind AI"). Hook lab: reviewer ranked #2 and #5 over #1; kept #1 because both assume the reader studied Class 12 maths (logged self-reference check). |
| 2 (verify, same reviewer) | **SHIP** | 8 · 8 · 8 · 7 · 6 · 8 | All P0/P1 fixes verified; gates-r2.txt ALL PASS; Follow line downgraded to P2 (closer is not cover / s2 / hook) on the owner ruling; cover #1 accepted (self-reference check). No P0/P1 open. |

Blind learning gate (round 1, written before reading NOTES): the reviewer could explain ChatGPT as one function with next-word chances, learning by nudging numbers (derivative, chain rule/backprop, downhill), words as arrows, numbers in grids and weighted-dice picking. Gaps it named (what "a number" is on s3; what grids do in the model) were fixed in round 2. Matches the learning goal.

## P2 backlog
- s4 tile credit "shankar s. ·" wraps with the separator at the line end (kit photo_panel wrapping).
- Save / Share / Follow three-button closer is shared with ai-user-types and ai-youtube-degree (REGISTRY): vary the layout if they post back to back.
- s10 still has ~150px empty below the buttons.
- Log the owner ruling "a series-name Follow promise is OK when the next topic is undecided" in FEEDBACK.md Rulings (main session only; deck agents may not edit FEEDBACK.md).
- Optional cover variant from round 2: "You can understand ChatGPT with 6 Class 12 chapters."

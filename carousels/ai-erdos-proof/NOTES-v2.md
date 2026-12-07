# The AI that broke Erdős's 80-year guess · v2 (photo-first, 4 Dec 2026)

## Brief
1. **Learning goal:** after the last slide, the viewer can explain why OpenAI's May 2026 Erdős result counts and its October 2025 claim didn't (experts checked a new proof the same day vs. answers that were already in old papers), and can run 3 questions on any "AI solved X" headline.
2. **Main persona:** Riya (uses ChatGPT daily, follows AI pages, allergic to hype). Arjun gets the nerd note and the number-systems slide.
3. **Send line:** "send this to the friend who forwards every “AI solved X” headline" (changed in round 1 from "…who says AI can't do real maths", which scored Share 6).
4. **Keep reason:** slide 9, a 3-question checklist for the next "AI solved X" headline, with this story's answers filled in.
5. **India hook:** in the caption, not on slides (slides are at the word cap): Erdős rerouted a 1974 trip through Madras to meet undergraduate Krishnaswami Alladi (The Hindu; Caravan; Wikipedia). True, sourced, and not part of the AI story, so it stays a footnote.
6. **Series and next:** "Stories you never heard" (true stories behind AI headlines). The closer promises the next true story: the $25M deepfake video call (Case File Nº1, already built in `carousels/case-deepfake-call`). **Open for Suraj:** confirm that deck really posts next, or change the line.

**Story engine:** Case File, told as two claims from the same company (Oct 2025 false alarm vs May 2026 checked result) with the reveal "who checked". One visual language throughout: the chalkboard (wood frame, chalk tray, Kalam chalk headlines, matchstick drawings) with real photos as panels. Plot-twist slide (s5, the false alarm) uses a red-brown board. Wording rule after round 1: the critics' own words ("embarrassing", "a dramatic misrepresentation"); never "fake", which no source used.

## Build
```
cd carousels
ERDOS_PHOTOS=~/Projects/ai-signal/series/carousels/photos/ai-erdos-proof python3 ai-erdos-proof/erdos2.py
NODE_PATH=diffusion/node_modules node ai-erdos-proof/render2.cjs v2 erdos 10      # slides, contact.png, words.txt
NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-erdos-proof/v2 10      # geometry gate
```
`erdos2.py` writes `v2/credits.txt` from every `panel()` credit; the caption's photo credits are pasted from it. Photos live outside the repo with `CREDITS.md` (licences, VRT tickets, what was searched and not used). The v1 files (`erdos.py`, `erdos-slide-*.png`) are untouched.

**Licence rule followed:** text sits over a photo only when the photo is public domain, CC0 or CC BY (s1 none, s3 none, s8 Gauss PD, s10 none over the photo). CC BY-SA photos (Tao s2, Hassabis s5, grave s6, Gowers s7) carry only their credit line; all slide text sits on the board beside or below them.

## Slides
| # | Beat | Main visual | Licence | Words | Honest visual % |
|---|---|---|---|---|---|
| 1 | Cover: "His guess stood for 80 years. An AI broke it." + "Seven months after OpenAI's last maths claim fell apart." | Erdős, Budapest 1992, tall panel | CC BY 3.0 | 22 | 51.1 |
| 2 | Second cover: "He put $500 on a dot puzzle. In 2026, an AI cracked it."; 1,500 papers, one suitcase; Terence Tao | Erdős with Tao, 1985 | CC BY-SA 2.0 | 27 | 50.2 |
| 3 | The puzzle: dots joined when exactly one matchstick apart; 4→5, 7→12 | chalk examples + real matchsticks photo | CC BY 2.0 | 20 (+ art labels) | 52.4 |
| 4 | Erdős's guess, 1946: barely more matches per dot; nobody could prove it for 80 years | Erdős's own square grid drawn edge to edge in chalk; a circle 5 squares wide around one dot passes through 12 grid dots, so that dot gets 12 matches (labelled "illustration") | ours | 23 | 52.1 |
| 5 | Plot twist, Oct 2025, "The false alarm.": Weil's deleted post; Hassabis "This is embarrassing."; answers were in old papers | Hassabis, Nobel week 2024 | CC BY-SA 4.0 | 30 by words.txt, which includes the DELETED stamp (29 without it). Counted: "The false alarm. / Kevin Weil, OpenAI VP Oct 2025 “GPT-5 found solutions to 10 (!) previously unsolved Erdős problems…” / “This is embarrassing.” / Demis Hassabis. The answers were in old papers." | 50.5 |
| 6 | 20 May 2026: nearly 30 years after he died, an AI proved him wrong | Erdős's grave, Budapest | CC BY-SA 3.0 | 30 | 51.0 |
| 7 | Who checked? 9 mathematicians the same day, incl. Gowers and Alon; Bloom twist | Gowers + Alon diptych | CC BY-SA 2.0 de / CC BY 4.0 | 28 | 51.6 |
| 8 | How? Erdős used a square grid = Gauss's numbers; the AI swapped in bigger ones, where more dot pairs sit exactly one match apart | Gauss, 1840 painting | public domain | 28 | 50.5 |
| 9 | Screenshot slide: next "AI solved X" headline? Ask 3 things (answered with this story) | checklist board | ours | exempt (~70) | exempt (board ~3% honest; 48.9% measured) |
| 10 | Closer: Claims are cheap. Checked proofs are rare. Save / Send ("the friend who forwards every “AI solved X” headline") / Follow + next | Erdős with Ron Graham and Fan Chung, 1986 | CC BY 3.0 | 37 (cap 45) | 53.8 |

Honest visual = panel width × (panel height − 0.495 × gradient share × panel height) ÷ 1,458,000 (the `.grad` reaches 0.70 opacity at ~49.5% of its height, as in metro3). s3 adds the convex hulls of the two filled chalk shapes (rhombus 19.5k px², hexagon 58.5k px²) to the photo. s4's square grid is drawn edge to edge across its 1080×704 box (grid lines every 64px, a dot on every crossing, filled circle), so the whole box is painted art. measure.cjs output: `v2/measure-v2-r2.txt` (round 2) (ALL PASS except s9, the exempt screenshot slide).

Word counts come from `v2/words.txt` (render2.cjs counts every `[data-w]` element; chrome, NEXT bars, credits, source lines, art labels and the DELETED stamp are not marked). s6 is exactly 30: "20 May 2026 | Nearly 30 years after he died, an AI proved him wrong. | An OpenAI model found endless dot patterns with more matches per dot than he thought possible."

## Simplifications (log)
- "Exactly one matchstick apart" = unit distance. "Matches" = unit-distance pairs.
- "More dots, a few more matches per dot. But barely." = Erdős's conjecture u(n) ≤ n^(1+o(1)): matches per dot keep growing, but slower than any power of n.
- "Endless dot patterns with more matches per dot than he thought possible" = infinitely many n with configurations of ≥ n^(1+δ) unit distances, fixed δ > 0.
- "Gauss's numbers" = Gaussian integers (the square grid read as numbers a + bi). "Far bigger number systems" = algebraic number fields with infinite class field towers.
- s4 (from round 1): now shows Erdős's own idea, a square grid with a chosen match length. A match 5 squares long joins the centre dot to 12 grid dots, because 5² = 0²+5² = 3²+4² = 4²+3² gives 12 points (±5,0), (0,±5), (±3,±4), (±4,±3). His 1946 construction picks lengths with many such splits; the slide shows one. It agrees with s8.
- "Bigger ones, where more dot pairs sit exactly one match apart" = number fields in which many elements share the same size (norm), giving more unit-distance pairs than the square grid.

## Fact table
| Claim on slide/caption | Source (exact snippet) |
|---|---|
| Erdős posed the problem in 1946; 1946 → 2026 = 80 years | OpenAI, "An OpenAI model has disproved a central conjecture in discrete geometry", 20 May 2026: Erdős posed the planar unit distance problem in 1946 |
| Erdős's guess: at most n^(1+o(1)) unit distances | OpenAI, 20 May 2026 ("conjectured upper bound of n^(1+o(1))"); Wikipedia, Erdős unit distance problem |
| He put $500 on this puzzle; an AI cracked it in 2026 | arXiv:2605.20695 (preprint): "we can unambiguously say that the AI has solved a $500 Erdős problem" (either proof or disproof qualified); Wikipedia, Erdős unit distance problem: $300, later raised to $500; OpenAI: "Erdős even offered a monetary prize for resolving this problem." (erdosproblems.com/90 could not be fetched from here) |
| About 1,500 papers; lived out of a suitcase | Wikipedia, Paul Erdős: "around 1,500 mathematical papers"; "living out of a suitcase" |
| Erdős with 10-year-old Terence Tao, Adelaide, 1985; Tao a future Fields medallist (Fields Medal 2006) | Commons file description of Paul_Erdos_with_Terence_Tao.jpg; Wikipedia, Paul Erdős (1985 Adelaide visit) |
| 4 dots → 5 matches; 7 dots → 12 matches | geometry of the drawn rhombus (two unit triangles) and unit hexagon with centre; countable on the slide |
| Kevin Weil (OpenAI VP) post: "GPT-5 found solutions to 10 (!) previously unsolved Erdős problems…", later deleted, Oct 2025 | TechCrunch, "OpenAI's 'embarrassing' math", 19 Oct 2025 (quoting The Decoder): "GPT-5 found solutions to 10 (!) previously unsolved Erdős problems and made progress on 11 others." |
| Demis Hassabis: "This is embarrassing." | TechCrunch, 19 Oct 2025 |
| The answers were already in old papers | TechCrunch, 19 Oct 2025, Thomas Bloom: GPT-5 "found references, which solved these problems, that I personally was unaware of." |
| Thomas Bloom (runs erdosproblems.com) called it "a dramatic misrepresentation" | TechCrunch, 19 Oct 2025 |
| Seven months apart (Oct 2025 → May 2026) | dates above |
| 20 May 2026: an OpenAI model, general-purpose (not built for maths), disproved the conjecture with infinitely many configurations of ≥ n^(1+δ) unit distances | OpenAI, 20 May 2026: "a new general-purpose reasoning model", not trained specifically for mathematics |
| Nearly 30 years after he died | Wikipedia, Paul Erdős: died 20 September 1996 (29 years 8 months before 20 May 2026) |
| Same day, 9 mathematicians posted a checked version: Alon, Bloom, Gowers, Litt, Sawin, Shankar, Tsimerman, Wang, Wood | arXiv:2605.20695, "Remarks on the disproof of the unit distance conjecture", submitted 20 May 2026; abstract: a short, human-verified version |
| Tim Gowers, Fields Medal 1998 | IMU Fields Medal list, 1998 |
| Erdős's 1946 example was a square grid; it can be read through Gauss's numbers | Wikipedia, Erdős unit distance problem: "By considering points in a square grid with carefully chosen spacing, Erdős found the improved lower bound"; OpenAI: "Erdős's original lower bound can be understood through the Gaussian integers" |
| The AI used far bigger number systems | OpenAI, 20 May 2026: Gaussian integers generalised to algebraic number fields, "infinite class field towers and Golod–Shafarevich theory"; Wikipedia: "class field tower method" |
| Key ideas existed "at least in retrospect" (the "making them work was new" line was cut in round 1: unsourced) | arXiv:2605.20695 abstract: the argument relies on ideas that may, "at least in retrospect", be attributed to Ellenberg–Venkatesh, Golod–Shafarevich and Hajir–Maire–Ramakrishna |
| Nerd note (caption): for infinitely many n; Will Sawin's refinement gives more than n^1.014 | OpenAI, 20 May 2026; Wikipedia; MathWorld, Erdős unit distance problem: "Sawin (2026) … for arbitrarily large n, more than n^(1.014)" |
| Oct 2025 answers: already in old papers; May 2026: new (s9 Q2) | TechCrunch, 19 Oct 2025 (Bloom quote above); arXiv:2605.20695 abstract (a disproof, short human-verified version) |
| s4: a circle of radius 5 grid squares passes through 12 grid points | arithmetic: 25 = 0²+5² = 3²+4² = 4²+3², with signs → 12 points |

## Hook lab (10 covers, ≤12 words)
1. His guess stood for 80 years. An AI broke it. *(current)*
2. Same company. Same claim. Seven months apart. One was fake. *(out: "fake")*
3. In 2025 OpenAI's maths claim fell apart. In 2026 it held. *(reworded in round 1)*
4. An 80-year-old maths guess just fell. To an AI.
5. Erdős put cash on this puzzle in 1946. An AI cracked it. *(basis of the new s2)*
6. The man who called AI's maths claim fake checked the real one. *(out: misquotes Bloom)*
7. Dots, matchsticks, and the AI that beat an 80-year guess.
8. Next time someone says "AI solved maths", ask one question. *(out: the deck has 3 questions)*
9. It took an AI 80 years, two tries and nine mathematicians. *(out: false)*
10. The AI maths breakthrough that was real, after the one that wasn't.
Reviewer's ranking (round 1, pairwise): 1 > 3 > 10 > 8 > 5 > 4 > 2 > 7 > 6 > 9.
- **#1 (used on the cover):** a number, an awe flip, a named person, and it holds back the how.
- **#3 (runner-up, reworded):** names OpenAI, and the contrast is the lesson; Riya prefers it. Its idea now sits in the cover's sub-line.

## Alt text (paste into Instagram)
1. Paul Erdős, an elderly man in glasses and a grey suit, stands in a doorway; chalk text reads "His guess stood for 80 years. An AI broke it. Seven months after OpenAI's last maths claim fell apart."
2. Erdős and 10-year-old Terence Tao sit on a sofa studying a sheet of maths together, under the headline "He put $500 on a dot puzzle. In 2026, an AI cracked it."
3. Chalk drawings of dots joined by matchsticks (4 dots with 5 matches, 7 dots with 12) beside a macro photo of red match heads.
4. A chalk square grid of dots. A dashed circle 5 squares wide surrounds one dot, and 12 matchsticks run from it to the 12 grid dots on the circle, illustrating Erdős's 1946 square-grid idea.
5. "The false alarm." Demis Hassabis speaking at a press conference, beside a deleted post claiming GPT-5 solved 10 Erdős problems and his reply "This is embarrassing."
6. Erdős's white stone grave in a Budapest cemetery, under the line "Nearly 30 years after he died, an AI proved him wrong."
7. Portraits of mathematicians Tim Gowers and Noga Alon, two of nine who checked the AI's proof the same day.
8. An 1840 painting of Carl Friedrich Gauss. Text: Erdős used a square grid, Gauss's numbers; the AI swapped in bigger number systems where more dot pairs sit exactly one match apart.
9. A chalkboard checklist: three questions to ask the next time a headline says "AI solved X", answered with this story.
10. Erdős smiling with Ron Graham and Fan Chung in a Japanese shop in 1986, above the line "Claims are cheap. Checked proofs are rare."

## Caption
An AI disproved Paul Erdős's 80-year-old unit distance conjecture in May 2026, and this time mathematicians checked it the same day.

In 1946 Erdős asked: put dots on paper and join any two that are exactly one matchstick apart. How many matches can n dots hold? He guessed: more dots means a few more matches per dot, but only barely. Nobody could prove him right or wrong. He put $500 on it.

An India footnote: in 1974 Erdős rerouted a trip to Australia through Madras just to meet an undergraduate who had written to him, Krishnaswami Alladi of Vivekananda College. A talk on Marina Beach that afternoon became their first joint paper; Erdős also wrote his letter of recommendation to UCLA. (The Hindu; Caravan.)

October 2025: OpenAI's Kevin Weil posted that GPT-5 had found solutions to 10 open Erdős problems. The answers were already in old papers. "This is embarrassing," said Demis Hassabis. The post was deleted.

20 May 2026: an OpenAI model disproved the guess, and nine mathematicians, including Thomas Bloom, who'd called the first claim "a dramatic misrepresentation", posted a checked version the same day. Honest note: it's one problem, and the experts say the key ideas existed "at least in retrospect". (Nerd note: for infinitely many n, there are at least n^(1+δ) unit distances; Will Sawin's forthcoming refinement reportedly gives δ = 0.014.)

Next "AI solved X" headline: who checked it?

Sources: OpenAI, 20 May 2026 · Alon, Bloom, Gowers, Litt, Sawin, Shankar, Tsimerman, Wang & Wood, arXiv:2605.20695 (preprint) · TechCrunch, 19 Oct 2025 · Wikipedia (Paul Erdős; Erdős unit distance problem).

Photos cropped; all from Wikimedia Commons: Paul Erdős, Budapest, 1992 · Kmhkmh · CC BY 3.0; Erdős with 10-year-old Terence Tao, Adelaide, 1985 · Billy or Grace Tao · CC BY-SA 2.0; Real matchsticks · Charles Knowles · CC BY 2.0; Demis Hassabis, Google DeepMind CEO, Dec 2024 · Arthur Petron · CC BY-SA 4.0; Erdős’s grave, Kozma Street Cemetery, Budapest · Dr Varga József · CC BY-SA 3.0; Tim Gowers, Fields Medal 1998 · Martin Greuel · CC BY-SA 2.0 de; Noga Alon, 2020 · Nurit Alon · CC BY 4.0; Carl Friedrich Gauss, 1840 painting by Christian Albrecht Jensen · public domain; Erdős (left) with Ron Graham and Fan Chung, Japan, 1986 · Che Graham · CC BY 3.0.

#mathematics #artificialintelligence #openai #erdos #thinksafari

**First comment:** Impressed or sceptical?

## Music (add in the Instagram app at upload, not vidIQ)
Pick: **"Clair de Lune" by Claude Debussy** (solo piano, no vocals, calm and curious; changed 4 Dec because the diffusion deck already uses the Tiersen piece). Fallbacks: **"Una Mattina" by Ludovico Einaudi**; a "curious piano" / "thinking" search in the in-app library. Check the pick exists in our account's library before posting.

## Review log
**Round 1** (fresh attention-agent, "Loaded 142 checks"): Stop 7 · Swipe 8 · Save 7 · Share 6 · Follow 6 · Design 8 → FIX FIRST.
- P0-1 "fake"/"faking" is the wrong word → s1 sub "Seven months after OpenAI's last maths claim fell apart.", s5 "The false alarm.", NEXT bar on s4, hooks marked.
- P0-2 caption "barely more than one per dot" was wrong → "more dots means a few more matches per dot, but only barely".
- P0-3 s4's triangle lattice contradicted the guess and s8 → redrawn as Erdős's square grid, radius 5 squares, 12 matches from the centre.
- P0-4 caption credit placeholder → credits pasted from `v2/credits.txt`.
- P1-1 cover had no "you" and didn't name OpenAI → OpenAI now named in the sub-line ("you" not added: hook #1 ranked top without it).
- P1-2 s2 didn't work as a cover → "He put $500 on a dot puzzle. In 2026, an AI cracked it."
- P2 fixed: s3 "n dots" → "more dots"; s8 plain-words line; s9 Q2 May answer, quote marks off Q3, bigger list fills the dead space; "(preprint)" on s8, s9 and the caption; s5 counted words listed; nerd note "for infinitely many n"; first comment; unsourced "Making them work was new" cut; send line rewritten.
- Gate after fixes: `v2/measure-v2-r2.txt`, ALL PASS except s9 (exempt screenshot slide, 48.9%).
- `tools/lint.cjs` does not exist in this repo, so the lint half of step 7 could not run (word counts come from `v2/words.txt`; licence allowlist checked by hand).

**Round 2** (same reviewer, verify only, "Loaded 142 checks from carousels/FEEDBACK.md"): all P0/P1 fixed, no new P0. Stop 8 · Swipe 8 · Save 7 · Share 7 · Follow 7 · Design 8 → **SHIP**. P2 (a) applied after: "forthcoming … reportedly" added to the nerd note.

## P2 backlog
- No "you" on the cover; A/B test hook #3 ("In 2025 OpenAI's maths claim fell apart. In 2026 it held.") later.
- s3's matchstick macro adds no information (mood only).
- Confirm the $25M deepfake deck really posts next (closer promise).

## After SHIP (4 Dec 2026, orchestrator)
- s10 closer: "Next true story: the $25M deepfake video call" → "Follow @thinksafari for the next true story." The deepfake deck posts first (8 Dec), so the promise would have been stale.
- India hook added to the caption (Madras 1974, Alladi). Sources: The Hindu "Paul Erdős, a legendary mathematician in Madras"; Caravan "By the Numbers"; Wikipedia "Krishnaswami Alladi".
- Noga Alon photo kept: CC BY 4.0 on Commons, uploader states the photographer (Nurit Alon) released it. No VRT ticket; swap it if Commons ever flags the file.

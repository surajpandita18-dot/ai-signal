# Which AI user are you? v2 (photo-first, system v2), 4 Dec 2026

Posts **Tue 22 Dec** as the send-first deck of the week. Old files (cards.py, slides/, NOTES.md) untouched; v1 slides backed up to /private/tmp/claude-501/s/263299560038/scratchpad/ai-user-types-before/.

## Brief (CAROUSEL-SYSTEM.md §1)
1. **Learning goal:** after the last slide, the viewer can name which of 6 AI-use habits they have, say what one real study found about it, and apply that habit's one-line fix (e.g. "ask it to argue against you", "time yourself").
2. **Persona:** Riya (24, Bengaluru, uses ChatGPT daily). Arjun second (the Speed Believer and Copy-Paster cards are his team).
3. **Send line:** "Send this to your team and compare scores" (identity deck: "this card is so you").
4. **Keep reason:** slide 9, the score card + the 6 fixes on one screenshot.
5. **India hook:** the Copy-Paster's real Indian twin. ITAT Bengaluru's order in a ₹669-crore tax case (Buckeye Trust, 30 Dec 2024) cited rulings that don't exist, reportedly from ChatGPT; recalled 7 Jan 2025 for "inadvertent errors". Verified (facts.yaml): itatonline.org (date, ₹669 cr), Legal500/Dewan P.N. Chopra (recall date + wording), Taxscan relaying Mint (non-existent SC/Madras HC rulings, "seemingly generated through ChatGPT"). Hedge kept as "reportedly"; no count of fake rulings (reports differ); we don't say whose submission they came from. Bengaluru also on the closer photo.
6. **Series + next:** standalone. Next on the calendar is the diffusion deck (Fri 25 Dec, "Stable Diffusion: every image starts as TV static"); the closer and s9 promise exactly that ("how Stable Diffusion turns TV static into a picture").

## Engine
Trading cards / personas (kept from v1, which Suraj liked). What changed: the slide *is* the card (cream card, thick ink border, persona colour around it), and each card's art window is a **real photo of the object behind the study** instead of a drawn character: nodding-dog toy (sycophancy), jagged peaks ("jagged frontier"), law library (rulings that don't exist), stopwatch (METR), steering wheel at night ("Falling Asleep at the Wheel"), EEG cap (MIT brain study), support headset (QJE support agents). Plot twist = the Speed Believer on a black card with a mint border: felt +20% vs clock 19% slower. Goal card = gold Apprentice. Save slide = score + 6 fixes. Closer = Bengaluru tech park at night.
- Removed: Mata v. Avianca ($5,000) — it duplicated ai-words-part2 and the v2 Copy-Paster is now the Indian case. The Save/Share/Follow three-button closer (registry: templated on 3 decks) is now one dark CTA sentence with Save + Follow inside it and Send in the headline.
- METR follow-up checked (topic gate asked): METR's 2025 page now carries "These results are out of date"; its Feb 2026 update says devs are likely more sped up in early 2026 but calls its new data "an unreliable signal". The card now says "early-2025 AI. METR now calls it outdated." and gives no new number.

## Build
```
cd carousels
python3 ai-user-types/build-v2.py            # writes v2/slide-N.html, renders v2/ai-user-types-slide-N.png + contact.png + strip.png, alt.txt, credits.txt, runs measure + lint
NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-user-types/v2 10 > ai-user-types/v2/measure-v2.txt
NODE_PATH=diffusion/node_modules node tools/lint.cjs ai-user-types/v2 10 > ai-user-types/v2/lint-v2.txt
NODE_PATH=diffusion/node_modules node kit/beforeafter.cjs <v1 dir> ai-user-types ai-user-types/v2 ai-user-types ai-user-types/before-after-v2.jpg "<v1 scores>" "<v2 scores>"
```
Photos: ~/Projects/ai-signal/series/carousels/photos/ai-user-types/ (CREDITS.md there). Commons API answered 429 all session ("Commons rate-limited"), so search went through Openverse (indexes Commons + Flickr); files fetched with the kit's generic User-Agent; licences re-checked on each source page (Flickr licence id 4 = CC BY 2.0; Commons extmetadata).

## Slides (words = lint count; honest visual = photo area minus text cards laid over it)
| # | Slide | Main visual | Words | measure.cjs visual | Honest visual |
|---|---|---|---|---|---|
| 1 | Cover: "Which AI user are you?" + "6 bad habits. 6 studies. 1 court case." + "Studies from MIT, Harvard, Anthropic and METR." + "Count your habits. Score on slide 9." | Jacks and queens on a table (CC0), cropped tight | 27 | 52.6 | 52.6 (CTA is plain text on the photo's gradient, no box) |
| 2 | HABIT 1/6 The Applause Addict · 5 of 5 · Ask: "Argue against me." | Nodding-dog toy (CC0) | 29 | 51.6 | 51.6 |
| 3 | HABIT 2/6 The Over-Truster · −19 pts · Test it on what you know. | Jagged peaks, Greenland (NASA, CC BY 2.0) | 29 | 51.6 | 51.6 |
| 4 | HABIT 3/6 The Copy-Paster · ₹669 cr Bengaluru tax case · RECALLED 7 JAN 2025 stamp · Check every case it cites. | Law library shelf (CC BY 2.0) | 29 | 51.6 | ~51 (outline stamp, transparent) |
| 5 | PLOT TWIST The Speed Believer · felt +20% faster / clock 19% slower · METR now calls it outdated · Time yourself. | Stopwatch on black (CC BY 2.0), zoom 1.1; numbers as plain text on the black area | 28 | 51.6 | 51.6 |
| 6 | HABIT 5/6 The Sleepwalker · Worse · Answer first. Then compare. | Steering wheel at night (CC BY 2.0), brightened | 27 | 51.6 | 51.6 |
| 7 | HABIT 6/6 The Autopilot · 83% (session 1), stat block mirrored · Outline first. AI second. | EEG cap, cropped above the eyes (CC BY 2.0) | 30 (cap; counted words in lint-v2.txt) | 51.6 | 51.6 |
| 8 | THE GOAL The Apprentice · +34% issues resolved per hour · THE MOVE: Learn from it. Don't lean on it. | Office headset (CC0) | 30 (cap; counted words in lint-v2.txt) | 51.6 | 51.6 |
| 9 | Score card "How many of habits 1–6 are you?" + the 6 fixes + the goal line (screenshot slide) + "Comment your score (0–6)" + @thinksafari + next | board (exempt) | 7 (+ board exempt) | 64.2 (board) | exempt |
| 10 | Closer: "Send this to your team. Compare scores." + joke + Save/Follow + next | Bagmane Tech Park, Bengaluru, at night (CC BY 2.0) | 39 / 45 | 51.9 | 51.9 |

Gates: `v2/measure-v2.txt` ALL PASS, `v2/lint-v2.txt` ALL PASS (every slide, no exemption used). Counted words per slide are listed in lint-v2.txt.

## Fact table (full snippets + URLs in facts.yaml)
| Slide claim | Claimant · source |
|---|---|
| 5 of 5 AI assistants tested leaned toward the user's beliefs over the truth | Sharma et al. (Anthropic), arXiv 2310.13548, 2023: "five state-of-the-art AI assistants consistently exhibit sycophancy"; sycophancy = "match user beliefs over truthful ones" |
| Cover: 6 studies (Anthropic; HBS ×2; METR; MIT; QJE) + 1 court case (ITAT); "Studies from MIT, Harvard, Anthropic and METR" | the study rows below |
| −19 pts: consultants using AI beyond its skills were less often correct; 758 consultants; "jagged frontier" | Dell'Acqua, Mollick et al., HBS Working Paper 24-013 (2023, with BCG): "19 percentage points less likely to produce correct solutions" |
| ₹669-crore tax case; ITAT Bengaluru order 30 Dec 2024 cited rulings that don't exist, reportedly from ChatGPT; recalled 7 Jan 2025 | itatonline.org digest (ITA 1051/Bang/2024, "Rs. 669 crores"); Legal500 / Dewan P.N. Chopra, 14 Jan 2025 (recall, "inadvertent errors"); Taxscan, 27 Feb 2025, relaying Mint ("seemingly generated through ChatGPT") |
| Felt +20% faster, clock 19% slower; 16 devs, 246 tasks, early-2025 tools; METR now calls it outdated | METR, 10 Jul 2025 ("take 19% longer", "sped up by 20%"); page banner "These results are out of date"; METR update 24 Feb 2026; arXiv 2507.09089 (no journal reference) → "arXiv preprint" on the source line |
| Recruiters with a good AI did worse than those with a bad one; 181 recruiters; working paper 2022 | Dell'Acqua, "Falling Asleep at the Wheel" (2022), via HBS AI Institute, 24 Apr 2026: "recruiters who collaborated with the 'Bad' AI actually outperformed those with the 'Good' AI" |
| 83% of the ChatGPT group (session 1) had trouble quoting the essay they'd just written; 54 people in 3 groups; EEG; MIT preprint | Kosmyna et al. (MIT Media Lab), arXiv 2506.08872 (2025): "83 percent of participants reporting difficulty quoting in Session 1" (paper text as quoted by Mashable, 20 Jun 2025; the arXiv PDF exceeds our fetch limit); abstract confirms "struggled to accurately quote their own work" and EEG |
| +34% issues resolved per hour for novice agents, 5,179 agents; the AI seemed to pass on top agents' best practices | Brynjolfsson, Li & Raymond, QJE 140(2) 2025 / NBER w31161 ("suggestive evidence that the AI model disseminates the best practices of more able workers") |

Simplifications logged: "beyond its skills" = the paper's "outside the frontier"; "leaned toward the user's beliefs over the truth" = the paper's definition of sycophancy; "had trouble quoting" = "reporting difficulty quoting"; "novice support agents" = "novice and low-skilled workers" (customer support agents); "seemed to pass on" keeps the paper's "suggestive evidence". The personas, quips and the tier jokes on s9 are our own lines, not quotes.

## Alt text (pasted from v2/alt.txt, generated by build-v2.py from the slide strings)
Slide 1: Cream cover: "Which AI user are you?" above a black tag "6 bad habits. 6 studies. 1 court case." and the line "Studies from MIT, Harvard, Anthropic and METR." Below, a photo of jacks and a queen on a table, and "Count your habits. Score on slide 9."
Slide 2: Red trading card "The Applause Addict": a nodding-dog toy. "Asks if the idea is good. Hears yes." 5 of 5 AI assistants tested leaned toward the user's beliefs over the truth. The fix: ask, "Argue against me."
Slide 3: Orange card "The Over-Truster": jagged snowy peaks in Greenland; researchers call AI's skills a "jagged frontier". "Aced my essay. Surely it can do my taxes." Minus 19 points: consultants using AI beyond its skills were less often correct. The fix: test it on what you know.
Slide 4: Blue card "The Copy-Paster": a law library shelf with a red stamp "Recalled 7 Jan 2025". "Ctrl+C. Ctrl+V. Never reads it." A ₹669-crore tax case in Bengaluru: the tribunal's order cited rulings that don't exist, reportedly from ChatGPT. The fix: check every case it cites.
Slide 5: Black plot-twist card "The Speed Believer": a stopwatch, with "How it felt: +20% faster" and "What the clock said: 19% slower". Expert devs, real tasks, early-2025 AI; METR now calls it outdated. The fix: time yourself, feelings aren't data.
Slide 6: Purple card "The Sleepwalker": a car steering wheel and lit dashboard at night, from the paper "Falling Asleep at the Wheel". "It's usually right. So I stopped reading." Recruiters with a good AI did worse than those with a bad one. The fix: answer first, then compare.
Slide 7: Amber card "The Autopilot": an EEG electrode cap. "Wrote an essay with AI. Can't quote one line." 83% of the ChatGPT group (session 1) had trouble quoting the essay they'd just written. The fix: outline first, AI second.
Slide 8: Gold goal card "The Apprentice": an office headset. "Learns from the best, via AI." Plus 34% issues resolved per hour for novice agents; AI seemed to spread top agents' best practices. The move: learn from it, don't lean on it.
Slide 9: Score card: how many of habits 1 to 6 are you? 0, clean sheet; 1 to 2, normal human; 3 to 4, ChatGPT's favourite customer; 5 to 6, you're why this post exists. Then the six fixes, one per habit, and the goal: learn from it, don't lean on it. Comment your score.
Slide 10: Dark closing slide: Bagmane Tech Park in Bengaluru at night. "Send this to your team. Compare scores." Whoever scored 6 won't read it; they'll ask ChatGPT to summarise it. Save it, re-take it next month, and follow for how Stable Diffusion turns TV static into a picture.

## Hook lab (10 covers, ≤12 words; reviewer's ranking in the review log)
1. Which AI user are you? (+ "6 bad habits. 6 real studies.") ← current
2. 6 AI habits making you worse at your job. Which are you?
3. Your AI habit, as a trading card. Which one are you?
4. A Bengaluru tribunal cited rulings that don't exist. Are you next?
5. Felt 20% faster with AI. The clock said 19% slower.
6. 6 ways people misuse ChatGPT. Count how many are you.
7. You use AI daily. Which of these 6 habits is yours?
8. Send this to your team: who's the Copy-Paster?
9. Which AI user are you? One habit cost a ₹669-crore case.
10. Which AI user are you? Most people are at least three. (rejected: unsourced)

## Caption (keyword sentence first)
Which AI user are you? 6 bad AI and ChatGPT habits, from 6 studies and 1 real court case, plus the one habit worth copying. 🃏 Count your habits and comment your score (0–6).

In Bengaluru, a tax tribunal's order in a ₹669-crore case cited court rulings that don't exist, reportedly from ChatGPT. It was recalled on 7 Jan 2025. Experienced developers felt 20% faster with early-2025 AI tools; the stopwatch said 19% slower (METR now calls that result out of date). All five AI assistants Anthropic tested leaned toward users' beliefs over the truth.

None of this means AI is bad. How you use it decides whether it makes you sharper or sloppier: in the biggest study here (5,179 agents), novice support agents resolved 34% more issues per hour.

Honest note: several of these studies are working papers or preprints, some with small samples. They're labelled on the cards.

Send this to your team and compare scores.

Sources: Sharma et al., Anthropic (2023) · Dell'Acqua, Mollick et al., HBS/BCG working paper (2023) · ITAT Bengaluru, Buckeye Trust order 30 Dec 2024, recalled 7 Jan 2025 (Taxscan/Mint, Feb 2025) · METR (Jul 2025, arXiv preprint; update Feb 2026) · Dell'Acqua, "Falling Asleep at the Wheel" (2022) · Kosmyna et al., MIT Media Lab preprint (2025) · Brynjolfsson, Li & Raymond, QJE (2025)

Photos (cropped; pasted from v2/credits.txt): Face cards · LarryBroom · CC0 · A nodding-dog toy · Gordito1869 · CC0 · Peaks in Greenland. Researchers call AI’s skills a “jagged frontier” · NASA Goddard Space Flight Center · CC BY 2.0 · A law library · Janet Lindenmuth · CC BY 2.0 · A stopwatch · William Warby · CC BY 2.0 · The paper’s title: “Falling Asleep at the Wheel” · Jeremy Atkinson · CC BY 2.0 · An EEG cap. The study recorded brain activity · Chris Hope · CC BY 2.0 · An office headset · Petey21 · CC0 · Bagmane Tech Park, Bengaluru · Ajith Kumar · CC BY 2.0

#AI #ChatGPT #AIhabits #FutureOfWork #thinksafari

## First comment
Your score?

## Music (add in the Instagram app at upload; check it exists in our account's library)
Pick: **"Arabesque No. 1" – Claude Debussy** (light, playful solo piano, no vocals; fits a card game without going childish). Fallbacks: **"The Entertainer" – Scott Joplin** (ragtime piano, game-show bounce, no vocals); **"Gymnopédie No. 3" – Erik Satie** (calm piano; distinct from the No. 1 another deck picked). Checked against carousels.json and every NOTES-v2/v3 pick on disk (Experience, Clair de Lune, Una Mattina, Nuvole Bianche, Gymnopédie No. 1, Comptine, Time, Saman).

## Review log
- **Round 1 (fresh attention-agent, full review; "Loaded 142 checks"):** Stop 7 · Swipe 7 · Save 8 · Share 8 · Follow 6 · Design 7 → FIX FIRST (Stop 7, not <7, so no REDO). Blind learning gate: matches (gap: the goal card had no action). Hook lab top 2: #5 "Felt 20% faster with AI. The clock said 19% slower." (sharpest gap, but no "you", spoils s5, source now out of date → use for the story/reel, not the cover); #2 "6 AI habits making you worse at your job. Which are you?". Cover kept as #1 with the pill fixed.
  Fixed: caption "each backed by a real study" → "from 6 studies and 1 real court case" (P0); METR is an arXiv preprint (no journal ref) → s5 source says so, caption "several … working papers or preprints" (P0); s7 "session 1" + "n=54, 3 groups" (P0); cover pill "6 bad habits. 6 studies. 1 court case." + trust names line + tighter, smear-free crop (P1); card-count logic: s9 "How many of habits 1–6 are you?", "0 → Clean sheet", cover "Count your habits" (P1); layout run broken: s4 RECALLED stamp, s7 mirrored stat block (P1); s8 unit "issues resolved per hour", "THE MOVE: Learn from it. Don't lean on it.", credit "An office headset" (P2); source lines shortened to one line so they clear the FIX bar (P2); s5 stopwatch zoom 1.1 (P2); s6 photo brightened (P2); s9 goal line fills the empty band; s10 text moved down (P2); alt.txt generated from slide strings and pasted here (P2); caption "biggest study (5,179 agents)" (P2).
  Cross-deck (resolved by orchestrator): ITAT Bengaluru stays on this deck; the merged ai-words deck switched its twist to a 2026 Supreme Court of India case, so no clash. Cover + pill approved; 20%/19% hook kept for a Story. HUGO name tag on the CC0 toy photo approved. Closer's diffusion promise confirmed (Fri 25 Dec).
- **Round 2 (same reviewer, verify round-1 fixes; "Loaded 142 checks"):** Stop 8 · Swipe 7 · Save 8 · Share 8 · Follow 6 · Design 7 → **SHIP**. All 3 P0 and 5 P1 fixes VERIFIED; fact gate PASS (hedges kept: reportedly, early-2025, out of date, session 1, preprint, seemed to); no new P0/P1. Round 3 not needed. Before/after sheet: before-after-v2.jpg.

## P2 backlog
- s5: crop the stopwatch tighter so the dial fills ≥50% of the photo window (honest visual ~35–40%).
- s6: photo still murky; consider "Bad AI won" as hero.
- s4: "₹669 cr at stake"; move RECALLED stamp off the printed spines into the dark band above the books.
- s10: ~130px empty band at the bottom; enlarge headline or move block down.
- Cover: faint purple tint top right.
- s7 and s8 are exactly 30/30 words: recount after any edit.
- ai-words NOTES line 33 says this deck posts "Tue 8 Dec"; it's Tue 22 Dec (that deck's fix).
- s5/s10: the NEXT bar is ink on an ink slide (low contrast); s10 kicker low contrast.
- s6 "Worse" is the only hero with no number (reviewer idea: "Bad AI won").
- karpathy-deep-dive (18 Dec) closes on "A tool, not an oracle": don't reuse "oracle" wording here.

# Script QC, round 3: SCRIPT.md v2.0 (story rewrite)

Scorer: independent QC agent. I did not write v2.0 and did not score rounds 1 or 2. Date: 2026-12-03.
Scope: Stage 4 S1–S8, plus P3, T6 and T7 from `video-scoring.md`. A "Cinematic storytelling" sub-score set was requested. Facts: only the ⟳ rows. Pass bar is 8 in every category.
L## means the line number in SCRIPT.md v2.0. SCRIPT.md was not edited.

---

## 1. Verdict

**Not ready to record. It passes once the 13 required edits in §4 are made. No round 4 is needed if they go in word for word.**

v2.0 is a much better read than v1.0, and the structure works. What blocks it is small and fixable:
1. **Three lines dramatise past the facts.**
   - L31 "in his universe… it's a crime". Asking a question isn't banned in Dune. Building the machine is.
   - L93 "If the machines never attacked…". The books never say that. They just never show an attack.
   - L204 "sand bury a town without anyone noticing". People did notice. L50 says the government was planting grass to stop it.
2. **Two ⟳ facts need rewording.** L56 "best-selling… of all time" needs attribution. L85 "Herbert names his war after him" states an inferred link as fact.
3. **TTS mechanics.**
   - There are 3 ellipses: L31, L93 and L106. L106 wasn't flagged in the brief.
   - One sentence runs 26 words (L216).
   - Raw "⟳" and "[POV]" sit inside spoken lines (L56, L121). Make sure the TTS pipeline strips them.

---

## 2. Score table

| Cat | v2.0 | After §4 | Evidence (exact lines) | Fix |
|---|---|---|---|---|
| **S1 Hook** | 8 | 9 | "It's a little before midnight." lands in about 1 s. The oddity lands at about 0:22: "And in his universe… it's a crime." Three loops open by 0:55: "why", "you'll see they're the same place. // And you're standing in it." (L38), and "You've probably had one in the last hour" (L28). Weakness: the first 20 s are pure atmosphere with no fact, and the oddity line is inaccurate. | E1 |
| **S2 Structure** | 9 | 9 | The protagonist is "you", with Herbert as guide. Stakes rise from sand, to the war, to who holds the machine, to your thinking, to your future. The payoff "It was about the mind." (L220) answers the commandment card (L33). | — |
| **S3 Retention** | 9 | 9 | Estimated re-hooks: L38 ~0:55, L56–57 ~2:05, L66 ~2:35, L86–89 ~3:45, L93 ~4:20, L107 ~5:05, L111 ~5:35, L141 ~6:50, L157 ~8:05, L166 ~8:50, L181 ~9:45, L206 ~11:05. No gap is longer than about 90 s. Housekeeping: the header's item 5 says the hour loop is answered "at 5:30", but L142 lands at about 6:50. | Fix the header only |
| **S4 Value density** | 8 | 8 | About 21 sourced facts in 12 min, roughly 1.8 a minute. That's a little below v1.0 because the grass-removal twist and two of the three habits were cut for story. Facts worth repeating: the car-manual publisher (L55), the prequels not being Frank's (L89–90), silicon from sand (L66), 300 likes ≈ spouse (L168), "Without Me You're Nothing" (L184). | Optional: put the cut grass-removal fact back as an on-screen note, as the script already suggests |
| **S5 Spoken clarity** | **7** | 9 | Most sentences are 6–14 words. The script uses words for numbers, years and "ten thousand one hundred and ninety-one" throughout, and no digits reach TTS. Fails:<br>• Ellipses at L31 "universe… it's", L93 "attacked… //" and L106 "human… or".<br>• L216 runs to 26 words.<br>• L56 has a "⟳" glyph inside the spoken line, and L121 has "[POV]". Confirm the pipeline strips both.<br>• L212 "What do I think the answer is?" can sound like the narrator asking. | E1, E8, E10, E13, E3 + R5 |
| **S6 Ending** | 9 | 9 | L209–211 repeat the cold open word for word, then turn it: "This time, they stop. // For ten seconds." L214 "Nobody will make a film about it." pays off L29. L225 hands off to the next video. | — |
| **S7 Voice & POV** | 8 | 8 | The opinion is earned: "That's the war. // Not people against robots." (L113) and "He was never against the machine." (L186). First-person asides are down from 5 in v1.0 to 2: L121 "I build AI products for a living" and L185 "The way I read it". The rubric's 10 is one aside a minute. The cinematic narrator mostly makes up for it. | Condition: Suraj confirms L121 is true. Optional R6 |
| **S8 Share & save** | 8 | 8 | Lines people will screenshot: L143 "It feels like nothing. // So does sand.", L170 "It looks smarter when you become more predictable.", L195 "Don't hand over the thinking." The takeaway is concrete and dramatised (L211–213). v1.0 had three habits; v2.0 has one. | — |
| **P3 Promise match** | 8 | 8 | The first 30 s promise "Dune banned the machine that answers you, and you're part of this". That fits "Why Dune Banned AI (It Wasn't the Robots)" and "Dune Didn't Fear Robots. It Feared Us." The robots reversal doesn't arrive until about 3:50 (L89), but "you're standing in it" carries the "us" promise. | Condition: don't lead with a title whose promise is "killer robots" or "Herbert predicted ChatGPT" |
| **T6 Story inside** | 9 | 9 | It has real people (Butler, Herbert), a fictional scene with stakes (the gom jabbar, L103–107), two twists (the prequels aren't Frank's, and he wrote a computer guide), and an ending that changes the protagonist's behaviour. | — |
| **T7 Risk** | 9 | 9 | No likenesses. "Jihad" appears only in the proper noun on the L59 card. "Holy war" is in-world canon. L120 "decide what those answers say" leans toward a gatekeeper framing, but L121–122 balance it. No fear words. | Optional R2 |

**Below 8 now: S5 only.** It passes once E1, E3, E8, E10 and E13 are in.

---

## 3. Cinematic storytelling sub-scores

| # | Axis | Score | Evidence |
|---|---|---|---|
| 1 | Four timelines: one converging story, or a gimmick? | **7** | It works, because TONIGHT is the spine: it cuts in after each world (L64, L116, L140, L165) and keeps tying it back with "Now come back to tonight." But the three past timelines aren't really intercut. They play once each, in order (1957 → 1863 → 10,191), and then they converge by **recap**. L203–205 is a list: "Three places. // A sheep farm… A beach in Oregon… A planet…". The cold-open promise "they're the same place" (L38) is paid off by being told, not shown. 1863 gets about 50 s and never comes back except in the recap. That's not a gimmick, but it isn't Nolan-level crosscutting yet. Cheapest upgrade (optional): one returning beat for Butler, for example after L114: "Butler was right that the machines were coming. // He was wrong about who'd be holding them." |
| 2 | Does the opening scene's return re-contextualise? | **9** | This is the best move in the script. L209–210 are verbatim repeats of L24–25, and the change is one action: "This time, they stop." (L211). L214 "Nobody will make a film about it." flips L29 "Nobody would make a film about it." By then the viewer has just watched one. The visual (L222) mirrors the cold open and the sand on the screen blows away. Minor: L213 "against a source they trust" is a bit instructional for a cinematic beat, but it's the useful takeaway, so keep it. |
| 3 | Does the sand motif earn itself, or turn purple? | **7** | It earns itself at L51–52 ("It doesn't attack. // It drifts. … one morning, the road is gone."), at L143 "It feels like nothing. // So does sand." (the best line in the script) and at the L218 bookend. It tips over in three places:<br>• L67 "the same stuff that was swallowing that town". Chip silicon comes from high-purity quartz, not dune sand, and "a town" overstates it.<br>• L149 "And the road is a little more buried than yesterday." This asserts a decline straight after L147 admits one study proves nothing. The metaphor smuggles back the claim the fairness line just withdrew.<br>• L204 "without anyone noticing". That's false.<br>Visually, L151 "until it stops turning" makes the same over-claim. Fix those 3 lines (E4, E11, E12) and the motif scores 9. |
| 4 | Are the two "audience is wrong" reversals set up before they're knocked down? | **7** | **Reversal 1 (killer robots): 8.** It's seeded by the commandment card (L33) and "a war against thinking machines" (L61). Then it's set up explicitly: "So you'd think you know how this war goes. // Most people do." (L86–88). The knock-down comes at L89–91, and L113 "Not people against robots" pays it off. **Reversal 2 (Herbert hated computers): 6.** It's set up and knocked down in the same breath: L181 "must have hated computers" → L182 "In nineteen eighty… published a book… About home computers." Nothing earlier plants the belief, so the twist arrives without tension. Fix: plant it in Part Four (R1). |
| 5 | More gripping to read than v1.0? | **9** | Yes, clearly. Compare:<br>• Cold open. v1.0: "No computers. No phones. No AI. // That's the world of Dune." v2.0: a scene, a person and a crime. The thesis hides inside the scene instead of being announced.<br>• The test. v1.0: "The test is pain." v2.0: L104–106 give the box, the needle, the rule and the question. That's a real scene.<br>• Chapters. v1.0 used labels like "Chapter two. Who holds the machine?". v2.0 uses worlds and dates.<br>• Ending. v1.0 ended on three bulleted habits ("Before you ask, think for ten seconds… once a week, notice what the feed chose"). v2.0 dramatises one habit as the payoff of the opening.<br>What was lost: about 10% of fact density, the grass-removal irony (3b), and some of Suraj's voice ("my favourite idea in all of Dune").<br>Net: v2.0 is the version to ship. |

**Cinematic overall: 8/10 now, about 9 after E4, E11, E12 and R1.**

---

## 4. Line edits

### Required (E1–E13)

**E1. L30–31** (dramatises beyond the facts, plus an ellipsis). Dune bans *making* thinking machines, not asking one a question.
OLD: `But sixty years ago, a writer built an entire universe around that moment.` / `And in his universe… it's a crime.`
NEW: `But sixty years ago, a writer imagined a universe where that moment can't happen.` / `Because in his universe, the machine that answers is forbidden.`

**E2. L50** (fact 3, 20 words, makes "burying" concrete)
OLD: `But they were creeping over the land, burying it, and the government was trying to stop them by planting grass. [3]`
NEW: `But they were creeping inland, burying roads and even houses. // The government was trying to stop them by planting grass. [3]`

**E3. L56** (fact 4b: attribute it, and take the ⟳ glyph out of the spoken line)
OLD: `It became the best-selling science fiction novel of all time. ⟳ [4b]`
NEW: `Today it's often called the best-selling science fiction novel ever written. [4b]`

**E4. L66–67** (fact S1, plus purple prose)
OLD: `Every AI model running on Earth tonight runs on chips made of silicon. // And silicon comes from sand. [S1]` / `We built our thinking machines out of the same stuff that was swallowing that town.`
NEW: `Every AI model you've ever used runs on silicon chips. // And silicon is refined from quartz, the main mineral in sand. [S1]` / `In a way, we built our thinking machines out of sand.`

**E5. L78** (fact 6: "newest machines" is false. Steam power was about 150 years old by 1863.)
OLD: `Steam engines are the newest machines on Earth.`
NEW: `Steam engines and railways are changing the world.`

**E6. L85** (fact 6c: the link is inferred. Herbert never confirmed it, and in-universe sources trace the name to a fictional Butler family.)
OLD: `A hundred years later, Herbert names his war after him. [6c]`
NEW: `A century later, Herbert's war carries the same name. // Almost certainly not by accident. [6c]`

**E7. L90** (accuracy: Brian Herbert co-wrote the books with Kevin J. Anderson, and the trilogy ran 2002–2004)
OLD: `It comes from prequel books his son published in two thousand and two. Sixteen years after Frank died. [7] [8]`
NEW: `It comes from prequel books his son co-wrote, starting in two thousand and two. Sixteen years after Frank died. [7] [8]`

**E8. L93** (an ellipsis, plus an over-claim. Row 10 supports "never rebel", but nothing supports "never attacked".)
OLD: `If the machines never attacked… // who was the war against?`
NEW: `So if the machines never rebelled, // who was the war against?`

**E9. L103** (fact 11b: kneeling is staged in the 2021 film, but I couldn't confirm it in the novel. The script's own rule is no film imagery.)
OLD: `A fifteen-year-old boy called Paul kneels in front of an old woman. [11]`
NEW: `A fifteen-year-old boy called Paul faces an old woman. [11]`

**E10. L106** (ellipsis)
OLD: `It's a test. Is he a human… or an animal that runs from pain?`
NEW: `It's a test. // Is he a human? // Or an animal that runs from pain?`

**E11. L149** (the metaphor asserts a decline right after L147 withdraws it)
OLD: `The answer arrives before the question has really landed. // And the road is a little more buried than yesterday.`
NEW: `The answer arrives before the question has really landed. // That's how sand works. A little every day.`

**E12. L204** (false: people noticed, and the government planted grass. "A town" also overstates it.)
OLD: `A beach in Oregon, where a writer watched sand bury a town without anyone noticing.`
NEW: `A beach in Oregon, where a writer watched sand bury the roads, a little every day.`

**E13. L216** (26 words. It also restores round 2's attribution for the years-of-school figure.)
OLD: `Used that way, these tools make us better. In Nigeria, students who got AI tutoring in English, with a teacher in the room, gained more than a year of normal school in six weeks. [27]`
NEW: `Used that way, these tools can make us better.` / `In Nigeria, students got six weeks of AI tutoring in English, with a teacher in the room.` / `The researchers put the gains at more than a year of normal school. [27]`

### Recommended (R1–R9, not blocking)

- **R1. L132, plant reversal 2.** OLD: `After the war, a galaxy has to run without computers.` NEW: `After the war, a galaxy has to run without computers. // And Herbert seems to like it that way.` Part Six then overturns a belief the film itself planted.
- **R2. L120.** Change "decide what those answers say" to "shape what those answers say". It's closer to how models work and to v1.0's passed wording.
- **R3. L182.** Change "Frank Herbert published a book" to "Frank Herbert co-wrote a book" (with Max Barnard). L183 "friendly" is unsourced. Use "A practical guide…" instead.
- **R4. L88.** Change "the version in most Dune videos" to "the version a lot of Dune videos tell". "Most" can't be checked.
- **R5. L212.** Change `What do I think the answer is?` to `They ask themselves: // what do I think the answer is?`. It keeps TTS from sounding like the narrator is asking.
- **R6. L133.** Bring back an aside: `So Herbert does my favourite thing in all of Dune. // He makes people become them.`
- **R7. Visual L151.** Change "until it stops turning" to "until it slows". It shouldn't show what the study can't prove.
- **R8. Header item 5.** Change "answers it at 5:30" to "about 6:50". Re-time all section headers from the TTS render. REC 04 runs about 2:00, not 1:50.
- **R9. TTS.** Check how the render says "Omnius", "Bene Gesserit" (BEN-ee JESS-er-it), "Mentats" and "Carnegie Mellon". If any is mangled, add it to `SUB` in `tts/direction.py`. Strip "⟳" and "[POV]" before `speak()`.

### Lines checked for melodrama or fear (kept)

- L157 "And it's the most dangerous one." This is mild, and Part Five justifies it.
- L214 "the smallest act of resistance there is." This is a little grand, but L215 "Not a war. Not a ban." undercuts it on purpose. Keep it.
- L80 "His argument is wild for the time." This is casual but fine.
- No fear, urgency or hype words anywhere.

---

## 5. TTS readiness and runtime

- **Ellipses:** 3 (L31, L93, L106). All are removed by E1, E8 and E10. Note that `chunks()` treats "…" as a sentence end, so L93 would currently be split into two fragments.
- **Sentences over 25 words:** 1 (L216, 26 words), fixed by E13. The next longest are L144 (21) and L50 (20, fixed by E2).
- **Italics:** none. **Digits in narration:** none. Every year and number is written as words. "ChatGPT", "AI" and "MIT" are handled by `SUB`.
- **Non-speech glyphs in spoken lines:** "⟳" (L56) and "[POV]" (L121).

**Runtime estimate**
- Narration ("> " lines without the end card): 1,512 words.
- Five voiced quote cards: about 83 words.
- 1,595 words at 150 wpm = 10:38.
- Pauses: 44 short (`//`) × about 1 s, plus 1 long (`///`) × 2 s = 0:46.
- Slow quote-card reads, visual-only holds (the three title cards, the cold-open phone) and the final hold: about 0:30.
- **Total: about 11:55** (range 11:40–12:15), plus about 14 s of end card. The 12-minute target holds. E13 adds about 5 words; the other edits are roughly neutral.

---

## 6. Fact results (⟳ rows)

Method: WebSearch summaries only. Page fetching was blocked (gutenberg.org and huggingface.co failed DNS/proxy). No print copy of *Dune* was available.

| # | Claim | Result | Status | Source |
|---|---|---|---|---|
| 3 | Dunes "burying" the land; grass planted | Verified in substance. NPR: "Roads, railroad tracks, even homes were being swallowed up by blowing sand." The feds planned to plant 300 acres of European beach grass near the Siuslaw River. "Burying roads and even houses" is the precise, sourced version. L204 "bury a town without anyone noticing" is not supported. | **FIX** (E2, E12) | NPR 9 Mar 2024; Oregon Encyclopedia; Portland Monthly 2015; OSU 2024 |
| 4b | Best-selling SF novel of all time | Widely stated but never formally ranked. Wikipedia says "frequently described as". Kirkus says "reportedly". Britannica says "almost 20 million copies". Encyclopedia.com says ">12 million". | **FIX**: attribute ("often called…", E3) | Britannica; Kirkus; Wikipedia "Dune (novel)"; Encyclopedia.com |
| S1 | AI chips are silicon; silicon comes from sand | Verified with a nuance. Silicon metal is made by reducing quartz/quartzite (SiO₂) with carbon in arc furnaces, then purified (Siemens process) and grown into crystals (Czochralski). The feedstock is high-purity quartz, not ordinary beach or dune sand. "Refined from quartz, the main mineral in sand" is accurate. "The same stuff that was swallowing that town" is a stretch. | **FIX** (E4) | Wikichip "metallurgical-grade silicon"; LibreTexts 7.10; MKS; USGS MCS 2025/2026 quartz |
| 6 | Sheep farm in the mountains; steam engines the newest machines | The farm is verified: Butler held Mesopotamia station at the headwaters of the Rangitata, Canterbury high country, 1860–64. "Newest machines on Earth" is false: steam engines dated from the 1700s, and the telegraph was newer. | **PASS** (farm) / **FIX** (E5) | Te Ara 1966 "Mesopotamia Station"; Wikipedia "Mesopotamia Station" |
| 6b | "War to the death should be instantly proclaimed against them." | Verified. The full sentence is "Our opinion is that war to the death should be instantly proclaimed against them." The card's excerpt matches. The 1917 *Notebooks* reprint differs slightly from *The Press* original, so cite *The Press*, 13 June 1863. "One day they'll be our masters" is supported by "the time will come when the machines will hold the real supremacy over the world and its inhabitants". | **PASS** | Wikipedia / Wikisource "Darwin among the Machines"; NZETC *A First Year in Canterbury Settlement* |
| 6c | "Herbert names his war after him" | No primary statement from Herbert was found. Commentators infer the link to Butler (*Erewhon* or the 1863 letter). In-universe sources (*Dune Encyclopedia*, the prequels) trace "Butlerian" to a fictional Butler. "Almost certainly" is the honest level. | **FIX** (E6) | Wikipedia "Dune (franchise)"; Big Think; SlashFilm; FAI "Maniacal Visions" |
| 11b | Gom jabbar: poisoned needle at the neck; pulling the hand out means death; human vs animal | Verified in substance. The needle with poison is held at Paul's neck, his hand is in a pain-inducing box, and the test separates humans from animals ("kills only animals"). Exact book wording isn't print-verified. "Kneels" (L103) could not be confirmed in the novel and may come from the 2021 film. | **PASS** / **FIX** "kneels" (E9) | SparkNotes Book I; LitCharts Book 1 Part 1 and "gom jabbar" symbol; Shmoop ch. 1 |
| 23b | "The way I read it, the 'me' is you" | v2.0 L185 already says "The way I read it". Resolved. | **PASS** | — |
| 7/8 | Prequels 2002, sixteen years after 1986 | Correct by arithmetic. *Legends of Dune* ran 2002–2004, so "published in 2002" understates it. | **PASS** / minor FIX (E7) | Prior rows 7–8 |

Still unverifiable from this session: the print-exact gom jabbar wording, and whether Paul kneels in the novel. Check both against chapter 1 of a physical or ebook copy, along with the other quote cards, before recording.

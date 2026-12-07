# THINKSAFARI Video Scoring System (v2, Dec 2026)

Use it for every YouTube video, every Short/Reel cut from it, and standalone reels.
v1 was the 10-category QC table on finished reels (see reward-hacking-PRODUCTION.md). v2 scores **every step**, from picking the topic to the numbers after publishing, so problems are caught when they are cheap to fix.

---

## How scoring works

**Scale (same for every category)**

| Score | Meaning | Test |
|---|---|---|
| 10 | Best in the niche (Fern, Johnny Harris, Veritasium level) | Nothing to add or cut |
| 9 | Excellent | A pro would change one small thing |
| 8 | **Pass.** Competitive, publishable | Small fixes only |
| 7 | Works but forgettable | A stranger leaves or scrolls here |
| 5–6 | Real problem | Needs a rewrite or a redo |
| ≤4 | Broken | Redo the step |

**Rules**
1. **Pass bar is 8 in every category.** Averages don't save a weak category, because a viewer leaves at the weakest moment.
2. **Gates are pass/fail** (marked GATE). One fail blocks publishing, whatever the other scores.
3. **The scorer is not the maker.** A separate QC agent that didn't write the step scores it, strictly. Every score must quote the exact line, frame or timestamp it's judging. "Feels good" isn't evidence.
4. **Below 8: name the fix, apply it, score again.** Up to 3 rounds. If a category still can't reach 8, write down why (a constraint, e.g. "no real archive footage exists") and accept it knowingly.
5. **Score at the step, not just at the end.** A 6 on topic can't be fixed by editing.
6. **Calibrate with real numbers.** After publishing, compare the predicted scores with the actual retention and CTR (stage 12). When a high score meets bad numbers, the rubric is wrong and gets updated.

**Stage weights** (for an overall number only; the pass bar still applies per category)

| Stage | Weight |
|---|---|
| 1 Topic | 15% |
| 2 Packaging (title + thumbnail) | 15% |
| 3 Research & accuracy | GATE |
| 4 Long-form script | 20% |
| 5 Shorts scripts | 10% |
| 6 Voice recording | 5% |
| 7 Visual direction | 10% |
| 8 Edit & transitions | 10% |
| 9 Music & sound | 10% |
| 10 Shorts extraction | 5% |
| 11 Metadata & publishing | GATE (checklist) |
| 12 After publishing | calibration, not scored |

---

## Stage 1 · Topic

| # | Category | What a 10 looks like | What a 6 looks like |
|---|---|---|---|
| T1 | **Demand** | Proof people want it: search volume, outlier videos on similar topics (vidIQ keyword research + outliers) | "I find it interesting" |
| T2 | **Timeliness** | A fresh news peg (a ruling, a launch) that still matters in 6 months | Evergreen with no reason to watch now, or news that dies in a week |
| T3 | **Gap** | Says something the top 10 videos on it don't (India angle, new evidence, better story) | A remake of what already ranks |
| T4 | **Brand fit** | "AI explained like a normal person would", grows the series | Off-brand, or chases a trend |
| T5 | **Stakes for the viewer** | The viewer realises it's about *them* | Interesting, but about someone else |
| T6 | **Story inside** | A real person, a conflict, a twist and an ending exist in the facts | Only an explainer, no characters |
| T7 | **Risk** | Low risk: recommendable, no defamation exposure, sensitive parts handled | Political, medical claims, accusations without rulings |

GATE: **If the honest version kills the hook, drop the topic.** (Playbook rule.)

## Stage 2 · Packaging (YouTube)

| # | Category | 10 | 6 |
|---|---|---|---|
| P1 | **Title** | ≤60 characters, curiosity + clear subject, a keyword people search, no lie | Vague, or a clickbait promise the video doesn't keep |
| P2 | **Thumbnail** | Reads at 120 px wide in 1 second: one focal object, ≤3 words, high contrast, doesn't repeat the title | Busy, small text, says the same as the title |
| P3 | **Promise match** | Title + thumbnail + first 30 s promise the same thing | The opening is about something else |
| P4 | **Alternatives tested** | 3 titles and 2 thumbnails ready for YouTube's A/B test | One option |

vidIQ title and thumbnail scores are inputs, not the judge.

## Stage 3 · Research & accuracy (GATE)

All must pass:
- [ ] Every factual claim has a source in `factcheck.md` (primary where possible: court orders, filings, the company's own words).
- [ ] Numbers checked against the source, not memory.
- [ ] Contested claims are attributed ("according to…"), not stated as fact.
- [ ] Each company accused gets its official position stated fairly.
- [ ] Nothing implies a crime or verdict that no court has given ("alleged", "settled without admitting").
- [ ] Every "as of now" is true on the publish date.
- [ ] Sensitive people (private individuals, medical, minors) are shown with care; no private images.

## Stage 4 · Long-form script (YouTube)

| # | Category | 10 | 6 |
|---|---|---|---|
| S1 | **Hook (0–30 s)** | First line lands in under 10 s; clear promise; at least one open loop the viewer needs closed; a teaser of the best moments | Slow context, "in this video we will…" |
| S2 | **Story structure** | A protagonist, rising stakes, chapters that each escalate, a payoff that pays back the hook | A list of facts in order |
| S3 | **Retention design** | A re-hook every 60–90 s (question, twist, "but"), no stretch over 45 s without new information, payoff before the final 20% | Flat middle, chapters that could be reordered |
| S4 | **Value density** | 2+ "I didn't know that" facts per minute; at least 3 facts a viewer would repeat to a friend | Background people already know |
| S5 | **Spoken clarity** | 6–14 words per sentence, numbers rounded unless exact matters, no tongue-twisters, every acronym explained | Written prose read aloud |
| S6 | **Ending** | Pays off the opening, lands a final twist, hands off to the next video | Summary + "like and subscribe" |
| S7 | **Voice & point of view** | Sounds like Suraj; a clear opinion that's earned; one aside per minute | Neutral Wikipedia voice |
| S8 | **Share & save triggers** | Lines a viewer screenshots or sends; a useful takeaway (how to check / protect) | Nothing to do afterwards |

## Stage 5 · Shorts / Reel scripts

| # | Category | 10 | 6 |
|---|---|---|---|
| R1 | **Hook (0–3 s)** | Spoken from frame 0, under 12 words, on-screen text matches, a contradiction or a shock | Setup before the hook |
| R2 | **Standalone** | Makes full sense to someone who never sees the long video | Needs context |
| R3 | **One story** | One idea, setup → turn → payoff | Three ideas squeezed in |
| R4 | **Payoff timing** | Payoff before 70% of runtime | Payoff in the last second |
| R5 | **Length fit** | Within the playbook band for its format (20–35 / 45–70 / 60–85 s) | Over the hard cap |
| R6 | **Loop & CTA** | Last line flows into the first; one CTA (send / save / watch full) | Several asks |
| R7 | **Send trigger** | A specific person to send it to, or a fact that wins an argument | Generic |

## Stage 6 · Voice recording (scored when the audio arrives)

| # | Category | 10 | 6 |
|---|---|---|---|
| V1 | **Clarity** | Every word understood on a phone speaker | Mumbled words |
| V2 | **Energy & variation** | About 20% above normal chat; slower for heavy lines, faster for lists | Same speed and pitch throughout |
| V3 | **Room & noise** | No echo, fan or traffic after cleaning | Audible room |
| V4 | **Take selection** | Best take of every line, no retakes or Hindi asides left in | Stumbles kept |
| V5 | **Pacing** | Planned pauses after reveals (0.6–1.2 s), tight elsewhere (~0.2 s) | Dead air or no air |

## Stage 7 · Visual direction (editorial documentary)

| # | Category | 10 | 6 |
|---|---|---|---|
| D1 | **Style system** | One consistent look (palette, type, grain, layout grid) decided before building; chapter cards match | Every scene looks different |
| D2 | **Every line has a picture** | A visual idea for every spoken idea; no static frame > 4 s (long) / > 2 s (short) | Text slides over stock |
| D3 | **Evidence on screen** | Documents, quotes and numbers shown with their source line, like a newsroom | Claims with no on-screen source |
| D4 | **Typography & legibility** | Readable on a phone; safe zones respected (Shorts: top 14%, bottom 35%) | Small text, text under UI |
| D5 | **Restraint & taste** | No AI-slop, no fake photos of real people, no stock clichés (hooded hacker, binary rain) | Cliché visuals |
| D6 | **Rights (GATE)** | Every asset logged with source + licence; no other creators' clips; logos only as fair editorial reference | Unknown sources |

## Stage 8 · Edit & transitions

| # | Category | 10 | 6 |
|---|---|---|---|
| E1 | **Pace curve** | Fast in hooks and lists, slow on emotional beats; planned, not uniform | Same cut rhythm throughout |
| E2 | **Transitions with purpose** | Chapter transitions are designed moments (title card + music change); match cuts and J/L cuts inside scenes; no decorative wipes | Default wipes and zooms |
| E3 | **Pattern interrupts on re-hooks** | Every re-hook line gets a visual change (cut to black, scale change, colour shift) | Re-hook line with the same shot |
| E4 | **Captions** | Accurate, in the safe zone, 2–5 words per chunk on Shorts; burned-in only on Shorts | Auto-captions over burned-in captions |

## Stage 9 · Music & sound

| # | Category | 10 | 6 |
|---|---|---|---|
| M1 | **Emotional map** | A music plan per section (mystery → curiosity → tension → resolve) written before picking tracks | One loop under everything |
| M2 | **Changes on structure** | Music changes at chapter cards and big reveals; silence used deliberately (1–3 drops per video) | Changes at random |
| M3 | **SFX** | Subtle, synced to on-screen events (stamps, counters, page turns) | None, or loud cartoon SFX |
| M4 | **Mix** | Voice 18–22 dB above music while speaking; −14 LUFS integrated; no clipping; checked on a phone speaker | Music fights the voice |
| M5 | **Licence (GATE)** | Source + licence logged for every track | Unknown |

## Stage 10 · Shorts extraction (each Short scored on its own)

Each Short is scored on R1–R7 (stage 5) plus:
- X1 **Not a trailer.** It delivers a full payoff by itself, not "watch the full video to find out".
- X2 **Re-cut, not cropped.** Visuals rebuilt for 9:16 and the hook re-recorded if needed.
- X3 **Connects back.** A related-video link to the long video; the Short makes people want more, not feel done.

## Stage 11 · Metadata & publishing (GATE checklist)

- [ ] Description: first 2 lines = keyword + promise; sources listed; chapters with timestamps.
- [ ] 3 titles + 2 thumbnails loaded into YouTube's test.
- [ ] End screen → the next video; pinned comment asks a real question.
- [ ] Shorts scheduled across the week after the long video, each linked to it.
- [ ] Captions file (.srt) uploaded.

## Stage 12 · After publishing (calibration)

| When | Check | Compare with |
|---|---|---|
| 48 h | CTR, first-30-s retention, avg view duration (AVD) | P1–P3 and S1 scores |
| 7 days | Retention graph dips (timestamps), AVD %, subs gained, shares | S2–S4, E1–E3 |
| 7 days (Shorts) | Viewed vs swiped away, avg % viewed, shares | R1–R7 |

Every dip over 5% in the retention graph gets one line: timestamp → what was on screen → what we'd change. Those notes update this rubric.

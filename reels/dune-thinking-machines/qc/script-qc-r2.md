# Script QC, round 2: SCRIPT.md v0.4

Scorer: independent QC agent (did not write the script, did not score round 1). Date: 2026-12-03.
Scope: Stage 4 S1–S8, plus P3 and T7, from `video-scoring.md`. Pass bar is 8 in every category. Fact-check covers only the claims new in v0.4.
Line numbers (L##) are the actual line numbers in SCRIPT.md v0.4. SCRIPT.md was not edited.

---

## 1. Verdict

**PASS once 5 small line edits are made (§4 A1–A5). No round 3 is needed.** S5 Spoken clarity is the only category below 8, and it scores 7 for mechanical reasons:
1. One ellipsis is still in the script (L76). Round 1 asked for it to be removed.
2. The script's header says `tts/direction.py` turns numerals into words. That is only partly true. The normaliser handles only `20xx` years, so **1957, 1965, 1863, 1986 and 1980 reach Chatterbox as raw numerals**. It also turns **2002 into "twenty two"**. Fix this in the script or in the pipeline (§4 A2).

Fact-check:
- One factual slip came out of the v0.4 edits: "That was ten years ago" (L124). The PNAS study was published in January 2015, which is almost 12 years before release.
- Two new claims need small wording fixes: 13b (L83) and 27 (L159).
- Claim 3b and the Herbert and Butler phrasing pass.

Every round-1 rewrite (#1–#10, plus the three "also apply" items) was applied. As instructed, I accept the two lines the author kept deliberately: "In 1957" (Herbert's letter of 11 July 1957) and "Its director says Herbert meant the story as a warning" (AFP wire, 3 Dec 2026). My searches found nothing that contradicts either one.

---

## 2. Score table

| Cat | r1 | r2 | Evidence (v0.4) | Fix |
|---|---|---|---|---|
| **S1 Hook** | 7 | **9** | L23 "No computers. No phones. No AI. // That's the world of Dune." lands in about 3 s. The central question, L26 "Why would a whole civilisation do that?", comes at about 0:13 (42 words in), inside the 0:20 gate. There are two open loops: L31 "Something you've probably done in the last hour." (closed at L100) and L33 "why his answer was never a ban" (closed at L136–160). The three teaser cards preview the best moments. | — |
| S2 Structure | 8 | **9** | Herbert is now the throughline at each turn: L94–95 "After the war, how does a galaxy run without computers? Herbert's answer…" and L136 "Did he want us to smash them? // No." The payoff at L167–168 ("never really about the machine. // It was about the mind.") answers the commandment card at L28. | — |
| S3 Retention | 8 | **9** | The weakest stretch in round 1 (the biography) now has a mini-twist: L44 "Today, ecologists are pulling some of that grass back out." Re-hooks still come every 60–90 s: L54, L74–75, L98, L117, L121, L138. No stretch I could find runs past 45 s without new information. | Housekeeping only: the header timestamps drift. Measured from word counts, ch.1 starts at about 1:05, not 0:45. Re-time them from the TTS render. |
| S4 Value density | 7 | **8** | v0.4 adds 3b grass removal, Butler's pen name, 60%→90%, academia and open models, the Villeneuve warning, and the years-of-school equivalence. That makes roughly 24 "didn't know that" facts in about 11.5 min, or about 2.1 a minute. At least 4 are worth repeating to a friend: L46 car-manual publisher, L138 "Without Me You're Nothing", L122–123 300 likes ≈ spouse, L44 grass being pulled out. | — |
| **S5 Spoken clarity** | 7 | **7** | Improved: no sentence now runs over 25 words (the longest are L103 at 22 and L57 at 21). No italics remain. The ellipses at L20, L49, L119 and L155 in v0.2 are gone. **Still open:** (a) L76 "people stop thinking for themselves… // and whoever holds the tool". `speak()` turns "…" into "...", so it reaches Chatterbox. (b) Years: `direction.py` L44 only matches `\b20\d\d\b`, so L32/L46 "1965", L42 "1957", L52 "1863", L55 "1986" and L137 "1980" go through as digits. The `year()` function turns L56 "2002" into "twenty two". (c) "MIT" (L103, L104) has no respelling in `SUB`, so it risks being read as "mitt". | A1, A2 in §4. |
| S6 Ending | 8 | **9** | L167–168 pay off the commandment. L170 brings back the buried cursor from the cold open. The end-card VO at L173 hands off to the next video. | Keep the condition already in the script: voice it only if the next video exists. |
| S7 Voice & POV | 7 | **8** | There are 5 first-person asides in about 11.5 min: L32 "I build AI products for a living", L95 "my favourite idea in all of Dune", L84 "I work on this stuff", L125 "Here's the part I keep thinking about", L139 "The way I read it". The opinion is earned: "Not machines. // Other men. // With machines." (L75). The generic lines from round 1 (phone numbers and maps, "ultimate superpower", "uncomfortable part", "remarkable") are all gone. | **Condition:** Suraj confirms L32 "I build AI products for a living" is literally true. Round 1 left it as "[Suraj: confirm wording]", and SCRIPT.md doesn't show that it was confirmed. If it isn't confirmed, S7 falls to 7 and P3 weakens. |
| S8 Share & save | 8 | **9** | L125 "A prediction machine looks smarter when you become more predictable." is worth a screenshot. L162–164 give three concrete habits, and L163 is now checkable: "check one claim against a source you trust." | Visual only: the L170 habit card says "CHECK ONE THING" but the narration says "check one claim". Change the card to "CHECK ONE CLAIM". |
| P3 Promise match | 7 | **8** | The first 30 s promise "this isn't about killer robots, it's about you". L30 "Most people think this is a story about killer robots. // It isn't." lands at about 0:31. That matches "Why Dune Banned AI (It Wasn't the Robots)" and "Dune Didn't Fear Robots. It Feared Us." closely. | **Condition:** lead with one of those titles. If title #1 "I Build AI for a Living…" is used, its promise lands at about 0:39 (L32), outside 30 s, and P3 = 7. |
| T7 Risk | 8 | **9** | L156 "Not a holy war. // Not a ban." is fixed. The word "Jihad" now appears only in the proper noun on the L49 card. "holy war" at L57 and L118 describes in-world canon. There are no film likenesses or designs (L87, L129). The AI-voice disclosure is ON. | — |

**Below 8: S5 only.** It passes once A1 and A2 are done. S7 and P3 pass on the stated conditions.

---

## 3. Round-1 fix audit

| r1 item | Applied? | New problem introduced? |
|---|---|---|
| #1 Cold open | Yes, L23–33 | Numerals came back ("1965" at L32) under the new "direction.py converts them" policy. That policy is only half true (A2). The cold-open visual cue at L35 still says `On "something you've done today"`. Change it to `On "in the last hour"`. |
| #2 Oregon / grass | Yes, L42–46. "In 1957" was kept on purpose (accepted). Adds "Dune began with sand." | No. Each sentence is 7–14 words. |
| #3 Butler | Yes, L52–53 | "fake name" is accurate. "pen name" is more precise and calmer (optional, A5). |
| #4 AI Index block | Yes, L78–83, plus "more than" a hundred million (fact gate) | **Rhythm:** L82–84 have three openers in a row ("That's not… / And it's not… / And open models… / And I work…"). 13b wording is slightly off the source (A3). |
| #5 Last-hour loop | Yes, L99–101 | No |
| #6 Villeneuve | Kept as the fact-gate wording (accepted) | No |
| #7 Likes / feed | Yes, L122–124 | **Factual slip:** "That was ten years ago." The study is from Jan 2015. At release (Dec 2026) that is almost 12 years (A4). |
| #8 Prediction lines | Yes, L125–127 | No |
| #9 Ending / Nigeria | Yes, L156–159 | Attribution (A3b): the authors' "1.5–2 years" is not clearly tied to the English score alone. |
| #10 Habit + end card | Yes, L163, L173 | The habit card text doesn't match the narration (see S8). |
| Also-apply: row 24 cut, "GUIDE" card, "lore videos retell", "Kevin Anderson" | All yes | No |
| Ellipses (5) / italics (3) | Italics: all removed. Ellipses: 4 of 5 removed. | **L76 missed** (A1) |
| Lines over 25 words (3) | All split | No |

Brand check across v0.4: the tone is calm, and nothing uses fear, urgency or hype. The fairness lines L82–84 and L104 are better than in v0.2. The only new line that reads generic is L161 "And you can start it today." It is acceptable, but "start" doesn't sit well with "the Dune answer" (optional, A5).

---

## 4. Final line edits

### Required

**A1. L76 (S5, leftover ellipsis)**
OLD: `It's a tool so useful that people stop thinking for themselves… // and whoever holds the tool quietly holds them.`
NEW: `It's a tool so useful that people stop thinking for themselves. // And whoever holds the tool quietly holds them.`

**A2. Years (S5).** Choose one:
- (a) **Script.** Write the years as words in the narration, and keep the numerals for captions and on-screen cards: L32/L46 "nineteen sixty-five", L42 "nineteen fifty-seven", L52 "eighteen sixty-three", L55 "nineteen eighty-six", L56 "two thousand and two", L137 "nineteen eighty". The `20xx` years (2015, 2024, 2025) are already handled correctly.
- (b) **Pipeline** (`tts/direction.py`; not edited by QC). Add `'2002': 'two thousand and two'` to `YEARS`. Change L44 to `re.sub(r'\b(1[89]\d\d|20\d\d)\b', year, t)`. Make `year()` use the first two digits (`{'18':'eighteen','19':'nineteen','20':'twenty'}[a]`). Add `(r'\bMIT\b', 'M I T')` to `SUB`.
- Then fix the header note "direction.py converts them". It is false today.

**A3. L83 (13b accuracy and rhythm), together with L84**
OLD: `And it's not the whole picture. Universities still write the most cited research. And open models, that anyone can download, keep spreading.` / `And I work on this stuff. Most people making those calls…`
NEW:
> It's not the whole picture, either. // Universities still produce the most top-cited research. And open models, ones anyone can download, are catching up. [13b]
> I work on this stuff. Most people making those calls are trying hard to get them right.

Why: the AI Index 2025 says academia is "the single leading institutional producer of highly cited (top 100) publications" and that open-weight models are "closing the gap" (8% → 1.7% on some benchmarks). It does not say they are "spreading". The edit also removes the run of three lines starting with "And".

**A3b. L158–159 (27 attribution)**
OLD: `In Nigeria, a World Bank trial gave students six weeks of AI tutoring. // A teacher stayed in the room.` / `The researchers put the gain in English at more than a year of normal school.`
NEW:
> In Nigeria, a World Bank trial gave students six weeks of AI tutoring in English. // A teacher stayed in the room.
> The researchers put the gains at more than a year of normal school. [27]

Why: the authors' "1.5 to 2 years of business-as-usual schooling" comes from their cost-effectiveness section, next to both the 0.31 SD overall and the 0.23 SD English effects. The sources I could see do not clearly tie it to the English score alone. "More than a year" is still a safe floor. On screen: "+0.23 SD in English · ≈ 1.5–2 yrs of schooling (authors)".

**A4. L124 (factual slip)**
OLD: `That was ten years ago.`
NEW: `That was more than a decade ago.`

### Optional (not needed to pass)

**A5.**
- L52 "under a fake name" → "under a pen name". The letter was signed "Cellarius", a Latinised form of his name.
- L161 "That's the Dune answer. And you can start it today." → "That's the Dune answer. // And it starts with a habit." This sets up L166.
- L170 card: "CHECK ONE THING" → "CHECK ONE CLAIM".
- L35 cue: "something you've done today" → "in the last hour".

---

## 5. Fact results for the claims new in v0.4

Method: WebSearch summaries only. Page fetching was not attempted again because round 1 found it blocked. No primary PDF was opened, so the PASS results rest on search-quoted text from the named sources.

| # | Line | Result | Source and finding |
|---|---|---|---|
| 3b | L44 "Today, ecologists are pulling some of that grass back out." | **PASS** | NPR / Outside/In, 1 and 9 Mar 2024 ("A visit to the dunes that inspired Frank Herbert's Dune"; "The disappearing dunes of Dune"): the US Forest Service "has reversed course. Instead of planting grass, now they're trying to get it out." The Siuslaw NF / USDA pages list hand pulling, cutting, scraping, burning and herbicide. The Oregon Dunes Restoration Collaborative aims to restore open, moving sand. "Pulling" is literally one of the methods, and "some of" is correctly modest. Optional on screen: "US Forest Service · Oregon Dunes Restoration Collaborative". |
| 13b | L83 universities and open models | **FIX** (A3) | Stanford HAI, AI Index 2025 (R&D chapter and top takeaways): "Academia has remained the single leading institutional producer of highly cited (top 100) publications over the past three years." "Open-weight models are closing the gap with closed models, reducing the performance difference from 8% to just 1.7% on some benchmarks." "most cited research" is a fair paraphrase. "keep spreading" is not what the report says, so change it to "are catching up". |
| 27 | L159 "more than a year of normal school" | **PASS with FIX** (A3b) | De Simone et al., WB PRWP 11125 (May 2025), abstract: "Cost-effectiveness analysis revealed substantial learning gains, equating to 1.5 to 2 years of 'business-as-usual' schooling." The equivalence is the authors' own, so "more than a year" is a fair, conservative spoken floor. The same abstract gives 0.31 SD (overall, including AI and digital skills) and 0.23 SD (English). The WB blog rounds it to "~0.3 SD ≈ two years". Because of that ambiguity, drop "in English" from the equivalence clause. |
| 3 (phrasing) | L42–43 "a journalist named Frank Herbert went to the Oregon coast… His story was about grass." | **PASS** | Consistent with the fact gate: the magazine piece "They Stopped the Moving Sands" (1957, via agent Blassingame) was about the USDA's European beach grass plantings near Florence. It was never published and is reprinted in *The Road to Dune*. NPR 2024 also gives 1957. |
| 6 (phrasing) | L52 "he wrote to a newspaper under a fake name" | **PASS** (optional A5) | Wikipedia and Wikisource "Darwin among the Machines"; H. F. Jones 1912 bibliography (darwin-online): a letter to the editor of *The Press*, Christchurch, 13 June 1863, signed "Cellarius", a Latinised form of Butler's name. "Pen name" is more precise. |
| 22 (new timing) | L124 "That was ten years ago." | **FIX** (A4) | PNAS 112(4), published 12 Jan 2015. That is about 11.9 years before the 10–12 Dec 2026 upload. |

Could not verify in this session: the full text of PRWP 11125 (whether the 1.5–2 year figure is computed from 0.23 or from 0.31), and current Forest Service project acreage. Neither changes the recommended wording.

Sources: [NHPR/NPR, dunes that inspired Dune](https://www.nhpr.org/2024-03-09/a-visit-to-the-dunes-that-inspired-frank-herberts-dune) · [NHPR, disappearing dunes](https://www.nhpr.org/environment/2024-03-01/the-disappearing-dunes-of-dune-and-the-people-working-to-save-them) · [Oregon Encyclopedia, Oregon Dunes NRA](https://oregonencyclopedia.org/articles/oregon_dunes_national_recreation_area) · [AI Index 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report) · [AI Index 2025 R&D](https://hai.stanford.edu/ai-index/2025-ai-index-report/research-and-development) · [WB OKR, From Chalkboards to Chatbots](https://openknowledge.worldbank.org/entities/publication/15e1ff08-15ae-4f7a-b2a8-d146e6c113ee/full) · [WB blog](https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria) · [RePEc wbrwps 11125](https://econpapers.repec.org/RePEc:wbk:wbrwps:11125) · [Wikipedia, Darwin among the Machines](https://en.wikipedia.org/wiki/Darwin_among_the_Machines) · [darwin-online, Jones 1912](https://darwin-online.org.uk/converted/published/1912_Jones_F2536.html)

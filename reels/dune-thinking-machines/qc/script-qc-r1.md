# Script QC, round 1: SCRIPT.md v0.2

Scorer: independent QC agent (did not write the script). Date: 2026-12-03.
Rubric: `video-scoring.md` Stage 1 (T1–T7), Stage 2 (P1–P4), Stage 4 (S1–S8). Pass bar: 8 in every category.
Context read: `research/01-youtube-analytics.md`, `research/02-story-and-facts.md`, `research/03-craft-playbook.md`.
SCRIPT.md was not edited.

---

## 1. Summary verdict

**NOT READY. Revise to v0.3 and run round 2.** 7 of 19 categories are below 8: T1, P1, P3, S1, S4, S5, S7.

What works: the thesis is the accurate one ("other men with machines", L68–71), and none of the competitors in 01 make it their main point. The but/therefore spine holds. Re-hooks come often. The fairness paragraph is good (L77–78, L97). The ch.5 twist (Herbert co-wrote a home-computer guide) is the best moment in the video. The closing line "It was about the mind." pays off the commandment.

What blocks it:
1. **The hook is slow.** The central question ("So why did they ban the machines?", L32) is spoken at about **0:59**. The playbook gate (03 §5 item 2) requires it by **0:20**. The credibility line "I build AI for a living" (L31) lands at about 0:50, so title #1 ("I Build AI for a Living…") does not match the first 30 s.
2. **TTS hygiene.** There are 3 sentences over 25 words (L41, L49, L115), 9 years written as numerals, 5 ellipses, and 4 italic stresses. The playbook (03 §3.6) says ellipses and italics are unreliable in Chatterbox. Several chunks are 3 words or fewer, which come out clipped.
3. **Value density is about 1.2 new facts a minute.** The rubric asks for 2 or more. The research file already holds unused facts: Butler's pen name, 60% → 90% industry share, academia still leading on highly cited research, the beach grass now being removed, and the 1970 Crimson line calling prescience "a trap".
4. **Generic lines** that would fit any AI video: L31, L93, L110, L116, L117, L150.
5. **Overclaims against the claim table.** L112 "Its director calls it a warning" is still marked ⟳ with no primary source. L116 "Every app… What you'll believe" has no source. L119 "We've handed our futures to machines" is unsupported. L150 "scores jumped" is stronger than +0.23 SD. L41 gives "1957" as certain, but it is ⟳ (NatGeo says 1953), and L43's "Eight years" depends on that date.
6. **Runtime is shorter than the header says.** The header claims about 1,800 words. The narration is actually **1,310 words**. See §5.

Not scored here (Stage 3 gate, separate): ⟳ rows 2, 3, 5, 12, 15–17, 21, 24 and 25 remain open.

---

## 2. Score table

| Cat | Score | Quoted evidence | Fix |
|---|---|---|---|
| **T1 Demand** | **7** | 01 §0: "vidIQ… Blocked… No search volumes, competition scores, outlier multiples". The only proof is indirect: Lorebrarians timeline "~1.6M", Nerd Cookies "370K+ over ~3 years" | Not a line fix. Top up vidIQ, then run `keyword_research` on "why dune banned ai", "butlerian jihad explained" and "dune ai", plus `outliers` for the Mar 2024 window. If "why dune banned ai" has volume, re-score to 8. |
| T2 Timeliness | 9 | "Release peg: Dune: Part Three, in cinemas 18 Dec 2026… Upload Thu 10 – Sat 12 Dec." The AI-dependence question outlives the film. | — |
| T3 Gap | 8 | 01 §5: "I found no video that makes it the thesis". The script makes it the thesis at L72: "whoever holds the tool quietly holds them." The India angle is only one line (L75). | Optional: in L75, add "And Dune: Part Three opens here in Hindi, too." Not required to pass. |
| T4 Brand fit | 9 | L97: "To be fair: the MIT study had fifty-four people, and it hasn't been peer reviewed." This is calm and sourced, and fits "explained like a normal person would". | — |
| T5 Stakes | 8 | L30: "Something you've probably done today. // Maybe in the last hour." L153–155 turn that into three habits. | The loop is never closed out loud (see rewrite #5). |
| T6 Story inside | 8 | L41–43: the Oregon grass article, more than 20 rejections, a car-manual publisher. L129–131: the home-computer twist. | — |
| T7 Risk | 8 | L149: "Not a Jihad." This uses a real religious word as a common noun outside its in-world name. The rest is low risk; film IP is avoided ("no likenesses, no film designs"). | Change L149 to "Not a holy war. // Not a ban." Keep "Jihad" only inside the proper noun "Butlerian Jihad". |
| **P1 Title** | **7** | 01 §6: #1 "I Build AI for a Living. Dune Made Me Uneasy." has curiosity but no searched phrase. #2 "Dune Banned AI 10,000 Years Ago. Here's Why." has the phrase but a generic tail. No title carries both the search phrase and the twist. | Add these and test them: **"Why Dune Banned AI (It Wasn't the Robots)"** (41 chars) · **"Dune Didn't Fear Robots. It Feared Us."** (38) · **"The Dune Author Who Banned AI Owned a Computer"** (46). |
| P2 Thumbnail | 8 | Concept 1: "**'BANNED.'** A single brass pocket calculator… half-buried in a sand dune." One object, one word. Concept 3 shows the full commandment on a card, which is unreadable at 120 px, and says "human mind" while L26 says "man's mind". | For concept 3, show only "MIND" circled plus "1965". Pick one commandment wording after the ⟳ check on row 2. Don't pair "BANNED." with a title containing "Banned". |
| **P3 Promise match** | **7** | The first 30 s (L20–28) is lore: "Imagine a civilisation that can cross the galaxy". The title #1 promise ("I Build AI for a Living") is only paid at L31, about 0:50. | Use the cold-open rewrite in §4 #1. It puts the credibility line and the question inside 0:30. Otherwise pair only titles 2/3 or the new P1 titles with this cut. |
| P4 Alternatives | 9 | 8 titles and 3 thumbnail concepts are ready. | Score them on vidIQ once credits return. |
| **S1 Hook** | **7** | The first line lands fast: "Imagine a civilisation that can cross the galaxy… // but doesn't own a single computer." But the question "So why did they ban the machines?" (L32) arrives at about 0:59, which fails the 0:20 gate. "Imagine…" is a stock opener. "the less it feels like science fiction" (L31) is a cliché. | §4 rewrite #1. |
| S2 Structure | 8 | Spine: "Dune has no computers → BUT… → THEREFORE…" Each chapter card is a question (L40, L64, L87, L107, L127). The protagonist is split between Herbert, Paul and "we". | Optional: open ch.3 with Herbert ("Herbert gave his galaxy a replacement.") so he stays the throughline. |
| S3 Retention | 8 | Re-hooks at about 0:33 "It isn't.", 1:10, 2:02 "Even the name is a clue", 2:25 "He never wrote the war", 3:05, 3:58 "Read that again", 4:19, 5:03, 5:57 "We went the other way", 7:15 "It's a trap", 7:55 "It's the feed", 8:19, 9:09 "The title?", 10:06. The widest gap is about 75 s (1:10–2:25). No stretch over 45 s without new information. Weakest stretch: 1:13–1:56, which is biography right where viewers drop off most. | §4 rewrite #2 tightens it. Fix the heading timestamps: ch.2 starts at about 3:22, not 2:50 (see §5). |
| **S4 Value density** | **7** | About 14 distinct facts in about 11.3 min, or 1.2 a minute. Facts worth repeating to a friend: L43 "best known for car repair manuals", L131 "Without Me You're Nothing", L115 "300 likes ≈ spouse". | Add sourced facts already in 02: rewrites #2, #3, #4 and #7 add five. |
| **S5 Spoken clarity** | **7** | L41 (27 words), L49 (28), L115 (28) are over 25. Numerals: "1957", "1965", "1863", "1986", "2002", "2024", "2015", "2025", "1980". Ellipses in L20, L49, L72, L119, L155. Italics in L71 "*Other men*", L79 "*us*", L153 "*you*". Chunks of 3 words or fewer: "It isn't." "No." "The title?" "It's the feed." "It's a trap." | See the §3 TTS list. Split the three long lines (rewrites #2, #3, #7). Write years as words. Replace every "…" with "//". Move stress to the end of the sentence. |
| S6 Ending | 8 | L158–159: "Because the commandment was never really about the machine. // It was about the mind." This pays off L26, and the buried cursor (L161) closes the cold-open image. There is no hand-off to the next video. | Add an end-card VO (rewrite #10). |
| **S7 Voice & POV** | **7** | Asides: L31, L78 "And I work on this stuff", L89 "Herbert's answer is beautiful", L132 "The way I read it". That is about 4 in 11 min against the rubric's 1 a minute. Generic lines: L93 "We don't remember phone numbers. We don't read maps." L110 "It sounds like the ultimate superpower." L117 "And here's the uncomfortable part." L150 "these tools are remarkable". | Rewrites #1, #5, #8 and #9. Add 2–3 first-person asides tied to Suraj's real work. **Suraj must confirm each one is true; do not invent experience.** |
| S8 Share & save | 8 | L117: "A prediction machine looks smarter when you become more predictable." This line is worth a screenshot. L153–155 give three habits. "check one thing in it" is vague. | Change L154 to: "When the answer comes back, check one claim against a source you trust." |

**Below 8:** T1, P1, P3, S1, S4, S5, S7.

---

## 3. TTS readiness

Average sentence length is about 10 words, which is fine. Line-by-line issues:

**Over 25 words (Chatterbox drifts; split these)**
- L41 (27): "In 1957, a newspaper reporter called Frank Herbert went to the coast of Oregon…"
- L49 (28): "In 1863, he wrote a letter to a newspaper arguing… // and that we should destroy them…"
- L115 (28): "Back in 2015, researchers showed that a computer looking at three hundred of your Facebook likes…"
- Borderline (19–22 words; fine, but watch the take): L53 (21), L96 (22), L76 (20), L150 (19).

**Numbers to write as words in the `say` field** (unless `direction.py`'s year normaliser is confirmed to catch them)
- L41 1957 → "nineteen fifty-seven", or better "the late nineteen-fifties" (see the ⟳ year)
- L43 1965 → "nineteen sixty-five"
- L49 1863 → "eighteen sixty-three"
- L51 1986 → "nineteen eighty-six"
- L52 2002 → "two thousand and two"
- L74 2024 → "twenty twenty-four"
- L95 2025 → "twenty twenty-five"
- L115 2015 → "twenty fifteen"
- L129 1980 → "nineteen eighty"
- Already correct: "three hundred and nineteen", "fifty-four", "a hundred million", "fifteen-year-old", "ten seconds".

**Ellipses (03 §3.6: "unreliable"); replace with `//` and add the pause in post**
- L20, L49, L72, L119, L155.
- L46 is a quote card. If voiced, read it without the leading "…".

**Italics (03 §3.6: "don't work"); move the stress to the end of the sentence**
- L71 "*Other men* with machines." → "Not machines. // Other men. // With machines."
- L79 "what happens to *us*" → "His point was about us. // What happens when we stop checking."
- L153 "What do *you* think…" → "What do you think the answer is? // You first."

**Short chunks (3 words or fewer; merge with a neighbour or use a carrier phrase)**
- L29 "It isn't."
- L114 "It's the feed."
- L110 "It's a trap."
- L129 "No."
- L131 "The title?"
- L109 "Every path. Every outcome."
- L149 "Not a ban."
- L140 "Three times."

**Acronyms and brand names**
- "MIT" → `M. I. T.`
- "ChatGPT" (L75, L96) → `Chat G P T`
- "AI" → check that Chatterbox says "A I", not "eye".
- "TV" is fine.
- "Kevin J. Anderson" (L52): the "J." can trigger a full stop → `Kevin Jay Anderson`.

**Tongue-twisters and sibilant clusters (mild)**
- L74 "Stanford's AI Index counted the most significant…" stacks s-sounds. "notable" is also the source's actual word (AI Index: "notable models"), so use it.
- L90 has three facts in one line: Mentats + Bene Gesserit + the Reverend Mother. That is a dense name cluster; generate it as 3 chunks.

**Pronunciation sheet** (the `say` field only; captions keep canonical spelling)

| Term | Line | Target | Respelling to test | Fallback |
|---|---|---|---|---|
| Herbert | L32, L50… | HUR-bert | `Hur-bert` | `Her-burt` |
| Mentat(s) | L90, L99 | MEN-tat | `Men-tat` | `Mentat` |
| Bene Gesserit | L90 | BEN-ee JESS-er-it | `Benny Jess-er-it` | `Ben-ee Jesser-it` |
| Butlerian | card L46 (if voiced) | but-LEER-ee-un | `But-leery-un` | `Butler-ian` |
| Jihad | L46, L149 | jih-HAHD | `Jee-hahd` | `Jih-hahd` |
| Omnius | L53 | OM-nee-us | `Om-nee-us` | `Ahm-nee-us` |
| Erewhon | not narrated (add only if used) | ERR-eh-hwon | `Err-eh-won` | `Air-wun` |
| Christchurch | on screen only (L58) | KRYST-church | `Kryst-church` | — |
| Villeneuve | not narrated ("Its director", L112) | veel-NUHV | `Veel-nuhv` | `Vill-nuv` |
| Oregon | L41 | OR-ih-gun (not "Ore-gone") | `Or-ih-gun` | `Orry-gun` |
| Carnegie Mellon | L95 | CAR-nuh-gee MEL-un | `Car-nuh-gee Mell-un` | — |
| prescience | L109 | PRESH-ee-ence | `Presh-ee-unss` | `Presh-unss` |
| Messiah | L112 | meh-SIGH-uh | as written | `Meh-sigh-uh` |
| Leto | card L135 (if speaker is voiced) | LEE-toh | `Lee-toh` | — |
| Samuel Butler | L48 | as written | — | — |

---

## 4. Ten highest-impact line rewrites (old → new)

**#1 Cold open (S1, P3, S7, brand). Moves the central question to about 0:14 and the credibility line inside 0:30.**
OLD (L20–32): "Imagine a civilisation that can cross the galaxy… // but doesn't own a single computer. / No phones. No search engine. No AI. / … / I build AI for a living. And the more I read Dune, the less it feels like science fiction. / So why did they ban the machines? // And what did Frank Herbert see coming, sixty years ago?"
NEW:
> No computers. No phones. No AI. // That's the world of Dune.
> Not because they never built thinking machines.
> Because thousands of years earlier, they went to war to destroy them.
> Why would a whole civilisation do that? // The answer is one commandment.
> [QUOTE CARD]
> Most people think this is a story about killer robots. // It isn't.
> Frank Herbert was worried about something much quieter. // Something you've probably done in the last hour.
> I build AI products for a living. [Suraj: confirm wording] // And Herbert saw this coming in nineteen sixty-five.
> By the end, you'll see why his answer was never a ban.

**#2 L41–43 (S5 long line, the ⟳ 1957 date, S4 +1 fact)**
OLD: "In 1957, a newspaper reporter called Frank Herbert went to the coast of Oregon to write about grass, planted to stop the dunes from swallowing a town. / The article never ran. // The idea of a planet made of sand never left him. / Eight years and more than twenty rejections later, Dune was published in 1965. By a company best known for car repair manuals."
NEW:
> In the late nineteen-fifties, a reporter named Frank Herbert went to the Oregon coast.
> His story was about grass. It was planted to stop the dunes from swallowing a town.
> The article never ran. // Today, ecologists want that grass gone.
> But the idea of a planet made of sand never left him.
> After more than twenty rejections, Dune came out in nineteen sixty-five. // Its publisher was best known for car repair manuals.

**#3 L49 (S5 28 words, ellipsis, S4 +1 fact)**
OLD: "In 1863, he wrote a letter to a newspaper arguing that machines were evolving faster than us… // and that we should destroy them before it was too late."
NEW:
> In eighteen sixty-three, he wrote to a newspaper under a fake name.
> He argued that machines were evolving faster than we were. // And that we should destroy them, before it was too late.

**#4 L74–77 (fairness, S4 +2 facts, accuracy: "notable", "hundreds of millions" has no table row)**
OLD: "Stanford's AI Index counted the most significant AI models released in 2024. Nearly nine out of ten came from companies, not universities. / … / So a few teams, in a few companies, shape how a model answers questions for hundreds of millions of people. … / That's not a conspiracy. Building these models costs a fortune, so few can."
NEW:
> Stanford's AI Index tracks the notable AI models each year.
> In twenty twenty-four, nearly nine in ten came from companies. // A year earlier, it was six in ten.
> In India alone, a hundred million people use Chat G P T every week.
> So a few teams, in a few companies, shape the answers millions of us get. // What it refuses. What it suggests. What it treats as true.
> That's not a conspiracy. Building these models costs a fortune, so few can.
> And it's not the whole picture. Universities still write the most cited research. Open models anyone can download keep spreading.

(Source for all of it: 02 item 1, AI Index 2025. If a global user number is wanted, add a claim-table row first.)

**#5 L93–94 (generic lines; closes the cold-open loop out loud)**
OLD: "We don't remember phone numbers. We don't read maps. We ask before we've finished wondering. / Researchers are starting to measure what that costs."
NEW:
> We ask before we've finished wondering.
> That's the thing you probably did in the last hour. // You had a question. A machine answered it first.
> Researchers have started to measure what that habit costs.

**#6 L112 (overclaim: row 21 is still ⟳; use the sourced fallback)**
OLD: "That's where the new film picks up. Dune: Part Three is based on Dune Messiah, the book where the bill for that power arrives. Its director calls it a warning."
NEW (unless a primary Villeneuve interview with the word "warning" is found):
> That's where the new film picks up. // Dune: Part Three is based on Dune Messiah, the book where the bill for that power arrives.
> In nineteen seventy, one reviewer called Paul's total foresight exactly that. // A trap.

(Harvard Crimson, 11 Mar 1970; 02 row 11. Add it to the claim table.)

**#7 L115–116 (S5 28 words, overclaim "Every app… What you'll believe")**
OLD: "Back in 2015, researchers showed that a computer looking at three hundred of your Facebook likes could judge your personality about as well as your husband or wife. / Every app on your phone is now trying to see your next move. What you'll watch. What you'll buy. What you'll believe."
NEW:
> In twenty fifteen, researchers gave a computer three hundred of a person's Facebook likes.
> It judged their personality about as well as their husband or wife could.
> That was ten years ago. // Today, the apps you use most are built to guess your next move. // What you'll watch. What you'll buy.

**#8 L117–119 (slop phrasing, overclaim "handed our futures", ellipsis)**
OLD: "And here's the uncomfortable part. // A prediction machine looks smarter when you become more predictable. / … / Paul could see the future, and it trapped him. // We've handed our futures to machines that see us… // and it's a quieter version of the same trap."
NEW:
> Here's the part I keep thinking about. // A prediction machine looks smarter when you become more predictable.
> The easiest future to predict is one where you do what you're shown.
> Paul could see the future, and it trapped him. // A feed can't see your future. // But it can narrow it, one suggestion at a time.

**#9 L149–151 (T7 "Jihad" as a common noun; the "remarkable"/"jumped" overclaim)**
OLD: "Not a Jihad. // Not a ban. / Because used the right way, these tools are remarkable. In Nigeria, a World Bank trial gave students six weeks of AI tutoring, with a teacher in the room. Their English scores jumped."
NEW:
> Not a holy war. // Not a ban.
> Because used the right way, these tools help.
> In Nigeria, a World Bank trial gave students six weeks of AI tutoring. // A teacher stayed in the room.
> The researchers put the gain in English at more than a year of normal school.

(02 item 17: "+0.23 SD… about 1.5–2 years of normal schooling". "More than a year" is a safe floor. Keep "+0.23 SD" on screen.)

**#10 L159 + end card (S6 hand-off; S8 concrete habit)**
OLD L154: "When the answer comes back, check one thing in it."
NEW L154:
> When the answer comes back, check one claim against a source you trust.

OLD (after L159): nothing; "Cut to black. Silence. End card."
NEW end-card VO, after 2 s of silence:
> Herbert had one more warning. It wasn't about machines. It was about heroes. // That story is next.

(Point it at a real next video, or drop the line. Don't promise a video that won't exist.)

Also apply:
- L130: "had set up Herbert's own computer at home" → "had designed Herbert's own home computer system". This matches 02; row 24 is ⟳.
- Teaser card in L34: "HE WROTE A COMPUTER MANUAL" → "HE WROTE A COMPUTER GUIDE". It was a consumer guide, not a manual.
- L53: "It's what most Dune videos tell you." → "It's the version most lore videos retell."

---

## 5. Runtime estimate

- **Narration words (">" lines only): 1,310.** Per section: cold open 123 · ch.1 260 · ch.2 202 · ch.3 220 · ch.4 227 · ch.5 130 · ending 148.
- At 150 wpm that is **8:44**. The voiced quote cards add about 70 words at a slow 120 wpm, about +0:35.
- Pauses add about 1:45: 31 short `//` pauses of about 1 s, 1 long `///` pause of about 2 s, sentence gaps of about 0.4 s, and 6 chapter changes of about 2.5 s.
- **Estimated total: about 11:00–11:20.** A line-by-line timing model gives 11:18.
- The header's "~1,800 words" is wrong. The video still fits the 10–14 min band and the 11–12 min target only because of the pauses.
- The heading timestamps drift. Estimated actual starts: ch.1 1:10 (not 0:50), ch.2 3:22 (not 2:50), ch.3 5:15, ch.4 6:57, ch.5 8:48, ending 10:06.
- The rewrites above add about 60–80 words (+0:30). The cold-open rewrite removes about 15 s.

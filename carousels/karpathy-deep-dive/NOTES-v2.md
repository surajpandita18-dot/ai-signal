# Karpathy "Deep Dive into LLMs like ChatGPT": v2, photo-first watch guide (4 Dec 2026)

**Learning goal:** after swiping, a viewer can say how internet text becomes ChatGPT: it reads the web in token pieces, learns to copy the ideal answers hired labellers wrote, then practises. That is why it sounds sure but has holes, so you use it as a tool and check it.
**Main persona:** Meera (curious non-coder who uses ChatGPT daily); also Riya (student who heard of the lecture but won't sit through 3.5 hours).
**Save reason:** slide 9 is a tickable watch guide to the 3.5-hour lecture (10 timestamps + 3 "use it" rules).
**Share reason:** slide 10's "send this to the friend who says 'ChatGPT ne bola hai, toh sahi hoga'".
**Series / next:** lecture-in-slides; next is Karpathy's follow-up video "How I use LLMs" (Feb 2025). Suraj to confirm.

**Story engine: Annotated watch guide.** The deck is the lecture's own player. A scrubber at the top of every slide has tick marks at the real chapter times. The playhead sits where each slide's idea comes from, and a ▶ h:mm:ss chip gives the time. The cover asks a question ("who?"); slides 2–5 build the machine; slide 6 (ox-red, the twist) answers with Karpathy's own words; 7–8 show the consequences; 9 is the save slide; 10 closes.

v1 (`build.py`, `karpathy-slide-*.png`) is kept untouched. Round-1 v2 renders (9 slides, "stranger" story) are archived outside the repo in the scratchpad.

## Build
```
KARPATHY_PHOTOS=~/Projects/ai-signal/series/carousels/photos/karpathy-deep-dive python3 build2.py
NODE_PATH=../diffusion/node_modules node render2.cjs          # v2/karpathy-slide-1..10.png + v2/contact.png
cd .. && NODE_PATH=diffusion/node_modules node tools/measure.cjs karpathy-deep-dive/v2 10   # ALL PASS (saved: v2/measure-v2.txt)
```
`build2.py` writes `v2/slide-N.html` and `v2/credits.txt` (one line per photo with its real slide number, then a caption-ready line built from the same `panel()` strings). Photos stay outside the repo, with a `CREDITS.md` that lists sources, licences, sizes, the search log and rejected files.

## Hook lab (10 cover hooks, ≤12 words; picked by the fresh reviewer)
1. You're talking to a simulation of a str█
2. Karpathy explains who you're really talking to in ChatGPT.
3. ChatGPT can't count the r's in strawberry. Karpathy explains why.
4. Karpathy's 3.5-hour ChatGPT lecture, with timestamps, in 10 slides.
5. Training GPT-2 cost $40,000 in 2019. Karpathy did it for $672.
6. You're not talking to a mind. Karpathy says it's someone else.
7. Brilliant at maths, stumped by 9.11 vs 9.9. Karpathy explains why.
8. "ChatGPT ne bola hai, toh sahi hoga"? Karpathy's 3.5 hours disagree.
9. Every ChatGPT reply imitates one kind of person. Karpathy says who.
10. Who are you really talking to in ChatGPT? Karpathy's 3.5-hour answer.

**Top 1 (used):** #9 tweaked: "Your ChatGPT replies imitate one kind of person. Karpathy says who." (11 words).
- Why it won: "your" makes it personal, "one kind of person" opens a curiosity gap, and the name carries authority. All three personas would tap.
- Condition: the payoff must be Karpathy's own term ("a simulation of a human labeller", ▶1:17:40). It must not be our word "stranger", which is why the v1 "stranger" story was dropped.

**Top 2:** #10 tweaked: "Who are you really talking to in ChatGPT? Karpathy answers." Same gap, but a question is weaker than a claim. Riya and Meera would tap; Arjun only maybe.

**Rejected, with reasons:**
- #1: "stranger" isn't his word.
- #3: no longer reliably true.
- #4: no curiosity gap.
- #5: gives the answer away, and $40,000 is an estimate.
- #6: puts our claim in his mouth.
- #7: too technical for the cover.
- #8: needs non-verbatim quote marks. Its line moved to the closer.

**Slide 2 as a stand-alone cover:** "Before it imitates anyone, it reads the internet." + 44 TB.

## Slides
| # | Chapter / ▶ time | Photo | What the slide says |
|---|---|---|---|
| 1 | Start (cover) | Andrej Karpathy (lecture still) | Kicker "Andrej Karpathy's 3.5-hour lecture, with a watch guide" + hook |
| 2 | Data ▶0:02:13 | CERN data centre | "Before it imitates anyone, it reads the internet." 44 TB of cleaned-up web text (FineWeb), ~15 trillion word-pieces |
| 3 | Tokens ▶0:11:48 | Printer's type case + token chips (labelled illustration) | "It doesn't see letters. It sees pieces." GPT-4 knows 100,277; strawberry r's "can trip it up" |
| 4 | Cost ▶0:33:33 | NVIDIA H100 cards | $40,000 (GPT-2, 2019, estimate cited in the lecture) → $672 (Karpathy, 2024, one day on 8 H100s). "Better chips, code and data." |
| 5 | Base model ▶0:43:27 | 1907 Remington typewriter (full bleed) | "At first, it's just autocomplete." France → Germany continuation (labelled illustration) |
| 6 | Who's replying ▶1:17:40 (twist, ox red) | Two data labellers, hands and screen only (no faces) | "Karpathy's answer: roughly, a simulation of a human labeller." Labellers write ideal answers by rules: helpful, truthful, harmless |
| 7 | Making things up ▶1:20:33 | Emmental | Confident examples → sounds sure when it doesn't know; "Swiss cheese" skills; 9.11 vs 9.9 |
| 8 | Practice ▶2:11:36 | Siyavula school textbooks | Textbook analogy (reading / worked examples / practice); DeepSeek's "Wait…" "aha moment" |
| 9 | Watch guide (save / screenshot slide) | none (board) | 10 timestamps with empty tick boxes + 3 "use it like he does" rules; @thinksafari; "save this" |
| 10 | The end (closer) | Temple of Apollo, Delphi | "A tool, not an oracle." "Save slide 9." + Send line, Follow + next episode, not-affiliated line |

Chips mark where each topic starts in the lecture: approximate (±1 min), from a timestamped summary, and printed as such on slide 9. On slide 7 the chip marks the start of the hallucination chapter (1:20:33). The 9.11 vs 9.9 example comes later, at about 2:05:31, so slide 9 lists it under 2:01 "why it struggles to spell and count".

## Honest visual % (text cards and the ≥70%-dark part of each gradient not counted)
Formula per photo panel: w × (h − 0.495 × grad × h) / 1,458,000. measure.cjs, which counts the whole panel, is in brackets.

| Slide | Honest % | measure.cjs % | Note |
|---|---|---|---|
| s1 | 51.8 | 55.7 | |
| s2 | 53.5 | 67.6 | |
| s3 | 53.4 | 59.3 | ≈50.1 if the token chips are also treated as a text card |
| s4 | 51.8 | 60.9 | |
| s5 | ≈51 | 100 | Full bleed: top gradient ~270 px ≥70% dark (kept dark so the headline is off the typed sheet), bottom 253 px; minus both chat bubbles as text cards |
| s6 | 51.2 | 55.0 | |
| s7 | 51.9 | 62.4 | |
| s8 | 50.9 | 54.1 | |
| s9 | 0 | 52.6 | The deck's one screenshot/save slide, exempt because all others pass honestly |
| s10 | 52.4 | 61.5 | |

## Words per slide
Counted with `words.cjs`: all visible text except chapter label, counter, scrubber, NEXT bars, photo credits, source lines, token chips and "illustration" tags. Chat lines are counted.

| Slide | Words | Note |
|---|---|---|
| s1 | 19 | |
| s2 | 22 | |
| s3 | 22 | |
| s4 | 29 | |
| s5 | 29 | |
| s6 | 28 | |
| s7 | 30 | |
| s8 | 30 | |
| s9 | 100 | Screenshot/save slide, exempt |
| s10 | 32 | Closer, cap 45 |

## Alt text
1. Andrej Karpathy speaking at a lecture, under the headline "Your ChatGPT replies imitate one kind of person. Karpathy says who."
2. Rows of server racks in CERN's data centre with "44 TB" in large type: the web text an AI model reads first.
3. Metal printing type in a wooden sort case, with coloured chips splitting "ChatGPT isn't magic." into pieces.
4. Four NVIDIA H100 graphics cards under a crossed-out $40,000 and a new price of $672 for training GPT-2.
5. An antique Remington typewriter; a chat bubble asks the capital of France and the model just continues with more questions.
6. Close-up of two data labellers' hands at a computer, with the text "roughly, a simulation of a human labeller."
7. A block of Emmental cheese full of holes, illustrating Karpathy's "Swiss cheese" picture of AI skills.
8. A pile of school maths and science textbooks, with three columns: reading, worked examples, practice.
9. A checklist of ten lecture timestamps with empty tick boxes, plus three rules for using ChatGPT well.
10. Ruined columns of the Temple of Apollo at Delphi under a blue sky, with the line "A tool, not an oracle."

## Simplifications (precise term → slide wording)
- tokens → "word-pieces" (s2) / "pieces" (s3). 15 trillion is FineWeb's token count.
- pre-training dataset → "cleaned-up web text"; FineWeb is the example dataset Karpathy uses, not necessarily ChatGPT's own data (hence "Karpathy's example").
- supervised fine-tuning on human-written conversations → "people hired to write ideal answers by the rules… it learned to copy them".
- Karpathy's "a (statistical) simulation of a human labeler" → "roughly, a simulation of a human labeller" (no quote marks; British spelling).
- pre-training / SFT / RL → reading / worked examples / practice (Karpathy's own textbook analogy).
- "one day" = Karpathy's 24-hour llm.c run.

## Fact table
No full transcript could be fetched from this machine: the YouTube transcript tool was out of credits, and the transcript PDF host refused the download. Lecture claims were checked against a timestamped summary (publish.obsidian.md, "LLM - Detailed dive into LLM w Andrej Karpathy", with YouTube t= links) plus independent summaries, as noted.

| Slide | Claim | Source |
|---|---|---|
| 1 | Karpathy is a founding member of OpenAI | Wikipedia, "Andrej Karpathy" (founding member; research scientist at OpenAI 2015–17; Tesla AI director 2017–22) |
| 1, 9 | "Deep Dive into LLMs like ChatGPT", ~3.5 hours, YouTube, Feb 2025 | YouTube 7xTGNNLPyMI. Summary timestamps run to 03:30:58; write-ups dated 6 Feb 2025 give 3h31m |
| 2 | FineWeb ≈ 44 TB of filtered web text, ≈ 15 trillion tokens; Karpathy's example dataset (▶0:02:13) | Obsidian summary: "around 44 terabytes", "15 trillion token sequence". olxyk.bearblog.dev agrees. FineWeb paper, Penedo et al., arXiv 2406.17557: 15T tokens, 96 Common Crawl snapshots |
| 3 | GPT-4's tokenizer has 100,277 tokens (▶0:11:48) | bearblog summary: "a vocabulary size of 100,277 tokens"; tuananhbui89 summary; OpenAI tiktoken cl100k_base |
| 3 | Models see tokens, not characters, so counting letters can fail (strawberry; ▶2:03:44) | Obsidian: "LLMs see tokens, not individual characters", "counting the number of Rs" |
| 4 | GPT-2 (2019) training cost estimated ~$40,000 (▶0:33:33) | Obsidian: "estimated to be approximately $40,000" |
| 4 | Karpathy reproduced GPT-2 (1.6B) for $672 in 24 h on one 8×H100 node, July 2024 | Karpathy, llm.c GitHub discussion #677, "Let's reproduce GPT-2 (1.6B): one 8XH100 node, 24 hours, $672, in llm.c", **11 July 2024** (round-1 fix: not May; May 2024 was #481, the 124M run). The post credits better data (FineWeb-Edu), H100s and software, hence "Better chips, code and data." |
| 5 | A base model is a token autocomplete; it continues documents rather than answering (▶0:43:27) | bearblog: "purely a stochastic text auto-complete system"; tuananhbui89: "powerful token autocompleters" |
| 6 | Human labellers write ideal conversations following instructions: helpful, truthful, harmless (▶1:02:51, ▶1:11:56) | Obsidian: "helpful, truthful, and harmless responses"; bearblog: humans prepare ideal request-and-response dialogues |
| 6 | The reply is roughly a simulation of a human labeller (▶1:17:40) | Obsidian: "a simulation of a human labeler, who is often an educated expert"; biagioantonelli summary: "statistical simulators of the persona that labeled the data". Paraphrase, so no quote marks |
| 7 | Training answers are confident, so it imitates a confident tone when it doesn't know (▶1:20:33 / 1:21:46) | Obsidian 01:21:46: humans provide confident answers, the model adopts a similar tone |
| 7 | "Swiss cheese" model of capabilities; 9.11 vs 9.9 failure (▶2:05:31) | Obsidian: '"Swiss cheese" model of capabilities'; "asked if 9.11 is bigger than 9.9" |
| 8 | Textbook analogy: exposition, worked solutions, practice problems (▶2:11:36) | Obsidian: "exposition, problems with worked solutions, and practice problems" |
| 8 | DeepSeek's model began writing "Wait…" and re-checking; called an "aha moment"; emerged from RL (▶2:28:52) | DeepSeek-R1 paper, arXiv 2501.12948 (22 Jan 2025), §2.2.4, Table 3 (R1-Zero: "Wait, wait. Wait. That's an aha moment I can flag here.") |
| 9 | Timestamps: 0:02 data, 0:11 tokens, 0:33 GPT-2 cost, 0:43 base model, 1:02 assistant/SFT, 1:20 hallucinations, 1:33 tool use, 2:01 spelling/counting, 2:10 RL, 2:28 DeepSeek | Obsidian summary t= links (02:13, 11:48, 33:33, 43:27, 1:02:51, 1:20:33, 1:33:42, 2:01:11, 2:10:06, 2:28:52); marked "≈ ±1 min, from a timestamped summary" on the slide |
| 9, 10 | Use LLMs as tools, not definitive answers; check their work; let them search or run code for facts and maths | Obsidian 02:07:25: "LLMs should be used as tools, not relied upon to provide definitive answers"; "always check and verify their work"; 01:57:57 use tools instead of memory |
| 10 | Temple of Apollo at Delphi = seat of the ancient oracle | Britannica, "Delphi" |
| 10 | Next: Karpathy's "How I use LLMs" | Real Karpathy video, ~2 h, 27 Feb 2025. Whether @thinksafari makes it is Suraj's call |

Cut as unverifiable: "drafts and ideas" advice, "long rules" for labellers, "thousands of ideal conversations", "months of training", and v1's "that's why there are suddenly so many AI models".

## Caption
Your ChatGPT replies imitate one kind of person. Karpathy says who. 🎓

Andrej Karpathy's 3.5-hour lecture "Deep Dive into LLMs like ChatGPT", in 10 slides: the data, the tokens, the cost, autocomplete, who's really replying, why it sounds sure when it's wrong, and how it learns by practice. Slide 9 is a watch guide with timestamps: save it for when you watch the full thing.

Send it to the friend who says "ChatGPT ne bola hai, toh sahi hoga."

Sources: Andrej Karpathy, "Deep Dive into LLMs like ChatGPT" (YouTube, Feb 2025; timestamps approximate) · FineWeb, Penedo et al., 2024 · Karpathy, llm.c GitHub discussion #677 (July 2024) · DeepSeek-R1 paper (Jan 2025). Summary ours, not affiliated with Karpathy.

Photos (Wikimedia Commons), from v2/credits.txt: Andrej Karpathy, OpenAI founding member · Gladwin Analytics · CC BY 3.0 | CERN’s data centre, 2010 · Hugovanmeijeren · CC BY-SA 3.0 | Type in a printer’s sort case, Edinburgh · Edinburgh City of Print · CC BY 2.0 | NVIDIA H100 graphics cards · 极客湾Geekerwan · CC BY 3.0 | A 1907 Remington typewriter · Gianni Careddu · CC BY-SA 4.0 | A trainer and a data annotator (image labelling) · Nacho Kamenov & Humans in the Loop · CC BY 4.0 | Emmental · Coyau · CC BY-SA 3.0 | Siyavula open textbooks, South Africa · Siyavula Education · CC BY 2.0 | Temple of Apollo, Delphi, home of the ancient oracle · Andy Hay · CC BY 2.0. Photos cropped by @thinksafari (the Karpathy still also upscaled 2x). Token chips and chat lines are illustrations.

#AI #ChatGPT #LLM #Karpathy #MachineLearning #thinksafari

## Music (add in the Instagram app at upload, never in vidIQ)
Search **"Nuvole Bianche" by Ludovico Einaudi** (calm solo piano, no vocals). Fallback: **"Gymnopédie No. 1" by Erik Satie**.

## Review log
- Round 1 (old 9-slide "stranger" deck): FIX FIRST. Stop 7, Swipe 7, Save 6, Share 6, Follow 5, Design 7. All 12 failed checks addressed by the rebuild above. The main ones:
  - scrubber made real with timestamps
  - stock laptop photo replaced
  - $672 date corrected to July 2024
  - "stranger" dropped
  - "doesn't see letters" and "can trip it up" softened
  - Delphi crop
  - empty tick boxes
  - Follow line at 32 px
  - start-of-scrubber sliver removed
- Round 2 (rebuilt 10-slide watch guide; system v2 gate; "Loaded 142 checks"): FIX FIRST on one P0. Stop 8, Swipe 8, Save 8, Share 7, Follow 7, Design 7. No P1. Hook-lab condition met; learning gate matches.
  - P0 (licence): CC BY 4.0 / BY-SA 4.0 photos are cropped, so the credits must say they were changed. Fixed: build2.py appends "Photos cropped by @thinksafari (the Karpathy still also upscaled 2x)." to the caption credit line. I used "cropped", not "colour-graded", because nothing is graded.
  - P2s also fixed: "Save slide 9." on the closer; s9 header no longer wraps; s5 headline now sits on a solid dark band, off the typed sheet; s6 credit reworded to match the source ("a trainer and a data annotator").
- Round 3 (final): **SHIP.** Stop 8, Swipe 8, Save 8, Share 7, Follow 7, Design 8. P0 closed, no P1, ALL PASS. The P2 backlog below stays open.

## P2 backlog (does not block SHIP)
- s9: switch to the video's own chapter markers if they exist. The reviewer says tokenization starts at 0:07:47 and RL at 2:14:42, against 0:11 and 2:10 here. Neither time could be checked from this machine, so the footnote now just says "approximate, from a timestamped summary".
- s10: one dim, unidentifiable distant tourist about 25 px high at (780, 890).
- s6: the twist lands on slide 6, not slides 3–5. Accepted: it is the cover's answer.
- s6: the pointing-hand gesture is ambiguous at first glance; a tighter crop on screen and mouse would help.
- s1: the photo is soft (490 px source; the only free Karpathy photo).

## Open for Suraj
- Slide 10 promises "Next: Karpathy's 'How I use LLMs', in slides." Confirm or change.
- The only free Karpathy photo is a 490 px 2019 video still (2x upscaled); the cover looks a little soft.
- Timestamps come from a third-party timestamped summary (±1 min). Worth a quick check against the video before posting.

## Timestamp check (4 Dec 2026, after round 3)
Checked every timestamp against the video's own YouTube transcript (5,761 caption lines, video 7xTGNNLPyMI). All match the spoken moment within 3 s: 0:02:13 FineWeb, 0:11:48 vocabulary ~100k, 0:33:33 GPT-2 cost, 0:43:27 base model, 1:02:51 human labelers, 1:17:43 "simulation of a [human labeler]", 1:20:33→1:20:44 hallucinations, 1:33:42 tools, 2:01:11 spelling, 2:10:06 RL, 2:11:36 school/textbooks, 2:28:52 DeepSeek paper. The reviewer's 0:07:47 / 2:14:42 are chapter *starts*; our times are the exact moments, so they stay. Slide 9 footer changed from "Times approximate…" to "Times checked against the video's transcript". Note: in the video Karpathy says "about $600" (0:33:47); the slide's $672 comes from the llm.c #677 post and is sourced to it.

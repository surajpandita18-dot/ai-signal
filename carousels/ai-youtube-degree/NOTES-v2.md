# ai-youtube-degree v2: "Your free AI degree is 7 YouTube videos"

Posts Fri 1 Jan 2027 (New Year). System v2 upgrade of the v9 deck (topic score 28/35, BUILD). Old files (yt.py, NOTES.md, slides/) untouched.

## Brief (6 lines)
1. **Learning goal:** the viewer can find all 7 free videos again, in order, from slide 10 (and knows a non-coder can stop after 4, under 2 hours), and keeps one idea from the first four: an LLM read more text than a person could in 2,600+ years; an AI "neuron" starts as a thing that holds a number; the T in GPT is Transformer; a whole model like Llama 2 70B is just two files (70 billion numbers plus ~500 lines of C) that run offline on a laptop, slowly.
2. **Persona:** Riya (24, Bengaluru, product analyst; uses ChatGPT daily and has said "I'll learn AI this year" twice). Meera (non-technical marketing manager) takes the 1–4 lane; Arjun (software engineer) takes all 7.
3. **Send line:** "Send this to the friend who keeps saying 'I'll learn AI this year.'"
4. **Keep reason:** slide 10 is a transcript with tick boxes and exact lengths: screenshot it and tick one a week.
5. **India hook:** the NPTEL elective slide (IIT Delhi + IIT Bombay, free to enrol, optional ₹1,000 exam), the ₹0 tuition stamp, plus the photos: State Central Library Bengaluru, chai in Kerala, Convocation Hall, University of Mumbai. All are true and sourced.
6. **Series + next:** Learn-AI resources. Next promised on the closer: "the AI words these videos use" (AI Words deck, Tue 5 Jan, SHIP per the orchestrator).

## Engine
**Course catalogue.** "The Free AI University, Class of 2027": each video is a semester with a credit stamp (1/7 → 7/7), the exact YouTube title in italics, and one idea from that video tied to a real photo. Semester 4 is the **plot twist** (a whole AI is two files). After 7 there is a Made-in-India elective, then the transcript (save slide), then the diploma (closer).

## Hook lab (10 covers, top 2)
| # | Cover line | Verdict |
|---|---|---|
| 1 | Your free AI degree is 7 YouTube videos. | **Top 1 (shipped):** concrete number, a reframe (degree → playlist), ₹0 stamp |
| 2 | "I'll learn AI this year." Here's the whole syllabus: 7 videos. | **Top 2:** mirrors the New Year send line; weaker stop on a non-1-Jan day |
| 3 | The 7 YouTube videos that explain ChatGPT, in order. | generic list |
| 4 | 9 hours of YouTube = how ChatGPT works. | overclaims |
| 5 | Start with 8 minutes. End by building a GPT. | good, but sits better as the slide-2 promise |
| 6 | Karpathy, 3Blue1Brown, Stanford: one free AI degree. | names mean little to the beginner persona; kept as the kicker label |
| 7 | Class of 2027: the free AI university. | kept as the banner |
| 8 | Your New Year AI resolution, as 7 videos. | dated after 1 Jan |
| 9 | Don't buy an AI course before watching these 7. | implies a comparison we can't source |
| 10 | Skip the paid AI course: these 7 free videos cover the core. | can't be verified, cut |

## Build
From `carousels/`:
```
python3 ai-youtube-degree/build2.py            # HTML + PNGs + contact.png + alt.txt + credits.txt, runs the gates
NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-youtube-degree/v2 11
NODE_PATH=diffusion/node_modules node tools/lint.cjs ai-youtube-degree/v2 11
NODE_PATH=diffusion/node_modules node kit/beforeafter.cjs ai-youtube-degree/slides ai-youtube-degree ai-youtube-degree/v2 ai-youtube-degree ai-youtube-degree/before-after-v2.jpg "<old>" "<new>"
```
Photos: `~/Projects/ai-signal/series/carousels/photos/ai-youtube-degree/` (CREDITS.md there, with search log and rejects). Gate output for round 1: `v2/measure-v2-r1.txt`, `v2/lint-v2-r1.txt` (both ALL PASS).

## Slides
| # | Role | Hero | Words (lint) | Honest visual (measure) | Photo |
|---|---|---|---|---|---|
| 1 | Cover | "Your free AI degree is 7 YouTube videos." + "Said 'I'll learn AI this year'?" ₹0 stamp | 25/30 | 57.3% | Lecture hall, Ohio University (CC0) |
| 2 | Sem 1 | GPT-3's training text = 2,600+ years of non-stop reading | 24/30 | 59.3% | State Central Library, Bengaluru (CC BY 4.0) |
| 3 | Sem 2 | An AI "neuron" starts as "a thing that holds a number" | 29/30 | 54.6% | Purkinje cells, microscope (CC0) |
| 4 | Sem 3 | The T in ChatGPT: not this kind of transformer | 24/30 | 66.7% | Pole-mounted transformer (CC BY 4.0) |
| 5 | Sem 4, **plot twist** | Llama 2 70B is just two files (70 billion numbers, 140 GB + ~500 lines of C); offline, slowly | 28/30 | 57.0% | Opened hard drive (CC BY 4.0) |
| 6 | Sem 5 | 3.5 hours = three sittings, three chais (chapter times) | 25/30 | 54.6% | Chai, Kerala (CC BY 4.0) |
| 7 | Sem 6 | Dubois: "what matters in practice is mostly… data, evaluation and systems" | 27/30 | 54.8% | Memorial Church, Stanford (CC BY 3.0) |
| 8 | Sem 7 | Build a tiny GPT that writes fake Shakespeare | 26/30 | 56.3% | First Folio, Folger (CC0) |
| 9 | Elective (India) | IIT Delhi + IIT Bombay teach LLMs free on NPTEL; certificate exam ₹1,000, optional | 28/30 | 56.3% | IIT Delhi Main Building (CC0) |
| 10 | **Save** (transcript) | Tick one a week, done in 7 weeks | 8/30 | exempt (screenshot) | none |
| 11 | Closer | Diploma + send/save/follow | 43/45 | 56.3% | Convocation Hall, University of Mumbai (CC BY 4.0) |

What changed from v1 (overlaps and gate fixes):
- The cat/mat "62%" illustration (it belongs to ai-class12-maths) is gone. Slide 2 is now 3Blue1Brown's own "over 2600 years" line.
- No Karpathy photo anywhere (the Gladwin still belongs to karpathy-deep-dive). Slide 6 points to "our 18 Dec post" for the full watch guide.
- Stanford length corrected (1:44:31, the old notes guessed 1.25–1.5 h). Deep Dive length is exact (3:31:23).
- Old lint failures fixed: the cover was 37 words, stamps had 14–18px text, the code slide had 64 words, and three slides had credit-panel failures.
- The registry flagged the old three-button Save/Share/Follow closer as templated. It is now one closer box.
- The old "next: Class 12 maths" promise was stale (that deck posts 11 Dec, before this one), so it was replaced.

Simplifications (all hedges kept):
- "About 9 hours" = 9:05:54 total.
- "3.5 hours" = 3:31:23.
- "under 2 hours" = 1:53:40.
- Deep Dive chapter times are written h:mm:ss (0:01:00 / 0:59:23 / 2:07:28) so they can't be read as m:ss.
- "2,600+ years" = 3B1B's "over 2600 years" for a person reading 24-7.
- "~500 lines" = Karpathy's "about 500 lines of C".
- The Dubois quote is cut with an ellipsis and is not paraphrased. The academia/industry line is attributed ("he says").

## Facts
All rows in `facts.yaml` (claim, URL with timestamp, exact transcript snippet, accessed 2026-12-04).

| Claim on slide | Source | Where |
|---|---|---|
| 7 videos, lengths, dates | yt-dlp metadata of each video | facts.yaml `videos` |
| ~9 h total; sem 1–4 under 2 h | sum of durations (32,754 s; 6,820 s) | facts.yaml |
| 2,600+ years | 3Blue1Brown, LPZh9BOjkQs ▶1:34 | transcript |
| "a thing that holds a number" | Grant Sanderson, aircAruvnKk ▶2:52 | transcript |
| GPT = Generative Pre-trained Transformer; "core invention underlying the current boom in AI" | 3B1B, wjZofJX0v4M ▶0:00, ▶0:23 | transcript |
| Llama 2 70B = two files; 70 billion parameters; 140 GB; ~500 lines of C; MacBook, no internet; "70b would be running about 10 times slower" | Karpathy, zjkBMFhNj_g ▶0:26, 0:45, 1:58, 2:27, 2:41–2:49, 3:29 | transcript |
| Deep Dive chapters 0:00 / 0:59 / 2:07 | Karpathy's own chapter list, 7xTGNNLPyMI | video description |
| Dubois quote (▶2:36) + academia focuses on architecture | Stanford Online, 9vM4p9NN0Ts ▶2:21–2:41 | transcript |
| Fake Shakespeare; Python + calculus + statistics | Karpathy, kCc8FmEb1nY ▶3:54/4:46, ▶7:22 | transcript |
| NPTEL LLM course, IIT Delhi + IIT Bombay, instructors | NPTEL syllabus PDF 106102576 | PDF |
| Free to enrol; optional exam ₹1,000 | nptel.ac.in/aboutus | page text |
| 12 weeks; prerequisites ML + Python | NPTEL intro video + syllabus | facts.yaml |
| "our 18 Dec post" | carousels.json (karpathy-deep-dive, Fri 18 Dec) | registry |

## Alt text
1. An empty tiered lecture hall under the headline "Your free AI degree is 7 YouTube videos", with a red ₹0 tuition stamp.
2. The reading room of the State Central Library in Bengaluru, above the claim that reading GPT-3's training text non-stop would take over 2,600 years.
3. Real neurons (Purkinje cells) under a microscope, with a card: in AI, a neuron is just a thing that holds a number.
4. An electrical transformer on a pole against blue sky, captioned: the T in ChatGPT, not this kind of transformer.
5. Plot twist on dark red: an opened hard drive labelled "parameters: 70 billion numbers, 140 GB" and "run.c, ~500 lines of C": Llama 2 70B is just two files, and it runs offline on a laptop, slowly.
6. A glass of chai beside a three-sitting plan for Karpathy's 3.5-hour Deep Dive: pretraining from 0:01:00, post-training from 0:59:23, reinforcement learning from 2:07:28.
7. Stanford's Memorial Church under Yann Dubois's quote: what matters in practice is mostly data, evaluation and systems.
8. Shakespeare's 1623 First Folio in a dark display case: build a tiny GPT that writes fake Shakespeare.
9. IIT Delhi's main building with a card about NPTEL's free LLM course from IIT Delhi and IIT Bombay; the certificate exam is optional and costs ₹1,000.
10. A dark transcript card listing all seven videos with lengths and tick boxes, plus an NPTEL elective row.
11. The Convocation Hall of the University of Mumbai, with a diploma: certified, you can now explain how ChatGPT works.

## Caption
Our pick of free AI videos on YouTube, in order: 7 videos, about 9 hours, ₹0.

1. Large Language Models explained briefly, 3Blue1Brown (7:58)
2. But what is a neural network?, 3Blue1Brown (18:40)
3. Transformers, the tech behind LLMs, 3Blue1Brown (27:14)
4. [1hr Talk] Intro to Large Language Models, Andrej Karpathy (59:48)
5. Deep Dive into LLMs like ChatGPT, Andrej Karpathy (3:31:23, do it in three sittings)
6. Stanford CS229 I Machine Learning I Building Large Language Models (LLMs), Stanford Online (1:44:31)
7. Let's build GPT: from scratch, in code, spelled out, Andrej Karpathy (1:56:20, needs Python)

Not technical? Stop after 4. That's under 2 hours.
Made in India elective: NPTEL's "Introduction to Large Language Models (LLMs)" (IIT Delhi + IIT Bombay) is free to enrol. The certificate exam is optional and costs ₹1,000; check exam dates on nptel.ac.in.

Save slide 10 and tick one a week.
Send this to the friend who keeps saying "I'll learn AI this year."

Sources: each video's own YouTube page and transcript (timestamps on the slides); NPTEL course syllabus and nptel.ac.in/aboutus. Lengths checked 4 Dec 2026. Not sponsored.

Photos (Wikimedia Commons): Lecture hall, Ohio University · Garden Sprite · CC0 | State Central Library, Bengaluru · RayeeMetha · CC BY 4.0 | Neurons, microscope · Lennart Rikk · CC0 | A pole‑mounted transformer (the other kind) · Candeadly · CC BY 4.0 | A hard drive, opened (any disk will do) · Mk2010 · CC BY 4.0 | Chai, Kerala · Navaneethpp · CC BY 4.0 | Memorial Church, Stanford University · MARELBU · CC BY 3.0 | Shakespeare's First Folio, 1623, Folger Library · Daderot · CC0 | Main Building and Dogra Hall, IIT Delhi · Naveenbhardwaj108 · CC0 | Convocation Hall, University of Mumbai · DesiBoy101 · CC BY 4.0. Photos cropped by @thinksafari.

#learnAI #freecourses #machinelearning #NPTEL #thinksafari

## First comment
Which semester are you starting with? Comment 1–7 (or "elective"). I'll reply with what to watch next.

## Instagram in-app music (calm, no vocals)
- **Pick:** "Divenire", Ludovico Einaudi (solo piano that builds; a start-of-the-year feel).
- **Fallback 1:** "Le Onde", Ludovico Einaudi.
- **Fallback 2:** "Opus 23", Dustin O'Halloran.
- Checked against carousels.json ig_music and every NOTES pick on disk on 4 Dec. None of these three is used by another deck. The used list: Experience, Clair de Lune, Una Mattina, Time, Saman, Comptine, Nuvole Bianche, Gymnopédie No. 1/No. 3, Kiss the Rain, Mariage d'Amour, Arrival of the Birds, Arabesque No. 1, The Entertainer, Married Life, A Town with an Ocean View, Merry-Go-Round of Life, plus Bombay Theme, River Flows in You and Luv Letter in older notes.
- Confirm the track is in the account's in-app library before posting.

## Review log
**Round 1** (fresh attention-agent, full review; gates ALL PASS, `v2/*-r1.txt`). Loaded 142 checks from FEEDBACK.md. Scores: Stop 7 · Swipe 7 · Save 8 · Share 7 · Follow 6 · Design 7. Verdict: FIX FIRST (not REDO: Stop 7 is not below 7).
Fixes made (gates ALL PASS again, `v2/*-r2.txt`):
- P0 bystanders. s2 has a privacy blur over two small readers. s9 has a blur over two small figures by the stairs. s7 was already cropped (zoom, top origin).
- P0 s5 hedge. "It runs offline (slowly, he admits)." Karpathy's 3:29 caveat ("a 70b would be running about 10 times slower") is now in facts.yaml.
- P0 s6 times. Now 0:00:00 / 0:59:23 / 2:07:28, alt text updated, footer "Times: Andrej Karpathy's own chapters".
- P0 s6 NEXT. Now "Semester 6: a Stanford lecturer's verdict".
- P0 s9. Headline is "IIT Delhi and IIT Bombay teach LLMs, free." Body: "Certificate: ₹1,000 exam, optional."
- P0 caption. "The best" became "Our pick of".
- P1 cover. The subline now says: Said "I'll learn AI this year"? About 9 hours. Start with an 8-minute one.
- P1 s2. "shows how it works" (was "what it learned").
- P2 fixes:
  - s3 counter is on a dark chip, the credit is shorter so it no longer wraps, "starts as" replaces "is just", and the length moved to the banner.
  - Stamps: the dashed inner ring was removed and the text tightened. ELECTIVE became NPTEL so no letter touches the ring.
  - s5 labels: "parameters: 70 billion numbers · 140 GB" and "~500 lines of C". The length moved to the banner.
  - s7: ▶2:36, the exact YouTube title, and a shorter body.
  - s10: exact titles for Sem 6 and 7; the board is aligned to 72px.
  - s11: boxes aligned to 72px and the spacing tightened.

**Round 2** (same reviewer, verify only; gates `v2/*-r2.txt` ALL PASS). Scores: Stop 8 · Swipe 7 · Save 8 · Share 8 · Follow 6 · Design 7. Every round-1 item is FIXED, and items 11 and 17 are accepted as P2 backlog. One new P1: the s2 blur was a hard-edged box. The blind learning gate now matches the reworded goal.
Fixes made:
- s2 and s9 blurs are now soft radial ellipses, solid to 52% and then faded.
- s3 source line: "▶2:52 · Oct 2017" is nowrap.
- s6 first chapter is now 0:01:00 (his "pretraining data" chapter).
- Gates `v2/*-r3.txt` ALL PASS. facts.yaml parses.

**Round 3** (same reviewer, final, verify only; gates `v2/*-r3.txt` ALL PASS). The s2 blur is FIXED: soft, with no box, and the readers can't be recognised. The s9 blur, the s3 source line and the s6 0:01:00 chapter are FIXED. No new P0 or P1.
Final scores: Stop 8 · Swipe 7 · Save 8 · Share 8 · Follow 6 · Design 8. **Verdict: SHIP.**
Reviewer's new checks (proposed, not added to FEEDBACK.md): one time format per deck (h:mm:ss at 1 hour or more); stamp lettering at least 6px inside every ring; keep the source's caveat within ±60 s of any "you can / no X needed / free" line.

 (4 Dec, answers to the round-1 open questions):**
1. Keep the "next, the AI words these videos use" promise. AI Words is SHIP and is the next deck on the calendar (Tue 5 Jan).
2. Blurring small, unrecognisable, distant people is OK. Anyone recognisable gets cropped out or a different photo. The s2 and s9 blurs fall under this ruling.
3. Pointing to nptel.ac.in for exam dates in the caption is enough. No Jan 2027 exam is stated on the slides.

## P2 backlog
- s2 and s9 use a soft privacy blur on tiny figures. A cleaner crop would need different photos.
- s7: the Memorial Church links weakly to an LLM lecture. A Gates Computer Science Building photo (CC) would be closer; not searched because Commons was rate-limited.
- s9: the Jan 2027 NPTEL run and exam dates are not verified. The caption sends people to nptel.ac.in for dates.
- s4: power cables cross the headline (white text with shadow, still legible).
- s1: the lecture-hall photo is good but generic (not Indian). An Indian empty lecture hall in CC0/CC BY wasn't found in Openverse; Commons search was rate-limited.
- Counters on s2, s4 and s11 sit on dark chips (local `.onph` class) because the kit's counter vanished over sky and leaves.

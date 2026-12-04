# AI Words (merged parts 1 + 2): "One question, 6 words" (4 Dec 2026)

Planned post: **Tue 5 Jan 2027** (confirmed by the coordinator; ai-movies moved to Batch 3; see TOPIC-SCORES "Posting calendar"). Replaces ai-words-part1 (23/35) and ai-words-part2 (22/35), both REWORK at the topic gate for the banned "10 facts on cards" pattern. Old folders are untouched. Part 3 (bingo) stays its own deck and shares no terms with this one.

## Brief (6 lines)
1. **Learning goal:** after the last slide, the viewer can explain in their own words the 6 AI words they hear most: token, embedding, LLM, parameters, context window and hallucination.
2. **Persona:** Meera (33, Delhi, non-technical, uses ChatGPT in Hinglish for everyday questions, nods when colleagues say "tokens" or "hallucinating").
3. **Send line:** "Send this to the friend who asks ChatGPT everything." (Round 1: was "…who chats with ChatGPT in Hinglish", which gave the friend no payoff.)
4. **Keep reason:** s10 is a 6-word save sheet: one plain line per word, tick boxes and a "__ / 6" self-score.
5. **India hook:** the whole deck follows one Hindi question ("क्या कल दिल्ली में बारिश होगी?").
   - The token counts are our own, made with OpenAI's tiktoken: GPT‑4 split the question into 28 pieces, GPT‑4o into 7.
   - Sarvam's 105B model (Indian AI lab, TechCrunch Feb 2026).
   - India's Supreme Court flagging a trial court that relied on 4 non-existent, allegedly AI-generated judgments as possible misconduct (Gummadi Usha Rani, LiveLaw 2 Mar 2026).
   - The photos are from Delhi, Kolkata and Hyderabad.
6. **Series + next:** "AI, explained". The deck uses a series-name follow only ("Follow @thinksafari for more AI, explained"). It names no next deck, because none is on the calendar after 5 Jan (FEEDBACK ruling). A RAG deck ("how ChatGPT reads a PDF it was never trained on") is a candidate.

## Story engine: Watch it happen (each word unlocks the next)
One real question, "Will it rain in Delhi tomorrow?", typed in Hindi, travels through ChatGPT:
- It is chopped into **tokens** (s2).
- Each token becomes a list of numbers, an **embedding** (s3). The meaning-map maths leads to the **king − man + woman** reveal: s4 asks, s5 answers "≈ queen", with its hedge.
- An **LLM** guesses the next token. The viewer does it first with a Hindi proverb (s6).
- It learned to guess by tuning **parameters**, its sliders (s7).
- It can only see what fits its **context window** (s8).
- Plot twist (red, s9): **hallucination**. It predicts what sounds right, not what's true. India's Supreme Court flagged a trial court's reliance on non-existent judgments as possible misconduct.

After that, s10 is the save sheet, and s11 brings the rain question back: "did it check, or just predict?"

**Overlaps handled** (REGISTRY plus current renders, re-checked 4 Dec after round 1):
- **ai-class12-maths:** its NOTES-v2 now promises only "Follow for part 2"; its king − man + woman episode was moved into AI Words. This deck owns the king/queen reveal (s4–s5, not on the cover). None of class12's hero facts, art or closer is reused:
  - facts: 12,288 numbers per word, 175B, "mat 62%", the happy/joyful graph
  - art: Hinton, chai
- **Diffusion's next promise:** the coordinator changed diffusion's closer to a plain series follow, so it no longer promises "words into numbers". No overlap left.
- **Hallucination example:** ai-user-types v2 s4 (posts Tue 8 Dec) already uses the ITAT Bengaluru order. So s9 now uses the Supreme Court's 2026 Gummadi Usha Rani case, which a grep of every deck folder shows unused. Mata v. Avianca is not used either.
- **Sarvam 105B** stays on this deck; the coordinator asked the bingo deck (ai-words-part3, Fri 8 Jan) to swap its Sarvam example.
- **Tokens:** none of these, which other decks already use:
  - strawberry (karpathy-deep-dive)
  - "~4 characters per token" on the slides
  - GPT‑3 175B
  - Dartmouth
  - Transformer 2017

## Hook lab (10 covers, ≤12 words; reviewer's pairwise tap test, round 1)
1. You ask ChatGPT one question. 6 AI words explain what happens next. (the r0 cover)
2. Your Hindi question cost ChatGPT 4× more. Here's why, in 6 words.
3. Type one question into ChatGPT. Watch 6 AI words happen to it.
4. ChatGPT chopped "बारिश" into scraps. 6 words explain the rest.
5. 6 AI words everyone uses. One rain question explains all of them.
6. **What actually happens after you hit send on ChatGPT? 6 words. ← PICKED (#1), now the cover**
7. Token, embedding, LLM… follow one Delhi question through ChatGPT.
8. **Can't explain "token" or "hallucination" yet? One question fixes that. ← runner-up (#2)**
9. One Hindi question. 28 pieces. 6 words. ChatGPT, explained.
10. Before ChatGPT answers "Will it rain?", 6 things happen.

Ranking: 6 > 8 > 2 > 1 > 4 > 10 > 9 > 5 > 3 > 7.
- **#6:** the strongest curiosity gap, on an action everyone does. It is exactly the "watch it happen" engine, so the deck keeps the promise.
- **#8:** self-reference plus a quiet identity challenge: readers feel caught nodding. It frames the deck as a fix worth saving.
- **Rejected:**
  - #2 is false in the present tense (GPT‑4o uses 7 tokens), and "here's why, in 6 words" isn't kept.
  - #1 reads like a glossary.
  - #4: "ChatGPT chopped" is true only of GPT‑4's 2023 tokenizer.
  - #10: "6 things happen" is untrue, since parameters and hallucination aren't steps.
  - #9 has no context.
  - #5 is flat.
  - #3 has an awkward verb.
  - #7 gives the answers away.

The cover also carries a trust tag under the bubble: "GPT‑4 cut this into 28 pieces · our count, OpenAI's tokenizer". Slide 2 doubles as a cover: "Same question. In Hindi, GPT‑4 chopped it into 28 pieces." above the token board.

## Build
```
cd carousels
NODE_PATH=diffusion/node_modules python3 ai-words/build.py      # writes v2/slide-N.html, credits.txt, alt.txt; renders aiwords-slide-N.png + contact.png; runs measure + lint
uv run -q --with tiktoken==0.14.0 python ai-words/tokens.py     # reproduces the s2 token counts
NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-words/v2 11 > ai-words/v2/measure.txt
NODE_PATH=diffusion/node_modules node tools/lint.cjs ai-words/v2 11 > ai-words/v2/lint.txt
```
- Photos and CREDITS.md live outside the repo, in `~/Projects/ai-signal/series/carousels/photos/ai-words/`.
- Both gates print ALL PASS (v2/measure.txt, v2/lint.txt).

## Slides, words, visual
- **Words** = the lint.cjs count: headline + body + closer. Chrome, credits, sources and art labels are not counted.
- **Honest visual** = measured, minus the ≥70%-dark part of each credit gradient (≈0.495 × grad × panel area), minus any text card that sits on a photo (FEEDBACK: text cards are not art).

| # | Slide | Words | Visual: measured → honest |
|---|---|---|---|
| 1 | Cover: "What actually happens after you hit send on ChatGPT? 6 words." Rain at Connaught Place, Hindi chat bubble, trust tag (plate blurred) | 11 | 62.2 → 52.1 (minus gradient 2.5, bubble 5.1, tag 2.5) |
| 2 | TOKEN: "Same question. In Hindi, GPT‑4 chopped it into 28 pieces." Token board: English 7 · Hinglish 10 · Hindi GPT‑4 28 · Hindi GPT‑4o 7 | 27 | 50.7 → 50.7 (the board is the diagram) |
| 3 | EMBEDDING: Kolkata spice jars + 2D meaning map ("in your question" rings) + "rain → [0.21, −0.73, …]" strip (labelled illustration, made-up) | 26 | 52.5 → 51.0 |
| 4 | king − man + woman = ? (Lewis chessmen king, BY-SA, no overlay) | 17 | 53.3 → 51.5 |
| 5 | ≈ queen. The closest word to that sum; learned, not labelled; "the 2013 method got almost 40%" (Lewis queen, BY-SA, no overlay) | 30 | 53.3 → 51.5 |
| 6 | LLM: "Jaisi karni, waisi ___?" over the Hyderabad library. "You guessed 'bharni'. An LLM guesses too." | 29 | 57.8 → 51.6 (minus gradient 2.3, proverb card 3.9) |
| 7 | PARAMETERS: faders. 105 billion parameters in Sarvam's 105B model. "Parameters are its sliders." | 25 | 57.8 → 50.1 (minus gradient 2.3, stat card 5.4) |
| 8 | CONTEXT WINDOW: train window seat. 128,000 tokens, Sarvam 105B. "Text that takes more tokens fills it sooner." | 30 | 57.5 → 52.0 (minus gradient 2.3, number card 3.3) |
| 9 | Plot twist (red): HALLUCINATION. "It predicts what sounds right, not what's true." India's Supreme Court, 2026, flagged a trial court relying on 4 non-existent, allegedly AI-generated judgments as possible misconduct (SC photo, BY-SA, no overlay) | 28 | 53.3 → 51.2 |
| 10 | Save sheet: 6 words, one line each, tick boxes, __ / 6, series follow | 0 (screenshot) | exempt (the one screenshot slide) |
| 11 | Closer: "Next time ChatGPT says it'll rain tomorrow, ask: did it check, or just predict?" + send / save / follow | 38 / 45 | 52.9 → 50.8 |

**Privacy:**
- Scooter number plates on s1 and s11 are blurred.
- s9 has a few tiny, distant people in front of the court, too small to identify.
- No minors.

**Licence:** BY-SA photos (king, queen, court) carry only their credit line. Text overlays sit only on CC BY photos.

## Fact table (full claims, URLs and snippets in facts.yaml)
| Slide | Fact | Source |
|---|---|---|
| 1, 2, 10 | Same question: English 7 tokens (GPT‑4 and 4o), Hinglish 10 (GPT‑4o), Hindi 28 (GPT‑4) → 7 (GPT‑4o). "4× the tokens for the same question" = 28/7, this sentence only | Our count, tiktoken 0.14.0 (ai-words/tokens.py) |
| 2 | OpenAI's Hindi sample: 2.9× fewer tokens on GPT‑4o | OpenAI, "Hello GPT-4o", 13 May 2024 |
| 2 | AI reads, counts and prices text in tokens | OpenAI help article; OpenAI pricing page |
| 3 | Similar words get similar vectors | Mikolov, Yih & Zweig, NAACL 2013 |
| 4–5 | king − man + woman → closest to queen; male/female direction learned automatically; almost 40% on syntactic analogies | Mikolov, Yih & Zweig, NAACL 2013 |
| 5 | Input words are ruled out of the answer | Nissim, van Noord & van der Goot, Computational Linguistics 2020 |
| 6–7 | Pretraining = predicting the next word in huge amounts of text | OpenAI (Kalai et al.), 5 Sep 2025 |
| 7–8 | Sarvam 30B and 105B; the 105B has a 128,000-token window | TechCrunch, 18 Feb 2026 |
| 9 | Hallucinations = "plausible but false statements" | OpenAI, 5 Sep 2025 |
| 9 | India's Supreme Court flagged a trial court relying on 4 non-existent, allegedly AI-generated judgments; a decision based on them "would be a misconduct" (notice stage, case pending) | LiveLaw, 2 Mar 2026 (Gummadi Usha Rani v. Sure Mallikarjuna Rao) |

## Simplifications log
- **s2:** the token counts are for one sentence only. Other sentence pairs behave differently, and Hinglish is not always costlier, so the deck never generalises. ChatGPT now runs newer models than GPT‑4o; tiktoken maps both gpt‑4o and gpt‑5 to o200k.
- **s3:** the vector strip's numbers are made up and labelled "illustration, made-up".
  - "Every token becomes a list of numbers" is true of GPT-style models. The 2013 king/queen work used one vector per *word*, and s4 says "word numbers".
  - The meaning map is a labelled 2D illustration. Real embeddings have hundreds to thousands of dimensions.
- **s5:** "≈ queen" means the nearest word by cosine similarity, with the three input words excluded (Nissim et al.). The slide says so.
- **s6:** chat models are also tuned after pretraining (RLHF etc.). We skip that; the next-token core is the learning goal.
- **s7:** "nudge every slider a little" stands for gradient descent. In round 1 "knobs" became "sliders" to match the faders photo. Sarvam's models are mixture-of-experts (TechCrunch); we don't go into that.
- **s7, s8:** Sarvam is used because it is Indian and sourced. We never call it the "largest" and never name a city.
- **s8:** "Beyond it, it can't see" is the plain version of truncation. Round 1 removed "Those 28 pieces fill it sooner", which set a GPT‑4 token count against Sarvam's window (Sarvam has its own Indic tokenizer).
- **s9:** "predicts what sounds right, not what's true" compresses OpenAI's explanation: next-word pretraining, plus evaluations that reward guessing. We keep "allegedly AI-generated", say "flagged" (notice stage; the High Court, not the Supreme Court, found the judgments AI-generated) and "possible misconduct" (the court's "would be a misconduct"), and say "2026", the LiveLaw report date (the trial-court order was dated Aug 2025).
- **s11:** this is a question to ask. It does not claim that ChatGPT never searches the web.

## Alt text
1. A wet street at night at Connaught Place, New Delhi, with a parked scooter and bicycle in the rain. A chat bubble asks, in Hindi, "Will it rain in Delhi tomorrow?" Headline: What actually happens after you hit send on ChatGPT? 6 words. A tag reads: GPT-4 cut this into 28 pieces.
2. A dark board of coloured boxes, one per token: the question takes 7 tokens in English, 10 in Hinglish, 28 fragments in Hindi on GPT-4's tokenizer, and 7 in Hindi on GPT-4o's.
3. Shelves of spice and masala jars in Kolkata's New Market, above a small meaning map where rain, monsoon and umbrella sit together and Delhi, Mumbai and Kolkata sit together; rain and Delhi, the words from the question, are circled.
4. A 12th-century Lewis chessmen king on black, beside the sum king minus man plus woman equals question mark.
5. A 12th-century Lewis chessmen queen with her hand on her cheek, beside the answer: approximately equals queen, the closest word to that sum.
6. Book racks in the State Central Library, Hyderabad, with a fill-in-the-blank card: Jaisi karni, waisi blank.
7. Close-up of numbered faders on a sound mixer, with the number 105 billion: the parameters, or sliders, in Indian AI lab Sarvam's 105B model.
8. The view through a meshed train window, with the number 128,000 tokens: Sarvam 105B's context window.
9. On a red slide, the Supreme Court of India building, with the 2026 case in which it flagged a trial court that relied on four non-existent, allegedly AI-generated judgments as possible misconduct.
10. A dark checklist card: six AI words (token, embedding, LLM, parameters, context window, hallucination), one plain line each, with tick boxes.
11. Rain at night at Connaught Place, New Delhi, with the closing line: Next time ChatGPT says it'll rain tomorrow, ask: did it check, or just predict?

## Caption
AI words explained simply: token, embedding, LLM, parameters, context window and hallucination, by following one Hindi question through ChatGPT.

We typed "क्या कल दिल्ली में बारिश होगी?" (Will it rain in Delhi tomorrow?):
- **Token:** GPT‑4's tokenizer cut it into 28 pieces; GPT‑4o's cuts it into 7, the same as the English (our count, with OpenAI's open-source tiktoken). OpenAI's own Hindi sample needed 2.9× fewer tokens on GPT‑4o.
- **Embedding:** each token becomes a list of numbers. In 2013, Microsoft researchers found king − man + woman lands closest to queen.
- **LLM:** it writes by guessing the next token.
- **Parameters:** the sliders training tunes.
- **Context window:** how much it can see at once.
- **Hallucination:** when the guess sounds right but isn't. In 2026 India's Supreme Court flagged a trial court that relied on four non-existent, allegedly AI-generated judgments, saying a decision based on them would be misconduct (the case is pending).

Save the 6-word sheet (slide 10) and tick the ones you can explain to a friend.

Sources:
- OpenAI, "Hello GPT-4o" (May 2024)
- OpenAI help, "What are tokens"
- Petrov et al., NeurIPS 2023
- Mikolov, Yih & Zweig, NAACL 2013
- Nissim, van Noord & van der Goot, Computational Linguistics 2020
- OpenAI, "Why language models hallucinate" (Sep 2025)
- TechCrunch on Sarvam's 30B/105B models (18 Feb 2026)
- LiveLaw on Gummadi Usha Rani v. Sure Mallikarjuna Rao (2 Mar 2026)
- Token counts: our own, tiktoken 0.14.0

Photos (photos cropped): Rain at Connaught Place, New Delhi · Vyacheslav Argenberg · CC BY 4.0 · Spice jars, New Market, Kolkata · McKay Savage · CC BY 2.0 · Lewis chessmen king, 12th century · Nachosan · CC BY-SA 2.5 · Lewis chessmen queen, 12th century · Nachosan · CC BY-SA 2.5 · State Central Library, Hyderabad · Saiphani02 · CC BY 4.0 · Faders on a sound mixer · Michael (surroundsound5000) · CC BY 2.0 · A train window seat · Ishan Manjrekar · CC BY 2.0 · Supreme Court of India, New Delhi · Legaleagle86 · CC BY-SA 3.0 · Connaught Place, Delhi, at night · Vyacheslav Argenberg · CC BY 4.0

#AIexplained #ChatGPT #LearnAI #AIinIndia #ArtificialIntelligence

## First comment
Which of the 6 words was new to you? Reply with its number, 1 to 6. Follow @thinksafari for more AI, explained.

## Music (Instagram in-app; post from the app, because the API has no music field)
- **Pick:** "Bombay Theme" – A. R. Rahman. Instrumental (flute and strings), calm, no vocals; Indian and rainy-city in mood.
- **Fallbacks:** "River Flows in You" – Yiruma (solo piano); "Luv Letter" – DJ Okawari (instrumental piano).
- **Checked 4 Dec** against carousels.json ig_music and every deck's NOTES:
  - None of the three is used elsewhere.
  - Already taken, so avoided: Kiss the Rain, Mariage d'Amour, Arrival of the Birds (ai-class12-maths), Clair de Lune, Una Mattina, Experience, Time, Saman, Comptine, Nuvole Bianche, Gymnopédie No. 1, Arabesque No. 1, The Entertainer.
- Check that the pick is in the account's music library before posting.

## Photo search log
- **Commons API:** it answered 429 (rate-limited) all evening, so kit/commons.py search failed.
  - Files were found through Openverse instead.
  - They were fetched directly from upload.wikimedia.org and live.staticflickr.com with the kit's generic User-Agent.
  - Each licence was checked on the file's own page: Commons wikitext via action=raw, or the Flickr licence field.
  - The CREDITS.md rows were written by hand.
- **Rejected:**
  - a Flickr "King & Queen" chess photo: the licence was unclear, and it was possibly a museum's image
  - a "Lewis chessmen (crop)": it shows a bishop, not a queen
- **Commons thumbnails:** non-standard widths return HTML; use 960, 1280 or 1920.
- **Kept:** 9 files (CC BY 4.0, CC BY 2.0, CC BY-SA 2.5, CC BY-SA 3.0), listed in CREDITS.md.

## Review log
**Round 1 (fresh attention-agent, full review; loaded 142 checks from FEEDBACK.md).**

Scores: Stop 7 · Swipe 7 · Save 8 · Share 6 · Follow 6 · Design 8. FEEDBACK checks passed: 56 / 64. Verdict: FIX FIRST.
- **Baseline (old ai-words-part1, 14 slides):** Stop 6 · Swipe 4 · Save 7 · Share 6 · Follow 5 · Design 6.
- **Blind learning gate:** MATCH. Weakest link: no list of numbers was shown for "embedding".
- **Drop-off:** the biggest content drop was s2 → s3, because the slide's headline promises numbers it never shows.

Fixes applied after round 1:
- **P0, s1 NEXT bar:** "why Hindi used to cost 4× more" → "Word 1: 4× the tokens for the same question" (keeps the example's scope).
- **P0, s8:** "Those 28 pieces fill it sooner" mixed GPT‑4's count with Sarvam's window → "Text that takes more tokens fills it sooner."
- **P1, cover:** hook #6 is now the headline, plus a trust tag ("GPT‑4 cut this into 28 pieces · our count, OpenAI's tokenizer").
- **P1, s3:** added the "rain → [0.21, −0.73, …]" strip, labelled illustration, made-up.
- **P1, s9:** the ITAT Bengaluru case (already in ai-user-types v2) → the Supreme Court's 2026 fake-judgments case (LiveLaw). The court photo now matches the story.
- **P1, s10/s11/first comment:** the unscheduled RAG next-promise → the series-name follow. Removed the duplicate "SAVE THIS".
- **P2 polish:**
  - s2: the Hinglish row now fits on one line.
  - s4: the gap under the sum is smaller.
  - s5: "the 2013 method got almost 40%".
  - s6: "An LLM guesses too" (no absolute).
  - s7: knobs → sliders.
  - s11: the dark left strip is cropped out, the credit line no longer breaks, and the send line is "the friend who asks ChatGPT everything".
  - The NOTES overlap section is updated.

**Round 2 (verify fixes; two reviewers, because the parent session restarted mid-round).**
- **Reviewer A** (round-1 reviewer, resumed): all 13 fixes verified. Scores: Stop 8 · Swipe 7 · Save 8 · Share 7 · Follow 6 · Design 8. Verdict: SHIP. It logged the s9 "found" wording as a P2.
- **Reviewer B** (fresh attention-agent, per the brief's fallback): all 13 fixes verified. Scores: Stop 8 · Swipe 8 · Save 8 · Share 7 · Follow 6 · Design 8. Verdict: FIX FIRST, with one new P0 on s9:
  - "found" claimed a final Supreme Court finding. The case is at notice stage, and it was the High Court that found the judgments AI-generated.
  - "'Misconduct,' it said" dropped the court's conditional "would be".
- **We took the stricter call.** s9, the caption, alt 9 and facts.yaml now say "flagged … as possible misconduct", with a hedge for the notice stage.
- **P2s also applied:**
  - s3: labels moved clear of the dashed rings.
  - s10: the duplicate @thinksafari is dropped.
  - s11: the save line is now "before your next ChatGPT chat" (no AI-meeting overlap with the bingo deck). The crop is shifted and the plate blur moved with it.

**Round 3 (reviewer B, verifying only the s9 P0).**
- s9, the caption, alt 9 and facts.yaml: VERIFIED.
- No other changes broke anything.
- Final scores: Stop 8 · Swipe 8 · Save 8 · Share 7 · Follow 6 · Design 8.
- No P0 or P1 open. **Verdict: SHIP.**
- before-after-v2.jpg was rebuilt with the final scores: old part1 Stop 6 · Swipe 4 · Save 7 · Share 6 → Stop 8 · Swipe 8 · Save 8 · Share 7.

## P2 backlog
- s9 grammar: "flagged a trial court's reliance on…" would attach "misconduct" to the reliance rather than the court.
- s2: the headline repeats the cover's "28 pieces". Optionally lead with the GPT‑4o 7 twist.
- s3: the example token is the English "rain". "बारिश → […]" would keep the Hindi thread.
- s4: empty dark space under the body (about y 900–1250).
- s11: the shop signs are still half-cut at the top edge of the crop.
- s6 proverb: South Indian viewers may not know "Jaisi karni, waisi bharni". A gloss would cost words.

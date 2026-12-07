# AI meeting bingo (ai-words-part3, v2) — notes

Rebuilt from the old "AI words, Part 3" deck (part3.py, NOTES.md, aiwords3-slide-1..13.png are untouched).
Stands alone: does not depend on Parts 1–2 (being merged into the separate `ai-words` deck). Planned post: **Fri 8 Jan**.

## 6-line brief
1. **Learning goal:** after one swipe-through, a reader can explain 8 meeting AI buzzwords (agentic, AGI, MCP, GPU, open weights, reasoning model, benchmark, vibe coding) in plain words and has one question to ask back for each.
2. **Persona:** Riya (24, Bengaluru product analyst, sits in meetings where these words fly). Second reader: Meera (final-year student, hears them in placement talks and college seminars).
3. **Send line:** "Send this to the colleague who says “agentic” in every meeting."
4. **Keep reason:** slide 11 is a real, tickable bingo card (empty boxes, meaning + ask-back per square) to save and take to Monday's meeting.
5. **India hook:** Mumbai dabbawala (s2), Dhobi Ghat (s3), Zerodha Kite MCP (s5), IndiaAI Mission's 38,000+ GPUs (s6), IIT Madras's AI4Bharat sharing IndicTrans2's weights and data + a Kerala pickle jar (s7), JEEBench / JEE Advanced (s9), cutting chai (s12). All sourced in facts.yaml.
6. **Series + next:** standalone "AI, decoded" deck. Closer promises only "Follow @thinksafari for more AI, decoded" (changed in round 1 so it does not depend on the merged `ai-words` deck posting next). If `ai-words` is confirmed as the next post, the closer can name it.

## Engine
A meeting is AI bingo. Each square = one buzzword slide built the same way: **YOU'LL HEAR** speech bubble (the line someone says in the meeting) → plain-words headline → one India/real-world fact → **ASK BACK** question. Progress strip "square k of 8" keeps the game visible. Plot twist (s3): most "agentic AI" is relabelled chatbots (Gartner: ~130 real vendors among thousands). Save slide (s11): the whole card. Closer (s12): "You win by asking back."

## Hook lab (10 covers, ≤12 words)
1. Your next meeting is AI bingo. Here's how to win. **(current)**
2. Thousands sell "agentic AI". Gartner says about 130 are real.
3. AI meeting bingo: 8 words you'll hear. Can you explain one?
4. Nod less. Ask back. 8 AI buzzwords, decoded.
5. Play AI meeting bingo. Win by asking the right question.
6. Bring this card to your next meeting. Tick the AI words.
7. Someone will say "agentic" today. Here's what to ask back.
8. 8 AI words your manager uses. One question calls each bluff.
9. Heard "MCP" in a meeting and just nodded? Same.
10. The AI buzzword card for your next stand-up.

**Top 2 (after the reviewer's pairwise ranking 1 ≈ 9 > 7 > 3 > 8 > 2 > 4 > 5 > 6 > 10): #1 and #9.** Kept #1 as the cover headline (game frame + promise of a win; the card on the photo shows the game at a glance). #9 now rides on the cover as a yellow sticky note on the card ("Heard “MCP” and just nodded? Same.", round 2), so the cover both names the game and points at the viewer. Subline (round 2 wording): "8 buzzwords decoded, from Gartner to Karpathy, plus the one question that calls each bluff." #2 is the strongest fact but spoils the s3 twist.

## Build
```
cd carousels
python3 ai-words-part3/bingo_v2.py          # writes v2/slide-N.html, renders v2/bingo-slide-N.png + contact.png + strip.png, runs gates
NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-words-part3/v2 12
NODE_PATH=diffusion/node_modules node tools/lint.cjs ai-words-part3/v2 12
NODE_PATH=diffusion/node_modules node kit/beforeafter.cjs /private/tmp/claude-501/s/263299560038/scratchpad/ai-words-part3-before aiwords3 ai-words-part3/v2 bingo ai-words-part3/before-after-v2.jpg "<before>" "<after>"
```
Photos: `~/Projects/ai-signal/series/carousels/photos/ai-words-part3/` (outside the repo; CREDITS.md written by hand because Commons API answered 429 on every query on 4 Dec; found via Openverse, licences checked on each source page).

## Slide table
| # | Role | Counted words | Honest visual % | Photo |
|---|------|---------------|-----------------|-------|
| 1 | Cover (hook + card + sticky note) | 25/30 | 50.1 | 01-seminar (CC0) |
| 2 | Square 1: agentic | 30/30 | 51.4 | 02-dabbawala (CC BY 2.0, cropped below the face) |
| 3 | Plot twist: agent washing | 24/30 | 54.2 | 03-dhobi-ghat (CC BY 2.0) |
| 4 | Square 2: AGI | 30/30 | 50.6 | 04-goalpost (CC BY 2.0) |
| 5 | Square 3: MCP | 30/30 | 51.3 | 05-usb-c (CC BY 2.0) |
| 6 | Square 4: GPU | 30/30 | 50.7 | 06-gpu (CC BY 2.0) |
| 7 | Square 5: open weights | 29/30 | 51.7 | 07-pickle (CC0, zoomed past a white fleck that read as mould) |
| 8 | Square 6: reasoning model | 30/30 | 51.3 | 08-rough-work (CC BY 2.0) |
| 9 | Square 7: benchmark | 26/30 | 51.2 | 09-exam-hall (CC BY 2.0; author's date stamp cropped, its text kept in the credit) |
| 10 | Square 8: vibe coding | 28/30 | 50.7 | 10-code (CC BY 2.0) |
| 11 | Save slide: bingo card | 0 (screenshot-exempt) | exempt | — |
| 12 | Closer | 38/45 | 53.4 | 12-chai (CC0) |

Honest visual = photo area minus text cards, bubbles, chrome and ≥70%-dark gradient rows (script: scratchpad/bingo/honest.cjs). 

Gate notes: the s10 "COLLINS WORD OF THE YEAR 2025" badge is drawn without `data-stamp` (measure models stamps as circles; a wide two-line badge fails that model), so its clearance was checked by eye. Lint + measure: ALL PASS.

## Fact table (full rows with snippets in facts.yaml)
| Slide | Claim | Source |
|---|---|---|
| 2 | 33% of enterprise software apps will include agentic AI by 2028 (forecast; credit line says "for enterprise software") | Gartner, 25 Jun 2025, via Staffing Industry Analysts |
| 2, 11 | Agents act (direct their own tool use) | Anthropic, "Building effective agents", Dec 2024 |
| 3 | ~130 of thousands of agentic AI vendors are real; "agent washing" = rebranding chatbots/assistants | Gartner via SIA; SD Times; CIO Dive |
| 4 | DeepMind researchers compared nine AGI definitions (2023); OpenAI's definition quote | Morris et al., arXiv 2311.02462; OpenAI Charter |
| 5 | "a USB-C port for AI applications" | modelcontextprotocol.io |
| 5 | Zerodha Kite MCP: AI sees your portfolio, mostly read-only (GTT orders are the exception) | zerodha.com/products/mcp; Z-Connect 20 May 2025 |
| 6 | GPU does thousands of operations at once | NVIDIA blog, 2009 |
| 6 | 38,000+ GPUs onboarded by IndiaAI Mission | MeitY, 25 Mar 2026, via TelecomTalk |
| 7 | Open weights ≠ open training data | OSI FAQ; Schneier, Nov 2024 |
| 7 | IIT Madras's AI4Bharat shares IndicTrans2's weights and training data (BPCC) | AI4Bharat IndicTrans2 GitHub README; ai4bharat.iitm.ac.in |
| 8 | o1 trained to "spend more time thinking" | OpenAI, 12 Sep 2024 |
| 9 | JEEBench: 515 JEE Advanced problems; GPT-4 (best tested, 2023) <40% | Arora, Singh & Mausam, EMNLP 2023 |
| 10 | Karpathy coined vibe coding; "forget that the code even exists" | Karpathy on X, 2 Feb 2025 |
| 10 | Collins Word of the Year 2025 | Collins, 6 Nov 2025, via Euronews |

**Simplifications (logged on purpose):** "small sums" for GPU "operations"; "you don't review it" for Karpathy's "forget that the code even exists"; "apps" for "enterprise software applications" (s2 bubble); jar/recipe, tiffin delivery and dhobi-ghat "washing" are analogies or puns, not evidence. Speech bubbles are illustrative meeting lines, so no quote marks; only s2's bubble carries a number, and it is credited on the slide.

## Alt text
1. Dark cover: "Your next meeting is AI bingo. Here’s how to win. 8 buzzwords decoded, from Gartner to Karpathy, plus the one question that calls each bluff." A yellow sticky note on the card: Heard MCP and just nodded? Same. Below, an empty seminar room with a tilted bingo card: agentic, AGI, MCP, GPU, free, open weights, reasoning model, benchmark, vibe coding; agentic and MCP circled.
2. A Mumbai dabbawala’s bicycle loaded with steel tiffins. Speech bubble: by 2028, 33% of apps go agentic (Gartner forecast for enterprise software). Headline: agentic AI acts, not just talks; a chatbot tells you the route, an agent delivers the tiffin. Ask back: which step runs with no human?
3. Red plot-twist slide: "Thousands of vendors sell agentic AI. Gartner estimates about 130 are real. Many are old chatbots and assistants, relabelled. Gartner calls it agent washing," with an AGENT WASHING stamp, above colourful clothes drying at Dhobi Ghat, Mumbai.
4. Split slide. Left: speech bubble "AGI is two years away"; headline: AGI has no single definition; Google DeepMind researchers compared nine in 2023; OpenAI’s says AI that can outperform humans at most economically valuable work. Ask back: whose definition? Right: a tall crop of a football goal post on an empty field.
5. Headline: MCP is "a USB-C port for AI applications", as its official docs describe it. Speech bubble: just plug it in with MCP. Photo: a USB-C cable beside a laptop’s USB-C port. In India: Zerodha’s Kite MCP lets AI see your portfolio, mostly read-only. Ask back: can it only read, or also act?
6. Dark slide: a graphics card on a desk. Speech bubble: we need more GPUs. Big number: 38,000+ GPUs onboarded by India’s IndiaAI Mission for startups and academia. Headline: a GPU is a chip doing thousands of small sums at once. Ask back: building AI, or running it?
7. Left: a tall photo of a glass jar of cut raw mango from a Kerala kitchen. Right: speech bubble "It’s open!"; headline: open weights, the jar, not always the recipe; jar is the model, recipe is the data. In India: IIT Madras’s AI4Bharat shares its IndicTrans2 translator, both the weights and the training data. Ask back: is the data open too?
8. Headline: a reasoning model does rough work before answering; OpenAI trained o1 (2024) to spend more time thinking before it responds. Speech bubble: use the reasoning model. Ask back: does this need thinking, or speed? Below, a photo of handwritten maths working with a pen.
9. Dark slide: an empty exam hall with rows of desks. Speech bubble: it tops every benchmark. Score card: JEEBench, under 40%, GPT-4, 2023. Headline: a benchmark is the same exam, every AI; JEEBench gave models 515 JEE Advanced problems. Ask back: which test? Seen the questions before?
10. Headline: vibe coding, AI writes the code, you don’t review it. Speech bubble: I vibe coded it last night. Photo: code on a laptop screen. Quote from Andrej Karpathy, who coined it: "forget that the code even exists." Stamp: Collins Word of the Year 2025. Ask back: who read the code before launch?
11. The save slide: a printable AI meeting bingo card, 3 by 3, each square with an empty tick box, the word, its plain meaning and the question to ask back: agentic, AGI, MCP, GPU, a free square, open weights, reasoning model, benchmark, vibe coding. Three in a row is bingo.
12. Closing slide: a tall photo of a glass of cutting chai on the right. Left: "Meeting over. Chai? You don’t win bingo by hearing the words. You win by asking back." Send this to the colleague who says agentic in every meeting, save the card for Monday, follow @thinksafari for more AI, decoded.

## Caption
AI buzzwords decoded for your next office or college meeting: agentic AI, AGI, MCP, GPU, open weights, reasoning models, benchmarks and vibe coding, in plain words, with one question to ask back for each.

Save the bingo card (slide 11) for Monday. Send it to the colleague who says "agentic" in every meeting.

Sources:
• Agentic AI forecast for enterprise software, ~130 real vendors, "agent washing": Gartner, 25 Jun 2025 (via Staffing Industry Analysts, SD Times, CIO Dive)
• What an agent is: Anthropic, "Building effective agents", Dec 2024
• AGI definitions: Morris et al. (Google DeepMind), "Levels of AGI", 2023; OpenAI Charter
• MCP "a USB-C port for AI applications": modelcontextprotocol.io
• Zerodha Kite MCP, read-only except for GTT orders: zerodha.com/products/mcp (May 2025)
• GPUs: NVIDIA blog (2009); IndiaAI Mission 38,000+ GPUs: MeitY, Mar 2026, via TelecomTalk
• Open weights vs open data: Open Source Initiative FAQ; Bruce Schneier, Nov 2024. IndicTrans2 weights and data: AI4Bharat (IIT Madras), github.com/AI4Bharat/IndicTrans2
• o1 "spend more time thinking": OpenAI, Sep 2024
• JEEBench: Arora, Singh & Mausam (IIT Delhi), EMNLP 2023. The <40% is GPT-4's score in 2023, the best model they tested then.
• Vibe coding: Andrej Karpathy on X, Feb 2025; Collins Word of the Year 2025
Speech bubbles are example meeting lines, not quotes.

Photos (cropped): A seminar room, before the meeting · Nilo Velez (WordPress Photo Directory) · CC0 · A Mumbai dabbawala’s bike, 2007 · Joe Zachs · CC BY 2.0 · Dhobi Ghat, Mumbai, 2009 · Christian Haugen · CC BY 2.0 · The goalposts keep moving · theodoritsis · CC BY 2.0 · A USB-C cable and port · Maurizio Pesce · CC BY 2.0 · A desktop graphics card (GPU) · Sean MacEntee · CC BY 2.0 · Raw mango in a jar, Kerala · Bigul Malayi (WordPress Photo Directory) · CC0 · Rough work on paper · Marco (marco_1186) · CC BY 2.0 · An empty exam hall, 2010 · boon chuan low (Z17R0) · CC BY 2.0 · Code on a laptop screen · markus119 · CC BY 2.0 · Cutting chai · Amit Kumar Singh (WordPress Photo Directory) · CC0

#AIexplained #AgenticAI #TechCareers #LearnAI #ThinkSafari

## First comment
Which word did you hear most this week? Reply with one word.

## Instagram in-app music
Pick: **"Married Life" – Michael Giacchino** (Up soundtrack; light, playful piano/strings, no vocals; office-comedy warmth without going silly).
Fallbacks: **"A Town with an Ocean View" – Joe Hisaishi** (bright instrumental, no vocals); **"Merry-Go-Round of Life" – Joe Hisaishi** (waltz, instrumental).
Checked against carousels.json ig_music and every NOTES-v2/v3 pick on disk (Kiss the Rain, Mariage d'Amour, Arrival of the Birds, Clair de Lune, Una Mattina, Experience, Time, Saman, Comptine, Nuvole Bianche, Gymnopédie No. 1/No. 3, Arabesque No. 1, The Entertainer). Confirm the track is in the account's in-app library before posting.

## Photo search log
Commons API answered 429 on every query (4 Dec) → Openverse search, licences confirmed on each Flickr / WordPress Photo Directory / Commons source page. Privacy: the dabbawala photo is cropped below the man's face; the exam hall and seminar room are empty. Exam-hall photo carries the author's date stamp "Z17R0 16th AUGUST 2010" bottom-left (a handle + date, not a © notice); it is cropped by zoom and its content is kept in the credit line ("boon chuan low (Z17R0)", "2010") to respect CC BY 2.0 attribution.

## Review log
**Round 1 (fresh attention-agent, full review; loaded 142 checks from FEEDBACK.md).** Stop 7 · Swipe 7 · Save 8 · Share 7 · Follow 6 · Design 8. Blind learning gate: MATCH ("plain one-line meanings for 8 meeting buzzwords, each with one question to ask back; most 'agentic AI' vendors are relabelled chatbots"). Verdict FIX FIRST (no REDO: Stop not <7).
Fixed:
- P0-1 s9 score card read as "AI still fails JEE": label now "GPT-4, 2023"; headline "Benchmark: the same exam, every AI." (no unsourced "newer scores" line added).
- P0-2 s2 bubble credit now "Gartner forecast for enterprise software, Jun 2025".
- P0-3 s5 "Read-only." → "Mostly read-only." (GTT exception); source line adds "Zerodha, May 2025".
- P0-4 s9 watermark: it is the author's handle + date, not a © notice; handle and year kept in the credit (photo log).
- P1-1 cover subline names Gartner, OpenAI and Karpathy.
- P1-2 cover card words on one line each (title case, 22px), "Reasoning model" matches s11.
- P2: s3 gets the progress strip ("after square 1"); s4 credit "The goalposts keep moving" + strip on a paper pill; s6 ask "Building AI, or running it?" (no unexplained "training"), credit "A desktop graphics card (GPU)"; s7 Sarvam line names both models + source line, photo re-cropped past the white fleck; s12 closer no longer promises a specific next deck; NOTES dangling "open question" removed.
Not changed: s4 column length (30/30 words, kept the DeepMind + OpenAI pair because it is the evidence for "no single definition").

**Round 2 (same reviewer, verify only).** All 10 round-1 fixes verified; no new P0. Stop 7 · Save 8 · Share 7; FIX FIRST.
- New P1 (cover): "sourced from Gartner, OpenAI and Karpathy" overclaimed (other sources too) → subline now "8 buzzwords decoded, from Gartner to Karpathy, plus the one question that calls each bluff."
- Stop lever: hook #9 added as a yellow sticky note on the cover card ("Heard “MCP” and just nodded? Same.", Kalam 28px, art label). Card shrunk slightly so honest visual stays ≥50% (50.1%).
- P2: s5 "Zerodha, May 2025" moved into the IN INDIA card.
- Orchestrator note: the ai-words deck (posts Tue 5 Jan) already features Sarvam 105B, so s7's India example is now IIT Madras's AI4Bharat IndicTrans2 (weights and training data both open; sourced). Closer stays "Follow @thinksafari for more AI, decoded." No frame clash (ai-words uses a Hindi-question-through-ChatGPT frame).

## P2 backlog
- s4: the text column is dense (30 words); a shorter OpenAI quote would help if a cleaner phrasing can stay verbatim.
- s3: progress strip shows square 1 as the active box during the twist; a separate "twist" marker would be clearer.

## Round 3 (final, 4 Dec 2026): SHIP
Stop 8 · Save 8 · Share 7; no P0/P1; lint + measure ALL PASS. Verified: cover subline (P1 closed), hook #9 sticky, s5 Zerodha source inside the IN INDIA card, s7 AI4Bharat IndicTrans2 (weights and data).
Applied after SHIP (orchestrator): the reviewer's one P2. The sticky note is message text, so it counts toward the 30 words; subline trimmed to "8 buzzwords, from Gartner to Karpathy, plus one question that calls each bluff." (cover = 30 counted words incl. the sticky).

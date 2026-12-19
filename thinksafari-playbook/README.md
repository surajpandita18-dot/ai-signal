# ThinkSafari reel playbook: how we make reels and Shorts (as of 19 Dec 2026)

This is everything the ig-studio session has learned about making @thinksafari reels: topics, script, look, sound, honesty, QC, speed and posting. It is written for the other sessions (the story lane and the AI lane) so they can update their own repo rules. Example frames are in `img/` next to this file.

How to use it: copy the rules you don't have yet into your own rules file, keep the rule IDs (R1, D3, C4...) so all lanes speak the same language, and end every reel's report with a table of which rule IDs you used and at what second.

---

## 0. The goal and the taste

- Goal: 1M YouTube subscribers and 1M Instagram followers by the end of 2027. Every metric should go up.
- Taste: curious, intellectual, told cinematically. "Ordinary on the surface. A universe underneath."
- Mix: 60 to 70% AI (teach, case study, company, founders, money, geopolitics, jobs, policy, India, the truth behind the marketing), 30 to 40% other fields, mixing 2 or 3 at a time (history + AI, film + science, psychology + tech).
- Never: gossip, clickbait that the reel doesn't pay off, AI-looking slop, invented facts.

## 1. Topics: what to make

| Rule | What it means |
|---|---|
| Proven first, then experiment | About 80% of reels remake the delivery of the most viral reel in our taste on that idea. About 20% try one new thing. |
| T1 Formats, not niches | Find a format many people watch and few make. |
| T2 Proof = outlier | A small account with a huge view count proves the format, not the audience. |
| T3 Three ways to win | Make the best version, import a format proven elsewhere, or scale it. |
| T4 Move fast | Post while the topic is still talked about (r20 went out 15 days after Anthropic's paper). |
| T5 Feel new | The topic doesn't need to be exciting. It needs to feel new: a fact most viewers haven't heard. |
| Open on a name + number | Our numbers: openers with a named person, company or event plus a number or date beat abstract openers (about 1,100+ views vs about 130). |
| Find the yogurt | The FOUNDED yogurt reel (33.6k likes) beat the same account's Higgsfield reel (6.8k) because it had a tiny absurd cause ("it started with a stolen yogurt"). A big number alone is not a hook. |
| Story reels need a follow reason | Story reels get reach but almost no follows. Add a series tag ("AI FAILS #3"), a part 2, or a free sheet in the bio. |
| Teaching reels bring follows | The classic black line-art explainer gave 31 of our first 46 follows. Keep teaching at about half of AI posts. |

## 2. Script: the master checklist

Every plan and every final report uses these IDs. The full list with sources is in `series/ig-studio/LEARNINGS.md`.

**Hook (first 10 seconds)**
- **R1** The hook opens a question in 1 to 3 s, and it is said, shown and written at the same time.
- **R2** Copy a proven viral hook format; don't invent one.
- **H1** Myth flip: say what the viewer assumes, then "but it goes deeper".
- **H5** The 10-second rocket: (1) challenge a belief, (2) prove it with a number or receipt, (3) open a new gap before any answer.
- **D1** Never answer the hook straight away. Put a delay beat between the hook and the first answer.

**Middle**
- **R3** Re-hook every few seconds (a new question, number, twist or "but"). No gap longer than about 6 s.
- **D5** Attention runs out about every 25 s. Put a re-hook sentence ("Unless...", "But here's what...") before each 25 s runs out.
- **D2** Around the middle, remind viewers what they are still waiting for.
- **H2** Escalation ladder: each beat is bigger than the last (person, company, market, government).
- **H4** No run of stats longer than about 6 s without a "but", "why" or "then".
- **N1 to N4** New reveal, contrast against what they believe, a clock or a cost, and one real named source on screen.
- **S1 to S4** Stakes, the big question, the head fake (a real detail that flips expectations), and the re-hook loop.

**End**
- **R5** The payoff answers the exact hook question, in the last 10 s.
- **D3** End the second the payoff lands. No summary, no outro.
- **H3** End on a one-line verdict people will argue with.
- **A1** A comment-keyword CTA on screen at the payoff ("Comment YES or NO", "Maker or machine?"). A keyword CTA got 455 comments on a 2.3k-like reel.
- **S4** The last line loops back to the hook.

**Voice**
- Open-source voice: Kokoro `am_michael` at about 1.2x speed with tight pauses (0.95x is too slow). It should sound natural, not like AI slop.
- Always disclose: "AI voice (Kokoro, open source)" in the caption. In r19 we turned the disclosure into a story beat: "Even this voice is a machine. Every old painting you just saw was made by hand." It became the strongest honest moment in the reel.
- Remakes: copy the ref's sentence shapes beat for beat, then fact-check every line (see section 5).

## 3. Look: how we make it aesthetic

### 3a. The cover is frame 0

- **C4** IG uses frame 0 when no cover is set, so frame 0 must be the finished cover. It is held about 1 s with the voice already running under it, then dissolves. Never a 1-frame flash. Check it with `ffmpeg -i out.mp4 -frames:v 1 f0.jpg`.
- **C1** The cover is the hook: the open question is written on it.
- **C2** The huge number or stake is the biggest type; the tiny cause sits right under it.
- **C3** Professional, not meme: one strong image (a face, a painting, a symbol), at most 2 typefaces, one accent colour on the key word. No red marker rings, no stickers, no split stock-photo mashups. Test: would it pass as a Netflix doc poster?
- **C5** Key text stays inside the 3:4 grid crop (y 240 to 1680 on a 1080x1920 frame) and above y 1500, where the IG UI sits.
- **C6** Pick the cover from 2 or 3 options with a blind panel, judged in the feed and in the grid crop.

Examples: `img/r19-01-cover-frame0.jpg` (Dürer self-portrait, gold serif "RENAISSANCE") and `img/r20-01-cover-frame0.jpg` (red orb, "THIS AI SWITCHED TO A SECRET LANGUAGE", "TRUE · ANTHROPIC, DEC 2026" pill).

### 3b. Motion and pace

- **K1** Something lands or moves every 0.7 s or less (a word, a box, a highlight, a zoom), even inside a long shot. Cut count alone is not pace.
- **E1 to E3** Cut on a beat, speed the cuts up into the climax, let the payoff breathe.
- The automatic check fails a reel for black frames or any static stretch over 2 s. Fix those before any human review.
- Art sections may breathe slower than the ref (r19's Sistine section works at 1 to 2 s per shot), but number cards and lists may not.

### 3c. Type and captions

- **K2** Kinetic sentences: words land one by one; the key word gets a different font, colour or size.
- Captions: bold sans, at most 2 words at a time, on a soft dark plate (about 50% black, feathered edges), so they read on any picture. Thin white text on a busy painting failed QC.
- Big keyword pops: serif italic in gold/amber for the idea word ("renaissance", "four years"), condensed black caps for quotes ("THEY SHOULD NOT SEE IT.").
- Phone legibility: labels and name chips at least 40 to 46 px on a 960-wide canvas; figure captions at least 52 px. Anything smaller is "can't read" in QC.
- **K5** A section title bar on top that names the current chapter helps long explainers.
- Safe zone (960-wide canvas): keep text left of x 888 and above y 1248.

### 3d. Pictures

- **Real over generated.** In the cinematic and remake lanes we use real photos, real public-domain paintings and official footage. No AI art there. Story lanes may use AI illustrations with a disclosure.
- **Picture must match the word.** When the voice says "cry", show a crying face (r19 uses Isenbrant's mourning Virgin, `img/r19-05-painting-matches-word.jpg`). When it says "the next generation", show people, not a locust print. QC catches every mismatch.
- **Don't repeat a picture more than 2 or 3 times.** r20's orb-in-a-box shot in about 55% of frames was its main remaining weakness.
- **One symbol system.** r20: gold orb = the model is honest, red orb = it is hiding. Keep the code consistent (QC flagged the orb turning gold under a hiding quote).
- **Make modern things fit an art world.** r19 shows the modern world as 16th-century woodcut prints made by our own code from stock photos, presented whole on a paper page with a "Fig. I. The Server Hall, 2026" label (`img/r19-03-modern-as-woodcut-print.jpg`). Bold settings beat fine halftone, which looked like a photocopy.
- **Colour turn at the story turn.** r19 stays in sepia and print until Michelangelo, then the Sistine ceiling arrives in full colour (`img/r19-04-colour-turn-ceiling.jpg`). **K4** Each act gets its own colour world.
- **Never leave the payoff shot dark or the frame empty.** Two of our worst QC notes: the turn shot was dimmed to mud, and number cards sat on blank paper. Put numbers over a full-bleed picture.
- **The ending is an image too.** r19 ends on a real gallery wall with an empty gold frame and "YOU?" (`img/r19-06-ending-question.jpg`).

### 3e. Receipts (for AI and news reels)

- **K3 / N4** Show the real document, figure or headline on screen, highlighted as the voice reads it, plus a source chip on every beat ("SOURCE: ANTHROPIC, 9 DEC 2026").
- Crop tight so the receipt is readable on a phone: one sentence or one chart region, not the whole page (`img/r20-04-real-receipt-crop.jpg`, `img/r20-05-chart-crop-and-number.jpg`).
- Put the model's or person's own words full screen at the key moment (`img/r20-02-model-quote-full-screen.jpg`, `img/r20-06-punchline-quote.jpg`).
- Make the gibberish or the key text type on as the voice says that word (`img/r20-03-gibberish-types-on-the-word.jpg`).

## 4. Sound

- Loudness: -14 LUFS, true peak about -1.4 dBTP.
- Music sits 15 to 18 dB under the voice. At 20+ dB under, QC says the music "will barely be heard", so the swell and ending are lost.
- Change the music at the story turn (r19: from an ambient track with no drums to strings at Michelangelo). To raise one section, split it into two sections of the same file with an offset.
- For the key line, cut the music and hit a low boom (r20: "Partly, from us."). The stop before a reveal is the most used move in good edits.
- SFX: a few, on reveals, typing and stamps. Most cuts get no sound.
- Epidemic music only in our own renders. Never put it in a public repo.

## 5. Honesty rules (blockers in QC)

- Fact-check every line with a separate fact-checker agent. Remakes copy the ref's mistakes: r19's ref had the Petrarch timeline wrong, and r11's ref had 3 false lines.
- **Never splice a receipt.** r20's first receipt crop joined two separate sentences into one Anthropic never printed. It looked "real" and was false. Crop one true sentence, or show `[...]` where text is cut.
- If an on-screen example isn't from the source, label it "ILLUSTRATION".
- Hedge where the source hedges: "partly", "some of this", "contributes", "a partial fix". QC flagged "a lot of this" because the source says training data is "not the only cause".
- Prefer the source's own wording for the verdict line ("ends up in what the next AI learns from", not "teaches the next AI").
- Credit every CC BY / CC BY-SA photo by name and licence in the caption. Log each asset with its source and licence in `assets/SOURCE.tsv`.
- Disclose code-made art ("woodcut-style prints made with our own code, no AI art") and the AI voice.
- Official film stills are OK; official clips and film score need Suraj's OK first.

## 6. QC: how we check

- **The checker is never the maker.** A fresh agent that did not build the reel judges it cold.
- The judge samples frames (every 0.5 s for the first 4 s, then every 1.5 to 2 s), reads the SRT, the fact-check file and the audio report, and compares against the ref's contact sheet.
- Score 1 to 10: hook, retention (where people would swipe), story/payoff, visual design, legibility on a phone, picture-to-word match, pace vs the ref, ending/CTA, cover, honesty, sound, plus "match % to the ref".
- **PASS = overall 8 or more and no blocker.** Otherwise FIX, with the top 5 fixes ranked by impact, each with a timestamp.
- Automatic checks before the human-style QC:
  - attention check: black frames, static over 2 s, cuts per minute, loudness
  - layout check: text outside the safe zone, text overlapping text
  - music level under the voice, per line
  - frame 0 = cover
- After every fix round, spot-check the changed frames yourself before sending to QC again. One "brightness" fix in r19 actually made the ceiling black: the `dim` setting is a black overlay, so higher means darker.
- Our QC trajectory, for calibration: r19 went 6.5 → 7.4 → 7.6 → 7.8, and r20 went 6.5 → 7.3 → 7.8. The same problems came back every time. Check these in the plan so round 1 is already near 8:
  1. Empty or blank frames, and long holds on one picture
  2. The same picture shown 3+ times
  3. A picture that doesn't match the word being said
  4. Labels and chips too small to read
  5. Payoff shot too dark
  6. Music too far under the voice in the second half
  7. Text overlapping other text or box edges
  8. Receipt crops that are too wide, or not verbatim
  9. A missing licence credit in the caption

## 7. Speed: how to make it faster

- **Plan first, self-approve at 8+.** Grade the plan on a lever table (hook, look, pace, voice, sound) with a judge; build once all levers score 8 or more.
- **Run independent work in parallel:** teardown, fact-check and asset search at the same time. Renders, voice and cut-outs one at a time (one heavy job on the Mac).
- **Draft renders take about 10 to 20 s.** Build a draft, make a 1 fps contact sheet, fix, then do one full render (about 2 to 4 min).
- **Reuse:** a remake library (people, stock, shows, SFX, looks) so nothing is downloaded twice; templates from the last good reel (r11's gen.py for fast docs, r13's grade and music settings).
- **Tools that save the most:** automatic cut detection, a voice word-lock tool, SHOTMAP-driven timelines (only special shots written by hand), parallel QC.
- Realistic time: a heavy remake took about 3 h at first. The target is about 75 min heavy and about 45 min normal. r19 and r20 each needed 3 to 4 QC rounds of about 20 to 30 min. Most of that time went on the repeat problems in section 6, so fix those in the plan.

## 8. Posting

- **Max 1 post a day, at 6:00 PM IST (12:30 UTC)**, so each post gets its own reach. Before scheduling, list the posts for those dates with `vidiq_social_post_list` and pick a free day. vidIQ warns "too_close" when a day is crowded.
- Every IG reel also goes to YouTube Shorts at the same time (title ends with `#shorts`, privacy public with a publish time). The free vidIQ plan allows 3 YouTube uploads a day.
- The IG upload copy must be under 100 MB (re-encode at about 75 MB).
- A reel is "scheduled" only after `vidiq_social_post_status` or the post list confirms it.
- Reels Suraj asks for himself are shown to him first and scheduled only on his OK. Other reels that fully pass QC can be scheduled without asking.
- The caption carries: the hook line, 2 or 3 lines of story, a comment question, notes with sources and caveats, credits, the AI-voice line, hashtags.

## 9. References worth studying (all linked in LEARNINGS.md)

| Ref | What to take from it |
|---|---|
| FOUNDED, the stolen yogurt (33.6k likes) | Huge number + tiny absurd cause; re-hook every 4 to 6 s; payoff loops to the hook |
| FOUNDED, Higgsfield (6.8k likes) | What NOT to do: big number, no question, 35 s of stats |
| Prasoon Pandey, Jensen (130k likes in a day) | Myth flip, escalation ladder, receipts, colour acts, verdict ending; pace without many cuts |
| Kallaway, Hourglass Effect | Re-hook before 25 s; dark stage with glowing UI; section title bar; keyword CTA |
| Viewcci, "Your hook isn't the problem" | Delay the answer; end the second the payoff lands |
| pari.hooks, 367 hooks | The 10-second 3-stage rocket |
| Rabin, Eisenstein metronome | Cut on a beat; speed up into the climax |
| @creatorcamp, renaissance (1.07M likes) | The ref for r19: thesis hook, history parallel, "what part will you play?" |
| @atareh, Gaberil (86.8k likes) | The ref for r20: a model's own words as the hook, numbered list of examples |

## 10. For the two other lanes

**Story lane (live stories, true stories):**
- Find the yogurt: the tiny cause behind the big outcome.
- Stakes + big question + head fake + re-hook (S1 to S4). A hero to root for, something at risk, a clock.
- Pictures must match the words; real photos and paintings first. AI illustrations are OK in this lane with a disclosure, but keep one consistent style per reel.
- Give a follow reason every time (series tag, part 2).

**AI lane:**
- Receipts on screen: the real paper, figure, headline or model output, cropped tight and verbatim, with a source chip on every beat.
- Hedge exactly as the source hedges. Label illustrations.
- One symbol system for the abstract thing (r20's gold/red orb), but don't let it take more than about a third of the frames; break it up with props (charts, cards, a stamp, a counter).
- Teaching reels: the classic black line-art look is our best follow-getter.

---

## Example frames (`img/`)

| File | Shows |
|---|---|
| `r19-01-cover-frame0.jpg` | Cover as frame 0: one painting, gold serif keyword, 2 typefaces |
| `r19-02-gold-keyword-on-painting.jpg` | Idea word in gold serif italic over a real painting |
| `r19-03-modern-as-woodcut-print.jpg` | Modern photo turned into a woodcut print on a paper page with a Fig. label; caption on a soft plate |
| `r19-04-colour-turn-ceiling.jpg` | The colour turn at the story turn (Sistine ceiling) |
| `r19-05-painting-matches-word.jpg` | Picture matches the word ("cry" → mourning Virgin) |
| `r19-06-ending-question.jpg` | Ending image + comment question |
| `r20-01-cover-frame0.jpg` | Cover as frame 0: symbol + bold caps + TRUE source pill |
| `r20-02-model-quote-full-screen.jpg` | The model's own words full screen at 1.5 s |
| `r20-03-gibberish-types-on-the-word.jpg` | Text typing on exactly as the voice says it |
| `r20-04-real-receipt-crop.jpg` | A verbatim receipt crop (could be bigger) |
| `r20-05-chart-crop-and-number.jpg` | Chart cropped to the bars that matter + counting number |
| `r20-06-punchline-quote.jpg` | Punchline quote full screen |

### Image credits
Frames are from our own reels r19 and r20. Paintings are public domain (Dürer, Raphael, Michelangelo, Adriaen Isenbrant via The Met, CC0). Sistine ceiling photo: Antoine Taveneaux, CC BY-SA 3.0. Gallery photo: Krzysztof Popławski / SOULinPIX, CC BY 4.0. The woodcut print is made with our own code from a Pexels stock photo. Anthropic figure crops are from Anthropic's 9 Dec 2026 post, shown as quoted sources.

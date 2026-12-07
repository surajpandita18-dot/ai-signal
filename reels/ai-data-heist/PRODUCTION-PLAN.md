# The AI Data Heist: production plan (visuals, edit, music)

Scored against stages 7–9 of [video-scoring.md](../../video-scoring.md). Scene-level timings get locked to the real recording once the audio arrives.

---

## 1. Visual style: "Evidence Room" (editorial documentary)

The blueprint house style says "explainer". This video is an investigation, so it gets its own look, close to Fern and newsroom documentaries, with the brand blue kept as the accent.

| Element | Spec |
|---|---|
| Background | Near-black #0E0F12, slow-moving film grain 3–4%, soft vignette |
| Paper | Off-white #EDE8DD documents, court orders, book pages, with a soft shadow and slight rotation (±1.5°) |
| Accent | Brand blue #2F62E9 for "data flowing", red #E5484D for redaction bars, stamps and "taken", highlighter yellow #F5D547 at 70% only on quoted lines |
| Type | Chapter titles: Instrument Serif (editorial). Body and numbers: Inter Bold. Sources, dates, case numbers: JetBrains Mono, small, bottom-left, always on when a claim is on screen |
| Camera | Every still moves: slow push-in (3–5% over the shot), parallax on layered paper, never static more than 4 s |
| Recreations | Headlines and documents are re-typeset by us with the source line ("The Atlantic, Sept 2023"), never screenshots of other creators' videos. Real company logos only small, as editorial reference |
| Never | Hooded hackers, binary rain, AI-generated photos of real people, Lapine's medical photos (blurred placeholder only) |

**Recurring motifs** (they tie 10 minutes together):
1. **The search bar.** Opens the video, returns in Ch 3 ("your name"), closes the video. A full-circle callback.
2. **The counter.** A small mono counter, top-right, that keeps adding what's been scraped as the story goes on: pages → images → books → videos. It freezes red at the court ruling.
3. **The door.** A drawn door appears in the cold open (open), returns at "you didn't put up a sign" (still open), and closes on the last frame.

**Chapter cards:** black, chapter number in mono ("CHAPTER 02"), title in Instrument Serif 120 px, one red underline drawn left to right, 2.5 s total.

---

## 2. Edit & transitions

| Where | Transition | Why |
|---|---|---|
| Every chapter | Hard cut to black → 0.4 s silence → low hit → chapter card → new music | Signals a new act; the silence resets attention |
| Cold open → protagonist | Match cut: the cold-open search bar becomes Have I Been Trained's search bar | Same object, new meaning |
| Inside scenes | J-cuts: the next line starts 0.3–0.5 s before its visual | Keeps momentum without "slideshow" feel |
| "Problem one / two / three" | Whip-pan between three panels on one board + a counter "1/3" | Gives the list a shape the viewer can track |
| Re-hooks ("Read that again", "Here's the twist", "Okay. Let's talk about you.") | Freeze + desaturate + 110% punch-in, music cuts out | Pattern interrupt on exactly the lines that ask for attention |
| Quote cards | Typewriter reveal, highlighter sweeps the key words, soft paper SFX | Evidence feel |
| Big numbers | Counter rolls, then holds 1 s in silence | Lets the number land |
| Last line | Hard cut to black, no music | The ending lands in silence |

Banned: default wipes, spin zooms, glitch transitions, any transition that doesn't mean something.

**Pace curve:** fast (cold open, 2–3 s per shot) → slow (Lapine, 5–7 s, held frames) → building (Ch 1, 3–4 s) → tense (Ch 2, 3 s) → personal (Ch 3, 4 s) → heavy (Ch 4, 5–6 s) → slow then silence (ending).

---

## 3. Music & sound map

| Section | Emotion | Music brief | Silence / SFX |
|---|---|---|---|
| Cold open | Mystery, a heist | Low drone + slow muted pulse, 70–80 bpm, no melody | Typing clicks; one sub hit on "might be you" |
| Lapine | Intimate, unsettling | Sparse felt piano, lots of space | Music drops out for 1.5 s after "Only." |
| Ch 1 The Hunger | Curiosity → scale | Pulsing synth arpeggio that adds layers as numbers grow | Counter ticks |
| Ch 2 The Shadow Library | Heist, tension, dark humour | Plucked strings / low bass groove (heist feel, like Fern's) | Torrent progress-bar blips; paper cutter "chunk" on the scanning line (no cartoon SFX) |
| Ch 3 Your Turn | Personal, uneasy | Minimal ticking clock texture, warmer pad | Phone notification-like soft blip on each "Problem" |
| Ch 4 The Courtroom | Weight | Low strings, slow | No gavel (cliché); a paper stamp thud on the order; **full silence** on "You didn't put up a sign." |
| Ending | Resolve, with a sting | Warm pad resolves on "There's no undo button", then cut | Silence under the final two lines |

**Mix targets:** voice 18–22 dB above music while speaking, −14 LUFS integrated, true peak ≤ −1 dBTP, check on a phone speaker.

**Music source: Epidemic Sound (decided 1 Dec 2026).** Fern credits both Epidemic and Artlist; Epidemic is the better fit here because it has stems (so music can be thinned under the voice instead of only ducked) and a large SFX library in the same plan.

### Music shortlist brief (Suraj downloads, I place and mix)

Download **2 options per section**, as **WAV with stems** (Download → Stems), into `scripts/ai-data-heist/music/`. Name them `01-coldopen-a.wav`, `01-coldopen-b.wav`, etc. Filters on Epidemic: no vocals, and the mood/BPM below.

| # | Section | Search terms | Mood filter | BPM | Must have |
|---|---|---|---|---|---|
| 01 | Cold open | dark ambient pulse, investigation | Mysterious, Suspense | 70–85 | Slow build, no melody for the first 20 s |
| 02 | Lapine | sparse solo piano, melancholic | Sad, Dreamy | 60–75 | Lots of space between notes |
| 03 | Ch 1 The Hunger | documentary electronic, arpeggio build | Mysterious, Hopeful | 90–110 | Layers that add over time (for the growing numbers) |
| 04 | Ch 2 The Shadow Library | heist, pizzicato, sneaky bass groove | Sneaking, Quirky-dark | 95–110 | Playful-tense, like Fern's heist cues |
| 05 | Ch 3 Your Turn | minimal ticking, pulse, unease | Restless | 100–120 | Low intensity, a clock-like texture |
| 06 | Ch 4 The Courtroom | cinematic low strings, slow tension | Serious, Dark | 60–75 | Can drop to near-silence |
| 07 | Ending | warm ambient piano pad, resolve | Hopeful, Sentimental | 70–80 | Resolves cleanly (we cut before the last bar) |

**SFX (Epidemic SFX library):** rubber stamp on paper, paper guillotine cut, page turn, typewriter keys, soft UI blip, low sub hit / boom, wooden door creak + door close, paper slide. Download 2 of each into `music/sfx/`.

**Licence (GATE M5):** before publishing, connect the YouTube channel and the @thinksafari Instagram in Epidemic's account settings, so Content ID doesn't claim the video. Log every track name + Epidemic ID in this file.

---

## 4. Packaging (YouTube)

Search demand for "AI training data" phrases is very low (vidIQ: under 750 searches/month for every variant), so this video will live on **Browse and Suggested**, not search. That puts the weight on title + thumbnail, and on the consumer-object framing that works for the reference video and its outliers ("The iPhone conspiracy that turned out to be 100% true", 7.8× breakout; "The iPhone 18 Pro Scandal Is Worse Than You Think", 6.3×).

Titles and thumbnails: see SCORECARD.md (filled after the QC round).

### Chosen shortlist (picked 1 Dec 2026 from Epidemic metadata: genre, mood, BPM; not yet heard against the voice)

| # | Section | Pick A | Pick B |
|---|---|---|---|
| 01 | Cold open | Behind the Curtain · Blue Saga (75 BPM, ambient drone, suspense) | Shadowed · John B. Lund (90 BPM, mysterious) |
| 02 | Lapine | Life in Bits and Pieces · Rikard From (solo piano, sad) | Into the Night · Franz Gordon (dreamy, sad) |
| 03 | Ch 1 Hunger | Unseen · Elin Piel (118 BPM, ambient electronic, restless) | Mindscape · Lennon Hutton (108 BPM, electronic pulses) |
| 04 | Ch 2 Shadow Library | Hotel Lalo · Harry Edvino (125 BPM, dark jazz, sneaking) | Fraudulent Business · Marten Moses (also in Fern's music list) |
| 05 | Ch 3 Your Turn | Unfinished Stories · Lennon Hutton (65 BPM, ambient pulses) | Axon Terminal · Out To The World (120 BPM, dark, restless) |
| 06 | Ch 4 Courtroom | Unsettling Mystery · Hanna Ekström, Anna Dager (66 BPM, cinematic strings) | Remorse of a Murderer · Anna Dager, Hanna Ekström (60 BPM, dark) |
| 07 | Ending | A Soft Trace · Megan Wofford (55 BPM, ambient, sentimental) | Luxe · Johannes Bornlöf (62 BPM, elegant, hopeful) |

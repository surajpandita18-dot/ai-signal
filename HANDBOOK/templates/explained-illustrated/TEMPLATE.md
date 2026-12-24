# explained-illustrated: "<TITLE> EXPLAINED" illustrated recap series

**Source:** r29 DUNE EXPLAINED · 01. It remakes @oddarchive_101 "DUNE EXPLAINED" (Dg2-nkLKv9p, 31.7K likes, 224
comments, 174.9 s). Ours passed QA 8.4 and preflight with 0 FAIL, and the owner loved the look (21 Dec).
Use it for 2–3 min story recaps told as one continuous story, one illustration per line:
- **movies / books:** Dune parts, LOTR, Oppenheimer, Interstellar, Foundation
- **AI founder and company stories:** OpenAI's board weekend, how Nvidia bet on CUDA, DeepMind and AlphaGo
- **famous production bugs and outages:** CrowdStrike 2024, Knight Capital's $440M in 45 minutes, Ariane 5, Therac-25,
  the AWS S3 typo

Don't use it for list or number-heavy topics: those go to tier-board, money-ladder or deal-breakdown.

## Files
| File | What |
|---|---|
| `build.py` | the pipeline: prompts → overlays → voice → gen → cover → draft / full + IG encode |
| `STYLE.md` | the base style prompt block (between the STYLE markers) + genre add-ons + rules |
| `CHARACTERS.md` | how to write a consistent character sheet, the r29 drift lessons, real-person rules |
| `IMAGES.md` | the Canva full-res recipe (job → media id → design → 1620 px export), batching, image QA |
| `sample/` | Dune Part One port: `lines.json`, `characters.json`, `shots.json` (scene + chip + embers + camera) |

The sample was checked against r29 on the same word times (`--stage gen` on r29's `build/resolved.json`):
- all 63 framings, the camera moves, punch-ins, captions, music and every cue are identical;
- the only differences are chip file names and the frame-0 cover, which now uses the 3:4-safe layout.

## Steps and time per episode (realistic, Mac not busy)
| # | Step | Command / tool | Min |
|---|---|---|---|
| 1 | Topic + teardown: find the beats (film/book plot, a founder timeline, a post-mortem), check facts | research, FACTCHECK.md | 15–20 |
| 2 | Script: 28–32 lines, ~480–520 words, one picture-able beat per line (structure below) | `lines.json` | 15 |
| 3 | Character sheet + test shots for the 2–3 main faces | `characters.json`, CHARACTERS.md | 10 |
| 4 | Shots: one `scene` per line with `{keys}`, chips, embers, then prompts | `shots.json`, `build.py R --stage prompts` | 10 |
| 5 | 30 images in parallel batches + full-res export | IMAGES.md | 15–20 |
| 6 | Image QA + drift pass + 2–4 regens | contact sheet | 8 |
| 7 | Voice + gen + cover + 540p draft (voice ~1–2 min free Mac, render ~1 min) | `build.py R` | 5 |
| 8 | Preflight on the draft + whisper on the draft, fix | `--stage preflight` | 5–10 |
| 9 | Final 1080p render + IG encode + final preflight (whisper) | `build.py R --full`, `--stage preflight --full` | 15 |
| 10 | CAPTION.md + side-by-side or review | | 5 |
| | **Total** | | **≈ 100–120 min** |

- Steps 5–6 (images) run in parallel with steps 7–8. Voice and gen don't need the images, but the draft does, so start images first.
- **A later episode in the same series** reuses the character sheet and STYLE, which saves ~10 min: ≈ 90 min.
- Renders queue behind other heavy jobs on the mac guard. Add the wait if another reel is rendering.

## Script structure (from the reference teardown)
The ref is one continuous recap. Each line is one beat with one picture, cuts land on sentence starts, and there is no
on-screen hook text beyond the header. Our 30-line spine (Dune timings in brackets):

1. **Premise in one sentence** (0–6 s): who + what they are sent to do + "and the trap waiting for them there". Promise the
   whole story, not a tease.
2. **World rule** (6–14 s): the one thing the whole story turns on (spice; for a bug: the one config file every machine
   loads; for a company: the chip or model everyone needs). First red chip: the place/thing + 3-word subtitle.
3. **Stakes and power** (14–22 s): "So whoever controls X controls Y", and who gets it.
4. **Hero's hint** (22–28 s): the dream / the doubt / the early warning nobody acted on.
5. **Secret group or system** (28–35 s): the second chip (BENE GESSERIT / A SECRET SISTERHOOD; the team; the regulator).
6. **Test scene** (35–50 s): a short, concrete trial with a two-word payoff line ("He doesn't."), voiced slower (`slow`).
7. **Move + allies + enemy** (50–62 s): name the side characters the ref skipped (gap-fill), the enemy at full size.
8. **First danger, shown** (62–77 s): a choice that shows character (Leto saves the crew, not the spice).
9. **"But it's a trap."** (~77 s): a 1–2 s line, `beats` (pause before), `boom`, `slow`.
10. **Betrayal chain** (77–110 s): who, why (the hostage), how (the shields), the cost (the poison tooth), who escapes.
11. **Escape + vision** (110–129 s): the turn inward, the future they fear (the holy war). Plant the next episode's thread.
12. **Losses** (129–145 s): mentor dies holding them off; helper's last act.
13. **New world** (145–160 s): the outsiders take them in; a prophecy whispered (the FM6 plant).
14. **First irreversible act** (155–165 s): "Paul has never killed anyone before. And then he does." (`beats`, `slow`)
15. **Mirror line** (165–172 s): "Came as X. Now walks as Y, straight toward the thing he was trying to stop."
16. **Next-episode line** (last): "In Part Two, that prophecy starts to come true." End card PART TWO IS NEXT + the
    "SERIES · 02 NEXT" chip. This is a named next story (FM1), and Part One stays complete (no withheld answer).

For founder or bug stories, map it like this: premise (the company/system + "and the one mistake waiting"), world rule
(why it mattered), stakes, early warning, the system/team (chip), the test (launch, deploy), allies + rival, first
danger, "But it's a trap" moment (the bad config ships, the board meets), chain of failures, the scramble, the
losses (money, jobs, reputation, sourced), the new world (what changed after), the first irreversible act, the
mirror line, and Part Two / next story.

Pace: ~2.8–3.0 words/s, 172–178 s, hard cap 179.5 s (IG/YT Shorts 3 min). `build.py --stage gen` warns when the reel runs over.

## Look (built by build.py; change through `shots.json` "show")
- **Header**, fixed from 0.65 s: handle (Helvetica Neue Bold 30, grey), TITLE (Futura Medium ~100, wide tracking, white,
  auto-shrinks for long titles), kicker EXPLAINED (DIN Condensed Bold 42, yellow `#F7CF46`, thin ink stroke).
- **Red chips**: top left at x 55, y 395 (`chip: [TITLE, SUBTITLE]` on a shot). Use 3–4 per reel, for places, groups and new terms.
- **Captions**: chunk mode, 1–3 words, white 70 px with a 9 px dark stroke + shadow at y 1226, x 500 (clear of the IG rail).
  `activeColor` turns the spoken word yellow (karaoke, added to reelkit captions.js for r29). Off on the end-card line.
- **Camera**: slow push/drift per shot (`kb: [s0, s1, x0, y0, x1, y1]`, or cycled defaults). Any still longer than 3.9 s
  gets a hard punch-in (×1.08–1.2 onto the characters) on a word start, preferring commas and sentence ends.
  This keeps preflight K5 green; the ref holds 6–8 s.
- **fx**: `embers: N` (reelkit `fx.embers`, additive glowing sparks: 30–70 on desert/fire/spice shots), vignette 0.35,
  grain 0.05.
- **Cover (frame 0 and out/cover.png, same layout)**:
  - The IG profile grid shows only y 240–1680, so everything important sits inside it.
  - The header is drawn at ×1.35 from y 125 (handle ≈ y 311, kicker ends ≈ y 610), and the series chip
    "SERIES · NN" sits at y 680.
  - The subject is drawn in the lower two thirds by the style prompt.
  - `--stage cover` also writes out/cover_check.jpg (left = the 3:4 crop). Look at it every episode (r29 QA must-fix, 21 Dec).
- **End**: from the last line +0.2 s, "SERIES · NN+1 NEXT" chip + 2-line end card (white / yellow DIN 150).

## Voice + music
- **Voice:** Kokoro **am_fenrir at speed 1.02** (a 1.12 test came out at 4.2 w/s, far faster than the ref's 2.77).
  - EQ −2 dB @250 Hz, +3 dB above 3.5 kHz.
  - Gaps: sentence 0.32 s, line 0.42 s, and 0.6 s after the lines in `beats`. Twist lines in `slow` at 0.96.
  - Respell hard names in `say` ("Atray-dees", "You-eh", "Chah-nee").
  - Preflight passes a respelling that whisper hears as the written name.
- **Music:** Epidemic "Signs" (Lennon Hutton, `space-tension/`, dark pulse, 88 BPM). It matches the ref's low F-minor drone.
  - The bed rides line by line at 19 dB under the voice (our floor; the ref sits ~5 dB under). Duck 2 dB.
  - Master ceiling −2 dBTP.
  - Alternatives by lane: bugs/outages → a tense electronic pulse from `space-tension/`; founders → a curious-explainer bed. Keep it low and steady.
- **SFX:** low boom on the trap line and the last line (`boom`), soft whoosh into 4–5 act cuts (`whoosh`), and extra
  `cues` with reelkit anchors (`"@l08:doesn#1-0.05"`).
- Epidemic files stay in this private folder. Never copy them into the public repo (~/Documents/projects/ai_signal).

## Captions and disclosure (CAPTION.md)
- `## Instagram` section (preflight reads that heading).
- At most 5 hashtags, one CTA ("Follow so Part Two finds you."), no straight quote marks unless the quote is verbatim and sourced.
- Always end with: "Illustrations are AI-generated. Voice: AI voice (open source)." plus the source credit
  (book/film/company post-mortem) and "Fan explainer, not affiliated."
- **Real people (founders, CEOs):**
  - Add: "Illustrations are AI-generated caricatures for commentary; not affiliated with or endorsed by <name/company>."
  - Follow CHARACTERS.md "Real people": a respectful caricature, nothing defamatory, every claim in FACTCHECK.md,
    "alleged" for anything unproven, no invented quotes, no private individuals named.

## QC lessons (r29)
- Preflight K5 hold FAIL on 6–8 s stills: fixed by the automatic punch-ins.
- K13 quotes: no straight quote marks in CAPTION.md around non-quotes.
- K14: ≤5 hashtags, one CTA.
- K9 bed: ride on.
- K3 captions: the pixel scan reads dense ink art as "text". preflight now falls back to the timeline box when the band is taller than 320 px.
- QA must-fix: the cover header was cut by the 3:4 grid crop. Fixed by the cover layout above.
- QA notes: character drift (see CHARACTERS.md); give adults "grown adult"; no spoilers in looks (eye colour).

# ThinkSafari Studio Handbook

This is how @thinksafari Instagram reels and YouTube videos are made on Suraj's Mac. It is written for a fresh Claude session (on his phone, in the cloud, or in claude.ai) that has none of our context, so it can make work at the same quality.

Everything here comes from our working files as of 24 Dec 2026. Where two files disagreed, the newest one won. Numbers are exact. If a rule is not written here, do not invent one: ask Suraj, or say it is your own call.

**Companion files (read in this order):**
0. **[START-HERE.md](START-HERE.md)**: the entry point: who/goal, reading order, the phased work plan and the first 5 tasks.
1. **THINKSAFARI-HANDBOOK.md**: this file. The whole system.
2. **[SURAJ-TASTE.md](SURAJ-TASTE.md)**: everything he praised and disliked, in his words, turned into rules.
3. **[VOICE.md](VOICE.md)**: the exact voice recipes (Dune am_fenrir, Painting "Voice 3" Chatterbox, r15). Samples are in `refs/voice/`.
4. **[FRAME-BREAKDOWNS.md](FRAME-BREAKDOWNS.md)**: second-by-second tables of r43 (Dune) and r39 (Painting), plus text teardowns of the reference creators. Contact sheets are in `refs/sheets/`.
5. **[PROMPTS.md](PROMPTS.md)**: copy-paste prompts for the common jobs.
6. **[templates/README.md](templates/README.md)**: the code: template build scripts, reelkit, lint/preflight, QC agent briefs.
7. **[refs/LINKS.md](refs/LINKS.md)**: where every finished reel and video can be watched.
8. **[youtube/YOUTUBE-STRATEGY.md](youtube/YOUTUBE-STRATEGY.md)** and **[youtube/topic-banks/](youtube/topic-banks/)**: the YouTube growth strategy and the ranked topic banks (written by companion agents).

## Table of contents
1. [Who, goal, taste](#1-who-goal-taste)
2. [What works: real numbers](#2-what-works-real-numbers)
3. [Formats and lanes](#3-formats-and-lanes)
4. [The pipeline, end to end, with gates](#4-the-pipeline-end-to-end-with-gates)
5. [Topic evidence gate](#5-topic-evidence-gate)
6. [Frame-by-frame dissection and the 90% remake method](#6-frame-by-frame-dissection-and-the-90-remake-method)
7. [Story, hook, arc, script](#7-story-hook-arc-script)
8. [Voice (summary)](#8-voice-summary)
9. [Visuals: illustrated, painting, doc, covers](#9-visuals)
10. [Motion, layout and safe zones](#10-motion-layout-and-safe-zones)
11. [Sound](#11-sound)
12. [QC: lint, preflight, reel-qc G1–G8, audience sim](#12-qc)
13. [YouTube long-form and Shorts](#13-youtube-long-form-and-shorts)
14. [Third-party clips, credit and monetization safety](#14-third-party-clips-credit-and-monetization-safety)
15. [Posting and distribution](#15-posting-and-distribution)
16. [Pre-flight checklist (the mistakes QC keeps finding)](#16-pre-flight-checklist)
17. [Phone or cloud vs needs the Mac](#17-phone-or-cloud-vs-needs-the-mac)
18. [File map on the Mac](#18-file-map-on-the-mac)

---

## 1. Who, goal, taste
- **Suraj Pandita** is an AI product manager in India. He runs **ThinkSafari**: YouTube @ThinkSafari and Instagram @thinksafari.
- **Brand line**: "Ordinary on the surface. A universe underneath."
- **Goal**: **1,000,000 YouTube subscribers AND 1,000,000 Instagram followers by the end of 2027**, with every metric rising (CTR, 30 s retention, view duration, sends, saves, follows per 1K views). The short-term IG target is 10K followers in 100 days (set 19 Dec; there were 71 followers that day).
- **Taste**: intellectual AND interesting, told cinematically, in any field: films, books, paintings, history, psychology, science, AI from every side (geopolitics, war, money, founders, jobs, policy, India, the truth behind the marketing). It is never gossip, rage bait, a news recap or a lecture. Mix 2–3 fields where possible.
- **Language**: all content is in English. Suraj writes Hinglish. Talk to him in plain, simple English, one question at a time. His name is said "Sooraj".
- **Method**: about 70% proven (remake the delivery of a viral reel in our taste, fill its gaps) and about 30% planned experiments with one hypothesis and one metric.
- **Autonomy**: the team decides topics, scripts, design, voice and experiments from data plus his taste, and tells him each decision in one line. He checks in, gives "gyan", and his word overrides.
- **Approvals**:
  - A full QC pass means the work is approved for scheduling.
  - Reels he asked for himself: show him the final and schedule only on his OK.
  - Never show him a draft.
  - Ask before spending money or credits, or installing paid tools.

## 2. What works: real numbers
**Instagram, our own data (Dec 2026):**
- Account median reel ≈ 140–153 views. Founder/company theme median ≈ 808.
- **r15** "$10M gone → $5.4B" (founder money ladder): 1,390 views in 4 h, about 9× the median. "bahut chal gayi".
- **"5 ML algorithms"** (teach reel): 3,329 views, 31 follows.
- Follows per 1K views: story reels 0.8–1.3; **teach reels 9.3**.

**Quality scores of the gold standards** (reel-qc average of G1–G8; the audience sim score is out of ~250):

| Reel | Format | Length | QC | Sim |
|---|---|---|---|---|
| r29 Dune Part One Explained | illustrated | 168.9 s | 8.4 PASS | 123 |
| r31 Dune Part Two Explained | illustrated | 176.7 s | 7.9 → 8.2 PASS | 126 |
| r43 Dune Messiah (Part Three) Explained | illustrated | 175.8 s | 7.5 FIX → **8.8** delta PASS | 192 → **205** |
| r36 Interstellar Explained | illustrated with real stills | 157 s | 8.3 PASS | — |
| r41 Tenet Explained | illustrated (draft) | 169 s | script-mode 7.0 approve-to-build | — |
| r37 Painting Decoded 01 The Ambassadors | painting | 123.6 s | 7.9 → 7.1 → **8.3** PASS | 161 (v3) |
| r39 Painting Decoded 02 Ivan the Terrible | painting | 125.5 s | 7.5 → 8.3 → **8.8** final delta PASS | 178 → **192** |

(The second delta round appended to REEL-QC-delta.md on 24 Dec is the final verdict: PASS 8.8, no open items.)

**Reference proof:**
- @bymuseum.gallery painting reel: 7.0M views, about 98× its account median.
- @oddarchive_101 Dune Explained: 31.7K likes.
- Senate-hearing supercuts: 6–10M views (the clips-only lane).

**YouTube, 15 Dec snapshot:**
- The channel was new (3 subs, 22 videos).
- Mind Shorts won: "The man with a seven-second memory" 349 views, "Why AI hallucinates" 140.
- The Dune Messiah long video got 339 views (a trending film topic). AI-incident long videos got 10–20.
- So: big proven curiosity topics for long videos, and Shorts on mind and psychology topics.

## 3. Formats and lanes
**Templates** (code in `templates/`, index in `templates/TEMPLATES-INDEX.md`):

| Template | Example | Build time | Use for |
|---|---|---|---|
| **explained-illustrated** | r29/r31/r43, r36, r41 | 100–120 min | films, books, songs, conspiracies, timelines, founder/company stories, production bugs: any "decoded" topic. AI chibi caricature art |
| **painting-decode** | r37, r39 | ~40 min | one famous public-domain painting with a hidden story |
| money-ladder | r15 | 40–50 min | founder/company "loss → turn → money ladder → twist" |
| attention-doc (r13 doc kit) | r13 | 75–90 min | investigation/breakdown with real clips |
| clips-only-story | r42 "Senator, we run ads" | 45–60 min | a story told only by real people's clips (hearings, keynotes, mission audio). No narrator |
| notebook-doc | r23 | 50–60 min | — |
| deal-breakdown | r18 | 45–60 min | — |
| scandal-explainer | r16 | 40–50 min | — |
| tier-board | r28 | ~60 min | careful: r28 was "boring" |

**Other lanes Suraj asked for:**
- **Commentary + source clips**: our voice, plus short credited clips (≤8 s each) from a million-view talk, lecture or Substack, plus our comment. "I watched this, here's what was right." Expressive, not flat.
- **Beat edits**: stills cut on the beats of a trending edit song (e.g. r38 Paul Atreides to "Let Me Love You – Jack Loop", 123 BPM, 44 cuts). Deliver a music version for his review and a no-music version. **He uploads with the song in the IG app himself; we never schedule copyrighted songs.**
- **One-page list**: our own original terminal-table design, no music (he adds it), with content proven on Reddit and online.
- **Daily ML reel**: the 3K-view classic look exactly, no tweaks, no drums.
- **YouTube** (§13): what-ifs, movies "bht pyare se scripted", books, luck stories, company deep dives, timelines, cinema investigations, essay-led, unusual curiosity, invisible systems.

## 4. The pipeline, end to end, with gates
This is the standing pipeline since 22 Dec 2026 (PROCESS.md + FAST-LANE.md). Each reel logs minutes per step in `reels/<id>/TIMES.json`. A 45 s reel takes about 40 min; a 175 s remake about 95 min, excluding waiting for Suraj.

| # | Step | Output | Gate | Target |
|---|---|---|---|---|
| 0 | **Resource check**: credits (Canva AI, vidIQ), disk ≥ 10 GB free, render queue | — | all present, or choose the fallback BEFORE starting | 2 min |
| 1 | **Topic + evidence** | `WHY-THIS-TOPIC.md` (§5) | famous or proven topic with a real twist | 10 min |
| 2 | **Script first** | `lines.json` + `SOURCES.md`/`FACTCHECK.md` | reads interesting aloud, nothing lecture-like; fact-checker clean | 15 min |
| 3 | **Early sim** on script + cover | `SIM-EARLY.md` | a 4-viewer stranger panel + sim1000 by someone other than the maker; the hook holds, no early drop | 10 min |
| 4 | **DIRECTOR-TABLE**: one row per line: emotion, voice direction, shot, sound | `DIRECTOR-TABLE.md` | every line has a matching picture within ±0.3 s | 15 min |
| 5 | **Real material** (doc reels) | `assets/`, `CREDITS.tsv` | ≥50% real clips/recordings/documents, every item credited | 20 min |
| 5b | **Taste gate**: 3 style frames + a voiced animatic | `taste/sheet.jpg`, `taste/animatic.mp4`, `taste/APPROVED.json` | **no full build without approval** (a re-final of an OK'd reel is exempt) | 2–4 min |
| 6 | **Build from the template**, 540p draft | `out/draft.mp4` | — | 12–30 min |
| 6a | **Pre-QA lint** | `out/LINT.md`, `lint.json` | **errors block the final** (`lint.py --gate` exits 4); fix, or waive in `rules.local.json` with a reason | 2–3 min |
| 6b | **Cover is its own step**: 3 truly different options | `COVER-PICK.md` | blind stranger panel on feed + 3:4 grid crop + our profile grid; winner ≥ 8/10 "would tap" | 25 min |
| 7 | **Final render ‖ reel-qc** (in parallel) | `out/REEL-QC.md` | PASS = no BLOCK/FIX, every gate ≥ 7, average ≥ 8, G4 fun ≥ 4 | 15 min |
| 7b | **One fix round**: fix the WHOLE list at once, re-render only changed chunks; same checker in `delta` mode | `REEL-QC-delta.md` | delta PASS | 4–12 min |
| 7c | **Final preflight + IG encode** | `PREFLIGHT.md` | 0 FAIL (whisper large-v3, bed, loudness) | 1–5 min |
| 8 | **Board preview** (tools/review/board.py on port 8823), one batch message to Suraj | — | his OK or comments, then schedule (check the post list first) | — |

**Iron rules:**
- **The checker is never the maker.** Fix rounds are re-checked by the same checker.
- **One heavy job at a time** (render, voice, whisper). At most 3 reels in build at once. Closest-to-done goes first. Drafts are 540p; there is one 1080p render, after QA passes.
- **Never encode onto a hardlink.** Encode to a scratch file, then `mv`. (r27 lost its final this way.)
- **Build tools before a batch, never during it.**
- **Suraj's 6-point taste checklist** (gate at steps 3 and 7). Any "no" fails:
  1. a famous or proven topic with a real "I never knew that" twist
  2. doc reels ≥50% real material
  3. looks premium: one accent colour, generous space, no clutter or neon
  4. music catchy and fitting, with 2–3 options offered
  5. fun to the end, never a lecture, and the ending lands
  6. voice and picture in sync on every line
- **Remakes**: plan first, then one combined judge grades every lever. Fix anything under 8. Self-approve when every lever is ≥ 8. Build to ≥ 92% match (§6).

## 5. Topic evidence gate
`WHY-THIS-TOPIC.md` must show:

| ID | Requirement |
|---|---|
| **E1** | a reference outlier ratio ≥ 1.5× its account median, or ≥ 50K likes |
| **E2** | our theme's median ≥ our overall median (~153). Founder/company ≈ 808 |
| **E3** | a peg ≤ 30 days old, or evergreen |
| **E4** | 3+ primary sources |
| **E5** | send test: who would I send this to, and why |
| **E6** | the risk and how we reduce it |

Tell Suraj in one line why this topic was chosen.

YouTube topic rubric (craft/04-attention.md): score each 0–5 for demand, gap, peg, our edge and visual potential. Make it if the total is ≥ 14; prioritise ≥ 18. Add +2 if a video on the topic hit ≥ 5× its channel median on a channel under 100K subscribers in the last 12 months. **If it can't be packaged in a clickable, honest way, skip it.**

## 6. Frame-by-frame dissection and the 90% remake method
Suraj: "jo meine reel di wahin bnao frame by frame khud se exactly waise hi", "atleast 90 percent match in look feel pace voice", raised to **92%** on 17 Dec.

1. **Get the reference file.** Never download a URL inside the build tool. Save it first (Mac: `learn-refs/<id>.mp4`).
2. **Teardown** with `reelkit teardown ref.mp4 --out ref/td --ml --transcript`. It uses TransNetV2, PySceneDetect and ffmpeg scdet cuts, writes `SHOTMAP.tsv`, and produces `beats.jpg`, `contact_1fps.jpg`, `cuts_dense.jpg`, `hook_6fps.jpg`, and `teardown.json` (beats, cuts/min, beat lengths, w/s, the words in each beat).
   Without the Mac, any of these works:
   - `ffmpeg -i ref.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null -` for cut times
   - `ffmpeg -i ref.mp4 -vf fps=1,scale=216:-2,tile=10x6 contact.jpg` for a contact sheet
   - faster-whisper `large-v3` with `word_timestamps=True` for the transcript
3. **Write the shot table**: `# | ref time | what it shows | camera | caption chunks | chip | ours | line`. See FRAME-BREAKDOWNS.md §4a/§4b for two real ones.
4. **Read the look**:
   - header positions and font sizes (in px at 1080 wide)
   - chip colours (hex)
   - caption size, y position, style and karaoke colour
   - grain, vignette, embers
   - average shot length and range
5. **Read the voice**: gender, F0 (pyin), semitone range, words/s, sentence gaps, where the pauses sit. Test 4–5 Kokoro voices on the same 2 lines and pick the closest. VOICE.md has the table we used.
6. **Read the music**: remove the vocal stem with demucs. Note the mood, key, BPM, how far the bed sits under the voice, and any drops. Pick the closest track from our library.
7. **Gaps and fixes**: facts checked against primary sources; the reference's weak spots fixed (a stronger hook, an added twist). **A remake copies the reference's weak spots, so pick references whose middle holds.**
8. **PLAN.md with a lever table**:
   - **Levers**: hook, curiosity, re-hooks, pace, visuals, voice, sound, ending, cover, facts, plus % match in look/feel/pace/voice.
   - One combined judge grades them. Fix anything under 8, and self-approve when all are ≥ 8.
   - **Caps that don't count against the match**: 9:16 framing, the Kokoro voice, library music.
9. **Build**. Copy every big-word card from the reference into the first build. **Cut lock** (r13): use the reference's cut times within ±0.05 s, and place anchor words within ±0.1 s of the reference's word times (atempo ≤ ±6%).
10. **Match QC** against reference keyframes. Use a vs-ref sheet: rows of reference vs ours every 6 s. Ship at ≥ 92%, counting only what can change.
11. **Cold panel**, then ship. Turn every reference that works into `templates/<slug>` with a build script.

## 7. Story, hook, arc, script
**Hook (first 3 s):**
- Topic in the first ~5 words.
- The loop opens by ~3 s; the hook's payoff word lands by 2.4–3 s (r29 moved "trap" to 2.4 s after the sim).
- Three hooks agree: spoken, on-screen text (3–5 words) and picture.
- Hook templates that worked:
  - "The hero of Dune killed sixty-one billion people. And he saw it coming." (r43)
  - "He just struck his son. It will kill him. Look at his eyes." (r39)
  - "You've seen this painting. But you missed the skull." (r37)
  - "This AI startup burned $10 million on an idea that didn't work." (r15)

**Script mechanics** (STORY-MECHANICS SM1–SM18, the ones that mattered most):
- **SM1** Write the last line first.
- **SM2** One subject, one question.
- **SM4** Grade-5 words.
- **SM5** Lock-in at 3–8 s.
- **SM6** Foreshadow before 10 s.
- **SM7** "but/therefore" between beats, never "and then".
- **SM8** Every number gets a person, a before and a feeling.
- **SM9** Re-hook before 25 s and 50 s; restate the question at the midpoint.
- **SM10** 2.7–3.0 w/s.
- **SM11** Cut every line that changes nothing.
- **SM12** New information every 4–6 s.
- **SM13** Twist at 70–85%.
- **SM14** A forwardable verdict of ≤ 12 words.
- **SM15** Write down SEND TO (who) and SEND FEELING.
- **SM16** Caption = the hook again + context + one prompt.
- **SM17** Pay the hook in full.
- **SM18** Write 8–10 hooks and let a blind panel pick. Run experiments as Trial Reels.

**Arc** (STORY-ARC-PLAYBOOK):
- **Three clocks**: new information every 4–6 s, a turn every 8–12 s, loop openers before 25 s and 50 s.
- **Devices for the 25–30 s drop**: a question re-hook ("So why doesn't the most powerful man alive just stop it?" at 32 s; "So what could make a father do this?" at 34 s).
- **Six reveal types**: callback, irony, consequence, number, "you", verdict.
- **End**: loop back to the start (r39 ends on the same eyes as the hook).
- **Follow driver**: creative and series-based, never "follow for more". Examples:
  - "FOLLOW CAREFULLY · DUNE 01–03" with the line "So be careful who you'd follow into the desert"
  - "Next time, another secret hiding in plain sight" with an episode-ladder end card

**Other proven moves:**
- **LEARNINGS IDs**:
  - H1 myth flip ("It looks like… It isn't.")
  - H2 escalation ladder
  - H3 verdict ending
  - H5 10 s rocket
  - K1 something lands every ≤ 0.7 s in fast formats
  - D1 delay the answer
  - D5 hourglass at ~25 s
  - P3 a ×N counter
  - A1 comment-keyword CTA on screen only
  - Every video reports which IDs it used, with a count.
- **Fun over dense**: fewer items with felt moments. Receipts go in the caption, at most one on screen. One gag (the r43 warning sticker plus a stamp SFX).
- **Documentaries need journalist storytelling**: people, stakes, emotion, suspense. "What happens behind the deal, that others won't tell you." Never headline-news delivery.
- **Facts**: hedge absolutes ("reported", "historians read", "as the story goes"). Quotes must be verbatim and sourced in FACTCHECK.md. Never splice a quote. The fact-checker output is `line id | claim | VERIFIED/ADJUST/REMOVE | source | replacement`.

**Illustrated-explainer spine** (templates/explained-illustrated/TEMPLATE.md): 16 beats, 28–32 lines, ~480–520 words, 2.8–3.0 w/s, 172–178 s (hard cap 179.5 s for IG and YT Shorts):
1. hook
2. world setup + first chip
3. the secret group/system (28–35 s) + second chip
4. the plan
5. the trap
6. the turn
7. 3–4 chips in total
8. the twist at 70–85%
9. the verdict
10. the next-episode tease

**Painting-decode spine**:
1. hook "two lives / hidden thing" (0–5 s)
2. credit (painter, year, where)
3. myth flip
4. detail tour A
5. cross the line
6. tour B
7. reveal in the last third
8. proof details
9. full-view verdict
10. human or philosophical question
11. framed end card with the episode ladder

## 8. Voice (summary)
Full recipes, real `lines.json` markup, pause timing, take-picking and how to run it without the Mac are in **[VOICE.md](VOICE.md)**.

| Lane | Voice | Key settings |
|---|---|---|
| Dune / illustrated explained | Kokoro `am_fenrir` | speed 1.02; twist lines 0.96; sentence gap 0.32 s, line gap 0.42 s, 0.6–1.4 s after beats; EQ `equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3` |
| Painting Decoded (locked) | Chatterbox + 10 s Kokoro `am_michael` reference, no speaker_avg | per line: ex 0.45–0.85, cfg 0.33–0.5, temp 0.8, 2–3 takes; line gap 0.42 s, 0.9–1.0 s after reveals |
| Founder / money ladder | Kokoro `am_fenrir` | speed 1.2, sentence gap 0.22 s, max_pause 0.28, EQ high shelf +3.5 |
| Doc narrator (r33) | Kokoro `am_fenrir` + r15 EQ | low, calm, with pauses |
| YouTube fastvid | Kokoro `am_michael` | 1.02 (≈162 wpm; 1.08 was too dense) |

Always: respell names in `say`/`tts`, use a whisper large-v3 check, give soft starts 0.18 s of pre-roll, and add the disclosure "Voice: AI voice (open source)."

## 9. Visuals
### 9a. Illustrated caricature recipe (explained-illustrated)
**Style block**: paste it verbatim at the start of every image prompt (STYLE.md):
> Vertical 9:16 2D hand-inked comic book illustration, graphic novel style: thick bold black ink outlines, hand-drawn crosshatch shading, flat cel colours, warm painterly textured background, cinematic lighting. NOT 3D, NOT a render, NOT photographic. Cute chibi characters: big round simple white faces with tiny dot eyes and small mouths, small bodies, drawn large in the lower two thirds of the frame. Keep the top fifth of the image as calm empty sky or dark space. No text, no letters, no words, no logos, no watermark.

**Genre add-ons** (append one):

| Genre | Add-on |
|---|---|
| Movies/books | "Setting and costumes follow the story's world; no actor likeness." |
| Founders | "Modern setting: offices, garages, server rooms, stages, city at night. Friendly caricature, no real logos." |
| Bugs | "Setting: server racks, glowing monitors with abstract red error shapes (no readable text), control rooms, worried engineers." |
| History | "Period-accurate clothes and tools for the era named." |

**Shot add-ons**, when needed:
- "No blood, no gore."
- "a grown adult woman/man (not a child)". Chibi bodies drift childlike without it.
- "the screen shows only abstract shapes and glow, no readable text"

**Character consistency** (CHARACTERS.md, `characters.json`):
- One entry per *look*, not per person (e.g. `paul`, `paul_blind`, `chani_preg`).
- Each entry has 5 parts:
  1. name/role + an age word
  2. the face rule repeated ("big round simple white chibi face with tiny dot eyes and a small mouth")
  3. hair
  4. the one "always" feature ("a narrow strip of dark cloth tied over his eyes (always blindfolded)", "glowing deep-blue eyes")
  5. outfit
- Example: `paul`: "Paul, a teenage boy with a big round simple white chibi face with tiny dot eyes and a small mouth, messy dark brown curly hair, plain dark eyes (not blue), black high-collar uniform".
- Skin tone goes inside the face rule when it matters: "warm dark-brown skin (his face is dark brown, not white)".
- Scenes reference `{key}`, never a bare name. The build expands the full description into every prompt.
- Test the 2–3 main faces first.
- After all images, do a **drift pass**: put them on a contact sheet, list every face, hair or outfit drift, and regenerate those.
- **Triptych trick** (r41): ask for 3 vertical panels in one generation ("Same characters look identical in every panel"), then split them (`templates/explained-illustrated/split3.py`; note a triptych is a landscape image, so each panel is centre-cropped and upscaled to 1620×2880). Faces stay consistent and it costs a third of the credits.
- Real people: friendly caricature only, no likeness of actors, no real logos.

**Image generation** (IMAGES.md, Canva via its MCP connector, which also works from a phone session if Canva is connected):
1. `generate-image` (PORTRAIT_9_16, the full prompt) returns a job id.
2. `get-generate-image-job` returns a media id.
3. `create-design` type "Instagram Story", brief "Full-bleed only the referenced illustration…", references [media id].
4. `export-design` png, width 1620, pro. Download it, then convert: `sips -s format jpeg -s formatOptions 92` (or `ffmpeg -i x.png -q:v 2 x.jpg`).
5. Log it in `JOBS.tsv`.
- Batch 8–10 calls in parallel. About 30 images take 15–20 min.
- Contact sheet: `ffmpeg -pattern_type glob -i 'assets/img/s*.jpg' -vf scale=216:384,tile=10x3 sheet.jpg`.
- When the Canva quota runs out (quota_cooldown), reuse earlier episodes' art for generic shots (r43 reused r29/r31 images) and generate only the new story beats.

**Disclosure** in the caption: "Illustrations are AI-generated. Voice: AI voice (open source)." plus "Fan explainer, not affiliated." Turn on IG "AI info". AI art is allowed in this lane only. The cinematic, doc and painting lanes use no AI art.

### 9b. Painting-decode recipe
- **Painting**: famous, public domain, at the highest resolution available (Commons "Google Art Project" files, e.g. 30000 px). Record it in SOURCES.md with the museum page and inventory number.
- **Camera**: crop boxes `[cx, cy, w]` in % of the painting. Shot keys:
  - `on: "l12.2:Polisy"`: the shot starts on that word of that caption chunk
  - `glide` 0.3–0.9 s, `dissolve`, `to` (an end box: push 5–15%)
  - `fit` (whole painting, letterboxed on a blurred, darkened copy)
  - `ring` (a highlight circle on a detail)
  - `anam` (un-stretch an anamorphic detail, as with the skull)
  - `frame_line` (the painting shown as a framed object)
  - `inset` (a real archival photo, e.g. the 1913 slashed canvas)
- **A new crop every 2–4 s.** Hard cuts for shock words. Dissolves for grief and time.
- Captions: Montserrat Bold 62 px, baseline y 1420, max width 920, chunks split by ` | `.
- Cover:

  ```json
  {"hook": ["He's not the victim.", "He's the KILLER."], "amber": ["killer."], "size": 96, "hook_y": 720}
  ```
- End card: framed painting, title, "by … year", the previous episode in white, the next tease in amber.
- IG 2-pass encode at about 88 MB.
- Build:

  ```bash
  build.py <reel> --init
  # pd_cbvoice job / pick / align
  build.py <reel> timing
  build.py <reel> mix
  build.py <reel> render   # draft, then final
  ```

  The full order is in templates/painting-decode/TEMPLATE.md.

### 9c. Documentary and investigation reels
- **≥ 50% real material**:
  - the exact second someone says a line on YouTube (`docclips find "phrase" --n 15`, then `docclips cut URL 16:45.9 16:50.6 --fit blur`, ≤ 8 s)
  - a recorded article or X post with a highlighter sweep (`docclips page URL --highlight "phrase"`)
  - a PDF or screenshot close-up (`docclips doc file.pdf --find "phrase"`)
  - free archive footage (`docclips archive "computer 1960s" --kind video`)
- Every item appends a row to `CREDITS.tsv` and is credited on screen.
- Official government video (e.g. the senate.gov ISVP feed) is public domain. C-SPAN is not.
- **Cinematic tiers** (CINEMATIC-PLAYBOOK), from cheap to expensive:
  - **A**: 2.5D parallax from a still (cut-out + parallax). Default:

    ```bash
    parallax.py --zoom 1.55 --fg 0.16 --bg 0.03 --blur 5 --drift 30
    ```

    then grade with `eq=contrast=1.1:saturation=0.85:gamma=0.95,colorbalance=…,vignette=PI/4,noise=alls=8:allf=t`.
  - **C**: depth-map parallax.
  - **D**: AI video, at most 2 shots per reel, story lanes only, with disclosure. Credits are scarce: Kling free 66 credits; vidIQ 150 on 28 Dec.
- **Premium props**: Fluent Emoji 3D (MIT) and 3dicons (CC0) PNGs, photo cut-outs, drift, grain. Never flat code-drawn icons.
- Free make-tools order: code cards > cut-out/parallax > Canva > Photopea.
- **r13 doc grade**: `{'preset':'attention-doc','toe':0.11,'sat':1.2,'mid':0.15,'vignette':0.58,'shoulder':0.95}`.

### 9d. Covers (frame 0)
- **The cover IS the opening shot.**
  - Frame 0 is the finished cover, which doubles as the grid and feed thumbnail.
  - It holds **1.0–1.35 s** (rules floor 0.9 s) with a slow 5–6% push.
  - The voice starts under it at ~0.15–0.2 s and says the cover's keyword.
  - It dissolves into the video over 0.25 s.
  - Never a 1-frame flash. 75% of our hit's views came from the Reels tab, where nobody sees a grid cover.
- **Text**: 2–5 words, ONE amber keyword. Examples:
  - "61 BILLION DEAD. / IN HIS NAME." (Dune 8.0/10)
  - "He's not the victim. / He's the KILLER."
  - "There's a SKULL / in this painting."
  - "$10M GONE. / $5.4B IN 16 MONTHS" (r15 split-money cover)
- **Layout**: big type (Inter 900 120–140 px for lineart; 96 px for painting hooks), everything within y 400–1500 (illustrated: 240–1680), icons above y 1248. It must survive the **3:4 grid crop**: check `cover_check.jpg`. r29's header was cut by the crop once.
- **Process**: 3 truly different options, then a blind stranger-panel test, winner ≥ 8/10 "would tap", logged in `COVER-PICK.md`. Recipes: `split` (r15), `face_number`. Tools: `_lib/cover.py`, `reelkit cover <dir>` with `cover.json` (`hold 1.0, fade 0.25, bg_at`), and `cover-v2/`.
- **Spoilers**: the cover must not give away the reveal (QM17).

## 10. Motion, layout and safe zones
All numbers come from `templates/rules.json` (the ONE rules file; per-reel overrides go in `rules.local.json` with a reason).

| Rule | Value |
|---|---|
| Frame | 1080×1920, 30 fps, h264 yuv420p, ≤ 90 MB (IG refuses > 100 MB), ≤ 180 s (warn > 75 s for short formats) |
| Safe zones | nothing above **y 270** (header area for IG UI) · nothing below **y 1536** · right **button rail** x ≥ 918 below y 1100 · edges x 60–1020 · lower thirds end by x 880 |
| Caption baseline | **y 1400–1440** for standard captions. Illustrated reels use 70 px at y 1226, clear of the rail and the bottom 20% |
| Text sizes (rendered px) | any text ≥ 28 · chips/tags ≥ 40 (chip sub-lines ≥ 32) · must-read ≥ **52** · captions ≥ **54** · receipt x-height ≥ 40 · hero number 180 |
| Read time | 0.3 s per word + 0.5 s, min 0.8 s |
| Sync | keyword ±0.1 s · picture cut ±0.25 s of its word |
| Holds | WARN at > 2.5 s with no visual change, FAIL at > 4.0 s (slow drift doesn't count; punch-ins do) · a reveal at least every 6 s · WARN at > 12 s without a hard cut · re-hook by 25 s |
| Ken Burns (illustrated) | kb `[s0, s1, x0, y0, x1, y1]`, typically 1.00→1.08 or a 1.06 tilt y 0.62→0.42 · stills held > 3.9 s get a **punch-in** ×1.08–1.35 on a word start (`max_hold 3.9`) |
| Painting camera | push 8–15% per hold, a new crop every 2–4 s, glides 0.3–0.9 s |
| Finish | vignette 0.35 + grain 0.05 (illustrated); embers 30–70 on fire/desert shots |
| Brightness | mean luma ≥ 55 (WARN < 55 or < 45 for > 3 s). r43 was lifted with `eq=gamma=1.18:brightness=0.03` (luma 50 → 57) |
| Air | dead air ≤ 0.8 s unless planned · tail after the last word ≤ 1.2 s (FAIL 1.5) · end CTA held ≥ 2.5 s (QM11) |
| Caption post | ≤ 2,200 chars, ≤ 5 hashtags, one CTA type |
| IG encode | crf 19, maxrate 12M, bufsize 24M, AAC 256k (painting: 2-pass at ~88 MB) |

## 11. Sound
- **Bed under the voice**: **18–22 dB under** (rules.json). Preflight FAILs if a phrase is < 8 dB under (masking), if any 5 s+ stretch is more than 26 dB under (the bed vanished), or if the music stem is missing. A planned silence goes in `rules.local.json` → `{"override": {"bed": {"drops": [[80.0, 83.5]]}}}`.
  - Illustrated: "Signs" (Lennon Hutton, 88 BPM, space-tension) at 19 dB under, duck 2 dB, ceiling −2 dBTP.
  - Painting: 14.5 dB under with a +2.5 dB lift in gaps and a floor so pauses never hit dead air.
  - r15: 11 dB under.
- **Ducking** (craft 03-sound): start 0.3 s before the line, ramp 250–400 ms, hold until 0.5 s after, lift over 0.8–1.5 s, only in gaps ≥ 1.5 s.
- **Drop before or under the biggest reveal**, 1–2 per video:
  - fade out 0.6 s
  - hold 0.8–2 s (air at −24 to −28 LU)
  - return on a downbeat over 1.2–1.5 s
  - Painting: `dips` to −32 dB. r43: a section gap under "Paul won. That's the tragedy."
- **Impacts**:
  - a low boom 0.05 s before the key word, 0 to +2 LU, ≤ −3 dBFS, 3–5 per 10 min (r43 used 3 in 176 s)
  - whooshes −6 to −10 LU (reelkit −22 g)
  - UI ticks −15 to −20 LU
  - **No hits on sad or human lines**
- **SFX must clear the voice onset by 0.15 s.** Never on a first word (lint L-sfx-onset).
- **Loudness**: voice stem −16 LUFS, ≤ −3 dBTP. Master **−14 LUFS, true peak ≤ −1.5 dBTP** (FAIL at −1.0), LRA 5–9. Two-pass `loudnorm=I=-14:TP=-1.5:LRA=9` with `linear=true`.
- **Music choice**:
  - No lyrics under narration. 60–90 BPM beds under fast narration.
  - Pre-EQ the bed with `equalizer=f=2500:t=q:w=1.0:g=-4`.
  - Change the bed every 3–4 min (YT) on chapter turns.
  - Offer Suraj 2–3 music options and trust taste over scores.
- **Music sources**: Epidemic Sound (licensed to Suraj, used only on the Mac; never redistribute the files). On the IG app, use in-app music. Copyrighted songs: he adds them himself.
- **Clips-only reels**: each bite high-passed at 80 Hz, +2 dB at 3 kHz, −1.5 dB at 250 Hz, loudness-matched to −16 LUFS. Room tone in gaps, never digital silence.
- Frames per beat = fps × 60 / BPM (beat edits; hard on/off on audible kicks and snares).

## 12. QC
### 12a. Machines first: lint + preflight (never re-measured by humans or agents)
```bash
python3 tools/preflight/lint.py reels/<r>            # pre-QA lint incl. draft preflight → out/LINT.md; --gate exits 4 on errors
python3 tools/preflight/preflight.py reels/<r> --draft   # 540p: picture, captions, zones, stems (10–20 s)
python3 tools/preflight/preflight.py reels/<r>           # final: + whisper large-v3 vs lines.json (40–60 s)
```

| Check | What it covers |
|---|---|
| K1 | spec and loudness |
| K2 | frame 0 is the cover, held 0.9 s |
| K3 | caption line in the safe zone; text in the top 270 / rail / bottom 20% |
| K4 | black or blank frames |
| K5 | holds > 2.5/4 s; reveal gaps > 6 s |
| K6 | every word heard as written; clipped first words |
| K7 | onsets; air before questions |
| K8 | dead air and tail |
| K9 | bed 18–22 dB |
| K10 | luma |
| K13 | absolutes; verbatim quotes |
| K14 | caption limits |

Without the Mac, the core checks are three commands:
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt:format=duration,size -of compact "$V"
ffmpeg -hide_banner -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary
ffmpeg -i "$V" -frames:v 1 f0.jpg        # is frame 0 the cover?
```

### 12b. reel-qc: the ONE independent QC (brief in `templates/agents/reel-qc.md`)
**Modes**: `script` (before voicing), `draft` (default, on the 540p draft while the final renders), `delta` (re-check only the fixes and any regressions).

It reads LINT/PREFLIGHT (it never re-measures them), FACTCHECK, the DIRECTOR-TABLE and the taste-gate record. It never claims to have heard audio.

| Gate | Asks |
|---|---|
| **G1 Mechanics** | lint/preflight clean, plus what machines can't see: the picture matches the word (QM5), repeated assets (QM26), contrast (QM14), on-screen numbers = voice (QM24), cover spoilers (QM17) |
| **G2 Story + retention** | hook 0–3 s, topic in the first ~5 words, loop open by ~3 s, re-hook < 25 s, a reveal every 6 s, a drop-off map |
| **G3 Stranger panel** | Riya (20, Pune engineering student), Marcus (31, Seattle engineer, sceptical), Zoya (27, Mumbai film buff), Rajeev (48, Delhi parent, family WhatsApp). Each says STOP or SKIP in ≤ 12 words. Scores: stop 0–4, send 0–4, plus the one change that turns the most SKIPs |
| **G4 Fun** (1–5) | "mza aaya?": name one interesting element in the PICTURE and one in the VOICE. Past rejections: r28 "lecture", r21 "news / AI slop", "ordinary + robotic" |
| **G5 Accuracy** | every claim sourced and hedged |
| **G6 Look** | "Netflix doc poster?", readable at 360 px wide |
| **G7 Sound** | bed, drops, SFX, voice expression |
| **G8 Packaging** | cover, caption, hashtags, CTA |

- **PASS** = no BLOCK or FIX, every gate ≥ 7, average ≥ 8, G4 ≥ 4.
- **Output** `REEL-QC.md`:
  - a verdict line
  - a ranked issue table `# | sev (BLOCK/FIX/NIT) | time | gate | evidence | exact fix` (≤ 5 NITs)
  - the drop-off map
  - the stranger panel
  - the fun gate
  - "already settled"

### 12c. Audience sim
`series/ig-studio/research/sim_reel_2026-12-21.py` on the Mac (not copied into this handbook):
- 20 archetypes ("sim1000"), a length-aware Weibull survival model over the reel's beats, 3,000 runs, seed 20261221.
- Outputs: 3 s hold %, completions, saves, sends, follows and a score.
- Run it on the script (early sim) and on the final. Fix the weakest moment it names.
- Scores: r29 123 · r31 126 · r37 161 · r39 192 · r43 205.
- Without the Mac: run the 4-viewer stranger panel by hand and walk the beats asking "would this viewer still be here?" at 3, 8, 25 and 50 s and at the twist.

## 13. YouTube long-form and Shorts
**Engine: fastvid** (`~/Pojects/Thinksafari/tools/fastvid/fastvid <dir> [long|short|both]`; README copied to `templates/fastvid-README.md`):
- **The only input** is `script.json`:
  - `title`, `voice` am_michael, `speed` 1.02, `music`
  - `short_title` as 2–3 lines split by ` | ` + `short_hl` (the amber keyword line)
  - `short`: the beat ids for the 9:16 Short
  - `beats`: each has `id`, `say`, `v` (2–3 picture queries `provider:term`), and optionally `chip`, `num`, `card`, `hit` (the reveal sentence's words), `music`
  - `titles` (3), `thumbs` (3), `look`: classic / vivid / archive / noir / cool / warm. **Never noir when colour carries the story.**
- **Output**: `long.mp4` (16:9) + `long.en.srt`, `short.mp4` (9:16, burned captions), contact sheets, and `CREDITS.tsv` (paste CC BY / BY-SA credits into the description).
- **Picture providers** (all free, keyless): `mixkit:` (720p video), `nasa:`, `commons:`, `met:`, `cma:`, `rijks:`, `wellcome:`, `ia:`, `ov:`, `aic:`, `smk:`. Use object + culture + era words; prefer named objects and places. A nudity filter is on for museum art, but still check by eye.
- **Speed**: blank page to both videos took 9 m 42 s (w01). Machine time is 3–7 min after the script.
- **Long videos run 8–12 min**: write ~1,500–2,000 words. Length follows the story; never pad.

**The six formats + lanes** (mix 2–3 fields):
1. company deep dives
2. complete timelines
3. cinema investigations (not "ending explained": missed details, symbolism, psychology, philosophy)
4. essay-led (Experimental History, Astral Codex Ten, Works in Progress, Aeon, Quanta, Noema…)
5. unusual curiosity
6. invisible systems

Plus: what-ifs anchored in a real precedent (Carrington 1859, Tambora 1815), books (lead with the human story), luck stories, food, countries, very old companies. **Viewer**: a curious, restless (ADHD-style) mind; a surprise every 30–45 s; no lecture tone.

**Script rules** (STORY-RULES.md, copied to `templates/fastvid-STORY-RULES.md`):
- 0–10 s: a cold open with a concrete object, person or moment, with a date or number, plus one impossible-sounding claim. No "In this video".
- 10–30 s: the stakes, a clock or dilemma, 1–2 explicit questions, and an open loop.
- A mini-reveal before 90 s.
- Chapters of 60–90 s, each with a chip, each opening with a question and ending on a mini-reveal.
- A re-hook every 60–90 s (`hit` line, `num` card, "There was one problem, though").
- **Payoff at 70–80%** (Kurzgesagt 73%), then one complication, then widen.
- End on a callback to the opening image plus one analogy or emotional line, then a comment question card. No "like and subscribe".
- 140–160 wpm. But/therefore, never "and then".
- **Movies**:
  - open on one human moment from the film
  - one question carries the video
  - braid 2–3 real-world threads and go back to the film after each
  - a spoiler line at 0:05
  - quote the film rarely (one short credited line)
  - official stills are OK; **no film clips or score without asking Suraj**

**Pictures:**
- A picture every ~4 s (3–8 s); `v` queries ≈ beat seconds ÷ 4. Hold 6–8 s on money shots.
- **The picture shows the noun in the line.** A mood shot at most 1 in 6, never 2 in a row.
- Change the *kind* of visual every 20–30 s. The same picture never twice, except as the ending callback.
- **Banned clichés**: hoodie hacker, glowing brain, spinning globe, handshake, random clock or hourglass, AI-look render, red-eyed robot, Matrix rain.

**Music:**
- `music_vol` 0.08 with sidechain ducking, each track levelled to −14 LUFS first.
- Switch tracks per chapter mood (≥ 2 switches).
- `hit` only on real reveals, 4–8 per video, never 2 within 20 s, never on a sad line. The music dips to 15% for ~1.6 s around each hit.

**Packaging** (craft/04-attention.md):
- **Title**: ≤ 60 chars (hard max 70), searched words first, one concrete noun, Type I curiosity (the video fully pays it).
  - Proven shapes: "This X … and No One Knew", "Why X…", "How X Got So Y", "The [Mystery] of X", "X vs Y".
  - Suraj's picks: **the searched name + a curiosity twist in brackets**, e.g. "Where Gold Really Comes From (It's Not Earth)", "What Was Really Inside Pandora's Jar".
- **Thumbnail**:
  - 2–4 words that ADD to the title, one amber keyword, ONE focal subject filling ≥ ⅓ of the frame, bright on dark
  - readable at 168×94 px, passes a squint/greyscale test
  - nothing in the bottom-right (timestamp)
  - honest: no overclaim, no nude classical art
  - official film stills are OK
- **Pair test**: do title + cover tell one story and open one question that the first 30 s starts answering?
- **Give Suraj 3 titles + 3 covers with a preview, and mark our pick.** After upload, use Test & Compare; revisit packaging after 48 h if it underperforms.
- **Chapters**: a chip per chapter, 4–8 chapters in a 6–15 min video. Add timestamps to the description. Upload the SRT; long videos have no burned captions.

**QC** (`templates/agents/yt-final-qc.md`, independent):
- **Measures**: wpm 140–160; ~4 s per picture; re-hook gaps ≤ 90 s; ≥ 2 music switches; 4–8 hits; payoff at 70–80%.
- **Scores 1–5**: hook, entertainment, knowledge, interest, story, picture match, music/look, cover+title, Short.
- **PASS** = every score ≥ 3 and average ≥ 4. "Would I want to watch this myself?"
- **Plan first with** `yt-showrunner`: MAKE/SKIP with evidence, a 30 s hook, the spine, the look, a music plan, a picture plan, 3 titles + 3 covers. Topics are ranked by `yt-taste-picker`.

**Retention targets** (6–12 min essays):

| Point | Floor | Good | Great |
|---|---|---|---|
| 30 s | < 60% | 68–72% | ≥ 75% |
| 1 min | < 50% | 58–62% | ≥ 65% |
| 50% mark | < 30% | 38–42% | ≥ 48% |
| End | < 18% | 25–30% | ≥ 35% |
| AVP | < 30% | 38–45% | ≥ 50% |
| Shorts viewed-vs-swiped | < 55% | 65–75% | ≥ 80% |

Diagnosis:
- Low at 30 s: the packaging and hook don't match.
- Good at 30 s but low at 50%: add re-hooks and cut context.
- Low at the end: the payoff was weak or signalled too early.

**Shorts:**
- One self-contained fragment: one fact, one twist, one image. Not a trailer.
- Frame 1 is the hook; say the most surprising sentence in the first 1.5 s.
- 30–50 s (IG mirrors up to 179.5 s). Payoff in the last 3 s, and the last line leads back into the first.
- Link each Short to its parent long video. Shorts can have their own topics.
- Rebuild for 9:16; never letterbox a 16:9 frame.
- Captions 2–3 words, centre, off the bottom ~20% and the right edge.

**Cadence:**
- 2 long videos a day were planned (17:30 and 20:30 IST) during the Dec 15 batch. YT production was paused on 16 Dec to save credits.
- The vidIQ free plan allows **3 YouTube uploads per day**, resetting at 1:30 PM IST.

**Studio settings:**
- Altered or synthetic content = **Yes** when the narration is AI or realistic synthetic material is shown.
- Not made for kids. Category Film & Animation (movies) or Education (27, Shorts mirror).

## 14. Third-party clips, credit and monetization safety
From plan/GROWTH-PLAYBOOK.md §8 and research notes. **Check the live YouTube policy before relying on it.**
- **YPP "inauthentic content" policy** (renamed 15 Jul 2025):
  - Demonetized: "templated storylines" with little narrative or educational value, and mass-produced AI content from generic templates.
  - Fine: series where each video has "a distinct storyline, focus, or concept".
  - It is judged channel-wide.
- **"Reused content"** is separate from copyright and applies even with permission. It needs a meaningful, transformative element. Clip compilations with minimal narration fail.
- **Altered-content label**:
  - Needed for realistic synthetic real people, places or events, or AI music.
  - Not needed for script or thumbnail help.
  - Disclosure doesn't limit reach. We tick it whenever the narration is an AI voice.
- **Content ID**: a claim means blocking or shared revenue, not a strike. Even seconds can be claimed. Transformation is the key fair-use factor.
- **Our safety rules**:
  1. A unique one-line thesis per video.
  2. Templates only for brand elements, never a reused script skeleton.
  3. Narration is our own analysis, never a reading of others' text.
  4. No AI-generated realistic people or events; tick "altered content" if one is ever used.
  5. **Clips under 10 s with narration around them**; prefer stills.
  6. Sources in every description, ready for YPP review at 1K subscribers and 4K hours.
  7. Every remake keeps an originality log (new sources, structure, our narration) and answers ≥ 2 questions or corrections from the original's comments.
- **Handling a source clip** (e.g. a YouTube or Facebook interview):
  1. Find the exact second (`docclips find "phrase" --in <url>`, or the auto-subtitles).
  2. Cut only that bite, **≤ 8 s** (most are 2–5 s): `docclips cut URL start end --fit card` (a 16:9 band plus a channel/date/title card) or `--fit blur`.
  3. Put the speaker's name and date in a lower third (2.4 s) and a source chip, and credit it again on the end card and in the caption.
  4. Our narration sets the bite up and comments after it. Never replay a long stretch.
  5. The quote is verbatim in FACTCHECK.md with date and context. Never cut a quote so its meaning changes.
  6. Use official or primary feeds first (government = PD). News uploads are tier 3. Never get around bot blocks.
- **Film material**: official stills are OK (Suraj takes the risk). Film clips, trailers, scores and studio logos need his ask. Company or creator footage is OK where the reference itself used it, credited "Video: <owner>", and kept local, never in a public repo.

## 15. Posting and distribution
- **Our lane posts at most 1 reel per day, at 12:30 UTC (18:00 IST).** A separate cloud pipeline posts @thinksafari at 13:00 and 21:00 IST. **Always check the scheduled-post list first** (vidIQ `social_post_list`) so posts don't collide, and spread them out so each gets reach. **Caveat**: the cloud lane schedules through a different vidIQ login, so its posts do NOT appear in this lane's `social_post_list`. Also look at the live @thinksafari grid (or ask Suraj) before taking a slot; it also posts Mon 09:00 IST (AI week briefing) and a Sat 08:00 IST carousel.
- **Every IG reel also goes to YouTube Shorts** at the same time: title ≤ 100 chars ending "#Shorts", categoryId 27, public. Check that the YT destination has `publishAt` set before publishing. The IG caption links to YouTube.
- IG file ≤ 100 MB (we aim for ≤ 90). Re-encode if it is bigger (crf 22, or 2-pass at ~88 MB).
- **Caption**: the hook again, then context, then one prompt; ≤ 5 hashtags; credits and disclosures ("Illustrations are AI-generated. Voice: AI voice (open source)." / "Fan explainer, not affiliated." / photo and clip credits). Turn on IG "AI info" for AI images. Run experiments as **Trial Reels**.
- **Instagram algorithm** (IG-ALGO-2026):
  - originality = our voice + our edit + our analysis (credit alone is not enough)
  - first-3 s hold, watch-through, sends, saves
  - political and social topics get limited reach
- Schedulers: vidIQ (IG + YT) or Metricool (backup, LinkedIn). Beat-edit and song reels: Suraj uploads himself. Never post anything Suraj said to hold.

## 16. Pre-flight checklist
The mistakes that cost the most fix rounds (QC-MISTAKES.md top 10, plus the rest). Tick every item before asking for QC:

1. **QM1 Claims**: no absolute stronger than its source ("reported", "about", "historians read"). Every number is in FACTCHECK.md.
2. **QM3 No blank or half-empty frames**: no placeholder, no frame that looks like "image didn't load".
3. **QM4 No text on text.** Captions never collide with chips, cards or the header.
4. **QM2 Text size**: captions ≥ 54 px, must-read ≥ 52, chips ≥ 40, nothing < 28. Readable on a phone at 360 px wide.
5. **QM6 Pace**: no hold > 2.5 s without a change; a reveal at least every 6 s; cut count within 20% of the reference.
6. **QM12/13 Safe zones**: nothing above y 270, below y 1536, or under the rail (x ≥ 918, y ≥ 1100).
7. **QM5 The picture shows what the voice says**, within ±0.25 s.
8. **QM7/QM35 Voice**: names respelled; whisper large-v3 hears every word; soft starts get 0.18 s of pre-roll; no clipped first word.
9. **QM8 Quotes**: verbatim, sourced; no spliced receipts.
10. **QM25 Bed**: 18–22 dB under the voice; no phrase < 8 dB under; no 5 s stretch > 26 dB under unless it is a planned drop.
11. **QM15 Frame 0 is the cover**, held ≥ 0.9 s (we use 1.0–1.35 s) with the voice under it.
12. **QM10 No ghost crossfades** (a half-visible previous frame).
13. **QM11 End**: CTA held ≥ 2.5 s; the reel ends ≤ 1.2 s after the last word (≤ 1.5 s after the payoff for clips-only).
14. **QM17 Cover doesn't spoil the reveal.**
15. **QM24 On-screen numbers = spoken numbers.**
16. **QM26 No repeated asset** except deliberate callbacks.
17. **QM29 Brightness**: mean luma ≥ 55.
18. **QM34 Spec**: 1080×1920, 30 fps, −14 LUFS, true peak ≤ −1.5 dBTP, ≤ 90 MB.
19. **Timing guard**: `timing.json` is newer than every voice file, and the aligner gets 16 kHz audio (the 24 kHz bug made pictures trail by 3.3 s).
20. **G4 Fun**: name one interesting element in the picture and one in the voice. If you can't, it isn't ready.
21. **Disclosures and credits** are in the caption; music is licensed for the platform; no copyrighted song is scheduled by us.

## 17. Phone or cloud vs needs the Mac
| Task | On the Mac | Phone / cloud substitute |
|---|---|---|
| Topic research, evidence, outlier proof | vidIQ outliers, yt-dlp, IG reads in the logged-in browser pane | Web search plus the vidIQ connector, if connected (outlier search, IG profile reels) |
| Script, DIRECTOR-TABLE, lines.json / episode.json / script.json | any | **fully doable in claude.ai**: this is most of the creative work |
| Fact-check | fact-checker agent | web search; the same output table |
| Stranger panel, sim | agents + `sim_reel_2026-12-21.py` | the 4 personas by hand (§12b); a beat-walk instead of the sim |
| AI illustrations | Canva MCP (generate-image → design → export 1620 px) | the Canva connector works from any Claude with Canva connected; or any image model with the STYLE block. Record which tool and disclose |
| Painting source images | Commons / museum downloads | the same (Commons, Met, Rijksmuseum, NGA open access) |
| Voice: Kokoro | local venv, seconds | Colab / any Python: `pip install kokoro soundfile` (VOICE.md §A) |
| Voice: Chatterbox Voice 3 | local MPS, 8–40 s per take | a cloud GPU (Colab T4): `pip install chatterbox-tts`; make the Kokoro reference first (VOICE.md §B). No GPU: Kokoro am_michael fallback, and tell Suraj |
| Whisper check | faster-whisper large-v3 on MPS | faster-whisper on Colab; or `small.en` on CPU for a rough check, then large-v3 later |
| Render (reelkit, templates) | Chrome + ffmpeg pipeline, chunk cache | **needs the Mac** (or a Linux box with the same repo, Node + Chrome + ffmpeg + the venvs; see templates/README.md). From the phone: prepare all JSON, then hand off |
| Real clips (docclips) | yt-dlp + Playwright | yt-dlp in any cloud shell; respect ≤ 8 s and credits |
| Music | Epidemic library (local, licensed) | pick by name from notes; Suraj adds in-app music; never upload Epidemic files to public places |
| Lint / preflight | tools/preflight | the three ffprobe/ffmpeg commands in §12a + manual zone checks on a contact sheet |
| Posting / scheduling | vidIQ connector, built-in browser | vidIQ connector from any Claude where it is connected; check the post list first; never post unasked |
| Studio boards (IG Studio :8791, YT Studio :8790, board :8823, review :review.py) | local web apps | not available; send Suraj files or links |

## 18. File map on the Mac
- **Instagram**: `~/Projects/ai-signal/series/ig-studio/`
  - `reels/<rNN-slug>/` (one folder per reel: PLAN, lines.json / episode.json / shots.json, DIRECTOR-TABLE, FACTCHECK, COVER-PICK, TIMES.json, `out/`)
  - `templates/<format>/`
  - `rules.json`, PROCESS.md, FAST-LANE.md, LEARNINGS.md, QC-MISTAKES.md, STORY-MECHANICS.md, STORY-ARC-PLAYBOOK.md, IG-ALGO-2026.md, CINEMATIC-PLAYBOOK.md, REMAKE-KIT.md, R13-PLAYBOOK.md, TOPIC-EVIDENCE-GATE.md
  - `learn-refs/` (saved reference reels; not to be redistributed)
- **Tools**: `~/Projects/ai-signal/tools/`: `reelkit`, `preflight`, `tastegate`, `docclips`, `voice-clone`, `parallax`, `cutout`, `depth`, `livecover`, `earshot`, `review` (board.py :8823, review.py with timestamped notes → `<video>.REVIEW.md`), `mac-guard` (one heavy job at a time), `speed`, `media_fetch.py`.
- **YouTube**: `~/Pojects/Thinksafari/` (yes, "Pojects"):
  - `tools/fastvid/` (README, STORY-RULES, CRAFT-RESEARCH, CREATOR-ANGLES)
  - `whatif/` (FEEDBACK-LESSONS.md, PIPELINE-MISTAKES.md)
  - `craft/` (00-MACHINE.md, 03-sound.md, 04-attention.md, LESSONS.md)
  - `plan/` (SURAJ-INTENT.md, GROWTH-PLAYBOOK.md)
  - `dune/`
- **Agents**: `~/.claude/agents/` (reel-qc, yt-final-qc, yt-showrunner, yt-taste-picker) and `~/Projects/ai-signal/.claude/agents/` (reel-director, ig-stranger-panel, ig-taste-guardian, fact-checker). Copies are in `templates/agents/`.
- **Memory index** (standing rules): `~/.claude/projects/-Users-surajpandita-Projects-ai-signal/memory/MEMORY.md`.

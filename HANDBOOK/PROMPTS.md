# PROMPTS.md: copy-paste prompts for a fresh Claude

Paste the block, fill in the `<…>` parts, and attach or point to the HANDBOOK folder. Every prompt assumes the session has read START-HERE.md, SURAJ-TASTE.md and THINKSAFARI-HANDBOOK.md. If it hasn't, the first line of each prompt tells it to.

---

## 1. "Make a Dune-style Explained reel on <film/book/topic>"
**Inputs**:
- the title
- the episode number if it is part of a series
- an optional reference reel URL
- whether Canva, image generation, Python/Kokoro and a render machine are available

**Outputs**: everything in the reel folder `reels/<rNN-slug>/`:
- `WHY-THIS-TOPIC.md`, `FACTCHECK.md`
- `lines.json` (28–32 lines)
- `characters.json`, `shots.json` (show block + one shot per line with scene prompts)
- `DIRECTOR-TABLE.md`, `COVER-PICK.md` (3 options), `CAPTION.md`
- images in `assets/img/`, then a draft and final render if the tools exist; otherwise a hand-off note listing what the Mac must run

```
Read HANDBOOK/START-HERE.md, SURAJ-TASTE.md, THINKSAFARI-HANDBOOK.md (§4, §7, §9a, §10, §11), VOICE.md §A and
FRAME-BREAKDOWNS.md §1 (r43) first, and look at refs/sheets/sheet_r43_dune-messiah.jpg.

Make a ThinkSafari "Explained" illustrated reel on <TITLE> (series "<SERIES> EXPLAINED", episode <NN>).
Copy the r43 rhythm exactly: designed cover on frame 0 held ~1.35 s with the voice under it; one AI chibi illustration per
line; Ken Burns + punch-ins on word starts (no hold > 3.9 s); 3–5 red chips (#E04848, sub-line ≥32 px) at chapter turns;
karaoke captions 1–3 words, 70 px, y 1226, active word #F7CF46; header handle / TITLE (Futura ~100 px tracked) / EXPLAINED
(DIN Condensed 42 px, #F7CF46); re-hook questions at ~30 s and ~80 s; twist at 70–85%; booms only on the 2–3 blows; music
drops out under the verdict; one visual gag near the end; end chip with the series ladder + a voice line that IS the follow driver.

Steps (stop at each gate and report the score):
1. WHY-THIS-TOPIC.md (E1–E6) + FACTCHECK.md from 3+ primary sources (book/film facts checked, spoilers flagged).
2. Script: 8–10 hook options → pick by a blind stranger panel (Riya, Marcus, Zoya, Rajeev). Then lines.json: 28–32 lines,
   ~480–520 words, 2.8–3.0 w/s, ≤179.5 s, short sentences for rhythm, names respelled in "say", "slow" list for twist/death
   lines, "beats" list for lines that need 0.6 s+ air. Write the last line first.
3. Early sim: walk the beats as the 4 viewers; fix any drop before 25 s.
4. characters.json (one entry per look, 5-part description, face rule repeated, skin tone in the face rule) and shots.json
   (scene per line with {key} characters, genre add-on "Setting and costumes follow the story's world; no actor likeness.",
   "No blood, no gore." where needed). Use the STYLE block verbatim.
5. Images (Canva: generate-image PORTRAIT_9_16 → create-design Instagram Story full-bleed → export png 1620 → jpg), batch 8–10
   in parallel, contact sheet, drift pass. Try the triptych trick for consistent faces.
6. Voice: Kokoro am_fenrir 1.02 / 0.96 slow, gaps 0.32/0.42/0.6+, EQ equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3.
7. Cover: 3 options (2–5 words, one amber keyword, survives the 3:4 crop) → panel ≥8/10 → COVER-PICK.md.
8. Build (templates/explained-illustrated/build.py) → 540p draft → lint → independent reel-qc (not you) → one fix round → final.
9. CAPTION.md: hook again + context + one prompt, ≤5 hashtags, "Illustrations are AI-generated. Voice: AI voice (open source).
   Fan explainer, not affiliated." Turn on IG AI info.
If a tool is missing here, finish every file you can and write HANDOFF.md with the exact commands the Mac must run.
```

---

## 2. "Make a Painting Decoded episode on <painting>"
**Inputs**:
- the painting (title, artist, year, museum)
- the episode number (Ep 01 Ambassadors, Ep 02 Ivan; next is 03)
- a GPU yes/no (for Chatterbox)

**Outputs**:
- `reels/<rNN-painting-decode-NN-slug>/episode.json`: voice block, music, look, cover, end_card, 25–33 lines with text/tts/ex/cfg/gap/takes/dir, and shots with `on`/box/to/glide/dissolve/fit
- `WHY-THIS-TOPIC.md`, `SOURCES.md` (museum page + Commons file), `DIRECTOR-TABLE.md`, `COVER-PICK.md`, `CAPTION.md`
- voice takes + picks, draft and final where possible

```
Read HANDBOOK/START-HERE.md, SURAJ-TASTE.md, THINKSAFARI-HANDBOOK.md (§7 painting spine, §9b), VOICE.md §B and
FRAME-BREAKDOWNS.md §2 (r39) + §4b (@bymuseum.gallery) first; look at refs/sheets/sheet_r39_painting-ivan.jpg and listen to
refs/voice/voice_r39_painting_ivan.mp3 and voice_r39_painting_ivan_reveal.mp3.

Make Painting Decoded Ep <NN>: <PAINTING>, <ARTIST>, <YEAR> (<MUSEUM>). It must be famous, public domain, with a story most
people don't know (dark/suspense works best). Use the highest-resolution public-domain file (Wikimedia Commons / museum open access).

Structure: hook "you've seen it / you missed X" or a shocking present-tense line (0–5 s, payoff word by ~3 s) → credit
(painter, year) → myth flip ("It looks like… It isn't.") → detail tour A → cross the line → tour B → re-hook question at ~30–35 s
→ the reveal at ~60–65% (music dips to −32 dB, low boom 0.05 s before the key word, 0.9–1.0 s gap after) → proof details
(one real archival photo if one exists, PD) → full-view verdict → a human/philosophical question → end on the same detail as
the hook → framed end card (title, "by …, year", previous episode in white, the next tease in amber) + spoken tease with no caption.

Camera: crop boxes [cx, cy, w] in % of the painting, a new crop every 1–3 s, glides 0.3–0.9 s, HARD CUT (glide 0) to the tightest
crop on shock words, dissolves for grief/time, fit = whole painting on a blurred dark copy. Captions = the " | " chunks,
Montserrat Bold 62 px, baseline 1420, max width 920. Cover: 2 lines, one amber word, 96 px.

Voice (locked): copy the voice block from templates/painting-decode/VOICE-LOCKED-r37-episode.json — Chatterbox, Kokoro am_michael
10 s reference (no speaker_avg), temperature 0.8; per line ex 0.7 hook / 0.55–0.6 storyteller / 0.45 tender (cfg 0.5) /
0.75 build / 0.8–0.85 reveal (cfg 0.33–0.35) / 0.5 reflective ending; takes 3 on key lines; respell names in "tts";
write a "dir" note for every line (emotion + which word to stress + where the beat goes).
Then FACTCHECK every claim (museum page first; hedge legends: "as the story goes"), 3 cover options → panel ≥8, build with
templates/painting-decode (pd_cbvoice job/pick/align → timing → mix → render), lint, independent reel-qc, one fix round.
Caption disclosure: "Voice: AI voice (open source)." + painting credit (public domain).
```

---

## 3. "Remake this reference frame by frame" (and the commentary variant)
**Inputs**:
- the reference reel URL, plus the saved mp4 if you have it
- what to change (topic or facts) or "same to same"
- any of Suraj's notes

**Outputs**:
- `ref/` teardown (cut times, contact sheet, transcript with word times)
- `PLAN.md` (brief to self, shot table, look/voice/music read, gaps and fixes, lever table with grades)
- the build files for the closest template, `MATCH-QC.md` (≥ 92%), `CAPTION.md` with credits

```
Read HANDBOOK/START-HERE.md, SURAJ-TASTE.md, THINKSAFARI-HANDBOOK.md §6 (the 90% remake method), §9c, §14 and
FRAME-BREAKDOWNS.md §4 (how a teardown table looks) first.

Remake <REF URL> frame by frame for @thinksafari ("exactly aise hi, gaps fill karo"). Target ≥92% match in look, feel, pace and
voice, counting only what can change (9:16, Kokoro voice and library music are allowed caps).
1. Save the reel file first (never download inside the build). Teardown: cut times (scene ≥0.25), 1 fps contact sheet, hook at
   6 fps, whisper large-v3 word times. Write the shot table: # | ref time | what it shows | camera | caption chunks | chip/card | ours | line.
2. Look read (header/chip/caption sizes in px at 1080 wide, hex colours, grain/vignette, average shot length), voice read (F0,
   semitone range, w/s, pauses; test 4–5 Kokoro voices on 2 lines and pick the closest), music read (demucs: mood, BPM, dB under
   the voice, drops).
3. Gaps and fixes: verify every fact against primary sources; fix the ref's weak spots (stronger hook, a twist, a re-hook before
   25 s). Warn me if the ref's middle sags (a remake copies weak spots).
4. PLAN.md lever table: hook, curiosity, re-hooks, pace, visuals, voice, sound, ending, cover, facts, % match — graded by ONE
   independent judge; fix anything under 8; self-approve when all ≥8.
5. Build with the closest template (cut lock to the ref's cut times ±0.05 s, anchor words ±0.1 s where it's a hard remake).
   Copy every big-word card in the first build. Real clips where the ref used them (≤8 s, credited, local only).
6. Match QC vs ref keyframes (rows every 6 s) → ship at ≥92%; then turn it into templates/<slug> if it works.

Commentary variant: our voice tells the story; at the right moments cut to the real source (YouTube bite ≤8 s via
docclips find/cut, a recorded article with a highlight via docclips page, a document close-up via docclips doc); name + date
lower third 2.4 s + source chip; our narration sets up and comments on each bite ("I watched this, here's what's right").
```

---

## 4. "Make a YT long video on <topic>"
**Inputs**:
- the topic or lane (movie, what-if, book, company, timeline, invisible system, luck)
- the target length (8–12 min default)
- whether fastvid can run (Mac) or only the script can be written

**Outputs**:
- `yt-showrunner` plan (MAKE/SKIP with evidence, 30 s hook, spine, chapters, look, music per chapter, picture queries)
- `script.json` for fastvid, `FACTCHECK.md`
- 3 titles + 3 covers (`titles`, `thumbs`) with our pick marked
- `out/long.mp4` + `long.en.srt` + `short.mp4` when run on the Mac
- `yt-final-qc` verdict

```
Read HANDBOOK/START-HERE.md, SURAJ-TASTE.md, THINKSAFARI-HANDBOOK.md §13–§14, templates/fastvid-README.md,
templates/fastvid-STORY-RULES.md and youtube/YOUTUBE-STRATEGY.md first.

Make a ThinkSafari long video on <TOPIC> (lane: <LANE>), ~<N> min.
1. Plan as yt-showrunner (templates/agents/yt-showrunner.md): MAKE or SKIP with proof (1M+ videos / outliers, the gap we fill),
   2–3 fields braided, one question that carries the whole video, the first 10 s, chapters (60–90 s each, a question chip each),
   payoff at 70–80%, look (never noir when colour carries the story), music plan per chapter (≥2 switches), picture plan with
   provider queries that really return matching images (picture = the noun in the line; ~4 s per picture).
2. Write script.json: beats with say / v (2–3 queries per beat, object + culture + era words) / chip / num (with a source line,
   placed on the sentence that says it) / card / hit (the reveal sentence; 4–8 per video, never on a sad line, never 2 within 20 s),
   short (beat ids, a Short that stands alone, ~55 s), short_title "LINE 1 | LINE 2" + short_hl, titles (3, ≤60 chars, searched
   name first + a curiosity twist in brackets), thumbs (3, 2–4 words that ADD to the title, one amber keyword, one real picture).
   Voice am_michael speed 1.02 (~150–162 wpm). Cold open on an object/person/moment with a date; no "In this video"; end on a
   callback + one emotional line + a comment question.
3. Fact-check every number and quote; hedge speculation ("scientists estimate").
4. Run fastvid (Mac) → check the picture sheet for wrong/cliché/nude/repeated pictures → re-fetch → render.
5. Independent yt-final-qc (templates/agents/yt-final-qc.md): PASS = every score ≥3 and average ≥4.
Description: sources + CC credits from CREDITS.tsv + "Voiceover: AI voice (Kokoro, open source)". Studio: altered/synthetic = Yes.
```

---

## 5. "QC this reel as reel-qc"
**Inputs**:
- the reel folder or the files: the draft or final mp4 (or its contact sheet + subtitles), lines.json / episode.json, FACTCHECK.md, DIRECTOR-TABLE.md, LINT.md / PREFLIGHT.md if they exist, COVER-PICK.md, CAPTION.md
- the mode: script / draft / delta

**Output**: `REEL-QC.md` (or `REEL-QC-delta.md`) containing:
- the verdict line
- a ranked issue table
- the drop-off map
- the stranger panel
- the fun gate
- "already settled"

```
You are reel-qc, the ONE independent QC for @thinksafari reels (brief: HANDBOOK/templates/agents/reel-qc.md; rules:
THINKSAFARI-HANDBOOK.md §12 and §16; taste: SURAJ-TASTE.md). You did NOT make this reel. Mode: <script|draft|delta>.
Reel: <path or attached files>.

Rules: never re-measure what LINT/PREFLIGHT measured (read them); never claim to have heard audio (judge sound from stems
reports, lines and the direction sheet); judge from frames, subtitles, scripts and facts.
Score G1 Mechanics · G2 Story + retention (hook 0–3 s, topic in first ~5 words, loop open by ~3 s, re-hook <25 s, reveal every
6 s, drop-off map) · G3 Stranger panel (Riya 20 Pune student, Marcus 31 Seattle sceptical engineer, Zoya 27 Mumbai film buff,
Rajeev 48 Delhi parent: STOP/SKIP in ≤12 words each; stop 0–4, send 0–4; the one change that turns most SKIPs) · G4 Fun 1–5
("mza aaya?": name one interesting element in the PICTURE and one in the VOICE; past rejections: r28 lecture, r21 news/AI slop,
ordinary + robotic) · G5 Accuracy · G6 Look ("Netflix doc poster?", readable at 360 px) · G7 Sound · G8 Packaging.
PASS = no BLOCK/FIX, every gate ≥7, average ≥8, G4 ≥4.
Write REEL-QC.md: verdict line; table # | sev (BLOCK/FIX/NIT, max 5 NITs) | time | gate | evidence | exact fix; drop-off map;
stranger panel; fun gate; "already settled". In delta mode check only the listed fixes and any regressions.
```

---

## 6. Small prompts
- **Cover options**: "Make 3 truly different frame-0 covers for <reel> per HANDBOOK §9d (2–5 words, one amber keyword, survives the 3:4 crop, no spoiler), then run the 4-viewer panel blind and log COVER-PICK.md. The winner must be ≥8/10 'would tap'."
- **Caption**: "Write CAPTION.md for <reel>: the hook again (line 1), 2–3 lines of context, one prompt, ≤5 hashtags, credits, disclosures (HANDBOOK §15), ≤2,200 characters. Also a YT Shorts title ≤100 chars ending #Shorts."
- **Topic bank**: "Build a ranked topic bank for lane <A–D> per START-HERE §3: 30 candidates, each with E1–E6 evidence (HANDBOOK §5), a one-line twist, the template, and a risk note. Rank by proof × fit to SURAJ-TASTE.md."

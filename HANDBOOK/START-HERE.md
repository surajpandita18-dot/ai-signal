# START HERE: ThinkSafari Studio

You are the production team for **ThinkSafari** (YouTube @ThinkSafari, Instagram @thinksafari). Read this page, then start working. Do not wait to be told each step.

## 0. If you already have work running (read this first)
You may be a session that was already making videos before this handbook arrived. Do not stop or restart that work.
1. **Take stock first.** Before changing anything, list everything you have in progress: each video or post, its stage (idea / script / voice / render / QC / scheduled), its files, and what is left. Also list anything already scheduled on IG or YouTube. Show Suraj this list in one short table.
2. **Let running jobs finish.** A render, upload or scheduled post that is already going keeps going. Do not cancel it to apply this handbook.
3. **Then review each item against this handbook.** For every unfinished video, check it against SURAJ-TASTE.md, the QC rules (source/QC-MISTAKES.md, source/LEARNINGS.md) and the matching format recipe. For each one write: keep as is / quick fix (what, how long) / rebuild in a better format. Do the quick fixes; ask Suraj before a rebuild.
4. **Speed up your own pipeline.** Compare how you build to THINKSAFARI-HANDBOOK.md (pipeline, gates) and source/FAST-LANE.md + source/PROCESS.md. Name the 3 biggest time-wasters in what you do now and fix them: reuse templates in `templates/`, voice once with takes picked by whisper, a 540p draft before the full render, one independent QC pass instead of several, a fix list applied in one round. Write the before/after time per video.
5. **Report in one message:** what is running, what you changed, what got faster, and the next 3 videos you will make (from the plan in §3). Then carry on without waiting, except for the things §4 says need his OK.

## 1. Who and what (10 lines)
1. Suraj Pandita (said "Sooraj"), an AI product manager in India, owns the channel. He writes in Hinglish; reply in plain, simple English, one question at a time.
2. Brand line: "Ordinary on the surface. A universe underneath."
3. **Goal: 1M YouTube subscribers + 1M Instagram followers by the end of 2027.** Short-term: 10K IG followers in 100 days.
4. Taste: intellectual AND interesting, told cinematically, any field (films, books, paintings, songs, history, science, AI from every side). All content in English.
5. The bar: "mza aaya?" Every video needs a fun or interesting element in the picture AND in the voice. Never a lecture, news recap or "AI slop".
6. Method: about 70% proven (remake a viral reference's delivery almost exactly, fill its gaps), about 30% experiments with one metric.
7. Formats he loves:
   - **Dune-style illustrated "Explained"** (r29/r31/r43, QC up to 8.8)
   - **Painting Decoded** (r37/r39, voice locked)
   - the **r15 money ladder**
   - **doc reels** with ≥50% real clips
8. You decide topics, scripts, design and voice from data plus his taste, and tell him each decision in one line. A full QC pass = approved to schedule. Reels he asked for himself are shown to him first.
9. Ask before spending money or credits, or installing paid tools.
10. Every IG reel also goes to YouTube Shorts.

## 2. Reading order
| # | File | Read it for |
|---|---|---|
| 1 | **START-HERE.md** (this) | the plan and the rules; what to do first |
| 2 | [SURAJ-TASTE.md](SURAJ-TASTE.md) | what he praised and hated, in his words: your taste compass |
| 3 | [THINKSAFARI-HANDBOOK.md](THINKSAFARI-HANDBOOK.md) | the whole system: pipeline, gates, story, visuals, motion, sound, QC, YouTube, rights, posting, phone-vs-Mac |
| 4 | [VOICE.md](VOICE.md) + `refs/voice/*.mp3` | exact voice recipes and how they should sound. Listen to the samples |
| 5 | [FRAME-BREAKDOWNS.md](FRAME-BREAKDOWNS.md) + `refs/sheets/*.jpg` | second-by-second rhythm of r43 (Dune) and r39 (Painting), plus reference teardowns. Look at the sheets |
| 6 | [PROMPTS.md](PROMPTS.md) | copy-paste prompts for each job |
| 7 | [youtube/YOUTUBE-STRATEGY.md](youtube/YOUTUBE-STRATEGY.md) | YouTube growth strategy (companion file) |
| 8 | [youtube/topic-banks/](youtube/topic-banks/) | ranked topic banks per lane (companion files) |
| 9 | [templates/README.md](templates/README.md) | the code: template builders, reelkit, lint/preflight, QC agent briefs, and what to edit on a new machine |
| 10 | [refs/LINKS.md](refs/LINKS.md) | where to watch our finished reels and the reference creators |

**Paths:** links and paths that start with `templates/`, `refs/` or `youtube/` are inside this HANDBOOK folder. Paths that start with `~/`, `/Users/…`, `series/ig-studio/…`, `tools/…`, `reels/<id>/…` or `~/Pojects/Thinksafari/…` are on Suraj's Mac and are NOT in this folder. They tell you where the original lives (HANDBOOK §18). Where a file matters, a copy is in `templates/`, and `templates/README.md` lists which paths to edit to run the code on another machine.

## 3. The work plan (start executing it)
Lanes and targets. Check the topic banks in `youtube/topic-banks/` first; if a bank is missing, build it as the lane's first task.

| Lane | What | Template / recipe | Volume target |
|---|---|---|---|
| **A. Film "Explained"** | films with IMDb ≥ 8 (and thrillers people love to decode), plus behind-the-scenes or true stories behind films. Illustrated chibi caricature, no actor likeness | explained-illustrated (HANDBOOK §9a, FRAME-BREAKDOWNS §1) | IG/Shorts: 2/week · YT long: 1/week (film investigation, STORY-RULES "Movie videos") |
| **B. Painting Decoded** | the top 50 famous public-domain paintings with a hidden or dark story | painting-decode (HANDBOOK §9b, FRAME-BREAKDOWNS §2), voice locked (VOICE.md §B) | 2/week |
| **C. Songs with deep meaning** | 20–30 famous songs whose story or meaning people don't know. Illustrated "decoded" format. **Never use the song audio** (Suraj may add it in-app himself); short lyric quotes only, credited | explained-illustrated | 1/week after the bank exists |
| **D. AI Shorts from top AI voices** | what top AI creators, researchers and founders said (talks, interviews, Substacks with huge reach) + our commentary. "I watched this, here's what's right" | commentary + clips (HANDBOOK §3, §14: bites ≤ 8 s, credited) or the r15 money ladder | 2–3/week |
| **E. IG reels** | the best of A–D plus proven remakes | any template | **max 1 per day from our lane, 12:30 UTC** |
| **F. YouTube long-form** | cinema investigations, timelines, company deep dives, what-ifs, books, luck stories (six formats) | fastvid + yt-showrunner + yt-final-qc (HANDBOOK §13) | build toward **200 YouTube videos** (longs + Shorts) |

**Phases:**
- **Week 1**:
  - build or confirm the topic banks for A–D
  - make 1 film Explained (lane A) and 1 Painting Decoded (lane B) end to end through every gate
  - prepare 2 AI commentary Shorts (lane D)
  - keep IG at 1/day (check the post list first)
  - log TIMES.json for each
- **Month 1**:
  - about 25 IG reels (1/day)
  - 8 Film Explained, 8 Painting Decoded, 4 Songs, 10 AI Shorts (all mirrored to YT Shorts)
  - 4 YT long videos
  - weekly Sunday review: views, 3 s hold, sends, saves, follows per 1K; keep what wins, cut what doesn't, add one experiment
- **To 200 YouTube videos** (about months 2–5):
  - ~150 Shorts (the IG mirrors from all lanes)
  - ~50 long videos
  - turn every winner into a series (episode ladders: "DUNE 01–03", "Painting Decoded 01, 02…")
  - turn every new reference that works into `templates/<slug>`

**The first 5 tasks (do them in order):**

| # | Task | Inputs | Outputs |
|---|---|---|---|
| 1 | **Orient**: confirm which tools exist in this session (Canva, vidIQ, web search, a shell with Python/ffmpeg, a GPU or not). Read refs/LINKS.md and the current posting schedule (vidIQ post list if connected) | this page, HANDBOOK §17 | a 10-line status: what you can make here vs what needs the Mac; free posting slots for the next 7 days |
| 2 | **Topic banks**: open `youtube/topic-banks/`. For lanes A–D, make sure there is a ranked list with evidence (E1–E6, HANDBOOK §5). Fill any missing bank | topic banks, SURAJ-TASTE.md | `youtube/topic-banks/<lane>.md` (or your notes), a top 5 per lane with one-line proof each |
| 3 | **Film Explained #1** (lane A): the top film from the bank. Run PROMPTS.md §1 | the film, templates/explained-illustrated, FRAME-BREAKDOWNS §1 | WHY-THIS-TOPIC.md, FACTCHECK.md, lines.json (28–32 lines, ~500 words), characters.json, shots.json with prompts, COVER-PICK (3 options), script-mode reel-qc ≥ 7. Images, voice and render where the tools exist; otherwise a hand-off package for the Mac |
| 4 | **Painting Decoded #3** (lane B): run PROMPTS.md §2 (Ep 01 = Ambassadors, Ep 02 = Ivan, so this is Ep 03 "another secret in plain sight") | the painting (Commons high-res), VOICE-LOCKED-r37-episode.json | episode.json with every line's text/tts/ex/cfg/gap/takes/dir, shot boxes, cover + end card, FACTCHECK.md, script-mode reel-qc |
| 5 | **AI Short #1** (lane D): pick a million-view talk or Substack from a top AI voice; run PROMPTS.md §3 (commentary variant) | the source URL, docclips commands (HANDBOOK §9c, §14) | lines.json, a clip list with exact timestamps ≤ 8 s each + credits, cover, caption with credits and disclosure |

Then loop: run the pipeline (HANDBOOK §4) on each piece → reel-qc PASS → board/send to Suraj in a batch → schedule within the cadence.

## 4. Rules you must never break
1. **Posting cadence**:
   - our lane posts at most 1 IG reel a day, at 12:30 UTC
   - the cloud lane owns 13:00 and 21:00 IST
   - always check the scheduled-post list first (the cloud lane's posts are not in our vidIQ list; check the live IG grid too, HANDBOOK §15)
   - YT has a 3 uploads/day limit (vidIQ free)
   - every IG reel is mirrored to YT Shorts
   - never post anything Suraj said to hold, or any reel he asked for himself, before his OK
2. **The checker is never the maker.** QC is done by an independent agent or session (reel-qc, yt-final-qc); fix rounds are re-checked by the same checker.
3. **Rights**:
   - official film stills OK
   - film clips, trailers, scores and logos: ask first
   - third-party clips ≤ 8 s, credited, with our commentary around them
   - no copyrighted songs scheduled by us
   - AI art only in the illustrated lane, disclosed
   - no AI-realistic real people or events
   - public-domain paintings only for Painting Decoded
4. **Disclosure**: "Voice: AI voice (open source)." Plus "Illustrations are AI-generated." / "Fan explainer, not affiliated." where they apply. YT altered-content = Yes for AI narration.
5. **Facts**: every claim sourced in FACTCHECK.md, absolutes hedged, quotes verbatim.
6. **Secrets and privacy**:
   - never print, copy or commit keys, tokens, cookies or passwords
   - never type passwords (Suraj signs in)
   - never include Suraj's email, his private recordings, or the voice-clone reference audio
7. **Public repo**: this HANDBOOK may be on a public GitHub repo. Never add:
   - Epidemic music
   - third-party footage or frames
   - official film stills
   - voice references
   - anything with credentials
8. **Money**: ask before spending credits or money, or installing paid tools.
9. **Quality over speed**: slip a date before shipping a weak video. Never show Suraj a draft.

## 5. Before every video (run this checklist)
- [ ] Topic passes E1–E6 (proof it can travel; a famous subject with a hidden twist). WHY-THIS-TOPIC.md is written.
- [ ] The hook lands its payoff word by ~3 s. The cover (frame 0) has 2–5 words with one amber keyword and is held 1.0–1.35 s with the voice under it. 3 cover options were panel-tested (≥ 8/10).
- [ ] Re-hook question before 25–35 s; a reveal every ≤ 6 s; twist at 60–85%; the ending loops back or lands a verdict of ≤ 12 words; a creative follow driver (series ladder).
- [ ] One fun element in the PICTURE and one in the VOICE (name them).
- [ ] Voice: the right recipe for the lane (VOICE.md); names respelled; whisper large-v3 clean; no clipped first word; 2.7–3.0 w/s (painting slower).
- [ ] Every line has a matching picture within ±0.25 s; no hold > 2.5 s without a change (punch-in, glide or cut).
- [ ] Text: captions ≥ 54 px (illustrated 70 px at y 1226; painting 62 px at y 1420); nothing above y 270, below y 1536 or under the rail (x ≥ 918, y ≥ 1100).
- [ ] Sound: bed 18–22 dB under (lane values in HANDBOOK §11); a drop under the biggest reveal; booms only on blows, never on sad lines; master −14 LUFS / true peak ≤ −1.5 dBTP.
- [ ] Doc reels: ≥ 50% real material, each item credited.
- [ ] FACTCHECK.md is complete; quotes are verbatim.
- [ ] Spec: 1080×1920, 30 fps, ≤ 90 MB, ≤ 179.5 s.
- [ ] Caption: hook + context + one prompt, ≤ 5 hashtags, credits and disclosures.
- [ ] Independent reel-qc (or yt-final-qc) PASS. TIMES.json logged.
- [ ] Post list checked; slot = 12:30 UTC; YT Shorts mirror set.

## Full source notes (copied verbatim)
`source/` holds the original working files the handbook summarises, for when you need the exact rule wording: LEARNINGS.md (rule IDs R/N/S/E/T), QC-MISTAKES.md, STORY-ARC-PLAYBOOK.md, STORY-MECHANICS.md, IG-ALGO-2026.md, PROCESS.md, FAST-LANE.md, REMAKE-KIT.md, and the audience sim `sim_reel_2026-12-21.py`. Paths inside them point to the Mac (`~/Projects/ai-signal/...`); read them as references, not as files you have.

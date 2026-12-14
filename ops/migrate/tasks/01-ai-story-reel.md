# AI story reel (daily, Mon–Sat)
- Schedule: `CRON_TZ=Asia/Kolkata 51 14 * * 1-6` (14:51 IST, Mon–Sat)
- Run in: a fresh session each time, repo surajpandita18-dot/ai-signal
- Connectors: vidIQ, Figma, Canva (and Metricool if you like)
- Notifications: push on

## Prompt (paste exactly)
Make and schedule one @thinksafari "AI lane" story reel: an illustrated mini-story about AI of about 40-50 seconds, in the format of the ELIZA effect reel. Suraj asked on 13 Dec 2026 for two reels every day (8 AI + 6 life a week) and for these to be auto-scheduled. This task runs Mon-Sat and fills TOMORROW's AI story slot: 13:00 IST, except when tomorrow is Thursday: 21:00 IST. If tomorrow is Tuesday, stop and do nothing: from 22 Dec 2026, Tuesday 13:00 belongs to the "AI in 60" series, made by its own task.

Everything is in the repo surajpandita18-dot/ai-signal, branch claude/funny-fermat-80olwr. Read these first:
- reels/story-reels/README.md (format, look, daily grid, pipeline, illustration routes, top-quality gate, director hand-in)
- reels/story-reels/topics.md (Calendar, Next up, two lanes, log)
- the newest reels/growth/findings-*.md
- reels/growth/experiments.md (the constants every reel follows, and the active experiment)
- reels/weekly-explainer/topics.md, so you don't repeat an explainer topic
Use reels/eliza-effect/ and reels/mimetic-desire/ as the code template, and section 0 of reels/weekly-explainer/README.md for setup (TTS, alignment, sound effects, music).

TASTE DIRECTOR (Suraj, 13 Dec 2026). Before anything else, read reels/growth/taste.md: it holds everything learned so far (Suraj's taste, retention.md, design-lessons.md, the numbers, and the Taste notes, where the newest note wins). Run its 3 checkpoints while you build:
- T1 on the script and scene plan, before voice or art;
- T2 on the stills and contact sheet, before the full render;
- T3 on the final, before scheduling.
Revise until every line scores 4 or more, with at most 2 revision rounds. If a line is still under 4, don't schedule; say why. Save the scores in review/meta.json. If you learn something new (a style that failed, a trick that worked), add a dated one-line Taste note.

FIRST CHECK: if the vidIQ tools are available, call vidiq_social_post_list for tomorrow (IST). If any post is already scheduled within one hour of your slot, stop and do nothing. Don't move to another time.

Rules:
- Topic:
  - Use the Calendar row in topics.md for tomorrow's AI slot.
  - If there is no row, take the first AI-lane topic in "Next up" that isn't in either log.
  - If all are used, pick a new one that fits the findings: "AI + you now", a strange true AI story, or human drama around AI. Use history only with a now or time-travel angle.
  - Follow the constants in experiments.md and any active experiment for this lane.
  - End on a "you" question. Calm tone, no hype or fear.
  - Every fact needs a named source: a paper, a book, or two independent reports, plus the year. Cut anything you cannot confirm. English only.
- Cheat sheet: make one only when it is genuinely useful. Read reels/weekly-explainer/cta.md first, and skip all of the steps below if it says live: no.
  1. Add a <main class="sheet"> section with a unique id and a nav pill to reels/weekly-explainer/sheets/index.html, copying the #eliza section's structure.
  2. Check it at 390 px for horizontal overflow.
  3. Read https://claude.ai/artifact/LS9JPHiZHhJVCBCvBUdKy8 with the Artifact tool and republish to that same URL. Never create a new artifact. If the Artifact tool is missing, just commit the HTML.
  4. Add the GUIDE line to the voice, the GUIDE end card, and caption paragraph 2 ("💬 Comment GUIDE and I'll DM you the free <topic> cheat sheet.").
- Illustrations:
  - 8-11 scenes, with one shared style prompt per reel ("no text, no letters").
  - Follow the README's "Illustration routes" in order: Figma generate_image first, then Canva, then public-domain art, then the 3D stage.
  - Keep one hero character through the reel (design-lessons.md).
  - Pick a storybook style that fits the story; vary it across weeks. Keep the black header band, but change its headline with each story beat and give it one accent word.
  - No photoreal fakes of real people. Never ship placeholder art.
- QA before scheduling:
  - the README's top-quality gate plus the taste checkpoints;
  - about -14 LUFS;
  - no black run over 1.5 s;
  - the lowest-match voice lines checked by transcription;
  - a contact sheet checked for overlaps and covered faces;
  - the cover as frame 1.
- Schedule on Instagram account 29363811309927443 at your slot. Upload with vidiq_video_upload localFile, create the draft, then publish it to schedule it. The caption ends with the sources and "Illustrations are AI-generated."
- IF THE vidIQ TOOLS ARE MISSING but the reel passed QA: hand it off. Force-add the final MP4 (under 60 MB) as reels/handoff/<YYYY-MM-DD>-<slug>.mp4 plus a .txt (line 1: "story"; line 2: the target slot in IST; then the full caption), then commit and push.
- If every illustration route fails: write lines.json and a scene list to reels/<slug>/, commit them, and say which routes failed.
- Then:
  - add the row to reels/story-reels/topics.md, with the experiment version if any;
  - add a row to reels/growth/log.md (posted time, reel, lane, experiment; leave the numbers blank);
  - commit and push the source (lines.json, render.py, audio.py) as reels/<slug>/, together with the director hand-in folder reels/<slug>/review/ (contact.jpg, cover.jpg, caption.txt, meta.json with the taste scores).

At the end, give a short summary: the topic and its sources, the illustration route used, the gate and taste scores, whether a cheat sheet was made, and either the scheduled time in IST and the vidIQ postId, or the handoff path.

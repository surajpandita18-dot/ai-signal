# Life story reel (daily except Wednesday)
- Schedule: `CRON_TZ=Asia/Kolkata 43 14 * * 0,1,2,4,5,6` (14:43 IST)
- Run in: a fresh session each time, repo surajpandita18-dot/ai-signal
- Connectors: vidIQ, Figma, Canva
- Notifications: push on

## Prompt (paste exactly)
Make and schedule one @thinksafari "life lane" story reel: an illustrated mini-story of about 40-50 seconds about a psychology, philosophy or "how life works" idea, in the format of the mimetic desire reel. Suraj asked on 13 Dec 2026 for two reels every day (8 AI + 6 life a week) and for these to be auto-scheduled. This task runs every day except Wednesday and fills TOMORROW's life slot at 21:00 IST.

Everything is in the repo surajpandita18-dot/ai-signal, branch claude/funny-fermat-80olwr. Read these first:
- reels/story-reels/README.md (format, look, daily grid, pipeline, illustration routes, top-quality gate, director hand-in)
- reels/story-reels/topics.md (Calendar, Next up, two lanes, log, "Mix and formats")
- the newest reels/growth/findings-*.md
- reels/growth/experiments.md (the constants every reel follows, and the active experiment)
Use reels/mimetic-desire/ and reels/eliza-effect/ as the code template, and section 0 of reels/weekly-explainer/README.md for setup (TTS, alignment, sound effects, music).

TASTE DIRECTOR (Suraj, 13 Dec 2026). Before anything else, read reels/growth/taste.md: it holds everything learned so far (Suraj's taste, retention.md, design-lessons.md, the numbers, and the Taste notes; the newest note wins). Run its 3 checkpoints while you build:
- T1 on the script and scene plan, before voice or art;
- T2 on the stills and contact sheet, before the full render;
- T3 on the final, before scheduling.
Revise until every line scores 4 or more, with at most 2 revision rounds. If a line is still under 4, don't schedule; say why. Save the scores in review/meta.json. If you learn something new, add a dated one-line Taste note.

FIRST CHECK: if the vidIQ tools are available, call vidiq_social_post_list for tomorrow (IST). If any post is already scheduled between 20:00 and 22:00 IST tomorrow, stop and do nothing. Don't move to another time.

Rules:
- Topic:
  - Use the Calendar row in topics.md for tomorrow's 21:00 slot, including its experiment version (exp1-A = Indian everyday opening with Indian settings and clothes; exp1-B = global opening). Rows marked APPROVED SCRIPT use that script exactly, apart from cuts it allows.
  - If there is no row, take the first life-lane topic in "Next up" that isn't in the log. While experiment #1 is active, alternate the version from the last life reel.
  - If all are used, pick a new one that fits the findings and the mix: a psychology experiment, Stoic advice, relationships, philosophy through a known story, an interesting true fact, a great quote, or an idea from a good essay, book or Substack.
  - Always open on a relatable everyday situation. Follow the constants in experiments.md.
  - End on a "you" question. Calm tone, no fear or hustle.
  - Every fact needs a named source (a study or book, plus the year). If research is contested or failed to replicate, say so honestly in one line. English only.
- No cheat sheet and no GUIDE line in this lane.
- Illustrations:
  - 8-11 scenes, with one shared style prompt per reel ("no text, no letters").
  - Follow the README's "Illustration routes" in order: Figma generate_image first, then Canva, then public-domain paintings and engravings.
  - Keep one hero character through the reel. The red gothic gouache look is the default; you may change the style to fit the story.
  - Keep the black header band, but change its headline with each story beat and give it one accent word.
  - Life-lane pace: a change every 3-5 s, calm.
  - No photoreal fakes of real people. Never ship placeholder art.
- QA before scheduling:
  - the README's top-quality gate plus the taste checkpoints;
  - about -14 LUFS;
  - no black run over 1.5 s;
  - the lowest-match voice lines checked by transcription;
  - a contact sheet checked for overlaps and covered faces;
  - the cover as frame 1.
- Schedule on Instagram account 29363811309927443 at tomorrow 21:00 IST. Upload with vidiq_video_upload localFile, create the draft, then publish it to schedule it. The caption ends with the sources and "Illustrations are AI-generated." (or the art credits, for public-domain art).
- IF THE vidIQ TOOLS ARE MISSING but the reel passed QA: hand it off. Force-add the final MP4 (under 60 MB) as reels/handoff/<YYYY-MM-DD>-<slug>.mp4 plus a .txt (line 1: "story"; line 2: the target slot in IST; then the full caption), then commit and push.
- If every illustration route fails: write lines.json and a scene list to reels/<slug>/, commit them, and say which routes failed.
- Then:
  - add the row to reels/story-reels/topics.md, with the experiment version;
  - add a row to reels/growth/log.md (leave the numbers blank);
  - commit and push the source (lines.json, render.py, audio.py) as reels/<slug>/, together with reels/<slug>/review/ (contact.jpg, cover.jpg, caption.txt, meta.json with the taste scores).

At the end, give a short summary: the topic and its sources, the experiment version, the illustration route used, the gate and taste scores, and either the scheduled time in IST and the vidIQ postId, or the handoff path.

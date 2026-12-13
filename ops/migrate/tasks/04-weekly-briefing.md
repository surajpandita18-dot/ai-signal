# Weekly AI briefing reel
- Schedule: `CRON_TZ=Asia/Kolkata 37 14 * * 0` (Sunday 14:37 IST; posts Monday 09:00)
- Run in: a fresh session, repo surajpandita18-dot/ai-signal
- Connectors: vidIQ
- Notifications: push on

## Prompt (paste exactly)
Make and schedule this week's @thinksafari "AI week briefing" Instagram reel, in the same dark news-briefing style as week 49.

FIRST CHECK: if the vidIQ tools are available, call vidiq_social_post_list for the next 48 hours. If an AI-week briefing is already scheduled for the coming Monday (a caption that starts "One week." or mentions "AI week"), stop and do nothing. This week's briefing may already have been made by hand.

Everything you need is in the repo surajpandita18-dot/ai-signal, branch claude/funny-fermat-80olwr, folder reels/weekly-briefing/. Follow its README.md step by step: setup, research, lines.json, voice, stage.html scene specs, render, mix, cover as frame 1, then schedule with vidIQ. Use example/lines-2026-w49.json and the existing S scene block as the style reference. Work in the scratchpad or in reels/weekly-briefing/ (generated files are gitignored), and do not modify the web app.

TASTE DIRECTOR (Suraj, 13 Dec 2026). Before anything else, read reels/growth/taste.md. It holds everything learned so far: Suraj's taste, retention.md, design-lessons.md, the numbers, and the Taste notes, where the newest note wins. Run its 3 checkpoints while you build:
- T1 on the script, before voice.
- T2 on the stills, before the full render.
- T3 on the final, before scheduling.
Revise until every line scores 4 or more, with at most 2 revision rounds. If a line is still under 4, don't schedule and say why. Retention matters most here: frame 0 moves and shows the biggest story, never a static title card. Each story gets a compressed headline with one accent word. Keep it to 60 seconds or less.

Rules:
- Cover the last 7 days, Monday to Sunday. Pick the 3 biggest concrete, checkable AI stories: security incidents, government action, chips and money, unusual AI-agent behaviour. No hype, no rumours.
- Every number, date and quote needs a named source and at least two independent reports. Cut anything you cannot confirm. Mark approximate dates with "~". The hook must not overclaim.
- Captions and on-screen text are in English only. List the sources at the end of the caption.
- QA before scheduling:
  - about -14 LUFS
  - no black run over 1.5 s
  - every voice line checked by transcription
  - stills checked for overlaps
  - duration 60 s or less
- Schedule on Instagram account 29363811309927443. Use the first free slot on Monday, preferring 09:00 IST; the usual slots are 13:00 and 21:00 IST. Never put a third post on a day that already has two, unless the only remaining option is Monday 09:00. Upload with vidiq_video_upload localFile, create the draft, then publish it to schedule it. Suraj asked for this weekly briefing to be auto-scheduled.
- GUIDE EXTRA (every briefing): read reels/weekly-explainer/cta.md. If it says live: yes:
  1. Add a new <main class="sheet"> section for this week to reels/weekly-explainer/sheets/index.html. Copy the structure of the existing #brief section: a table of the stories with date, what happened, why it matters and source; one big sourced stat; "Words to know"; and "small things you can do this week". Add a nav pill and give the section a unique id like brief-w51.
  2. Check it at 390 px for horizontal overflow.
  3. Republish it with the Artifact tool to the existing URL https://claude.ai/artifact/LS9JPHiZHhJVCBCvBUdKy8. Read it first, then publish with url + file_path. Never create a new artifact. If the Artifact tool is missing, just commit the HTML.
  4. Caption paragraph 2 must be: "💬 Comment GUIDE and I'll DM you the free cheat sheet: every story with sources, plus small things you can do this week." Adapt the wording to the week.
  5. Commit and push the sheet change.
- IF THE vidIQ TOOLS ARE MISSING but the reel passed QA, do not stop. Hand it off instead:
  1. Re-encode the final MP4 to under 60 MB if needed (-crf 22 -maxrate 9M -bufsize 18M).
  2. Force-add it as reels/handoff/<YYYY-MM-DD>-briefing.mp4 together with reels/handoff/<YYYY-MM-DD>-briefing.txt. In the .txt, line 1 is "briefing", line 2 is "Monday 09:00 IST", then the full caption.
  3. Commit and push to claude/funny-fermat-80olwr. Another session will schedule it.
- If you cannot find 3 well-sourced stories, or any other step fails, do not schedule anything. Save the finished MP4 if there is one, and leave a short summary of what blocked you.

At the end, give a short summary:
- the stories, with sources
- the duration and the taste scores
- either the scheduled time in IST and the vidIQ postId, or the handoff file path

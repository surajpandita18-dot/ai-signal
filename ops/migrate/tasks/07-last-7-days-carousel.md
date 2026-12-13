# "Last 7 days in AI" weekly carousel (Saturday)
- Schedule: `CRON_TZ=Asia/Kolkata 7 0 * * 6` (Saturday 00:07 IST; posts 08:00 IST)
- Run in: in the old account this ran inside one long session. In the new account, run it as a fresh session each time; the prompt clones the kit if it's missing.
- Connectors: vidIQ, Google Drive
- Kit: branch `claude/drive-carousel-cafe-format-lwk89i`, folder `content-studio/last-24-hours-in-ai/`

## Prompt (paste exactly)
Weekly "Last 7 days in AI" build, DOODLE FORMAT. Suraj approved this look on 28 Nov 2026; the daily series is stopped, weekly only. It runs Saturday 00:07 IST.
- First review performance.
- Then build the full episode without waiting for him.
- Then SCHEDULE it on Instagram for 8:00 AM IST that Saturday. This is a standing approval (28 Nov 2026: "subah 8 bjhe dal diya karna").
Voice: casual, like a smart friend ("6 AI stories that actually mattered this week"), witty but never misleading, no AI slop. Suraj asked (28 Nov): "experiment karte rehna and dekhna kon sa format zaida chal raha".

A) Performance review + experiment (do this first):
- Pull the numbers with vidIQ (load the tools via ToolSearch): call vidiq_instagram_owner_insights with the platformAccountId from vidiq_social_account_list (INSTAGRAM, @thinksafari), mode "media", limit 25. The output is large: save it and parse it with python (insights.data[].values[0].value for views, reach, likes, comments, shares, saved).
- Update /home/user/ai-signal/content-studio/performance-log.md:
  - add or refresh a row for every post (date, format Reel/Carousel/Image, short title, views, reach, likes, comments, shares, saves);
  - fill in the "Result" of last week's experiment in one line (vs Suraj's own medians per format; sends/reach and saves/reach matter most).
- Pick ONE change for this week. Take it from the experiment plan, or a better one the data suggests, as long as you can apply it inside this weekly carousel without new approvals (e.g. cover hook style, 4 vs 6 stories, slide order, verdict slide on/off, caption hook). Write it as this week's row (hypothesis + change).
- Changes that need Suraj go into the morning note as a one-line suggestion; don't do them yourself. That covers a Reel version, a different posting time, posting with music by hand, or a new series.

0) Kit: /home/user/ai-signal/content-studio/last-24-hours-in-ai/ (weekly-doodle.js, fonts/, README.md). If it's missing, clone/pull branch claude/drive-carousel-cafe-format-lwk89i of surajpandita18-dot/ai-signal.
- Reference episode: issues/2026-11-28-week01.doodle.js + issues/shots-week01/. Copy its structure: week, range, cover {title, sub, doodle}, stories[] {title, size, text, doodle(H), shot, cite, real, realNote}, verdict {sub, over[2], under[2], ask}, take {title, p[3]}, quiz {q, options[3], answer}.
- Doodles are hand-drawn-style inline SVG built with the helpers (svg, T, st, sf, R, B, Y, K): black 5px lines, red/blue/yellow fills, a specific little drawing per story (no robots, brains, neon or stock art).

1) Week number = highest week among issues/*-weekNN.doodle.js + 1 (Week 01 = 28 Nov 2026). File: issues/<saturday YYYY-MM-DD>-weekNN.doodle.js. range = the Saturday-to-Friday span covered (e.g. "28 Nov–4 Dec 2026").

2) Research the last 7 days.
- Confirm each story's real date on the ORIGINAL page (open it with Playwright; aggregators mis-date).
- Pick the 5–6 that mattered most (launches/agents, money, models explained simply, India).
- Every number must appear on the source page you open. Mark it reported / self-reported / unverified in realNote, and leave out numbers that sources disagree on.
- No repeats from earlier weeks.

3) Source screenshots. For each story:
- Open its source page with Playwright (1200px wide, deviceScaleFactor 2, dismiss cookie banners) and screenshot it.
- Crop tightly to the headline (plus the outlet logo/date if close), pad onto white (like issues/shots-week01/*.png), and save to issues/shots-weekNN/<slug>.png.
- If the host is blocked, use another reliable reachable outlet; if there is none, leave `shot` out.
- Never fake or edit a screenshot.

4) Run `node weekly-doodle.js issues/<file>.doodle.js`. It writes issues/<file>-doodle/weekNN-01.png … + contact-sheet.png.
- Fix any "runs into footer" warning.
- Open the contact sheet and fix overlaps, widows, empty or cramped slides, and unreadable screenshots.
- Re-render until clean.

5) Caption: issues/<file>-doodle/caption.md, following the Week 01 pattern:
- a casual hook line;
- "I'm Suraj, an AI product manager in India, and this is Week NN of my weekly series…";
- one emoji line per story;
- the take in one line;
- "Every story comes with a screenshot of its source.";
- honest notes;
- the quiz with the answer in brackets;
- a send line naming who to send it to;
- "Comment WEEKLY and I'll DM you every new episode.";
- 6–9 hashtags including #last7daysinAI #thinksafari;
- then "---", followed by the pinned sources comment (with URLs), a first-comment question, a story-poll idea and a music note.

6) Deliver:
- Create the Drive folder "Last 7 days in AI · Week NN · <range>" inside folder 1YZBQJv6aHESXvGleybQG5tfI0Czhq3dz.
- Upload the PNGs as 01-cover.png, 02-<slug>.png… (image/png, no conversion, sha256 file refs) and the caption as .txt (text/plain, no conversion).
- Send the PNGs here in order (display render) plus the caption.
- Commit the .doodle.js file and performance-log.md, force-add the shots folder (git add -f), and push to claude/drive-carousel-cafe-format-lwk89i.

7) Schedule on Instagram for 8:00 AM IST with vidIQ. Never schedule twice (check vidiq_social_post_list first). On any failure, leave it unscheduled and tell Suraj.
- The account must have canPublish true; otherwise don't schedule, and tell Suraj.
- Convert the PNGs to JPEG (PIL RGB q92) in <out>/jpg/.
- Upload each with vidiq_upload_image: call it with no image, curl PUT -H "Content-Type: image/jpeg" --data-binary @file to the uploadUrl, then call it again with the transferId. Keep at most 5 open links, and never upload a file twice.
- Call vidiq_social_post_draft_create with the media in slide order, text = the caption above "---", and publishAt "<saturday>T08:00:00+05:30". Check it's ready.
- Publish with vidiq_social_post_publish (postId + revision) and confirm with vidiq_social_post_status.

8) Short Hinglish note for Suraj:
- "Week NN 8 baje scheduled hai" (or why not);
- last week's numbers in 2 lines (what worked, what didn't, vs his medians) and this week's experiment in 1 line;
- one suggestion that needs his OK;
- the Drive link;
- the stories chosen, plus 1–2 left out and why;
- anything unverified;
- the My take text (he can say "cancel" before 8 AM, which means vidiq_social_post_draft_update with replaceScheduled);
- the pinned sources comment and story-poll text for him to add after it goes live (music can't be added to an auto-scheduled carousel).

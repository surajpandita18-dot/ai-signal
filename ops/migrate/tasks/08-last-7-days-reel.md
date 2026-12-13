# "Last 7 days in AI" weekly Reel (Saturday evening)
- Schedule: `CRON_TZ=Asia/Kolkata 13 19 * * 6` (Saturday 19:13 IST)
- Run in: in the old account this ran inside the same long session as the carousel. In a fresh session there is no voice note, so it posts with music (Suraj's standing rule allows that).
- Connectors: vidIQ

## Prompt (paste exactly)
Weekly Reel step for "Last 7 days in AI". Suraj's standing instruction (28 Nov 2026): "news ke liye mein voice de dunga; nahi diya toh tum aise hi music ke sath post kar dena".

1) Find this Saturday's carousel folder: the newest /home/user/ai-signal/content-studio/last-24-hours-in-ai/issues/*-weekNN-doodle/ (weekNN-01.png …). If the kit is missing, fetch branch claude/drive-carousel-cafe-format-lwk89i first. If this week's carousel wasn't built, stop and tell Suraj.
2) Voice: check whether Suraj sent a voice note or audio file since this morning (an attached audio or video file, or one he says he uploaded to the Drive week folder).
   - If yes: save it locally and run `python3 weekly-reel.py <folder> --voice <file>`.
   - If not: run `python3 weekly-reel.py <folder>`, which uses the original music bed in music/.
   Either way, watch the result at a few timestamps (ffmpeg frame grabs) before posting.
3) Never post the same week's Reel twice: check vidiq_social_post_list for a Reel already posted or scheduled for this week. If there is one, stop.
4) Post with vidIQ (load the tools via ToolSearch):
   a. vidiq_social_account_list: find INSTAGRAM, @thinksafari, canPublish true.
   b. vidiq_video_upload with localFile (path, sizeBytes via wc -c, contentType video/mp4), run the returned command, then call it again with the uploadId until it's ready.
   c. vidiq_social_post_draft_create with an INSTAGRAM destination, media [{type:"video", id:<uploadId>}], and text = a short Reel caption:
      - line 1: the carousel cover title;
      - "The full breakdown with sources is in my carousel today.";
      - 3 one-line story teasers;
      - "Comment WEEKLY for the next one.";
      - the same hashtags as the carousel.
   d. Publish now with vidiq_social_post_publish (postId + revision) and confirm with vidiq_social_post_status.
5) Update content-studio/performance-log.md: add the Reel row (week, voice or music), so next Saturday's review can compare carousel vs Reel. Commit and push to claude/drive-carousel-cafe-format-lwk89i.
6) Tell Suraj in 2–3 Hinglish lines: the Reel is live (link), whether it used voice or music, and that he can reply to comments in the first hour. If anything failed, say so plainly and leave it unposted.

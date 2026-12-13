# First growth numbers review (one time: Mon 28 Dec 2026, 11:00 IST)
- Schedule: run once at 2026-12-28 11:00 Asia/Kolkata
- Connectors: vidIQ, Metricool

## Prompt (paste exactly)
First growth review for Suraj's @thinksafari reels (he asked for this on 13 Dec 2026). Repo surajpandita18-dot/ai-signal, branch claude/funny-fermat-80olwr. Read reels/growth/taste.md, retention.md and the newest findings-*.md first.
1. Get the numbers for every reel posted since 13 Dec 2026, in this order of preference:
   - Metricool (brand 8455003, Instagram reels connector, the fields listed in retention.md);
   - otherwise, one vidiq_instagram_my_post_analytics call with up to 25 platformPostIds (ids from completed rows in vidiq_social_post_list).
2. Fill reels/growth/log.md.
3. If vidIQ credits allow (they reset on 26 Dec), make 3-4 vidiq_instagram_tiktok_outlier_search calls on our top themes to check them on Instagram.
4. Update the findings and the "Next up" list in reels/story-reels/topics.md. Respect the minimum-sample rule.
5. Commit, push, and give Suraj a short read in English on what's working.

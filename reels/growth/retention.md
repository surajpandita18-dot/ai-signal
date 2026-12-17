# Retention: attention span rules (Suraj, 13 Dec 2026)

The goal is that people like the reel, so they watch to the end, share it, save it and follow. Views alone are not the goal. Retention is how we check whether they liked it.

## What our ML explainer showed (Insights screenshot, `insights/2026-12-13-ml-explainer-retention.png`)
- Length 2:55. The curve fell from 100% to about 20% in the first ~2 s, then to under 10% by ~10 s. Almost nobody reached the end.
- Views came 74.6% from the Reels tab and 19.8% from Explore, so it was shown to strangers. They swiped in the first 2 seconds.
- Comment rate 0.0%.
- Why: frame 0 was a black screen with small text ("Every ML Algorithms Explained..."). Nothing moved, there was no face, no situation and no reason to stay. The reel was also far too long for a cold audience.

Read with `hook-science.md` (the behavioural science behind these rules, a beat sheet and a 6-line check before every script).

## Rules for every reel (AI and life lanes, explainer and briefing)
1. **The first second decides.** Frame 0 shows a face with emotion or a moving scene, with large hook text. Never a black or static title card. No intro, no logo, no "hey guys".
2. **Hook triple.** The header text, the first picture and the first spoken line say the same thing, and the first line is a situation the viewer has lived.
3. **Length.** Story reels 35–50 s. Explainers 50–70 s, with 3 types maximum (a 4–6 item list becomes part 1 / part 2). Briefing at most 60 s, with 3 stories. Cut anything that isn't needed.
4. **Pace by lane.** AI lane: something changes every 2–3 s (a new scene, a zoom, a caption colour or a sound hit). Life lane: every 3–5 s, with slow motion inside each scene; it must feel calm, not frantic. No still frame longer than 5 s.
5. **Re-hook at about 40%:** an open question just before attention usually dips. Write it fresh for each reel and never reuse a stock phrase; the council marks repeats.
6. **The end loops** back to the first line, so the reel replays naturally. No long outro. The CTA is one short line.
7. **Captions are big** and always on, because many people watch with the sound off.

## Targets we track (our own working targets; adjust after 4 weeks of data)
| Metric (Instagram Insights) | Target | Red flag |
|---|---|---|
| Skip rate (swiped away in the first 3 s) | under 50% | over 70%: fix frame 0 and the first line |
| Reel view rate (watched 3 s+) | 60%+ | under 40% |
| Average watch % | 50%+ | under 30%: too long or a dead middle |
| Where the curve drops | no cliff after 3 s | a cliff: find that second in the reel and fix that scene |
| Shares + saves per 1K reach | 10+ (revisit after 4 weeks) | zero: the idea isn't worth passing on |
| Comments, follows | any, then rising | — |

## When the numbers count (council, 13 Dec 2026)
- Judge a reel only after 48 h and 300+ plays. Below that, log "not enough data".
- Change a rule only when 3+ reels show the same pattern. One reel is a hint, not proof.
- Week of 14 Dec: 4 long explainers (2–3 min) vs short story reels. Log it as "long vs short", but don't decide from that week alone.

## Where the numbers come from
1. **Metricool (free, automatic):** brand 8455003, Instagram reels connector. Fields: IGRE30 skip rate, IGRE28 reel view rate (3 s+), IGRE27 retention (average % watched), IGRE24 average watch time, IGRE11 reach, IGRE23 views, IGRE21 shares, IGRE12 saves, IGRE07 comments, IGRE10 likes, IGRE29 reposts, IGRE06 URL.
2. **Suraj's screenshots:** only the "How long people watched" graph, which Metricool doesn't give. They go in `insights/`.
3. **vidIQ:** a backup only, at 5 credits per call.

## How to read a reel's Insights (Suraj, 1 minute)
Open the reel, tap View insights, take screenshots of **Overview** (the retention curve and skip rate) and **Engagement**, and drop them in chat. I save them in `reels/growth/insights/` and the Monday council reads them.

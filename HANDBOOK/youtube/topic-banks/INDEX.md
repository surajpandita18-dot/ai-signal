# Topic banks: index and how to pick the next topic

**Built:** 24 Dec 2026, for @thinksafari (YouTube long + Shorts, IG reels). English. Overall strategy is in `../YOUTUBE-STRATEGY.md`; this folder only holds the topic lists.

| Bank | File | Rows | Lane / format | Top 5 picks |
|---|---|---|---|---|
| Films (IMDb 8.0+, 100k+ votes) | [FILMS-IMDB8.md](FILMS-IMDB8.md) | 127 rows (120 new, 40 A + 1 fresh A) + 26 near-miss | "Explained" long video, illustrated recap, behind-the-scenes doc | Inception, The Truman Show, The Dark Knight (ferry game theory), Project Hail Mary (2026), No Country for Old Men |
| Paintings | [PAINTINGS-TOP50.md](PAINTINGS-TOP50.md) | 50 (15 A, 5 blocked by copyright) | PAINTING DECODED (locked r37 voice) | Mona Lisa (the 1911 theft), The Starry Night, Madame X, Salvator Mundi, Girl with a Pearl Earring |
| Songs | [SONGS-DEEP-MEANING.md](SONGS-DEEP-MEANING.md) | 30 (18 global, 12 Indian; 11 A) | "Decoded" illustrated / doc card, no song audio on YT | Gloomy Sunday, Tears in Heaven, Hurt (Cash), American Pie, Shine On You Crazy Diamond |
| AI voices + Shorts | [AI-SHORTS-SOURCES.md](AI-SHORTS-SOURCES.md) | 29 voices, 30 Shorts (10 A) | commentary + source clip, illustrated explainer, doc card | Kokotajlo "70% extinction" (DOAC), the "hidden 60-page report" claim (Soares), Zitron "2027 breaks" vs the Anthropic IPO, Cembalest on AI debt, OpenAI chip agents' "virtual wedding" |

Status words used in every bank: **DONE** (already made: don't remake, only a clearly new angle), **PLANNED**, **PARKED** (draft exists; finish it), **NEW**.

## How to pick the next topic (in this order)

1. **Proven demand first.** Start with priority **A** rows. Each A row carries a proof video with a view count read from YouTube on 24 Dec 2026. Pick from the lane that today's calendar slot needs (`~/Pojects/Thinksafari/whatif/calendar.json` for YT; posting cadence rules for IG).
2. **Evidence gate (series/ig-studio/TOPIC-EVIDENCE-GATE.md).** Write `WHY-THIS-TOPIC.md` before scripting:
   - **E1 outlier ratio:** open the proof video's channel and compare its views with that channel's median. A topic is strong if the proof video is 3x or more the median (an outlier), not just big because the channel is big. Re-read the count; the numbers here are a snapshot.
   - **E2 our median:** compare with our own median for that theme or lane.
   - **E3 freshness:** not already DONE by us (check the DONE lines, `series/ig-studio/reels/` and the YT calendar). Prefer a fresh peg: a new release (The Odyssey and Project Hail Mary in 2026), an anniversary, Republic Day (26 Jan) for the patriotic songs, a news hook for AI claims (AI rows go stale in weeks; re-check them first).
   - **E4 sources:** 3+ primary sources for every number on screen. Each row gives a starting link; it isn't enough by itself.
   - **E5 send test:** who would someone send this to?
   - **E6 risk:** copyright (paintings in copyright = blocked; song audio = no audio on YT), sensitive topics (suicide, child death, communal, national anthem rules are in the song bank), and living people (no gossip).
3. **Taste tie-break.** If two A rows tie, pick the one with a cross-field "wow" (film + science, painting + scandal, song + true history, AI + money or power) and an AI link where it is natural, not forced.
4. **Mix.** About 70-80% proven A/B rows and 20-30% experiments (a C row with a gap, or a near-miss film). Don't run the same bank twice in a row on the same platform unless it is a planned series (Painting Decoded, Dune run).
5. **After posting,** add the real numbers to that video's `WHY-THIS-TOPIC.md`, change the row's status to DONE in the bank, and add one line on what worked to the learnings file.

## Notes
- No vidIQ credits were used (balance was 5, renews 28 Dec). The demand counts are public YouTube search-page counts read by script; anything not verified says "unverified".
- No song lyrics are in any bank. At most a short title or hook phrase.
- Refresh the counts monthly. Refresh the AI bank weekly.

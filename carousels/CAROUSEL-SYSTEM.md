# @thinksafari carousel system · v2 (4 Dec 2026)

This file is the order of work, from idea to posted to learned-from. The other files cover:
- **PLAYBOOK.md:** why the levers work.
- **FEEDBACK.md:** what has already gone wrong.
- **kit/README.md:** the code.

v2 merges a red-team of v1 with a research pass. Sources are at the bottom.

**What Instagram actually ranks** (from Mosseri and Meta's own feed page):
- **sends per reach** (the strongest signal for reaching non-followers)
- likes
- time spent
- whether people **swipe through the whole carousel** (Meta counts the cards)

A carousel someone skipped gets a second chance, shown from slide 2. Saves are *not* a listed ranking input, so they matter as a sign of usefulness and loyalty, not as reach. So every deck is built to be **sent**, swiped to the end, and useful enough to keep.

```
0 TOPIC GATE → 1 BRIEF → 2 ENGINE → 3 HOOK LAB → 4 SPINE + FACTS → 5 PHOTOS → 6 BUILD (kit) → 7 LINT → 8 REVIEW (≤3 rounds) → 9 APPROVAL CARD → 10 POST OPS → 11 48h DATA → 12 MONTHLY TUNE
```

## 0 · Topic gate (before anything is made)
- **Score the topic** 1–5 on each of seven points; total out of 35.
  - **Demand:** is it asked about on Reddit, in YouTube comments, Google autocomplete or our own comments?
  - **Proof:** is a similar post an outlier on 2 or more accounts?
  - **Sendability:** can you name who the viewer sends it to?
  - **Save value:** does it work as a reference?
  - **India relevance**
  - **Our original angle**
  - **Effort** (scored reversed)
- **Build only at ≥24/35 with Sendability ≥4.** A *different* agent from the builder does the scoring.
- **Registry:** `carousels/REGISTRY.md` lists every deck's hero facts, people, photos, engine and closer wording. A new brief is checked against it.
  - Overlap with an existing deck means merge it, or pick a new angle.
  - Repeating a closer line or hero photo means change it.
- **Originality:** since 30 Apr 2026 Instagram withholds recommendations from accounts that mostly post unoriginal carousels. So no re-posted screenshots or other people's slides. Every slide must be our own transformation.

## 1 · Brief (top of NOTES, required: preflight blocks the build without it)
1. **Learning goal:** after the last slide, the viewer can *do or explain* ___.
2. **Main persona:** Riya, Arjun or Meera.
3. **Send line:** "send this to the friend who ___". This is the #1 lever.
4. **Keep reason:** what makes it worth keeping as a reference (it does not depend on asking people to "save this").
5. **India hook:** an Indian person, company, ₹ figure, exam, city or everyday scene. If there honestly isn't one, write a waiver line saying why.
6. **Series and next:** where the deck sits, and what the closer promises.

## 2 · Story engine (never "10 facts on cards")
- **Case File:** a mystery with a late reveal.
- **Metro line:** a timeline drawn as a route.
- **Trading cards / personas.**
- **Course catalogue.**
- **Exam paper / textbook.**
- **Escalating ladder.**
- **Spot the fake / quiz:** the answer is on the next slide.
- **Myth → flip.**
- **Watch it happen:** one image changes step by step.
- **Analogy file:** an everyday system mapped 1:1.

Rules:
- One engine per deck, with one visual language.
- The layout changes every slide.
- One plot-twist slide in a different colour.
- **8–12 slides.** Meta counts cards for swipe-through, and no data shows longer is better. Cut any slide that doesn't move the idea.

## 3 · Hook lab
- Write 10 covers, each ≤12 words, mixing the levers: curiosity gap, "you", a number, a named person, an India hook.
- The reviewer ranks them pairwise ("which of these two gets more taps?"). Log the top 2 and why.
- **Slide 2 must work as a cover too.**
- Cover text stays inside the grid crop: the profile grid shows the central ~1012px of 1080, so our 72px margins are safe.

## 4 · Spine + facts
- **One beat per slide**, and each beat ends open. The payoff lands by slide 2–3. The NEXT bar names the hero of the next slide.
- **The reference slide** is the save magnet: a checklist, board, prompts or map that someone would screenshot.
- **The closer has three parts:**
  - a witty tie-back
  - one real ask: a question, or a comment-keyword only when there is a real offer, and not on every post (Meta demotes engagement bait)
  - what comes next in the series
- **`facts.yaml` per deck.** Every number, quote and qualifier gets: claim, URL, the exact snippet that contains it, and date accessed. The kit checks that every number, quote and qualifier on the slides and in the caption appears in a snippet. Name the claimant, not only the outlet.

## 5 · Photos
- Search with `kit/commons.py`: Wikimedia Commons first, then Openverse, then Unsplash/Pexels for scenes.
- Files land outside the repo in `~/Projects/ai-signal/series/carousels/photos/<slug>/`, and CREDITS.md rows are written automatically.
- **Under text overlays, use only public-domain, CC0 or CC BY photos.** Use CC BY-SA without overlay, or accept that the slide becomes BY-SA.
- Never use book covers, posters or film stills.
- Archival unnamed people are OK. Modern unnamed bystanders and minors get cropped out.
- Caption credits come from CREDITS.md and say "photos cropped".

## 6 · Build with the kit
- Import `kit/deck.py` and never copy-paste helpers.
- `photo_panel()` reads CREDITS.md and fails if the file is missing.
- Brand tokens keep the profile grid looking like one account.
- One build command renders the slides, contact sheet, strip, alt.txt and caption credits, and runs measure + lint.

## 7 · Lint (code catches the mechanical stuff, not the reviewer)
Two tools must both print **ALL PASS** before any review:
- **`tools/measure.cjs`:** honest visual ≥50% (one screenshot slide exempt), text inside x 72–1008, nothing clipped.
- **`tools/lint.cjs`:**
  - word counts (30, closer 45)
  - font sizes
  - widows
  - broken spans (hyphens, licences, ₹/$, quotes)
  - `·` spacing
  - chrome clearance ≥16px
  - text overlap
  - missing or upscaled images
  - licence allowlist

The reviewer receives the lint output.

## 8 · Review: ≤3 rounds, severity-tagged
A fresh `attention-agent` reviews the deck. Its first line must be "Loaded N checks". Every issue is tagged:
- **P0:** wrong fact, licence or privacy problem, or misleading art.
- **P1:** cover, slide 2 or hook.
- **P2:** polish.

How the rounds work:
- **Round 1** is a full review. **Rounds 2–3** only verify the listed fixes and may add new P0s.
- **SHIP** when lint is green, facts pass, and there is no P0 or P1, with Stop ≥8, Save ≥7, Share ≥7.
- **REDO** if Stop <7 in round 1: re-brief, don't polish.
- After round 3, a deck that isn't SHIP is **WEAK** and is shelved.
- P2 nits go to a backlog.

**Learning gate (blind):** a reviewer that has *not* seen the brief says what it learned, and that must match the learning goal.

## 9 · Approval card for Suraj (one message, his time ≤5 min)
- The cover
- The contact sheet
- The fact table
- Honest scores
- **At most 3 yes/no decisions**

Individual slides are sent only if he asks. Nothing posts without his OK.

## 10 · Post ops checklist
- [ ] **Music:** check that the pick exists in *our* account's library (business accounts get a smaller library), and keep 2 fallbacks. Music may add Reels-tab placement; it is not a ranking boost.
- [ ] **Post from the Instagram app:** add music, then share now or use Advanced settings → Schedule. vidIQ/Metricool can't add music. Check that the first scheduled carousel kept its music.
- [ ] **Paste alt text** from alt.txt.
- [ ] **Caption:** a keyword sentence first (posts are Google-indexed since July 2025), then sources, photo credits, and **at most 5 hashtags** (cap since Dec 2025).
- [ ] **First comment:** a one-word question.
- [ ] **Post time:** only in a slot where Suraj can reply for the first hour. Use reply templates in NOTES.
- [ ] **Story** with a poll the same day.
- [ ] If slide 2 or 3 underperforms, **reorder the slides** (possible since Mar 2026) instead of deleting the post.

## 11 · 48h data loop
- **Before posting,** write the prediction in `carousels/PREDICTIONS.md`: sends, saves and likes **per reach**, ranked against the median of the account's last 10 posts (higher / same / lower).
- **At 48 h,** log what Insights actually reports:
  - reach
  - sends
  - saves
  - likes
  - follows
  - profile visits
- **Data source (Suraj chose, 4 Dec 2026): Insights screenshots.** At 48 h Suraj sends a screenshot of the post's Insights; the agent reads the numbers into PREDICTIONS.md. Baseline: old posts get ~200 views, so the first decks are judged against that.
- **Never log per-slide drop-off.** Instagram doesn't report it for carousels.

## 12 · Monthly tune
- **Calibration:**
  - After 8 posts, compute the rank correlation (ρ) between the agent's predictions and reality.
  - If ρ < 0.3, the agent's scores leave the gate and it stays only as a defect-finder.
  - Change lever weights in PLAYBOOK only when an effect repeats in 2 or more posts and is bigger than the noise.
- **Before the first post,** calibrate on outsiders: the agent blind-scores ~30 comparable AI/edu carousels with known performance.
- **Outliers:** a post at ≥3× our median sends per reach gets a remake (new angle) 6–12 weeks later.
- **FEEDBACK hygiene:**
  - Agents only *propose* checks, in `PROPOSED-CHECKS.md`, at most 3 per deck. Suraj approves them weekly.
  - Mechanical checks move into lint.
  - The taste list stays at ≤25 checks.
  - Engine-specific checks live in engine packs.
  - A check that hasn't fired in 10 decks is archived.

## Cadence
- **Carousels: 2 a week,** alternating a send-first story deck and a keep-first reference deck.
- **Reels** stay their own lane (owned by the Story + AI session). Research says Reels win reach for small accounts and carousels win engagement and saves.
- Batch the work: one build day a week for the next 2 weeks of decks.

## Sources (research pass, 4 Dec 2026)
- **Meta feed ranking signals:** https://transparency.meta.com/features/explaining-ranking/ig-feed
- **Mosseri on watch time, likes and sends (Jan 2025):** https://www.socialmediatoday.com/news/instagram-shares-algorithm-2025/738034/
- **Mosseri: sends per reach (Nov 2026):** https://uppbeat.io/blog/creator-news/whats-working-on-instagram-right-now-carousels-and-sends-says-adam-mosseri
- **Slide-2 second chance:** https://www.socialmediatoday.com/news/ig-chief-recommends-posting-carousels-to-improve-reach/730232/
- **Originality rule (Apr 2026):** https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
- **Hashtag cap:** https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19
- **Grid crop:** https://petapixel.com/2025/01/23/instagram-swaps-square-profile-grids-for-rectangles/
- **Slide reorder:** https://petapixel.com/2026/03/24/photographers-can-now-reorder-their-pictures-on-an-instagram-carousel-post
- **Engagement bait:** https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/
- **Format studies:**
  - https://buffer.com/resources/instagram-reach-engagement-analysis/
  - https://metricool.com/instagram-research-study/
  - https://www.socialinsider.io/social-media-benchmarks/instagram-engagement-report

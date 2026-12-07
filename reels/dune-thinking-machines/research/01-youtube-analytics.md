# 01 — YouTube Analytics: Dune x Thinking Machines

Prepared 2026-12-03 for @thinksafari. Read-only research. Nothing was published or changed on any channel.

---

## 0. Read this first: what data I could get

| Source | Status | Effect on this report |
|---|---|---|
| vidIQ MCP (`keyword_research`, `outliers`, `youtube_search`, `score_title`, `video_transcript`, `get_videos_by_ids`) | **Blocked.** First call returned "Not enough credits. This tool costs 5 credits... the account has 2 left." No credits were charged. Every vidIQ tool I needed costs 5, so I made no more calls. | **No search volumes, competition scores, outlier multiples, title scores or transcripts.** |
| youtube.com, suggestqueries.google.com (YouTube autocomplete), youtubesummary.com, fandomwire.com | **Blocked by the session's network allowlist** (proxy 403 / DNS not resolved). | Could not open video pages to read view counts, lengths or captions. |
| WebSearch | Works | Everything below that has a number comes from WebSearch snippets, tagged **[WS]**. These are search-index snapshots: often stale, sometimes approximate. |

**To finish sections 1, 2, 3 and 6 properly, do one of these:** top up vidIQ credits (https://app.vidiq.com/upgrade/mcp/claude), or allow `www.youtube.com` in this environment's network settings. Then re-run this agent. A full pass costs roughly 25–30 vidIQ calls, about 150 credits.

The rule for this report: **I do not invent numbers.** Where a cell says "n/a", the data could not be retrieved.

---

## 1. Keywords

### 1a. Requested keywords (no volume data available)

vidIQ volume and competition: **n/a (out of credits)**. The tiers below are my qualitative read from the WebSearch results and how much published content exists. They are not measured. Treat them as hypotheses for vidIQ to check.

| Keyword | Demand signal (qualitative) | Competition signal (qualitative) | Notes |
|---|---|---|---|
| dune part three | Very high, event-driven | Very high (studio, trailer-breakdown and news channels) | Releases 18 Dec 2026 (US/UK/India) **[WS: CinemaView, IMAX, The Week]**. Hard to rank for; use it as a secondary tag. |
| dune messiah explained | High and rising into release | High | Many "Part 3 explained / trailer breakdown" uploads in 2026 **[WS]**. One Short shows 55K views (27 Jul 2026) **[WS]**. |
| butlerian jihad | Medium, steady, with spikes | Medium | Commonly used as an online meme or rallying cry about slowing AI **[WS: meme.com, Futures Garden]**. |
| butlerian jihad explained | Medium | Medium and **rising fast**: several new explainers are only 12–15 days old **[WS]** | The closest match to our angle, and it is getting crowded right before release. |
| dune thinking machines | Medium (helped by *Dune: Prophecy*) | Medium | Space.com and TheWrap explainers tied to Prophecy **[WS]**. |
| dune ai | Medium | Low–medium | Few videos target this exact phrase. |
| AI dune | Low (mostly the same intent as "dune ai") | Low | Merge with "dune ai". |
| is dune about ai | Low–medium, question intent | Low | Good for a chapter heading or the description, not the title. |
| dune philosophy | Medium, evergreen | Medium–high (many "The Philosophy of Dune" essays from March 2024) **[WS]** | Crowded generic phrase. |

### 1b. Five more phrases I found (from titles that keep recurring in search results)

| Phrase | Evidence [WS] |
|---|---|
| why dune has no computers | At least 3 videos use it ("Why Dune Has No Computers: Uncovering the Butlerian Jihad", "The Butlerian Jihad Explained: Why Dune Has No Computers"). GameRant and ScreenRant have articles on it. |
| why dune banned ai | "Why Dune Banned All AI & Thinking Machines Forever", "The Shocking Truth Behind Dune's Mentats (Why They Banned AI)" |
| dune golden path explained | At least 6 explainers, 2 of them less than 35 days old |
| frank herbert warning ai | "The Butlerian Jihad: Frank Herbert's Warning Against A.I." (about 2023). PopSci, Mar 2026: "'Dune' tried to warn us against AI" |
| thou shalt not make a machine in the likeness of a human mind | Back in the news: Timothée Chalamet quoted it when asked about AI in his **Vanity Fair cover profile, 17 Nov 2026** **[WS: Fiction Horizon, NetflixJunkie, Yardbarker]** |

Possible bonus phrases: "mentats explained" and "dune prophecy thinking machines".

---

## 2. Outlier / top-performing videos

vidIQ outlier multiples: **n/a.** WebSearch returned view counts for very few videos. This is everything I could verify:

| # | Title | Channel | Views | Length | Published | Outlier multiple | Title / thumbnail formula |
|---|---|---|---|---|---|---|---|
| 1 | Dune – The Complete Timeline Explained | The Lorebrarians (162K subs) | ~1.6M | ~10 min (Boing Boing called it a "10 minute video") | Oct 2021 (Boing Boing covered it 19 Oct 2021) | n/a. Roughly 10x subscriber count, a rough proxy for an outlier | "The Complete X Explained": a complete-history promise |
| 2 | What Was The Butlerian Jihad \| Dune Lore | Nerd Cookies | 370K+ over ~3 years (Know Your Meme) | n/a | ~2021–22 | n/a | A plain question + "Dune Lore" suffix |
| 3 | Why Dune Part Two Is a Sci-Fi Masterpiece | Movie Overload Podcast | ~230K | n/a (live) | 6 Mar 2024 | n/a | Release-week opinion piece |
| 4 | The AI Uprising Has Begun... ("Will it be a Butlerian Jihad?") | n/a | 75,874 | n/a | n/a | n/a | Present-tense alarm + ellipsis. **Off-brand for us: fear framing** |
| 5 | Dune: Part 3 (Messiah) EXPLAINED (Short) | n/a | 55K | Short | 27 Jul 2026 | n/a | "X EXPLAINED" |
| 6 | DUNE: The Butlerian Jihad (quinn's ideas animated) | Quinn's Ideas | n/a | n/a | n/a | n/a | Lore + animation |
| 7 | The Butlerian Jihad: Frank Herbert's Warning Against A.I. | n/a | n/a | n/a | ~2023 (~1,229 days old) | n/a | "[Lore term]: [Author]'s Warning Against [Modern Thing]". **The closest competitor to our angle** |
| 8 | Dune's Anti-AI Philosophy: Heidegger, Utopian Traps & Tech Dependency | n/a | n/a | n/a | ~2024 (~995 days old) | n/a | An academic list title. Low click appeal |
| 9 | Dune: The Butlerian Jihad Explained: Erasmus, the Robot Who Started the War | n/a | n/a | ~14 min | ~mid-Nov 2026 (12 days old) | n/a | Character-led lore (draws on the expanded-universe prequels) |
| 10 | Why Dune Banned All AI & Thinking Machines Forever | n/a | n/a | n/a | n/a | n/a | "Why X Banned Y Forever": a finality hook |

Search results also listed 2024 "The Philosophy of Dune" essays (one from Natural Hypertrophy, 31 Mar 2024) and a "Sci-fi films that predicted AI" listicle, all without view counts. For the "sci-fi predicted AI" category, WebSearch found **no verified 1M+ essay** from 2024–25. The only visible count was about 4.7K, which points to a thin, under-served category, though that is unconfirmed.

**What the visible titles have in common:**
1. Question or "Why" titles dominate ("Why Dune Has No Computers", "What Was The Butlerian Jihad").
2. "Explained" plus completeness ("Complete", "FULLY Explained") is the lore-channel default.
3. "[Author]'s Warning About AI" is the only bridge to present-day AI so far, and nobody visibly owns it at scale.

---

## 3. Hook analysis (first 60 seconds)

**Transcripts: n/a.** vidIQ `video_transcript` was out of credits, and youtube.com and summary sites were blocked. The only opening line I could see in search snippets: Film Comics Explained, "THE BUTLERIAN JIHAD (War of the Thinking Machines in DUNE) EXPLAINED", opens with a channel greeting ("Niyat here from film comics explained") **[WS]**. That is a classic low-retention lore opening: it greets the viewer before making any promise.

**Recommended once access is restored:** pull transcripts for #1 (Lorebrarians timeline), #7 (Frank Herbert's Warning Against A.I.) and the best-performing new release-week explainer. Measure:
(a) the time until the first concrete promise,
(b) the number of open loops in the first 60 seconds,
(c) whether a modern hook comes before the lore.

**Hook design for us.** This comes from the narration styles named in the brief, not from measured data:
- 0–8 s: a concrete, dated, real moment. Example: *17 Nov 2026, asked about AI, the star of Dune answers with a line written in 1965* **[WS-sourced fact; verify against the original Vanity Fair piece]**.
- 8–25 s: the promise. *By the end you'll know what Herbert was actually warning about. It isn't killer robots.*
- 25–60 s: open two loops. *Why a whole civilisation chose to think slower* and *the one thing in your pocket that Herbert would have flagged*. No greeting and no "subscribe" before the 60-second mark.

---

## 4. Length, structure and release timing

- **Length:** the only measured lengths from WebSearch are about 10 min (Lorebrarians, 1.6M) and about 14 min (new Erasmus explainer) **[WS]**. "Golden Path FULLY Explained" runs about 14 min and "Dune Messiah explained" about 19 min **[WS]**. The planned 10–14 min sits right in that range. Aim for about 12 minutes.
- **Structure among the winners (from titles and descriptions):** lore channels tell the story in time order, from ancient war to the ban to its consequences. The opinion essays go thesis first. Neither group visibly ends on a "what this means for you today" chapter.
- **Release-timing spike:** I **could not measure** the March 2024 window. That needs vidIQ `outliers`/`youtube_search` with `publishedAfter=2024-02-20`, `publishedBefore=2024-03-15`, or YouTube access. Indirect evidence **[WS]**:
  - Dune: Part Two released globally the week of 1 Mar 2024. A release-week opinion video (6 Mar 2024) reached about 230K, and a cluster of "Philosophy of Dune" essays appeared in March 2024.
  - Right now, before Part Three, explainers aged 12–35 days are already crowding the topic. Creators clearly *expect* a release spike.
  - India-specific momentum: Dune: Part Three opens in India on 18 Dec 2026 **in English and Hindi**. Paid IMAX previews reportedly start 16 Dec. Parts One and Two are re-released in Indian cinemas from 4 Dec, and advance sales were about ₹5 crore three weeks out (The Week, 28 Nov 2026) **[WS]**.
- **Recommended publish window:** **Thu 10 Dec to Sat 12 Dec 2026**. That gets indexed before the 16–18 Dec previews and release, during the India re-release week, and before the trailer-breakdown flood turns into post-release reviews. Publishing after 18 Dec means competing with spoiler and review content.

---

## 5. The gap

From what WebSearch surfaced, current videos fall into three groups:
1. **Lore recaps.** Omnius, Erasmus, the Battle of Corrin. Most of this comes from the Brian Herbert/Kevin J. Anderson prequels, not Frank Herbert.
2. **"Dune warned us about AI".** A fear framing, and it often misreads the books.
3. **Philosophy essays.** Heidegger and Machiavelli, with little or nothing on current events.

**What none of them visibly do:**
- **The accurate reading, told plainly.** Herbert's point was that *"men turned their thinking over to machines... which only permitted other men with machines to enslave them."* The danger is dependence and who controls the tools, not the machine itself. Several 2025–26 essays argue exactly this (Milwaukee Independent; paulgp.com, "The Butlerian Jihad Was Never About the Machines", Mar 2026) **[WS]**, but I found no video that makes it the thesis. This matches our calm, non-fear voice.
- **Concrete 2025–26 events mapped to Herbert's ideas.** For example: prescience vs. prediction machines; Mentats vs. "humans who verify AI output"; the Golden Path vs. long-term AI governance. (The fact-check agent should pick the specific events with named sources.)
- **An India angle.** India's huge cinema audience, a Hindi release of Dune 3, and an AI PM in India asking what Indian users and builders are handing over to machines. I saw no Dune x AI video from an Indian creator in the results.
- **Creator credibility.** "I build AI products" is a framing that none of the lore channels can offer.
- **A timely real-world hook.** Chalamet quoting the Orange Catholic Bible line in Vanity Fair (17 Nov 2026) is three weeks old and generated press coverage **[WS]**. I found no video using it yet.

**Positioning in one line:** *Not "Dune predicted killer AI". Instead: "Dune predicted we'd hand our thinking over, and asked who benefits."*

---

## 6. Titles and thumbnails

### Titles (all ≤60 characters; **vidIQ scores n/a, out of credits**)

| # | Title | Chars | My ranking (not a vidIQ score) |
|---|---|---|---|
| 1 | I Build AI for a Living. Dune Made Me Uneasy. | 45 | A (credibility + curiosity, calm tone) |
| 2 | Dune Banned AI 10,000 Years Ago. Here's Why. | 44 | A (uses the "why dune banned ai" search phrase) |
| 3 | Why Dune Has No Computers (and Why It Matters Now) | 50 | A– (strongest search phrase) |
| 4 | Dune's Real Villain Isn't a Machine | 35 | B+ (reframe; needs the thumbnail to carry it) |
| 5 | What Dune Knew About AI in 1965 | 31 | B+ |
| 6 | The Butlerian Jihad, Explained for the AI Age | 45 | B (search-friendly, lower curiosity) |
| 7 | Paul Could See the Future. So Can AI. Sort Of. | 45 | B (prescience angle, ties to the Messiah release) |
| 8 | The Dune Rule Every AI Company Is Testing | 41 | B– (check the claim is fair before using) |

Run all 8 through `vidiq_score_title` once credits are back, and A/B test the top two using YouTube's title testing.

### Thumbnail concepts (one focal object, ≤3 words, no film stills, no actor likenesses)

1. **"BANNED."** A single brass pocket calculator, or a vintage microchip, half-buried in a sand dune at low sun. Long hard shadow, warm sand palette, oxblood text. The object stands for the machines, and the sand says "Dune" without using any IP.
2. **"YOUR THINKING?"** Close-up of a smartphone face-down in rippled sand, with only the screen glow leaking out. This is the dependence thesis and fits title #1 or #4.
3. **"1965"** A yellowed typewritten index card reading *"Thou shalt not make a machine in the likeness of a human mind"*, with one word ("mind") circled in red. A bare cursor blinks on a dark band beside it. This pairs with title #5 and makes the date the shock.

---

## Sources (WebSearch, 2026-12-03)

- Release dates and India: cinemaview.in/blog/dune-part-three-release-date-by-country-imax · theweek.in (2026/11/28, Dune 3 India advance bookings) · imax.com/movie/dune-part-three · newsbytesapp.com (Dune films return to theaters) · gizmodo.com (Dune Part 3 official name)
- Chalamet Vanity Fair quote: fictionhorizon.com/timothee-chalamet-answers-an-ai-question-the-most-dune-way-possible · netflixjunkie.com (Chalamet channels Paul Atreides) · yardbarker.com · fandomwire.com/timothee-chalamet-dune-part-3-butlerian-jihad-quote
- View counts: boingboing.net/2021/10/19/the-entire-34000-year-dune-timeline-explained-in-one-10-minute-video.html · knowyourmeme.com/memes/butlerian-jihad · youtube.com/live/Y9ME81zcI-c · youtube.com/watch?v=HjKHmbfbFZQ · youtube.com/shorts/dAj0o54vhQc
- Competitor titles: youtube.com/watch?v=31nSp5g8z2Q · youtube.com/watch?v=D1TILvF-caM · youtube.com/watch?v=DmBxaikUf4I · youtube.com/watch?v=qoVRS_f2g_Y · youtube.com/watch?v=N9o39z6MwCM · youtube.com/watch?v=-Jw3-mt9Vrk · youtube.com/watch?v=nh-uHYcI6eo · youtube.com/watch?v=Wvylx4ei3Wk · youtube.com/watch?v=-PDjwKZQVLw
- Thesis and meme context: popsci.com/technology/dune-ai-warning · milwaukeeindependent.com (Dune not the anti-AI warning) · paulgp.com/2026/03/19/tools-are-tools.html · meme.com/memes/butlerian-jihad · garden.johanneskleske.com/butlerian-jihad

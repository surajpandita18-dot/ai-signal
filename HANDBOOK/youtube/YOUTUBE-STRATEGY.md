# THINKSAFARI YOUTUBE STRATEGY: the 200-video plan

**Written:** 24 Dec 2026. **For:** a fresh Claude session (no memory of our past chats) helping Suraj run the @ThinkSafari YouTube channel.
**Status:** strategy proposal built on our own data plus outside research. Suraj's word overrides anything here.

**How to read the source tags.**
- **[our data]** means our own channel numbers or Suraj's own feedback. These beat outside studies.
- **[link]** means a public source, linked inline.
- **UNVERIFIED** means we could not confirm it. Don't put an UNVERIFIED claim on screen.
- Channel and view numbers come from public YouTube pages read on 24 Dec 2026, unless a row says otherwise. Numbers move, so re-read a page before quoting it in a video.

---

## Table of contents

0. [Read this first: who, what, rules (context for a fresh session)](#0-read-this-first)
1. [The 7 strategic calls (summary)](#1-the-7-strategic-calls)
2. [Where we stand: our own numbers](#2-where-we-stand-our-own-numbers)
3. [Market research: who wins in each niche, and why](#3-market-research-who-wins-in-each-niche-and-why)
4. [What makes long-form explainers work in 2026](#4-what-makes-long-form-explainers-work-in-2026)
5. [Script-writing playbook (template + 2 worked outlines)](#5-script-writing-playbook)
6. [Money and policy: YPP, AI rules, fair use, music, RPM, sponsors](#6-money-and-policy)
7. [The 200-video plan](#7-the-200-video-plan)
8. [Lane playbooks: format, title, thumbnail, design, sources](#8-lane-playbooks)
9. [Shorts strategy and the Shorts-to-long funnel](#9-shorts-strategy)
10. [Metrics, predictions, kill and scale rules](#10-metrics-kill-and-scale-rules)
11. [Weekly operating loop](#11-weekly-operating-loop)
12. [Risks](#12-risks)
13. [File map and sources](#13-file-map-and-sources)

---

## 0. Read this first

### 0.1 Who and what
| Item | Value |
|---|---|
| Creator | Suraj Pandita, an AI product manager in India. He writes in Hinglish; reply in plain, simple English. |
| Channel | YouTube **@ThinkSafari** (channel id `UCsCOUlYUypr32zaikeFE96Q`), faceless. Instagram @thinksafari is a sister account. |
| Brand line | "Ordinary on the surface. A universe underneath." |
| Taste | Interesting **and** intellectual, told cinematically. Any field works: films, paintings, songs, AI, history, psychology, economics, books, world affairs. Never gossip, rage bait, plain news recaps or self-help listicles. |
| Goal | 1,000,000 YouTube subscribers by 31 Dec 2027 (set 12 Dec 2026). It is a stretch goal; we track a realistic "floor" line too (§10). |
| Viewer | A curious, restless (ADHD-style) mind who wants entertainment and leaves with real knowledge. Give a surprise every 30–45 s and never lecture. [our data: Suraj, 15 Dec] |
| Voice | Open-source AI voices: Kokoro (`am_michael`, `am_fenrir`) and Chatterbox "Voice 3" (Chatterbox with a Kokoro am_michael reference and per-line emotion). Paid ElevenLabs is planned for Jan 2027, not before. Never say "my own voice". |
| Field mix | Combine 2–3 unrelated fields in one video (cinema + psychology + philosophy, AI + power + money, history + economics). [our data: Suraj, 15 Dec] |

### 0.2 Rules that never change (Suraj's standing orders)
1. **Facts first.** Every claim gets a source. A claim still in doubt is cut or softened, never shipped on a guess.
2. **QC before upload.** An independent QC agent (`yt-final-qc` in `HANDBOOK/templates/agents/`) must PASS a video before it is scheduled. A full QC pass counts as approval to schedule. Items marked "your call" still go to Suraj.
3. **Official film stills are OK** in thumbnails and videos; Suraj takes that risk. **Film or trailer video clips, film music and studio logos need his yes first.**
4. **Short credited clips of other people's talks, interviews and YouTube videos are OK** for commentary. Keep each clip ≤8 s, credit it on screen, and talk about it rather than replay it. [our data: 21–22 Dec]
5. **AI illustrations are OK** in the illustrated "Explained" lane (the Dune chibi style) and the story lanes. Elsewhere use real archive or CC0 images and code-made graphics. Never make a realistic AI fake of a real person.
6. **No song lyrics reproduced anywhere**, and no copyrighted song audio by default (§6.5).
7. **Never type passwords, never enter API keys, never sign out** of the built-in browser (it is signed in to the ThinkSafari Google account). Ask before spending money or paid credits.
8. **Uploads:** through vidIQ (free plan: 3 YouTube uploads a day, reset at 1:30 PM IST). Always set `publishAt` before publishing a draft. vidIQ can report a "failed" publish that actually uploaded, so re-check the post list before retrying. [our data: memory, 3–9 Dec]
9. **One heavy job at a time on the Mac** (voice or render). A guard enforces it.

### 0.3 What a fresh session can and can't do from a phone
- **Can:** plan, research, write scripts, titles and thumbnail briefs, fact-check, and read vidIQ or YouTube data (read tools cost vidIQ credits, about 5 each; the balance was about 10 on 24 Dec, renewing 28 Dec).
- **Can't:** run the build tools. They live on Suraj's Mac: `~/Pojects/Thinksafari` (the "Pojects" typo is real) and `~/Projects/ai-signal`. Hand build work back to a Mac session with a clear brief: the lane, the template, `script.json` or `episode.json`, and the assets list.

---

## 1. The 7 strategic calls

1. **Make fewer, bigger, better long videos.** 19 long videos are live. 15 of them, made with the fast stock-footage engine (fastvid) from 16 Dec, have about 12 views between them; the median long video has 1 view. Only the Dune video, tied to a film in theatres, got real distribution: 350 views, 97% from Browse. [our data, §2] Volume without a "mass door" topic and strong packaging earns no impressions. YouTube's July 2025 and July 2026 "inauthentic content" rules also put templated, mass-produced channels at risk of losing monetization channel-wide ([YouTube policy](https://support.google.com/youtube/answer/1311392)). **Plan 100 long videos plus 100 Shorts over 25 weeks, at 4 long a week**, not 2 a day.
2. **Lead with the lane that already worked: films.** Film Explained and the stories behind films get **30%** of long slots. They are our only proven long-form door (Dune). The Dune run continues while Part Three is in theatres. Lore and "complete timeline" videos win at any length: Alt Shift X's "The real Dune" has 26M views at 1h26 ([link](https://youtu.be/R0krUthYxF4)).
3. **AI is our edge and the best money lane; tell AI as stories and scenarios, not news.** 23 long videos + 35 Shorts. The 2026 small-channel AI breakouts are scenarios and timelines at 100–5,000× the channel's usual views, and people/company stories ("The Rise of Anthropic Explained Like You're 5", 1.6M). Tech and education ads pay more than film or music (§6.6). The Shorts in this lane react to and explain what famous AI voices said, which is where our best Short came from: "Meta paid $14.3B. It started with a stolen yogurt", 1,391 views. [our data]
4. **Painting Decoded becomes a YouTube series with two title templates.** The search title is "[Painting]: [hidden thing]". The dark-curiosity title is "This Painting Gets Worse the Longer You Look": 1.08M views on a 9.7K-sub channel ([link](https://youtu.be/nvUERXTivqY)), with follow-ups holding at 83–109K. The plan is 20 long + 30 Shorts. Public-domain paintings cost nothing in copyright, and the template exists.
5. **Songs are a careful pilot, not a lane yet.** Content ID claims even seconds of a recording, and lyrics are copyrighted too ([YouTube](https://support.google.com/youtube/answer/2797466)). Run 3 pilots with no song audio and no lyrics. Only if 2 of the 3 clear claims and beat our median do we scale to 12 long videos.
6. **Unlock the account before the content.** Suraj should verify the channel (phone, then ID). Unverified channels are capped at 15 minutes per video ([YouTube](https://support.google.com/youtube/answer/71673)). Advanced features are needed for Test & Compare, which picks a winner by **watch-time share, not click-through rate** ([YouTube](https://support.google.com/youtube/answer/16391400)). Then set up the series playlists and end screens before the first new upload.
7. **Plan money around the 1 Feb 2027 YPP change.** From that date new applicants need 1,000 subs plus **8,000** watch hours in 12 months, or 20M Shorts views in 90 days ([YouTube blog, 10 Aug 2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)). We have about 6 watch hours [our data], so the old bar is out of reach before February. Long-form watch hours are the only realistic route. First target the 500-sub fan-funding tier (unchanged: 500 subs + 3,000 hours or 3M Shorts views), then ads at 8,000 hours.

---

## 2. Where we stand: our own numbers

**Snapshot of 24 Dec 2026, 08:23 IST** (public page snapshot `~/Pojects/Thinksafari/whatif/analytics/yt-20261224-0823.json`) [our data]:

| Metric | Value |
|---|---|
| Subscribers | **6** (3 on 12 Dec) |
| Videos | 48: 19 long, 29 Shorts |
| Lifetime views | 4,424: long 446, Shorts 3,978 |
| Median views | long **1**, Short **43** |
| Studio, 28 days to 11 Dec | 1.2K views, 5.7 watch hours, 99% new viewers, Browse 90%, Search 2% (`plan/analytics/2026-12-13.md`) |

**Top videos (all-time, 24 Dec)**
| Video | Kind | Views | Lesson |
|---|---|---|---|
| Meta paid $14.3B. It started with a stolen yogurt (`9uuw0KTN3HU`) | Short, 60 s | 1,391 | A business-AI story with an absurd specific travels |
| Talos: The First Robot in Myth (`gDIaAl8pTp0`) | Short, 39 s | 551 | Myth with an AI bridge |
| Paul Atreides Didn't Kill 61 Billion Alone (Dune Messiah Explained) (`CGbMaW0qvng`) | **Long, 6:40** | **350** | The only long video with distribution: a film peg. CTR 2.0%, 30-s retention 31%, AVD 0:50, Browse 96.6% (13 Dec Studio) |
| The man with a seven-second memory (and your AI's context window) | Short | 349 | Mind story + AI concept |
| Nvidia's CEO quit in a spy scandal. 11 days later he was back. | Short | 328 | AI-power story |
| The Riemann Hypothesis, explained (and the 2026 Lean proof) | Short | 182 | |
| His 8 Best Engineers Quit on the Same Day (and Built Silicon Valley) | Short | 179 | History of tech people |

**Long videos made with the fastvid engine, 16–23 Dec:** What If the 1859 Solar Storm Hit Today, Gold, Roman Concrete, Dancing Plague, Money transfers, Antibiotics, Undersea cables, Lykov family, Interstellar physics, Pandora, Memory palace, Newton, Everything Looks the Same, Soviet foxes. Each has **0–7 views**. HAL 9000 has 19. [our data]

**What our own data says** (these beat outside studies):
1. **Our long videos only get distribution when they open a mass door**, like a film in theatres. Topics with no peg, no search term and no Short feeding them get about 50 impressions (`plan/analytics/postmortems.md`).
2. **Depth holds the few who click.** "Why AI Agents Break the Rules" kept people 2:13 per view, 6× Dune V1, but drew only 38 impressions. Packaging and a feeder decide whether YouTube tests a video at all.
3. **Dune V1's losses were packaging and hook.**
   - It lost viewers at 0:18. The first line repeated a known fact ("61 billion").
   - The thumbnail didn't read as Dune.
   - Narration ran at 195 wpm.
   - (`craft/06-outlier-teardowns.md` §C4)
4. **Shorts that work here are stories:** a person, an absurd number, and AI or power. Generic "X explained" Shorts stay under 100 views.
5. **What Suraj liked** [our data, 21–22 Dec]:
   - the illustrated Dune "Explained" style (r29/r31)
   - Painting Decoded (r37 The Ambassadors; he loved it and locked the voice)
   - the low, calm r33 voice (Kokoro am_fenrir) for crazy documentary stories
   - the commentary format ("I watched this, here's what was right")

   **What he didn't:**
   - documentaries without emotion (r35 Knight Capital: weak hook)
   - dense receipts with a flat voice (r28)
6. **What Suraj picks in titles and covers** (`whatif/FEEDBACK-LESSONS.md`):
   - Titles: the searched name plus a curiosity twist ("What Was Really Inside Pandora's Jar", "Where Gold Really Comes From (It's Not Earth)") over clever "you" lines.
   - Covers: ones that say the whole idea in words.
   - Never nude classical art on covers.

**Implication:** the fastvid look (stock footage under a calm voice) is not a YouTube product on its own. Keep fastvid as a backend for timelines and what-ifs only after it gets a stronger visual system (§8.5). Don't schedule more videos in its current look.

---

## 3. Market research: who wins in each niche, and why

The full top-10 lists for every channel below are in `HANDBOOK/youtube/research-data/` (four text files, read from YouTube "Popular" pages on 24 Dec 2026). Here: the channels, their top 3–5 videos, and why they work.

### 3.1 AI (explainers, news, doom/safety, Claude/OpenAI/Anthropic)
| Channel | Subs | Length | Style | Top videos (views) |
|---|---|---|---|---|
| [3Blue1Brown](https://youtube.com/@3blue1brown) | 8.85M | 17–60 min | Manim maths animation, calm narration, "But what is…?" series | [But what is a neural network?](https://youtu.be/aircAruvnKk) 25M · [Fourier series](https://youtu.be/r6sGWTCMz2k) 19M · [Transformers](https://youtu.be/wjZofJX0v4M) 11M |
| [Welch Labs](https://youtube.com/@WelchLabs) | 918K | 30–48 min | History told as a mystery, plus animation | [Oppenheimer's Apocalypse Math](https://youtu.be/nD-Dco7xSSU) 4.1M · [The moment we stopped understanding AI](https://youtu.be/UZDiGooFs54) 2.5M · [AI can't cross this line](https://youtu.be/5eqRuVp65eY) 2.5M |
| [Kurzgesagt](https://youtube.com/@kurzgesagt) | 25.9M | 10–20 min | Vector animation, custom score | [AI Just Crossed the Terrifying Line](https://youtu.be/ujkD4SxPKOI) 25.3M in 2 months |
| [Species / Documenting AGI](https://youtube.com/@AISpecies) | 482K | 18–41 min | Cinematic doom scenarios, CGI + stock | [MIT Explains the 12 Possible Endings for AI](https://youtu.be/FLcrvMfHUJM) 18M · [An AI Literally Attempted Murder To Avoid Shutdown](https://youtu.be/f9HwA5IR-sg) 11M · [AI 2027](https://youtu.be/k_onqn68GHY) 5.4M |
| [AI In Context](https://youtube.com/@AI_In_Context) (80,000 Hours) | 481K, 24 videos | 24–43 min | Presenter-led investigative documentary | [We're Not Ready for Superintelligence](https://youtu.be/5KVDDfAkRgc) 11.55M · [You really should… be worried about Sam Altman](https://youtu.be/_eYTkvZqbnQ) 5.38M |
| [ColdFusion](https://youtube.com/@ColdFusion) | 5.27M | 16–26 min | Documentary: archive footage, ambient music, calm voice, mostly faceless | [Apollo 13](https://youtu.be/5OLtteIwwNs) 17M · [Theranos](https://youtu.be/3CccfnRpPtM) 13M · [FTX](https://youtu.be/20BEJouWBgY) 8.8M |
| [Fireship](https://youtube.com/@Fireship) | 4.36M | 5–6 min | Fast, meme-dense narration | [Every app on Earth is now open source…](https://youtu.be/wajoP_5Cpw8) 6.8M · [Anthropic leaks Claude's source code](https://youtu.be/mBHRPeg8zPU) 3.28M |
| [Two Minute Papers](https://youtube.com/@TwoMinutePapers) | 1.85M | 5–9 min | Paper demos, catchphrase ritual | [OpenAI Plays Hide and Seek](https://youtu.be/Lu56xVlZ40M) 11M |
| [AI Explained](https://youtube.com/@aiexplained-official) | 465K | 23–42 min | Analyst voice over paper screenshots | ['Sparks of AGI'](https://youtu.be/Mqg3aTGNxZ0) 917K · [GPT 6 Astra](https://youtu.be/Spuza-KwTJ4) 860K |
| [Robert Miles](https://youtube.com/@RobertMilesAI) | 175K | 7–46 min | Talking head + whiteboard, safety concepts | [The Orthogonality Thesis](https://youtu.be/hEUO6pjwFOo) 714K |
| [Matt Wolfe](https://youtube.com/@mreflow) | 1.04M | 15–33 min | Face cam + tool news | [21 Mobile AI Apps…](https://youtu.be/aaKKN4X9QRA) 1.5M |

**Big single AI videos on other channels**
- [ChatGPT Whistleblower](https://youtu.be/_g4l7YkDQwA) (Diary of a CEO): 24.8M
- [Ex-Anthropic insider tells CNN…](https://youtu.be/i30jVPqQeOM): 11.2M
- [Inside Anthropic, the $965 Billion AI Juggernaut](https://youtu.be/v1wZwxY3CMg) (Bloomberg Originals): 4.16M

**2025–26 small-channel AI outliers** (vidIQ breakout ratio, 24 Dec)
| Video | Channel (subs) | Views | Ratio |
|---|---|---|---|
| [Anthropic's AI Read 600 Billion Letters of DNA…](https://youtu.be/1CME9eQlJtU) | Juan Beltrán (933) | 434K | 4,915× (low engagement 0.5%: likely a farm) |
| [The ENTIRE History of AI: The 8 Researchers Who Built Modern AI](https://youtu.be/YovHdlRN7VM) | Built From Nothing (8K) | 1.2M | 1,258× |
| [I Gave 3 AIs Their Own Earth to Stop Global Warming](https://youtu.be/IvcNgIUVGEg) | Covalence (13.6K) | 804K | 641× |
| [An AI Takeover Scenario](https://youtu.be/r_rPkQ4Pzis) | Absolutely Agentic (32.6K) | 1.4M | 214× |
| [The First 3 Years of an AI Takeover](https://youtu.be/CSWIEXRLPwA) | Versors (8.7K) | 987K | 97× |
| [How AI Wipes Out Humanity: 2027 to 2041](https://youtu.be/Xa69RBUJYxU) | Orange Scarf (28.8K) | 2.2M | ~76× subs |
| [The Rise of Anthropic Explained Like You're 5](https://youtu.be/H5GYXhpE5yI) | Crayon Capital (349K) | 1.6M | 3.5× |
| [Every AI Model Explained in 17 Minutes](https://youtu.be/h1MEtoxegzw) | Just Explained (58.8K) | 928K | 19× |

**Why AI videos work**
- **Scenario and timeline titles win.** "AI 2027", "2027 to 2041", "First 3 years of…" all break out on channels under 35K subs.
- **Doom told as a story beats doom told as analysis.** Second-person or scenario framing, authority in the title ("MIT explains", "ex-Anthropic insider"), 20–40 min, a dread ending.
- **"But what is X?" concept explainers earn for years** (3B1B's neural network video is 9 years old). News breakdowns spike for a week. Do both: ride the moment, then publish the evergreen explainer.
- **Company rise-and-fall is the easiest way to tell an AI story** (ColdFusion, "The Rise of Anthropic"). Low-engagement outliers suggest AI-voice farms, so a crafted, sourced version of the same idea has room.

### 3.2 AI product management / building with AI
| Channel | Subs | Style | Top videos |
|---|---|---|---|
| [Lenny's Podcast](https://youtube.com/@LennysPodcast) | 662K | 60–95 min interviews | [Katie Dill (Stripe)](https://youtu.be/GLvFTMtw4Jk) 764K · [Head of Claude Code: Boris Cherny](https://youtu.be/We7BZVKbCVw) 587K. Anthropic guests are 3 of its top 8. |
| [Greg Isenberg](https://youtube.com/@GregIsenberg) | 759K | Screen-share builds | [MCP, clearly explained](https://youtu.be/7j_NE6Pjv-E) 1.3M · [How AI agents & Claude skills work](https://youtu.be/S_oN3vlzpMw) 1.0M |
| [Y Combinator](https://youtube.com/@ycombinator) | 2.47M | Talks, interviews | [Andrej Karpathy: Software Is Changing (Again)](https://youtu.be/LCEmiRjPEtQ) 2.6M |
| [Peter Yang](https://youtube.com/@PeterYangYT) | 124K | Tool tests | [Claude Design: Everything You Can Build in 16 Minutes](https://youtu.be/WMnk1LFBMqA) 399K |
| [Aakash Gupta (Product Growth)](https://youtube.com/@growproduct) | 48.7K | AI PM courses | Claude Code tutorial 84K (his reach is mainly off YouTube, UNVERIFIED) |

**Why they work:** "clearly explained" explainers of a brand-new term (MCP, agents, skills) get searched the week the term appears. Named insider roles read as authority. Time-boxed mastery titles ("…in 16 Minutes").

**For us:** this lane is Suraj's personal edge, but it is a face-and-screen genre, and our taste is cinematic. **Use it as a source, not a lane.** Turn AI PM insight into the AI-story lane: "why this product decision mattered".

### 3.3 World affairs / geopolitics
| Channel | Subs | Style | Top videos |
|---|---|---|---|
| [Johnny Harris](https://youtube.com/@johnnyharris) | 8.04M | Presenter on location + map animation | [Why People Think The Government Killed JFK](https://youtu.be/2r5eKpptixo) 18M · [The "Deep State" Explained](https://youtu.be/tWxh2oS7Ays) 14M · [What happens if China invades Taiwan?](https://youtu.be/VNZ0so0LCoM) 11M |
| [RealLifeLore](https://youtube.com/@RealLifeLore) | 7.93M | Faceless 3D maps | [The Ocean is Way Deeper Than You Think](https://youtu.be/GE-lAftuQgc) 50M · [Why Russia is Invading Ukraine](https://youtu.be/If61baWF4GE) 21M |
| [Vox](https://youtube.com/@Vox) | 12.7M | Studio motion graphics | [Why all world maps are wrong](https://youtu.be/kIID5FDi2JQ) 23M · [The rise of Xi Jinping, explained](https://youtu.be/1ZKBaRsP1gY) 23M |
| [fern](https://youtube.com/@fern-tv) | 5.8M | Cinematic 3D reconstruction | [Mapping the Trump Shooting](https://youtu.be/aVA7aXOH1pk) 22M · The Kids Who Hacked The CIA 20M · [The Death of Educational Content on YouTube](https://youtu.be/-Gnrp_caPvo) 11.9M in 3 months |
| [Wendover](https://youtube.com/@Wendoverproductions) | 4.92M | Faceless logistics, clean graphics | [How Aircraft Carriers Work](https://youtu.be/c0pS3Zx7Fc8) 14M · [China's Geography Problem](https://youtu.be/GiBF6v5UAAE) 12M |
| [CaspianReport](https://youtube.com/@CaspianReport) | 1.85M | Voice over maps | [How the UK is becoming a 'third-world' economy](https://youtu.be/OTWDzMjgsEY) 4.2M · [France secretly owns 14 countries](https://youtu.be/_-u1Pjce4Lg) 2.2M |
| [PolyMatter](https://youtube.com/@PolyMatter) | 1.93M | Flat graphics, China/economy | [Zimbabwe's Currency Crisis](https://youtu.be/5Wq0yv73NpY) 7.6M |
| [Hoog](https://youtube.com/@hoog-youtube) | 1.16M | Grey-clay 3D, urbanism + true crime | [Why Amsterdam is Building a New Red Light District](https://youtu.be/sA0Fh91Wlm8) 6.8M |
| [Kraut](https://youtube.com/@kraut_the_parrot) | 601K | Illustrated essay history | [How Vodka ruined Russia](https://youtu.be/vK7l55ZOVIc) 4.8M |
| [Half as Interesting](https://youtube.com/@halfasinteresting) | 2.95M | Witty 7–9 min trivia | [Why Photos of the Eiffel Tower at Night are Illegal](https://youtu.be/M16CGK1T9MM) 12M |

**Why they work:**
- Titles promise a hidden truth that reframes a belief the viewer already holds: "Why people think…", "The REAL reason…", "secretly owns", "deeper than you think".
- Odd specifics ("$2,614 per minute").
- Maps or 3D plus one voice is a proven faceless format.
- News spikes (wars) bring short-term views; the all-time leaders are evergreen curiosity.

**For us:** world affairs enters only through the AI lens (AI + war, chips, India) and through "invisible systems". We have no map engine yet.

### 3.4 Psychology / philosophy
| Channel | Subs | Style | Top videos |
|---|---|---|---|
| [Psych2Go](https://youtube.com/@Psych2go) | 13.2M | Cute 2D listicles | [8 Toxic Things Parents Say](https://youtu.be/GS_mATLF7BE) 18M (off our taste) |
| [Pursuit of Wonder](https://youtube.com/@PursuitofWonder) | 3.53M | Cinematic stock + short fiction + philosophy | [A Reason To Stop Worrying](https://youtu.be/4Tm6Z1y3h94) 11M · [What Is Kafkaesque?](https://youtu.be/LaffA9EyUgo) 6.8M |
| [Einzelgänger](https://youtube.com/@Einzelganger) | 2.39M | Soft voice, stock + film imagery | [TAOISM – The Art of Not Trying](https://youtu.be/tLAZvESoVgI) 7.4M · [Just Let Go – The Philosophy of Fight Club](https://youtu.be/Q03frcLDXWk) 4.8M |
| [Academy of Ideas](https://youtube.com/@academyofideas) | 2.04M | Narration over paintings | [Nietzsche and Psychology](https://youtu.be/gfyCzLbcAvk) 3.7M · [Is 1984 Becoming a Reality?](https://youtu.be/vEMlvpMY7yw) 3.5M |

**Why they work:** "thinker or work + a counterintuitive law" ("The Backwards Law"); paradox or tragedy wording; classical paintings give a cinematic look without a face; the film-philosophy crossover (Fight Club, The Matrix) is in their top 10.

**For us:** psychology is the hidden layer inside our film, painting and song lanes. It isn't a lane of its own.

### 3.5 Economics / business stories
| Channel | Subs | Style | Top videos |
|---|---|---|---|
| [MagnatesMedia](https://youtube.com/@MagnatesMedia) | 1.86M | Cinematic founder and company docs | [The Secret Chinese Company That Owns Everything](https://youtu.be/51fWzJ-A5w4) 12M (1h18) · [Rockefeller](https://youtu.be/fNh_GyRbJDA) 7.8M |
| [Company Man](https://youtube.com/@companyman114) | 1.81M | ~11 min, "The Decline of X…What Happened?" | [Chuck E. Cheese's](https://youtu.be/u6L65O4YC08) 6.4M |
| [Economics Explained](https://youtube.com/@EconomicsExplained) | 2.9M | Faceless + charts | [MIT Has Predicted that Society Will Collapse in 2040](https://youtu.be/kVOTPAxrrP4) 14M |
| [How Money Works](https://youtube.com/@HowMoneyWorks) | 1.77M | Faceless, sarcastic | [If AI Takes All Of Our Jobs… Who's Going To Buy Everything?](https://youtu.be/MYB0SVTGRj4) 3.2M |
| [Patrick Boyle](https://youtube.com/@PBoyle) | 1.38M | Dry-wit analyst | [Is the AI Bubble About to Be Tested?](https://youtu.be/T-oXyXwD6sE) 2.5M in 2 months · [Nvidia Had No Plan B](https://youtu.be/6dOFQHTVzEg) 2.2M in 1 month |
| [Modern MBA](https://youtube.com/@ModernMBA) | 864K | Deep case studies | [Fried Chicken Wars: The Fall of KFC](https://youtu.be/VVNSn7oYnOU) 3.5M |

**Why they work:**
- A locked title formula becomes a brand (Company Man's "The Decline of…").
- Decline, fraud and disaster beat success stories.
- **AI viewed through money is a rising subgenre** (Boyle, How Money Works).

**For us:** this is where the AI-business Shorts (our best performers) and the company deep-dive long videos live.

### 3.6 Film essays, explainers, lore and behind-the-scenes
| Channel | Subs | Length | Top videos |
|---|---|---|---|
| [Alt Shift X](https://youtube.com/@AltShiftX) | 2.04M | 12 min–2 h | [The real Dune](https://youtu.be/R0krUthYxF4) 26M (1h26) · [All Tomorrows](https://youtu.be/imNtSPM3-r4) 21M · [Dune Sequels Explained](https://youtu.be/hJ658qV-xAg) 8.8M |
| [Thomas Flight](https://youtube.com/@ThomasFlight) | 1.32M | 14–60 min | [Chernobyl Show vs Reality](https://youtu.be/P9GQtvUKtHA) 17.5M · [Why Do Movies Feel So Different Now?](https://youtu.be/5xEi8qg266g) 5.09M · [Why Dune's VFX Feels So Real](https://youtu.be/uIKupTibxKQ) 4.22M |
| [Every Frame a Painting](https://youtube.com/@everyframeapainting) | 2.27M | 7–9 min (inactive) | [Jackie Chan – How to Do Action Comedy](https://youtu.be/Z1PCtIaM_GQ) 25M |
| [Lessons from the Screenplay](https://youtube.com/@LessonsfromtheScreenplay) | 1.51M | 10–16 min | [Whiplash vs. Black Swan](https://youtu.be/ba-CB6wVuvQ) 6.7M · [The Dark Knight – Creating the Ultimate Antagonist](https://youtu.be/pFUKeD3FJm8) 5.7M |
| [Nerdwriter1](https://youtube.com/@Nerdwriter1) | 3.24M | 7–11 min | [Parasite's Perfect Montage](https://youtu.be/ma1rD2OP85c) 6.7M · [The Death of Socrates: How To Read A Painting](https://youtu.be/rKhfFBbVtFg) 4.5M |
| [Quinn's Ideas](https://youtube.com/@QuinnsIdeas) | 1.02M | 6–75 min | [Full Timeline of the Dune Universe](https://youtu.be/oI0Cd73lxcw) 4.4M · [The Politics of Dune Explained In FIVE Minutes](https://youtu.be/Cli2PU03u3A) 3.4M. His Dune Part Three review got 357K in 7 days. |
| [Defunctland](https://youtube.com/@Defunctland) | 2.23M | 30 min–2 h | Disney's FastPass: A Complicated History, 27M (1h43) |
| [Corridor Crew](https://youtube.com/@CorridorCrew) | 7.23M | 15–30 min | VFX Artist Reveals TRUE Scale of Attack on Titan, 29M |
| [The Take](https://youtube.com/@TheTake) | 1.52M | 10–20 min | American Psycho Ending Explained, 6M |
| [Like Stories of Old](https://youtube.com/@LikeStoriesofOld) | 1.05M | ~28 min | Why Movies Just Don't Feel "Real" Anymore, 6.7M |

**2026 film outliers:**
- [The Horror Of Dune's Spaceships](https://youtu.be/XP5k0bHmhqc): 8.91M on a 260K channel
- [The Complete History of Dune (Books Only)](https://youtu.be/5g4hHH8z5cI): 3.44M on 55K subs
- [There is acting, but then there is also this….](https://youtu.be/-gitexWSLlg): 6.58M on 178K

**Why they work:**
- **Comparison** ("Show vs Reality", "A vs B") puts the payoff in the thumbnail.
- **"Why X feels so real / different"** names a feeling the viewer has but can't explain.
- **Completeness wins in lore** ("Full Timeline", "the real X"); length is not a penalty when the promise is "everything".
- **Behind-the-scenes works as disaster or complexity history** ("A Complicated History", "Absolute Debacle", "True Scale").
- **A film in theatres is a peg:** Dune Part Three videos are collecting views right now.

### 3.7 Art and painting analysis
| Channel | Subs | Top videos | Note |
|---|---|---|---|
| [Great Art Explained](https://youtube.com/@GreatArtExplained) | 1.93M | [Michelangelo's David](https://youtu.be/-e16DmKH01s) 4.9M · [Mona Lisa](https://youtu.be/T9JvUDrrXmY) 4.7M · [The Great Wave](https://youtu.be/IBcB_dYtGUg) 4.5M · [Garden of Earthly Delights](https://youtu.be/vBG621XEegk) 3.9M (50 min) | One work, ~15 min, jargon-free. Recent uploads only 150–290K. The famous names are taken, but open again with a fresh angle. |
| [Art Deco](https://youtube.com/@Art_Deco) | 513K | [This Iconic Painting Destroyed Her Life. Here's Why.](https://youtu.be/bGtVMh7PY40) 8.3M · [This Painting Isn't As Innocent As It Seems](https://youtu.be/eF3YsSW1tzE) 3.3M | Faceless, dark-curiosity title template |
| [Perspective](https://youtube.com/@PerspectiveArts) | 528K | [The Unsettling Secrets Hidden In Holbein's Tudor Portraits](https://youtu.be/cWGvPjNPo1U) 2.6M | Re-uploaded TV documentaries |
| [The Art Assignment](https://youtube.com/@theartassignment) | 719K | [Behind the Banksy Stunt](https://youtu.be/X-6jMi4e-0Q) 2.2M | PBS host, "The Case for X" |
| [Smarthistory](https://youtube.com/@smarthistory-art-history) | 1.04M | [Ceiling of the Sistine Chapel](https://youtu.be/PEE3B8Fsuc0) 2.0M | Academic |
| [National Gallery](https://youtube.com/@NationalGallery) | 379K | "Why does this lady have a fly on her head?" 2.5M | One odd detail |

**2026 painting outliers on tiny channels:**
- [The Most Controversial Painting in Art History Explained](https://youtu.be/XZmbIqZ9PMI): 4.08M on 5K subs, 5 min
- [How Could This Be Painted 600 Years Ago?](https://youtu.be/s1xMkCP4LBU): 2.42M on 9K subs
- [This Painting Gets Worse the Longer You Look](https://youtu.be/nvUERXTivqY): 1.08M on 9.7K subs, 6:26
- [The Isle of the Dead](https://youtu.be/18794HfZBJo): 1.24M on 27K subs
- [One of the Most Tragic Paintings Ever Made](https://youtu.be/J61Sx7X0jzo): 841K on 19K subs

**Warning:** most of these are one-offs. Under The Pigment fell back to about 1K views per video. Oleumbra's follow-ups held at 83–109K because the template is repeatable.

**Why they work:** two title templates. One is search-proof: "[Famous Work]: Great Art Explained". The other is a dark-curiosity gap with the painting unnamed: "This Painting [darkness]. Here's Why." In both, the human story beats technique, and an odd detail gets decoded on screen.

### 3.8 Music and song meaning
| Channel | Subs | Top videos | How they handle audio |
|---|---|---|---|
| [Middle 8](https://youtube.com/@Middle8) | 717K | [The Darker Meaning Behind HEY YA!](https://youtu.be/J_fHZkgk980) 7.0M · [How SEVEN NATION ARMY Became A Stadium Chant](https://youtu.be/yYrvRAXF5ZU) 6.0M · [The True Meaning Behind PUMPED UP KICKS](https://youtu.be/LDFMmZ4IvX4) 4.4M | Narration + motion graphics, short excerpts (observed, UNVERIFIED) |
| [Polyphonic](https://youtube.com/@Polyphonic) | 1.16M | [What Makes John Bonham Such a Good Drummer?](https://youtu.be/UvOm2oZRQIk) 18M · [The True Meaning of Hotel California](https://youtu.be/yVkbwqKBO4E) 2.5M | Narration over archive footage. Recent uploads 46–133K. |
| [Rick Beato](https://youtube.com/@RickBeato) | 5.98M | [Top 20 Acoustic Guitar Intros](https://youtu.be/9UNuqYFP-pM) 23M | Says he has had ~4,000 claims in 9 years and disputes them with lawyers; publicly fought UMG in 2025 ([Saving Country Music](https://savingcountrymusic.com/rick-beato-is-right-to-rant-about-music-copyright-strikes)) |
| [Adam Neely](https://youtube.com/@adamneely) | 1.83M | [The most elegant key change in all of pop music](https://youtu.be/epqYft12nV4) 7.6M | Clips under 10 s each; nearly every video gets flagged; Patreon keeps him steady ([Berklee](https://www.berklee.edu/news/fair-play-asserting-fair-use-age-content-id)). Re-performing a song (MIDI) still gets claimed on the composition ([TorrentFreak](https://torrentfreak.com/youtubes-copyright-mess-is-stifling-music-education-190403/)). |
| [Professor of Rock](https://youtube.com/@ProfessorofRock) | 1.62M | "70s Legends Wrote This Song as a JOKE…" 2.0M | Host-told story, 22–38 min |
| [Nerdwriter1](https://youtube.com/@Nerdwriter1) | 3.24M | [Polly: Nirvana's Darkest Song](https://youtu.be/NJ97KdTQFww) 4.0M | |

**2026 outliers:**
- [Top 10 Saddest Stories Behind Rock's Most Iconic Songs](https://youtu.be/hYtCzkE8n3M): 1.2M on 5K subs
- [The Last Song The Beatles Recorded (And The Secret Behind It)](https://youtu.be/s6OVXt09BIM): 554K on 5K subs
- [We've Completely Misunderstood Ireland's Most Popular Song](https://youtu.be/O2LoWIKnh8U): 808K on 35K subs

**Why they work:** "the darker or true meaning behind [SONG]" with the song name in caps; a story twist in the title ("written as a joke"); controversy and lawsuit explainers. **The music lane carries the most audio risk.** Build each video so it holds up with zero song audio.

### 3.9 Ten cross-niche patterns we will use
1. **Name one famous object, then promise to decode it.** The name brings search; the decoding brings the click.
2. **Dark curiosity is the 2026 small-channel engine** in all three culture niches ("Gets Worse the Longer You Look", "Darker Meaning", "Horror of Dune's Spaceships").
3. **Human stakes beat technique** ("Destroyed Her Life", "Wrote It as a Joke", "Absolute Debacle").
4. **Comparison formats produce the biggest numbers** (Show vs Reality 17.5M).
5. **Completeness wins in lore and timelines** (1–2 h is fine when the promise is "everything").
6. **Scenarios and timelines win in AI**, even on tiny channels.
7. **A locked title frame per series becomes a brand** (3B1B, Company Man, Species "It Begins:").
8. **Cinematic faceless channels scale:** RealLifeLore, fern, Hoog, Species, MagnatesMedia, Pursuit of Wonder. Visual craft is not optional.
9. **Crossing fields multiplies reach:** AI + economics, AI + history, philosophy + film.
10. **Breakouts are often one-offs.** A repeatable template plus a series is what keeps the audience.

---

## 4. What makes long-form explainers work in 2026

### 4.1 Packaging comes first: the title and thumbnail are the promise
- **The promise:** write the title and thumbnail before the script. The script exists to keep that promise (Jake Thomas, [Creator Hooks](https://vidpros.com/insiders/jake-thomas-youtube-title-strategy/); Johnny Harris, [How I Write interview](https://sozai.app/transcript/johnny-harris-writing-youtube-videos/)).
- **Time on packaging:** Paddy Galloway says top creators spend ~30% of their time on the idea and packaging, against ~5% for small creators. His other rules are "familiar but unexpected" and 80% proven ideas / 20% experiments ([Colin & Samir](https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway)). Our version: make 30–40 title and thumbnail variants per video, start from the most exaggerated honest one and pull back (`craft/LESSONS.md`).
- **Legitbait, not clickbait:** Veritasium's split is "Type I" packaging (enticing but accurate) against "Type II" (misleading). Retitling added ~10M views to one video ([Clickbait is Unreasonably Effective](https://www.youtube.com/watch?v=k3ZqB07QLnU)). Suraj insists covers stay honest. [our data]
- **Thumbnail text:** 0–3 words, and never the title's own words. Show what the title can't say (Jake Thomas, above). Our teardown rule: eyes at the centre, one subject filling 40–60% of the frame, two complementary colours, one prop that names the genre, and test it at 168×94 px (`craft/06-outlier-teardowns.md` §C1).
- **Title length** is not the lever. Breakout and normal titles both have a median of 58 characters ([study](https://www.overseeros.com/blog/youtube-breakout-video-study)).
- **Test & Compare:**
  - Tests up to 3 titles and/or thumbnails.
  - The **winner is judged on watch-time share**. If nothing clearly wins, the first option stays.
  - It needs advanced features (channel verification), runs on desktop Studio only, and takes a few days to ~2 weeks.
  - It is not available for Shorts.
  - Never edit a video mid-test, and never touch a winner ([YouTube](https://support.google.com/youtube/answer/16391400); [YouTube](https://support.google.com/youtube/answer/16559651)).
- **Bigger screens:** bigger homepage thumbnails and TV viewing make packaging matter more on large screens (Todd Beaupré, [Creator Insider, Sep 2026](https://ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/)).

### 4.2 Hook: the first 30 seconds
- **YouTube's own advice:** the "Intro" metric is the share of viewers still watching at 0:30. If it's low, fix the title/thumbnail match or the first 30 s ([YouTube](https://support.google.com/youtube/answer/9314415)). Prove the promise in the first 5–10 s, with no logo or slow intro ([YouTube, Jul 2026](https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/)).
- **Benchmark:** 60–70% still watching at 0:30 is good; 80%+ is exceptional (vendor heuristic, [vidIQ](https://vidiq.com/blog/post/increase-audience-retention-youtube/)). Our quarterly target is ≥55% in Q1 and ≥60% from Q2 (`plan/LONG-TERM.md`). Dune V1 was at 31%. [our data]
- **Sentence one is an object or a date.** "This is [object], [year]" or a dated scene. That is how 11 of the 17 opening transcripts we read start: Fern, Hoog, Welch Labs, Kurzgesagt, Nerdwriter, 3B1B, Like Stories of Old and others. Never open on a quote or a definition (`craft/LESSONS.md`).
- **The turn on the popular view** ("But…") lands by 10–15 s. A 90-s setup lost ~70% of viewers before the turn (`craft/LESSONS.md`).
- **Answer the thumbnail in line 1.** Never repeat a fact the viewer already knows. This was our V1 lesson. [our data]
- **Johnny Harris:** cold open on action or a striking image; direct attention ("look at this"); How/Why titles ([interview](https://sozai.app/transcript/johnny-harris-writing-youtube-videos/)).
- **MrBeast memo** (leaked 2024; authenticity unconfirmed): the first minute must prove the thumbnail. Re-engage viewers at ~3:00 and ~6:00. Don't signal the end early ([text](https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/)).

### 4.3 Story spine
- **But / therefore, never "and then"** (Parker & Stone; carried into video essays by Tony Zhou, [No Film School](https://nofilmschool.com/2015/04/tony-zhou-storytelling-video-essay-f-fake-therefore-but-and-then)).
- **A question-led spine.** Every video answers one How/Why question. Chronological order gives a free backbone. End by zooming out to the bigger picture (Harris, above).
- **Roadmap in the first 2–3 min:** promise 2–3 concrete payoffs, one of them dated "later", and deliver each one (`craft/LESSONS.md`).
- **Hold the biggest reveal to ~60% of the runtime.** Never open a chapter with its own conclusion (`craft/LESSONS.md`).
- **Dark turn at ~65–75%:** the cost to real people. Bookend the opening image at the end. Leave exactly one open question (`craft/01-story.md` §F).
- **Great Art Explained** shows the series version of this: one work, ~15 min, jargon-free, the work as a door into the artist's life and era, aimed at an imagined viewer who is a curious 15-year-old ([Seen](https://www.seen.art/blog/the-accidental-art-educator-how-great-art-explained-james-payne-became-youtubes-most-beloved-art-teacher)).

### 4.4 Retention: picture, pace, music
- **Re-hook every 90–150 s** ("But…", "It's not just X", "Here's the part that shouldn't be possible"). 3 minutes is the hard maximum between re-hooks (`craft/LESSONS.md`).
- **Write script and picture together:** a visual cue every 1–2 sentences, then a rough "shame draft" timeline before polishing (Harris).
- **Picture density:** change something every 10–25 s at the very least (vendor data). Our own rule is stricter: a new visual, zoom or text every 4–6 s in long videos (`CLAUDE.md`).
  - B-roll must show the exact claim being made. In one test, ~40% coverage beat ~70% ([Opus](https://www.opus.pro/blog/does-b-roll-increase-watch-time)).
  - Our fastvid flops prove the point: generic stock footage changing every ~4 s holds nobody. [our data]
- **Narration pace:** 130–170 wpm overall, steady. Winners measure ~136–171. Control pace through the writing (short sentences, breath points, pauses ≤0.7 s in minute one), not by slowing the voice engine. Suraj rejected 0.88× as robotic (`craft/LESSONS.md`).
- **Music:**
  - **Very low under the voice** (Suraj, 15 Dec).
  - Change the bed per chapter or act. Kurzgesagt commissions a custom score for every video ([Kurzgesagt](https://kurzgesagt.org/youtube/)).
  - A 3-note house motif at each chapter turn is our proposed identity element (`craft/CHANNEL-STUDIES.md`).
  - Full rules: `craft/03-sound.md`.
- **Chapters:** they help explainers and rewatching. YouTube has published no retention study on them ([YouTube](https://support.google.com/youtube/answer/9884579)). For story essays, name chapters as climbing teases or questions, never spoilers.

### 4.5 Length
- **There is no ideal length** ([YouTube](https://support.google.com/youtube/answer/16559651)).
- **TV viewing:** TV passed mobile for US watch time in 2025 ([Tubefilter](https://www.tubefilter.com/2025/02/11/neal-mohan-youtube-letter-2025-youtube-tv-watch-time-creator-studio-businesses/)). Viewers in the living room want longer videos and series ([Beaupré, 2026](https://ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/)).
- **Ultra-long is fading.** Popular videos fell from ~35 to ~28 min after a Jan 2025 change ([Little Dot via Tubefilter](https://tubefilter.com/2026/02/12/little-dot-youtube-video-length-whitepaper-viewer-habits-2026)).
- **Mid-roll ads** need 8+ min ([YouTube](https://support.google.com/youtube/answer/6175006)).
- **The fast risers in our taste** run a median of 17–29 min (`craft/CHANNEL-STUDIES.md`).
- **Our rule:**
  - start at 10–15 min;
  - go up one length band (12–20, then 15–25, then 20–30 min) only after 3 videos in a row hold ≥55% at 0:30 and ≥35% average viewed;
  - lore or timeline flagships can go longer.

### 4.6 Cadence and volume
- **No frequency rule from YouTube.** Breaks aren't penalised. New channels need a "critical mass" so the system learns who to show them to ([YouTube](https://support.google.com/youtube/answer/141805); [YouTube](https://support.google.com/youtube/answer/16559651)).
- **vidIQ (10.2M channels):** growth rises with cadence, and the biggest jump in subscriber growth comes between 1–3 and 4–7 uploads a month. This is correlation only, and frequency "cannot compensate" for videos nobody wants ([vidIQ, Jul 2026](https://vidiq.com/research/youtube-upload-frequency-study/)).
- **Essay channels in practice:**
  - Wendover: every other week.
  - Thomas Flight: about monthly.
  - Fern: about weekly, with a 60-person studio.
  - Johnny Harris: about 4 months of work per video (sources above and `craft/CHANNEL-STUDIES.md`).
- **Our call: 4 long videos a week + 4 Shorts a week.** That is far more than any essay channel. It works only because templates, our voice tools and agents do the heavy lifting, and **every video still needs its own angle, story and look** so the channel never reads as templated (§6.2).

### 4.7 Series and bingeability
- **Official series playlists:** mark a playlist "Set as official series", and the other videos in it get featured during playback. It needs a verified account, and each video can sit in only one series ([YouTube](https://support.google.com/youtube/answer/6084043)).
- **End screens:** they run in the last 5–20 s. Point to the next episode, and have the last spoken line name that video ([YouTube](https://support.google.com/youtube/answer/6388789); `craft/LESSONS.md`).
- **Hype:** for long videos in their first 7 days, for channels with 500–500K subs in YPP ([YouTube](https://support.google.com/youtube/answer/15509925)). Once we're in YPP, ask for a hype in the first 48 h.
- **Series brands to copy:** Fireship "in 100 Seconds", Great Art Explained, Polyphonic's themed months, Kurzgesagt's fixed look and sound.

### 4.8 Faceless, AI-voice channels
- **Voice quality matters more than whether the voice is human or AI.** Low-quality synthetic voices pull attention away (vendor study, [TechSmith](https://techsmith.com/blog/ai-voices-avatars-in-training-videos)).
- **Commenters punish robotic delivery, wrong facts and mispronunciations** on AI-voiced winners (`craft/LESSONS.md`). A natural voice plus accuracy is our edge.
- **Faceless voice-led channels do grow:** ColdFusion 5.27M, Curious Droid 2.4M, Fascinating Horror 1.4M ([case studies](https://becomeviral.com/blog/curious-droid-case-study)).

---

## 5. Script-writing playbook

### 5.1 Process (nine steps per long video)
1. **Topic gate.** Proof of demand: a 1M+ video on the topic, or an outlier ≥3× its channel median. Plus a gap we fill (questions in the comments, ≥5 commenters across 2+ channels). Plus a mass door into our lens. Write `WHY-THIS-TOPIC.md` (`craft/00-MACHINE.md` Stage 1, gate ≥18/25).
2. **Packaging first.** Write 10 titles and 3 thumbnail concepts. Pick one; that is the promise.
3. **Research doc.** A dated chain of facts with URLs, each marked confirmed / alleged / theory. For AI and investigations, connect 3+ different source types: filings, papers, interviews, blogs.
4. **Beat sheet** on the template in §5.2. Every beat joined by "but" or "therefore".
5. **Draft for the ear.** Short sentences, active voice, one new idea every 30–45 s. Then run the `humanizer` skill.
6. **Direction table.** Per line: voice emotion, picture, sync word, music cue (LEARNINGS §14, `series/ig-studio/LEARNINGS.md`).
7. **Fact-check** (the `fact-checker` agent). Any WRONG or UNVERIFIABLE line is cut or fixed.
8. **Cold critic** (`yt-final-qc` in script mode, or `longform-critic`). Ship at ≥8/10.
9. **Predict.** Write a score out of 10 and week-1 views in `plan/PREDICTIONS.md` before upload.

### 5.2 Reusable long-form script template (12–15 min, about 1,800–2,200 words at ~150 wpm)

```
TITLE (promise): ______________________   THUMBNAIL (0–3 words + image): ______________
LANE / SERIES: ____________   PEG (date or search term): ____________   LENGTH TARGET: __ min
FIELDS MIXED (2–3): ____ + ____ + ____     LENS LINE ("the universe underneath"): ____________

0:00–0:15  COLD OPEN — "This is [object/person], [place], [year]." One absurd specific.
           Line 1 answers the thumbnail. Picture = the thumbnail's image, moving.
0:15–0:35  THE TURN — "But…" the contradiction / stakes. Restate the promise in new words.
0:35–1:00  THE QUESTION in one line + ROADMAP: 2–3 concrete payoffs, one dated "later".
           Lens line in ≤10 words.
1:00–3:00  ACT 1 — the first dated scene (a person wants something). End on a mirror to the viewer's life.
~3:00      RE-HOOK 1 — "Here's the part that shouldn't be possible."
3:00–6:00  ACT 2a — escalate. The mechanism made physical (an object or analogy). Chapter title = a climbing tease.
~6:00      RE-HOOK 2 — a new character, document or number.
6:00–8:30  ACT 2b — complications. Pay off promise #1.
~8:30–9:30 THE REVEAL (~60–65% mark) — the hidden layer, shown on screen (crop, receipt, still).
9:30–11:30 DARK TURN (~70–80%) — the cost to real people. Pay off the dated promise.
11:30–13:00 ZOOM OUT — what it means now (AI / today / you). Callback to the opening image.
13:00–13:30 ENDING — one open question + one line naming the NEXT video (end screen).
THROUGHOUT: visual change every 4–6 s; re-hook every 90–150 s; one dramatised primary-source
micro-scene in the first third; music bed changes per act, very low under the voice; 130–170 wpm.
DESCRIPTION: lines 1–3 answer the title's question; sources list; chapters named as questions;
"Voiceover: AI voice (open source)"; credits for stills/clips/CC images.
```

**Shorts template (45–60 s).**
- **0–1.5 s:** our bold cover is frame one, held about 1 s with the voice already under it (no 1-frame flash).
- **1.5–8 s:** the setup, with one name and one number.
- **8–25 s:** 2–3 escalating beats.
- **25–35 s:** the turn.
- **35–45 s:** a payoff of 8 words or fewer.
- **Last line:** loops back into line 1, or names the long video it links to.
- It must stand alone (`craft/06-outlier-teardowns.md` §C3).

**Lane variants**
| Lane | Spine change |
|---|---|
| Film Explained | Open on the film's most famous image + the question the film never answers. Acts = story beats + the hidden layer (book, history, psychology) + the "why it still matters" zoom-out. |
| Film behind-the-scenes | The rise-then-ruin arc: the dream → the impossible plan → 3 escalating disasters (each a dated scene) → the near-collapse (~60%) → the release → the legacy, plus one thing nobody noticed. |
| Painting Decoded (long) | "This is [painting], [year]." → the myth flip ("It isn't") → a detail tour (6–10 crops, each a reveal) → the painter's life and the commission → the hidden meaning (~60%) → the dark cost → a human question. |
| Song story | Open on the moment the song was written (dated scene) → what people think it means → but → the real story (life, politics, loss) → how it spread → what it means now. **No lyrics; describe what a verse does.** |
| AI story / investigation | A dated true scene ("this really happened") → the stakes in money or power → the people → a chain of receipts → the reveal → what it means for India, jobs or you. |
| AI scenario / what-if | A timeline (Day 1 → Year 10) with chips. Each step anchored in something real today. A twist near the end. |

### 5.3 Worked outline 1: Film behind-the-scenes (lane a)
**Topic:** *Apocalypse Now* (1979, IMDb 8.4 per IMDb page, re-check before publishing).
**Title options:**
- "Apocalypse Now Almost Destroyed Everyone Who Made It"
- "The Film That Became the War It Was About"

**Thumbnail:** an official still of the jungle and river in a sepia/orange grade. One word in house serif: **"MADNESS"**.
**Length:** 14–16 min. **Fields:** cinema + psychology + history.
**Sources to verify:** *Hearts of Darkness: A Filmmaker's Apocalypse* (1991, Eleanor Coppola's documentary); Eleanor Coppola's *Notes* (1979); press coverage of the 1979 Cannes Palme d'Or. Every number below gets fact-checked; a beat that can't be confirmed is dropped.

| Time | Beat | Picture |
|---|---|---|
| 0:00 | "This is the Philippines, 1976. A director has just watched a typhoon destroy his sets." The absurd specific: the shoot planned for weeks ran for well over 200 days (verify). | Official still, slow push; a date chip |
| 0:15 | **But** this wasn't the worst thing that would happen to this film. | A black frame and one sound |
| 0:35 | The question: how did a film about madness drive its makers mad, and why is that why it works? Roadmap: the actor who nearly died; the star who showed up unprepared; the line Coppola said at Cannes (payoff at the end). | 3 chips |
| 1:00 | Act 1: the dream. The source novel (Conrad, *Heart of Darkness*, 1899). The script's long road. Coppola, fresh from *The Godfather*, bets his own money (verify the amount). | Book-cover archive, a money counter |
| 3:00 | **Re-hook:** the lead actor is replaced after the shoot begins (verify: Harvey Keitel to Martin Sheen). | Two stills, a split |
| 3:30 | Act 2a: the typhoon, the shut-down, the budget climbing (verify the figures). Psychology beat: the sunk-cost trap, explained with a physical object. | A ledger that keeps growing |
| 6:00 | **Re-hook:** Martin Sheen's heart attack during the shoot (1977, verify), kept quiet. | A date chip, heartbeat SFX |
| 6:30 | Act 2b: Marlon Brando arrives unprepared; Coppola improvises in the dark, which becomes the film's famous look (verify the framing). | Dark stills, a lighting diagram |
| 9:00 | **Reveal (~60%):** the method became the meaning. The crew's experience of the jungle *is* what the film shows. Hidden layer: Conrad's colonial journey becomes Vietnam becomes the production itself. | A three-panel parallel |
| 10:30 | **Dark turn:** the human cost (health, marriages, money); Eleanor's documentary. | Archive stills |
| 12:00 | Payoff of the dated promise: Cannes 1979 and Coppola's line comparing the film to the war (quote verbatim with source, or paraphrase). The film wins. | Typeset quote card + source |
| 13:30 | Zoom out: why "suffering for art" myths are dangerous, and what they explain about obsession. Callback to the typhoon. | Bookend image |
| 14:30 | Open question + next video ("Next: the film whose star was *actually* lost at sea…" or the next episode in the playlist). | End screen |

**Short spin-off (45 s):** "This actor had a heart attack on set. They kept filming." Links to the long video.

### 5.4 Worked outline 2: AI people story (lane d, long)
**Topic:** the five days in November 2023 when OpenAI's board fired Sam Altman and then took him back.
**Title options:**
- "The 5 Days OpenAI Almost Died"
- "Why OpenAI's Board Fired Sam Altman (And Lost)"

**Thumbnail:** a Polaroid-style evidence board with red string. One word, **"FIRED"**, as a stamp. No realistic AI face.
**Length:** 12–14 min. **Fields:** AI + power + corporate governance (an analyst voice, like the investigation lane).
**Sources:** OpenAI's 17 Nov 2023 blog post; Microsoft's 20 Nov statements; reporting by The Verge, WSJ and NYT; the employees' letter (the commonly reported figure is 700+ of ~770 staff, verify); later interviews and testimony. Mark alleged versus confirmed on screen.

| Time | Beat |
|---|---|
| 0:00 | "Friday, 17 November 2023. A CEO joins a video call and is told he is fired." The absurd specific: the company is about to be worth tens of billions (verify the figure in the reporting). |
| 0:15 | **But** within five days he would be back, and the people who fired him would be gone. |
| 0:35 | The question: who really controls the most powerful AI company? Roadmap: the strange structure (a nonprofit owning a for-profit); the letter almost everyone signed; what changed after (payoff). |
| 1:00 | Act 1: why OpenAI was built with a board that could fire its CEO (2015 founding, the 2019 capped-profit structure). Show the org chart. |
| 3:00 | **Re-hook:** the board's one-line reason: "not consistently candid". |
| 3:30 | Day by day: Saturday, Sunday, Monday. Microsoft's move. The letter. A chip per day. |
| 6:30 | **Re-hook:** the board member who changed sides (verify the reporting on Ilya Sutskever). |
| 8:00 | **Reveal (~60%):** the board had the legal power, but the employees and the money had the real power. |
| 9:30 | **Dark turn:** what it meant for safety governance. Later departures and reporting (mark what is alleged). |
| 11:00 | Zoom out: what it means for every AI lab and for India's AI policy debates. Callback to the video call. |
| 12:30 | Open question ("Who would you trust with the off switch?") + next video (the Anthropic founding story, a natural sequel: researchers who left OpenAI). |

**Short spin-off:** "He was fired on a Friday. By Wednesday the board was gone." In the scandal-explainer look.

---

## 6. Money and policy

### 6.1 YPP thresholds (checked 24 Dec 2026)
| Tier | Until 31 Jan 2027 | From 1 Feb 2027 (new applicants) |
|---|---|---|
| Fan funding (memberships, Super Thanks, Shopping) | 500 subs + 3 public uploads in 90 days + 3,000 long-form watch hours in 12 months, **or** 3M Shorts views in 90 days | **Unchanged** |
| Ad revenue | 1,000 subs + 4,000 watch hours in 12 months, **or** 10M Shorts views in 90 days | 1,000 subs + **8,000** watch hours in 365 days, **or 20M** Shorts views in 90 days |
| Shorts ad revenue | Part of YPP | Needs **10M Shorts views in the last 90 days**; below that, a YPP channel earns on long-form only |

Sources: [YPP overview](https://support.google.com/youtube/answer/72851), [expanded YPP](https://support.google.com/youtube/answer/13429240), [YouTube blog, 10 Aug 2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/), [changes page](https://support.google.com/youtube/answer/12843009).

- **Shorts-feed watch time doesn't count toward watch hours.**
- **To stay "active" in YPP** a channel needs one of these: 1,000 hours in 365 days, 1M Shorts views in 90 days, or 2 long videos / 5 Shorts every 90 days.
- **Accept the new terms in Studio by 31 Jan 2027** once we're in the program.
- **Our path:** 3,000 hours (500-sub tier) by about Q2 2027, then 8,000 hours.
  - 8,000 hours is about 480,000 watch minutes. That is roughly 120K views at 4 minutes average view duration (AVD).
  - **AVD is the lever:** at 6 min AVD it takes ~80K views.

### 6.2 Inauthentic and reused content: the rule that can sink a high-volume faceless channel
- **What changed:** on 15 Jul 2025, "repetitious" content was renamed **"inauthentic"** and widened to cover "mass-produced" content. In Jul 2026 it was split into three groups ([policy](https://support.google.com/youtube/answer/1311392); [TechCrunch, 20 Jul 2026](https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/)):
  1. generic or repetitive content that "looks like it's made with a template"
  2. unsatisfying or off-putting content
  3. AI personas on sensitive topics
- **Not allowed:** image slideshows or scrolling text "with little narrative or value"; templated storylines; generic AI output with no original insight.
- **How reviewers judge it:** they look at the channel's theme, its top and newest videos, metadata and About page, and whether videos feel repetitive when watched in a row.
- **Enforcement:** large AI-slop channels were removed in early 2026 ([Tubefilter, 29 Jan 2026](https://tubefilter.com/2026/01/29/youtube-ai-slop-channel-crackdown-bans/)).
- **Allowed:** automated tools that serve the creator's own vision, AI-made backgrounds and characters, and the same intro/outro if the body differs.
- **Reused content:** commentary, criticism and footage with an added storyline are fine. Compilations, re-uploads and readings of other people's material are not, **even with permission**.
- **What keeps us safe (our checklist):**
  1. an original, researched script with a point of view in every video
  2. a distinct angle and story per video, logged in an originality note (new angle, new facts, comment gaps answered, own visuals)
  3. at least 4 visibly different looks across the channel; no lane repeated more than 3 times in a row on the upload calendar
  4. third-party material always transformed by commentary
  5. a human editorial About page and descriptions
  6. never an AI "doctor / lawyer / finance expert" persona

### 6.3 Disclosing AI or synthetic content
- **Required when realistic AI content:**
  - makes a real person appear to say or do something they didn't
  - alters real footage
  - creates a realistic scene that never happened
  - creates music that is the main focus of the video

  ([YouTube help](https://support.google.com/youtube/answer/14328491))
- **Not required:** clearly unrealistic or animated content, AI help with scripts or thumbnails, captions, colour fixes.
- **For us:**
  - An open-source narrator reading our own script is not on the required list.
  - Stylised chibi illustrations are clearly unrealistic.
  - A realistic AI image of a real person or real event **must** be disclosed, and we don't make those anyway.
  - In practice we have been ticking "AI use = Yes" in Studio (`plan/STATUS.md`, 13 Dec). That is safe, because a label does not affect recommendations or monetization ([YouTube blog, 27 May 2026](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/)). **Keep ticking it** on any video with AI illustrations, and write "Voiceover: AI voice (open source)" in every description.
- **Penalties for repeatedly not disclosing:** YouTube adding the label itself, removal, or YPP suspension.
- **Likeness detection** now lets real people find realistic fakes of themselves ([PetaPixel, May 2026](https://petapixel.com/2026/05/18/youtube-will-help-you-find-videos-featuring-your-ai-clone/)). One more reason never to make a realistic AI face of a real person.

### 6.4 Fair use for film stills, film clips and interview clips
- **The four factors** are purpose (transformative?), nature of the work, amount, and market effect.
  - Credit is not permission; "I do not own" disclaimers do nothing.
  - There is **no safe number of seconds** ([YouTube fair use](https://support.google.com/youtube/answer/9783148)).
- **Case law:**
  - *Hosseinzadeh v. Klein* (2017): a 14-min critique using ~3 min of the original was fair use, because it was critical commentary and no substitute for the original ([US Copyright Office summary](https://www.copyright.gov/fair-use/summaries/hosseinzadeh-klein-sdny2017.pdf)).
  - *Lenz v. Universal* (2015): rights holders must consider fair use before sending a DMCA takedown. This covers takedowns, not automatic Content ID ([opinion](https://cdn.ca9.uscourts.gov/datastore/opinions/2015/09/14/13-16106.pdf)).
- **India is narrower.** Copyright Act s.52 "fair dealing" covers a closed list of purposes, including criticism, review and reporting current events ([Bar & Bench](https://www.barandbench.com/columns/youtubers-in-peril-why-indias-fair-use-laws-need-urgent-clarification)). Stay inside criticism, review and reporting.
- **Content ID on films:** over 90% of claims are set to monetize, not block ([transparency report](https://transparencyreport.google.com/youtube-copyright)). Which studio blocks which title is UNVERIFIED and varies by country.
- **Practical risk ladder, lowest to highest:**
  1. public-domain paintings and archive
  2. our own illustrations and graphics
  3. official stills (Suraj-approved; rarely auto-matched, because Content ID matches audio and video, but still copyrighted)
  4. short interview or talk clips with commentary (approved, ≤8 s, credited)
  5. film or trailer clips (**ask Suraj first**; strip or replace the original soundtrack)
  6. songs (§6.5)

### 6.5 Music, songs and Content ID
- **Any amount of a copyrighted recording can be claimed**, "even if it's just a few seconds" ([YouTube](https://support.google.com/youtube/answer/2797466)).
  - Claims are block, monetize or track, and can differ by country. A claim is not a strike; only valid takedowns cause strikes.
  - Fixes in Studio: mute, trim, or replace from the Audio Library ([YouTube](https://support.google.com/youtube/answer/6013276)).
  - **A dispute without real rights can escalate to a takedown and a strike.**
- **Re-performing a song** (piano, MIDI, humming) still gets claimed on the composition (Adam Neely vs UMG, [TorrentFreak](https://torrentfreak.com/youtubes-copyright-mess-is-stifling-music-education-190403/)).
- **Lyrics are copyrighted literary works.** Licensed providers (LyricFind) supply YouTube ([Billboard](https://ca.billboard.com/fyi/new-lyricfind-service-automates-lyric-videos-rights-holders)).
- **Shorts:**
  - A Short over 1 minute with **any** active claim is **blocked worldwide** ([YouTube](https://support.google.com/youtube/answer/13053317)).
  - Songs from the Shorts audio library are licensed for up to 60 s (some 30 s; ~90 s in 3-min Shorts) ([YouTube](https://support.google.com/youtube/answer/15424877)).
  - A music track halves the Short's revenue allocation ([YouTube](https://support.google.com/youtube/answer/12504220)).
- **Our song-lane rules:**
  1. No original recording, and no cover or MIDI re-performance.
  2. **No lyrics anywhere** (voice, screen, captions, description, pinned comment). Name the song; describe what a verse *does*.
  3. Our own score or Epidemic library tracks (Suraj's licence) under the narration.
  4. Archive photos and illustrations, never a music video.
  5. Song-lane Shorts stay ≤60 s; any licensed library track stays within its limit.
  6. If a claim lands anyway, mute or trim in Studio. Never dispute without a lawyer's view.

  Full rules: `HANDBOOK/youtube/topic-banks/SONGS-DEEP-MEANING.md`.

### 6.6 RPM by niche (what we'd earn per 1,000 views, long-form)
| Niche | RPM (USD, mostly US-weighted audiences) | Source |
|---|---|---|
| Education / science explainers | median ~$10, top quarter ~$19.50 | [AIR, 300 channels, May 2025–May 2026](https://air.io/en/air-data-findings/which-youtube-niche-makes-the-most-money-in-2026-ranked-by-real-rpm-and-cpm) |
| Finance / business | $5–17 (vidIQ); AIR median $2 (small sample) | [vidIQ](https://www.vidiq.com/blog/post/most-profitable-youtube-niches), AIR |
| Tech / AI | AIR gadgets & tech median ~$2.3; AI CPM $10–25 | same |
| Film / entertainment | median ~$2.4, top quarter ~$5 | AIR |
| Art (crafting proxy) | median ~$2.4 | AIR |
| Music | median ~$2.3 (claims divert revenue) | AIR |
| News / geopolitics | median ~$2.6 | AIR |
| Shorts (all niches) | $0.02–1.48; typical $0.03–0.10 | AIR, [vidIQ](https://vidiq.com/blog/post/youtube-shorts-monetization/) |
| India-heavy audience | ~₹60–150 (~$0.7–1.8), UNVERIFIED | vendor blogs |

**Read it as:** the spread inside one niche is bigger than the gap between niches (AIR). US, UK, Canada and Australia audiences bring 3–5× India's CPM (vidIQ). Write in English for a global audience. Choose "education" framing (explainers) over "entertainment" framing where it is honest. Treat AI and business as the money lanes, and film and paintings as the reach lanes.

### 6.7 Sponsorships and other money (later)
- **When deals start:** around 50K–100K subs (CreatorDB, 1.66M channels; education is one of the easiest categories), and engagement matters as much as size ([CreatorDB, Aug 2026](https://creatordb.app/blog/where-youtube-sponsorship-begins/)).
- **Rates per 1,000 views:** about $25–60 for tech and $15–40 for education (vendor figures, not audited; [1of10](https://www.1of10.com/blog/youtube-sponsorship-rates/)).
- **BrandConnect** needs YPP, age 18+, an eligible country (India is listed) and no strikes ([YouTube](https://support.google.com/youtube/answer/9385307)).
- **Natural fits for our audience:** AI tools, learning platforms, books and audiobooks, museums and travel.
- **One sponsor at a time,** clearly labelled with Studio's "paid promotion" box.

### 6.8 Upload limits
- **YouTube publishes no exact daily upload limit.** Limits depend on the feature-access tier, and identity verification raises them ([YouTube](https://support.google.com/youtube/answer/9890437)).
- **"3 YT uploads a day" is a vidIQ free-plan limit** in our workflow, not a YouTube rule.
- **No documented penalty for uploading often.** The risk is policy (§6.2), not the algorithm.

---

## 7. The 200-video plan

### 7.1 Shape
- **200 videos = 100 long + 100 Shorts, over 25 weeks:** Mon 28 Dec 2026 to Sun 20 Jun 2027. It ends just before the 30 Jun 2027 quarterly gate in `plan/LONG-TERM.md`.
- **Each week: 4 long + 4 Shorts = 8 uploads.** That stays under vidIQ's 3-a-day cap. A day never carries more than 1 long + 1 Short, so each video gets its own reach window.
- **Suggested slots (IST):**
  - Long: Tue, Thu, Sat, Sun at **20:30** (morning on the US East Coast, afternoon in the UK).
  - Shorts: Mon, Wed, Fri, Sun at **13:45** (just after the vidIQ reset).
  - Time slots matter far less than packaging, so keep them fixed and move on.
- **Capacity check:** the pipeline can build about 2 long videos a day when it runs. At 4 a week, the other ~70% of build time goes to research, packaging (30–40 title/thumbnail variants), QC, fixes and sequels. Quality is the bottleneck we choose; volume is not.
- **Shorts share is 50%.** That sits above AIR's 25–40% sweet spot ([AIR](https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels)), but most of our Shorts are near-zero-cost mirrors of Instagram reels the IG pipeline already makes, and each must link to a long video. If Shorts send under 2% of long-form views by week 8, cut to 2 a week (§9).

### 7.2 Lane shares
| Lane | Long | Shorts | Why this share |
|---|---|---|---|
| **(a) Films: Explained + behind-the-scenes** (IMDb ≥8.0; suspense, thriller, sci-fi, classics of the last ~100 years) | **30** (18 Explained, 12 behind-the-scenes) | 20 | Our only long-form door that worked (Dune, 350 views, 97% Browse) [our data]. Biggest proven demand (Alt Shift X 26M, Thomas Flight 17.5M). Pegs (releases, anniversaries) are free reach. |
| **(b) Painting Decoded** (top 50 paintings) | **20** | 30 | Suraj loved it [our data]. 2026 tiny-channel outliers hit 1–4M (§3.7). Public-domain images, so no copyright risk. Template exists. |
| **(c) Songs: meaning and the story behind** (20–30 songs) | **12** (3 pilots first) | 8 | Huge demand (Middle 8 7M; Polyphonic 18M). Highest audio risk and lowest RPM, so pilot first. |
| **(d) AI: stories, scenarios, concepts; Shorts react to what top AI voices say** | **23** (10 people/company stories, 8 scenarios/timelines, 5 "But what is…" concepts) | 35 | Our edge (Suraj is an AI PM), our best Shorts [our data], the strongest 2026 outliers (§3.1), the best RPM (§6.6). |
| **(e) Other formats** (company rise and fall 5, invisible systems 3, full timelines 3, books 2, curiosity/essay-led 2) | **15** | 7 | Suraj's six-formats direction [our data], kept as experiments that may become franchises. |
| **Total** | **100** | **100** | |

**Re-allocation rule:** if the song pilot fails (§10.3), its 9 remaining long slots go to the best-performing lane at week 10. Any lane can win or lose slots at the week 6, 10 and 16 reviews (§10).

### 7.3 Order: proven first, then experiment
**Phase 0, setup (24–27 Dec, before any new upload):**
1. Suraj **verifies the channel** (phone, then ID). This unlocks >15-min videos, Test & Compare, official series playlists and higher limits. Only he can do it.
2. Create the **series playlists** (§7.4), mark each "official series", and file the existing videos (Dune V1, Before Dune Part 3, HAL 9000 and others).
3. Rewrite the **About page and channel trailer** around the lens: "Every video takes one thing you already know (a film, a painting, a song, an AI headline) and shows you the universe underneath it."
4. **Stop scheduling new videos in the fastvid stock-footage look** (§2). Leave the already-scheduled ones live; don't delete anything.
5. **Port the two hero templates to 16:9** for long-form: explained-illustrated and painting-decode (both are 9:16 reel builders today), plus a 16:9 cover recipe (§7.6).
6. **Decide the house frame** (§7.6). Suraj sees one line plus three mock thumbnails and can override.

**Phase 1, proven doors (weeks 1–4, 28 Dec–24 Jan), 16 long + 16 Shorts:**
| Week | Long (4) | Shorts (4) |
|---|---|---|
| 1 | Dune Part Three ending/explained (film, peg) · Painting A-tier #1 (from the A rows of `topic-banks/PAINTINGS-TOP50.md`) · AI story: the OpenAI board weekend (§5.4) · Film behind-the-scenes: Apocalypse Now (§5.3) | 2 AI reactions (from `topic-banks/AI-SHORTS-SOURCES.md`) · 1 Dune · 1 painting |
| 2 | Dune: complete timeline / "the real" lore (film) · Painting A #2 · AI scenario timeline ("The First 1,000 Days of…") · Film Explained classic (IMDb ≥8 thriller) | 2 AI · 1 film · 1 painting |
| 3 | Film Explained (sci-fi) · Painting A #3 · AI company story (e.g. how Anthropic was founded by people who left OpenAI) · **Song pilot #1** (A row in `topic-banks/SONGS-DEEP-MEANING.md`) | 2 AI · 1 painting · 1 song |
| 4 | Film behind-the-scenes #2 · Painting A #4 · AI "But what is…" concept (a big term with fresh search demand) · Company rise and fall #1 | 2 AI · 1 film · 1 painting |

Ride any other film peg that lands inside the window with a "before you watch" or "explained" video 3–7 days before the release and one after ([YouTube cultural-moments analysis via `craft/LESSONS.md`]). The pegs and their dates are in `~/Pojects/Thinksafari/plan/SEASONALITY.md` and `EVENT-CALENDAR.md`. Verify every date before building.

**Phase 2, find the franchise (weeks 5–10), 24 long:**
- Rotate all lanes in the planned shares.
- Run songs pilots #2 and #3.
- Run the first experiments in lane (e): 2 company, 1 invisible system, 1 timeline, 1 book.
- Review at week 6 and week 10 (§10.3).

**Phase 3, scale winners (weeks 11–25), 60 long:**
- **60–80% of long slots go to confirmed franchises** (§10.3).
- **Every 3×+ hit gets a sequel within 10 weeks; every 5×+ hit becomes a series** (`craft/LESSONS.md`).
- From week 13, one **flagship (20–30 min)** every 2 weeks on the strongest franchise, but only once the length-ramp rule allows it (§4.5).

### 7.4 Series and playlist structure
Each video sits in exactly one official series playlist. Topic playlists ("Dune", "Kubrick", "Renaissance") can be extra, ordinary playlists.

| Series playlist | Lane | Title frame (locked) | Opening line frame |
|---|---|---|---|
| **EXPLAINED** | a | "[Film] Explained: [the hidden question]" or "What [Film] Is Really About" | "This is [still], [year]…" |
| **BEHIND THE FILM** | a | "[Film] Almost Destroyed Everyone Who Made It" / "How [Film] Was Almost Ruined" | A dated production scene |
| **PAINTING DECODED** | b | "[Painting]: The [Hidden Thing] Nobody Notices" / "This Painting [dark verb]. Here's Why." | "This is [painting], [year]." |
| **THE STORY BEHIND THE SONG** | c | "The Darker Meaning Behind [SONG]" / "The True Story Behind [SONG]" | The night the song was written |
| **INSIDE AI** | d | "The [N] Days That [Changed/Almost Killed] [Company]" / "How [Person] Built [Thing]" | A dated true scene, then "this really happened" |
| **AI FUTURES** | d | "The First [N] Days of [Scenario]" / "What If [AI event]? A Realistic Timeline" | "Day 1." |
| **BUT WHAT IS…** | d | "But What Is [Term], Really?" (our version of a proven concept frame; never copy 3B1B's exact words) | "This is [object], [year]" |
| **RISE AND FALL** | e | "The Decline of [Company]: What Really Happened" | A dated boardroom scene |
| **INVISIBLE SYSTEMS** | e | "How [Thing] Actually Works (It's Not What You Think)" | An object the viewer owns |

**End screens:**
- Element 1 is the next episode in the same series.
- Element 2 is the series playlist.
- Add Subscribe.
- The last spoken line names the next video.

### 7.5 Title + thumbnail formula per lane (summary; detail in §8)
| Lane | Title formula | Thumbnail formula |
|---|---|---|
| Film Explained | The searched film name + a curiosity twist in brackets or after a colon: "Paul Atreides Didn't Kill 61 Billion Alone (Dune Messiah Explained)" [our best long]; "Why [Film]'s [X] Feels So Real"; "The Real [Character]" | An official still of the main face, eyes in the upper third, recognisable at 168 px (Suraj: the viewer must know it's Dune). 1–3 words that add a new idea. |
| Behind the film | "[Film] Almost [Destroyed / Killed] [Who]"; "The Disaster That Made [Film]"; "[Film] Took [N] Years and [$]. Here's What Went Wrong." | A production-era still or illustration + one stamp word ("MADNESS", "RUINED"). Red-string or ledger prop optional. |
| Painting Decoded | Search: "[Painting]: The Hidden [X] Nobody Notices". Dark-curiosity: "This Painting Gets [Darker] the Longer You Look" | A tight crop of the key detail (a face, a skull, a hand), never the full canvas. One word. No nudity (Suraj). |
| Song | "The Darker Meaning Behind [SONG]" (song in CAPS); "[Artist] Wrote [SONG] As a Joke. Then…" | An illustrated artist portrait (non-realistic) or archive photo with a clear licence. One word. Never lyrics. |
| AI story | "[N] Days That Almost Killed [Company]"; "Why [Board / Person] [Did X] (And Lost)"; "The Real Reason [AI event]" | An evidence board, stamp or document; logos only as small context. No realistic AI faces. |
| AI scenario | "The First [N] Days of [X]"; "[Year] to [Year]: How [X] Happens" | A timeline bar + one striking object; 2 words max. |
| Rise and fall | "The Decline of [X]…What Happened?" (Company Man's proven frame, our words) | The brand object, broken or faded. |

---

## 8. Lane playbooks

### 8.1 Lane (a): Films, Explained + behind-the-scenes (30 long, 20 Shorts)
- **Topic rule:**
  - IMDb ≥8.0 (check the live IMDb page; ratings drift).
  - Suspense, thriller, sci-fi or a classic from roughly the last 100 years.
  - Prefer films with a **peg** (a sequel or remake in theatres, an anniversary, a streaming arrival) or with proven explainer demand (an existing 1M+ explainer).
- **Seed list.** Ratings are approximate and must be verified. The other agent's bank in `topic-banks/` overrides this list if it has a films file.
  - **Explained:** Dune Part Two/Three, 2001: A Space Odyssey, Blade Runner, Interstellar, Inception, Memento, The Prestige, Shutter Island, Se7en, Parasite, The Matrix, Andhadhun, Spirited Away.
  - **Behind-the-scenes:** Apocalypse Now, Jaws (the broken shark), The Shining, Alien, Metropolis (the lost footage found decades later), Psycho, The Godfather (the studio fights), Mad Max: Fury Road, 2001 (Kubrick's years-long build).
- **Angle rule:** never a plot recap. Suraj wants details people missed, hidden symbolism, character psychology, philosophical readings, or a film tied to 2–3 real fields [our data, 15 Dec]. Behind-the-scenes = budget, years, disasters, near-collapse.
- **Format:** 12–16 min to start. Lore or timeline flagships can run 25–60 min once the length ramp allows.
- **Visual design:**
  - **The default is explained-illustrated** (the Dune chibi style Suraj liked: one illustration per line, slow push and punch-ins, red chips, a fixed header).
  - Port it to 16:9 with ~1 illustration per 4–6 s, mixed with **official stills** (allowed) for recognition.
  - Template: `~/Projects/ai-signal/series/ig-studio/templates/explained-illustrated/` (copy in `HANDBOOK/templates/explained-illustrated/`).
  - Real people (directors, actors) appear only as clearly non-realistic caricatures or real stills, never realistic AI faces.
  - **No film or trailer video clips or film music without Suraj's yes.**
- **Sound:** a dark drone bed per act, very low; a hit on each reveal. No film score.
- **Shorts:** one 45–60 s Short per long video, on its own self-contained beat (e.g. "This actor had a heart attack on set"), with the Related Video link set to the long video.
- **Proof it works:**
  - [our data] Dune V1: 350 views, the channel's only long video with Browse distribution.
  - Alt Shift X "The real Dune": 26M.
  - Quinn's Ideas Part Three review: 357K in 7 days.
  - "The Horror of Dune's Spaceships": 8.9M on a 260K channel.

### 8.2 Lane (b): Painting Decoded (20 long, 30 Shorts)
- **Topic bank:** `HANDBOOK/youtube/topic-banks/PAINTINGS-TOP50.md` (A/B/C priority by demand; image licences checked). **Done or parked:**
  - The Ambassadors (r37) and Ivan the Terrible (r39) are done as reels. They can become long YouTube versions, but never remake them as new Shorts.
  - The Harvesters is parked.
- **Topic rule (Suraj, 21 Dec):** a VERY famous painting with a surprising hidden story the viewer can **see** revealed. The ending must make people think "I never knew there was this much thought behind it."
- **Format:**
  - **Long, 10–15 min:** the Great Art Explained-length deep read of one painting, made with our camera-over-the-scan look.
  - **Shorts, 2–2.5 min** (these are the IG reels, mirrored): the existing painting-decode format.
- **Structure (long):**
  1. Hook: two lives or opposite meanings in one frame.
  2. Credit.
  3. Myth flip ("It looks like X. It isn't.").
  4. Detail tour, 6–10 crops, each a reveal.
  5. The painter's life and the commission (the human story).
  6. The hidden meaning (~60%).
  7. The dark cost or the scandal.
  8. A modern mirror (AI, today, you).
  9. A human question at the end.
- **Visual design:**
  - The painting-decode template (`series/ig-studio/templates/painting-decode/`): an eased camera over a ~9,000 px public-domain scan, the crop landing on each spoken word, white captions, a framed end card.
  - For 16:9: re-cut the crop boxes to landscape, add museum-placard lower thirds (name, year, museum) and code-made diagram overlays (sightlines, X-ray comparisons), and move from captions to an uploaded SRT.
- **Voice:** locked. Use the r37 Chatterbox Voice 3 recipe from `templates/painting-decode/VOICE-LOCKED-r37-episode.json` [our data, 22 Dec]. Don't run new voice tests.
- **Legal:** public-domain or CC0 scans only (Met, AIC, Rijksmuseum, NGA, Commons "Google Art Project"). In-copyright paintings (most 20th-century work) are C-tier: skip them.
- **Titles:** alternate the search template with the dark-curiosity template and compare them. That alternation is one of our planned experiments (§10.4).
- **Proof:** Art Deco 8.3M on 513K subs; "This Painting Gets Worse the Longer You Look" 1.08M on 9.7K subs, with follow-ups holding at 83–109K; Great Art Explained's top five at 3.7–4.9M.

### 8.3 Lane (c): Songs, meaning and the story behind (12 long, 8 Shorts; pilot first)
- **Topic bank:** `HANDBOOK/youtube/topic-banks/SONGS-DEEP-MEANING.md` (30 songs, A/B/C by demand, fact status per row). **Titles and one-line meanings only; never lyrics.**
- **Pilot:** 3 long videos (weeks 3, 6 and 9) from A-tier songs whose story is about people and history, not wordplay (so it holds up without lyrics).
- **Format:** 8–12 min, structured like Middle 8 and Professor of Rock: the dated night the song was written, then the popular reading, then the real story, then how it spread, then what it means now.
- **Visual design:**
  - explained-illustrated in a new colour grade per era, plus archive photos with clear licences, typeset newspaper clippings and our own motion graphics.
  - **No music video footage. No song audio** (§6.5). Our score sits under the narration.
- **Song title on screen:** title cards with the song title only; never lyric lines.
- **Risks to watch:** Content ID on the composition, even with no recording, if we hum or re-perform (so don't), and claims on archive TV clips (so don't use them).
- **Proof:** Middle 8 "Darker Meaning Behind HEY YA!" 7.0M; Riff Rotten "Top 10 Saddest Stories Behind Rock's Most Iconic Songs" 1.2M on 5K subs.

### 8.4 Lane (d): AI (23 long, 35 Shorts)
**Long sub-formats:**
1. **INSIDE AI: people and company stories, 10 long.**
   - Founders, boardrooms, deals, the truth behind the marketing.
   - Analyst voice: "I connected the filings, papers and interviews so you don't have to" [our data, 19 Dec].
   - Templates: notebook-doc (founder files), deal-breakdown (big numbers), money-ladder (loss, then turn, then valuation).
   - Long-form needs a 16:9 doc kit: evidence boards, typeset documents, receipts with highlighter, simple charts.
2. **AI FUTURES: scenarios and timelines, 8 long.**
   - "The First 1,000 Days of…", "2027 to 2035".
   - Every step anchored in something real today, with sources on screen. A twist near the end.
   - The format with the strongest 2026 outliers (§3.1).
   - Use explained-illustrated for the scenario scenes and timeline chips (fastvid's chip system can be reused).
   - Never present a scenario as fact. Say "a scenario" in the title or the first 15 s.
3. **BUT WHAT IS…: concepts, 5 long.**
   - A big term when search spikes (agents, MCP-style protocols, reasoning models, alignment).
   - The analogy before the jargon, the mechanism made physical, where it breaks.
   - Code-made diagrams (the studio scene library: ArchitectureDiagram, AnalogySplit).

**Shorts (35): react to and explain what top AI creators and news are saying.**
- **Topic bank:** `HANDBOOK/youtube/topic-banks/AI-SHORTS-SOURCES.md` (30 ready Shorts, with clip rules).
- **Format** (from our commentary-clips format, [our data, 21–22 Dec]):
  1. Our bold cover for ~1 s, with our voice under it.
  2. The claim: who said what, with a source clip of ≤8 s, at most 10–15 s of clips in total, a lower-third credit, re-framed and captioned.
  3. Context.
  4. **Our verdict: what's right, what's missing.** Expressive and teacher-like, never mocking.
- **Best visual design for this:**
  - the **scandal-explainer** kinetic-sentence look for power and scandal claims;
  - **deal-breakdown** for money and valuation claims;
  - **clips-only-story** when the source's own words tell the story (hearings, keynotes).
  - Change the look within a Short at the verdict (a colour act), so the commentary is visibly ours.
- **Why this lane matters:** AI and business stories are our best Shorts (yogurt 1,391; Nvidia spy 328) [our data]. AI angles lift non-AI channels to 6–10× their median (`craft/LESSONS.md`). Tech ads pay more (§6.6).
- **Speed rule:** AI reaction Shorts go up within 24–72 h of the source moment. Evergreen ones can wait.

### 8.5 Lane (e): Other formats (15 long, 7 Shorts)
| Format | Long | Example frame | Design |
|---|---|---|---|
| Company rise and fall | 5 | "The Decline of Nokia: What Really Happened" | notebook-doc / money-ladder looks in 16:9, archive photos, ledgers |
| Invisible systems | 3 | "How Your Money Moves When You Press Send" (we already made this in fastvid with 0 views; remake it with diagrams + a story spine, don't re-upload) | Code-made system diagrams (ArchitectureDiagram, data-flow animation), one object the viewer owns |
| Full timelines | 3 | "1,500 Years of Japan in 20 Minutes" | fastvid timeline chips, upgraded: maps, era colour grades, a picture per beat that matches the line exactly |
| Books | 2 | "Huxley vs Orwell: Who Was Right?" (dystopias, banned books, wild author lives) | explained-illustrated |
| Curiosity / essay-led | 2 | from Experimental History, Works in Progress, Quanta, Aeon essays that connect unrelated ideas | mixed |

**Kill fast:** if a format's first 2 long videos are both under 0.5× channel median at 28 days with CTR under 3%, park it (§10.3).

### 8.6 House frame (common to every lane, so the channel reads as one brand)
- **What stays the same everywhere:**
  - the series chip (top-left, small)
  - the house fonts: one bold sans for cards, one serif for single-word thumbnail text and end cards
  - one keyword colour (amber/gold) for emphasis
  - a 1-s bold cover as frame one in Shorts
  - a 3-note sound motif at chapter turns
  - placard lower thirds (name · year · source)
  - the same end-card layout
- **What changes per lane and per video:** the image world (chibi illustration, museum scan, evidence board, diagrams), the colour grade and the music bed. That is what keeps us clear of "templated" (§6.2).
- **Thumbnails:**
  - one subject filling 40–60% of the frame, eyes in the upper third
  - 0–3 words in house type
  - two complementary colours
  - tested at 168×94 px
  - real or official images where possible
- `craft/CHANNEL-STUDIES.md` proposed "Museum after dark" (near-black, gold serif word). It is **not adopted yet**. Show Suraj 3 mocks per lane in Phase 0 and adopt what he picks; until then, use the rules above.

---

## 9. Shorts strategy

- **Role:** Shorts are discovery and testing, **not the engine**. None of the fast risers in our taste grew on Shorts (`craft/CHANNEL-STUDIES.md`). Long-form converts more subscribers per view (Galloway, [via DIW](https://www.digitalinformationworld.com/2023/04/paddy-galloway-decoded-youtube-shorts.html)), and Shorts watch time doesn't count toward YPP hours (§6.1).
- **Sources:**
  - About 60% are mirrors of approved Instagram reels. The standing rule is that every approved reel also goes to YouTube Shorts.
  - About 40% are YouTube-only: AI reactions and film beats.
- **Every Short must:**
  1. stand alone, never be a trailer cut of a long video;
  2. open on the bold cover (about 1 s, voice under it), then the surprising fact;
  3. be 45–60 s for story Shorts, or up to 2.5 min for painting decodes (no claimed music at all if over 60 s);
  4. have the **Related Video** link set to the matching long video (Studio, then Content, then the Short, then Related video, [YouTube](https://support.google.com/youtube/answer/14075157));
  5. end with a 5-s verbal pointer to that long video. The long video must pay off the Short's promise in its first 5–10 s ([YouTube, Jul 2026](https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/)).
- **Formats that win in our taste** (`craft/LESSONS.md`):
  - a true experiment or mystery with a twist, on one archival image;
  - one frame, one hidden layer (a painting or film still decoded);
  - a map: "why did X never do Y";
  - an escalating countdown that promises its last item;
  - plus our proven AI-business stories (an absurd specific with a person and a number).
- **Judge Shorts by:** long-form views they send (Related Video clicks), viewed vs swiped, and subscribers gained. Not by raw views.
- **The week-8 rule:** if Shorts send under 2% of long-form views by week 8, cut to 2 a week and put the time into long videos (`plan/LONG-TERM.md` §7).

---

## 10. Metrics, kill and scale rules

### 10.1 Per-video scorecard (read at 48 h, 7 days, 28 days)
| Metric | Long target (Q1 → Q2) | Where |
|---|---|---|
| Impressions (week 1) | ≥1,000 (YouTube is testing it) | Studio, Reach |
| Browse CTR | ≥4% → ≥5% | Studio, Reach |
| Still watching at 0:30 | ≥55% → ≥60% | Studio, Engagement (key moments) |
| Average % viewed | ≥35% → ≥40% | Studio |
| Views per new subscriber | ≤140 → ≤120 | Studio |
| End-screen click rate | ≥2% after 300 views | Studio |
| Shorts: stayed to watch (vs swiped) | ≥50% | Studio |
| Shorts: long views sent | ≥2% of the long video's views | Related video report |

**Predictions:** before every upload, write a score out of 10 and a week-1 views estimate in `~/Pojects/Thinksafari/plan/PREDICTIONS.md`.
- For scale, the median long video on YouTube gets 234 views in week 1 and 70% get under 1,000, so 1,000+ in week 1 is already top 30% (vidIQ, 38.2M videos, `craft/LESSONS.md`).
- Compare the prediction with the result at 7 days and write one line on why.

### 10.2 Channel trajectory (from `plan/LONG-TERM.md`)
| Checkpoint | 1M line (target) | Floor (study-based) | Best long video |
|---|---|---|---|
| 31 Mar 2027 | 15,000 subs | 1,000 | ≥500K |
| 30 Jun 2027 | 100,000 | 10,000 | ≥2M |
| 30 Sep 2027 | 400,000 | 40,000 | ≥5M |
| 31 Dec 2027 | 1,000,000 | 100,000 | 2+ at ≥5M |

**The arithmetic:** channels like ours earn about 1 subscriber per 70–140 views, so 1M subs means about 70–140M views. That takes several 5M+ breakouts, not steady 50K videos (`craft/CHANNEL-STUDIES.md`). Report the honest line every Monday: "subs X (+Y), needed per week Z, status green, yellow or red".

### 10.3 Kill and scale rules
| Signal | Rule |
|---|---|
| **Franchise confirmed** | 2 videos in a row in one series at ≥3× channel median views (28 days) → the series gets 60–80% of the next month's slots |
| **Sequel** | Any video at ≥3× median → a sequel in the same title frame within 10 weeks. At ≥5× → plan a 4-episode run |
| **Packaging fix** | CTR under 2.5% after 1,000 impressions → run Test & Compare with 2 new thumbnails (and a title). Don't re-upload |
| **Hook fix** | 0:30 retention under 45% → the next video in that lane gets a new cold open (the dated scene, the turn by 15 s) and a stranger-panel check before voicing |
| **Lane review** | At weeks 6, 10 and 16, rank lanes by median views per video × average % viewed. The bottom lane loses 2 slots per week to the top lane, but no lane goes to zero before 6 long videos |
| **Song pilot** | Scale to 12 long only if 2 of 3 pilots have no blocking claim **and** ≥1× channel median views. Otherwise stop the lane, keep the song Shorts as IG-first, and move its slots |
| **Kill a format** | Lane (e) formats: 2 long videos both under 0.5× median with CTR under 3% → park it |
| **Never** | Raise volume while the last 4 long videos' retention is falling. Lower quality to hit cadence. Slip a date before shipping a weak video |
| **Floor check (31 Mar)** | Under 1,000 subs and no video over 100K → tell Suraj plainly, with numbers. Options: change franchise, invest (his money call), or hold |

### 10.4 Planned experiments (one variable each)
1. **Painting titles:** search template vs dark-curiosity template (alternate across 8 videos; metric: CTR and 7-day views).
2. **Length:** 10–12 min vs 15–18 min in lane (a) (metric: watch hours per impression).
3. **Voice:** r33 voice (Kokoro am_fenrir, low and calm) vs Chatterbox Voice 3 on AI stories (metric: 0:30 retention). The ElevenLabs A/B comes in Jan 2027 if Suraj buys it.
4. **Shorts:** IG mirror vs YT-native AI reaction (metric: long views sent).
5. **Thumbnails:** official still vs illustration, via Test & Compare on film videos (metric: watch-time share).

---

## 11. Weekly operating loop

| Day | What happens | Who / tool |
|---|---|---|
| Mon | Numbers: 48 h / 7 d / 28 d scorecards, trajectory line, predictions vs results, any kill or scale call | `growth-analyst` or the session; Studio in the built-in browser (read-only) |
| Mon | Pick next week's 4 long + 4 Shorts from the topic banks in the lane shares. Evidence per pick (`WHY-THIS-TOPIC.md`) | `yt-showrunner` + `yt-taste-picker` (never judge your own pick) |
| Tue–Wed | Packaging first, then research, script, fact-check, cold critic | agents in §5.1 |
| Wed–Fri | Voice and build on the Mac, one heavy job at a time; Shorts from the IG pipeline | Mac session |
| Fri–Sat | `yt-final-qc` on each video; fix; schedule through vidIQ with `publishAt`; set Related Video, end screen, playlist, subtitles (our own SRT), AI-use flag, chapters | session + built-in browser for Studio |
| Sun | Read comments for gaps (questions from 5+ commenters → topics); update `craft/LESSONS.md` with anything learned twice | session |

**Suraj's checkpoints:** he sees a one-line summary of decisions and the weekly numbers. He watches finals when he wants to; a full QC pass counts as approval to schedule. He alone verifies the account, buys tools and gives any new permission (film clips, music).

---

## 12. Risks

| Risk | Why it matters | Mitigation |
|---|---|---|
| **Templated or mass-produced flag** (inauthentic content) | Demonetization is decided for the whole channel at once (§6.2) | 4 long a week, not 14. A distinct angle and look per video, an originality log, varied lanes, a human About page |
| **The fastvid pattern repeats** (videos nobody is shown) | 15 long videos, ~12 views total [our data] | The mass-door test, packaging first, a feeder Short for every long video, no generic stock footage |
| **Copyright** (film clips, songs, lyrics) | A claim on a Short over 60 s blocks it worldwide; disputes can become strikes | The ladder in §6.4, the song rules in §6.5, Suraj's yes for any film clip |
| **YPP bar doubles on 1 Feb 2027** | No ad revenue until 8,000 hours | Long-form watch time first; the 500-sub tier as the first money milestone |
| **AI-voice backlash in comments** | Viewers punish robotic voices | Locked natural voices per lane, writing for the ear, Whisper checks for names, the ElevenLabs trial in Jan |
| **Factual errors** (AI and investigations) | Trust is the brand | Fact-check gate, confirmed vs alleged on screen, sources in the description |
| **Mac capacity** (one heavy job at a time) | Voice and renders queue up | 4 long a week leaves slack; render overnight; drafts at 540p first |
| **Taste drift under the 1M pressure** | Clickbait, conspiracy, gossip | The taste guardian's veto; Type I packaging only |
| **The 1M target vs reality** | Only a 60-person studio (Fern) did it in our taste | Two lines (target and floor), honest weekly reporting, many breakout attempts |

---

## 13. File map and sources

### 13.1 Our files
| File | What |
|---|---|
| `HANDBOOK/youtube/topic-banks/PAINTINGS-TOP50.md` | 50 paintings, demand, licences, facts (another agent's bank) |
| `HANDBOOK/youtube/topic-banks/SONGS-DEEP-MEANING.md` | 30 songs, demand, fact status, no-lyrics rules |
| `HANDBOOK/youtube/topic-banks/AI-SHORTS-SOURCES.md` | 30 AI reaction Shorts with sources and clip rules |
| `HANDBOOK/youtube/research-data/*.txt` | Raw top-10 video lists per channel, read 24 Dec 2026 |
| `HANDBOOK/templates/` | Copies of the build templates and QC agent briefs (yt-final-qc, yt-showrunner, yt-taste-picker, fact-checker) |
| `~/Pojects/Thinksafari/craft/` | 00-MACHINE (gates), 01-story, 02-visuals, 03-sound, 04-attention, 05/06 teardowns, CHANNEL-STUDIES, LESSONS |
| `~/Pojects/Thinksafari/plan/` | SURAJ-INTENT (his direction), LONG-TERM (12-month plan, gates), SEASONALITY + EVENT-CALENDAR (pegs), PREDICTIONS, analytics/ |
| `~/Pojects/Thinksafari/whatif/` | fastvid videos, calendar.json (upload log), FEEDBACK-LESSONS.md (Suraj's title and cover picks), analytics snapshots |
| `~/Pojects/Thinksafari/dune/SPRINT-PLAN.md` | The Dune run plan |
| `~/Projects/ai-signal/series/ig-studio/templates/INDEX.md` | All reel templates with build times |

### 13.2 Key outside sources (also linked inline)
- YouTube policy and help pages:
  - [YPP overview](https://support.google.com/youtube/answer/72851) · [YPP 2027 changes](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)
  - [Monetization / inauthentic content](https://support.google.com/youtube/answer/1311392) · [AI disclosure](https://support.google.com/youtube/answer/14328491) · [AI labels, May 2026](https://blog.youtube/news-and-events/improving-ai-labels-viewers-creators/)
  - [Fair use](https://support.google.com/youtube/answer/9783148) · [Content ID claims](https://support.google.com/youtube/answer/6013276) · [Shorts music](https://support.google.com/youtube/answer/13053317)
  - [Test & Compare](https://support.google.com/youtube/answer/16391400) · [Series playlists](https://support.google.com/youtube/answer/6084043) · [Related video for Shorts](https://support.google.com/youtube/answer/14075157) · [Audience retention](https://support.google.com/youtube/answer/9314415)
- Industry data:
  - [AIR RPM study 2026](https://air.io/en/air-data-findings/which-youtube-niche-makes-the-most-money-in-2026-ranked-by-real-rpm-and-cpm) · [AIR Shorts vs long, 18k channels](https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels)
  - [vidIQ upload frequency, 10.2M channels](https://vidiq.com/research/youtube-upload-frequency-study/) · [CreatorDB sponsorship thresholds](https://creatordb.app/blog/where-youtube-sponsorship-begins/)
  - [Little Dot video length](https://tubefilter.com/2026/02/12/little-dot-youtube-video-length-whitepaper-viewer-habits-2026)
- Craft:
  - [Johnny Harris on writing](https://sozai.app/transcript/johnny-harris-writing-youtube-videos/) · [Paddy Galloway's rules](https://www.colinandsamir.com/resources/the-new-rules-of-youtube-from-paddy-galloway)
  - [Veritasium, Clickbait is Unreasonably Effective](https://www.youtube.com/watch?v=k3ZqB07QLnU) · [MrBeast production memo (leaked)](https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/)
  - [Todd Beaupré, Creator Insider 2026](https://ppc.land/subscribers-skip-90-of-uploads-in-their-feed-youtube-director-says/) · [Great Art Explained profile](https://www.seen.art/blog/the-accidental-art-educator-how-great-art-explained-james-payne-became-youtubes-most-beloved-art-teacher) · [Kurzgesagt process](https://kurzgesagt.org/youtube/)
- Music and copyright cases:
  - [Rick Beato vs UMG](https://savingcountrymusic.com/rick-beato-is-right-to-rant-about-music-copyright-strikes) · [Adam Neely / Berklee](https://www.berklee.edu/news/fair-play-asserting-fair-use-age-content-id) · [TorrentFreak on music education](https://torrentfreak.com/youtubes-copyright-mess-is-stifling-music-education-190403/)
  - [Hosseinzadeh v. Klein](https://www.copyright.gov/fair-use/summaries/hosseinzadeh-klein-sdny2017.pdf) · [India fair dealing](https://www.barandbench.com/columns/youtubers-in-peril-why-indias-fair-use-laws-need-urgent-clarification)

*End of strategy. Update the "Where we stand" numbers (§2) and the lane shares (§7.2) after every week-6/10/16 review, and note the date at the top.*

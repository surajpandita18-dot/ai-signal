# @thinksafari content: review and scoring sheet

Everything made for Instagram (and LinkedIn) from 26 Nov to 7 Dec 2026, in one place, so it can be reviewed, scored and then scheduled.

- **Part A** (below): reels R1-R5 and carousels E01-E07, made in session `fervent-mccarthy`.
- **Part B** (end of file): content from 6 other sessions, merged into this same branch.
Nothing here is posted yet. Nothing here changes the website or the email product: all files live under `learning/`.

## How to review (for the next Claude session)

1. Open each piece (paths below). Reels: watch the MP4 and look at the cover. Carousels: look at all 10 PNGs in order.
2. Score each piece on the carousel-studio levers (total 100). Below 75 = rework or drop.

| Lever | Weight | Question |
|---|---|---|
| Shock gap | 20 | Out of 100 viewers, how many have NOT heard this? |
| Story arc | 20 | Protagonist, stakes, a turn? |
| Shareable last line | 15 | One line someone would DM to a friend? |
| Visual potential | 15 | Striking, specific visual (not stock, not AI art)? |
| Audience fit | 10 | AI + life + curiosity for Indian 22-35 urban viewers? |
| Save value | 10 | Worth coming back to? |
| Verifiability | 10 | Every number traced to a named source? |

3. Also check: typos, any text cut off or overlapping, one red element per slide, source lines readable on a phone.
4. Fill in the **Score / Verdict** column below (Post / Fix / Drop) and pick the posting order. Post at most one piece a day.

## Inventory

### Reels (`learning/vox-collage-reel/output/`)

| # | Title | Video | Cover | Length | Score | Verdict |
|---|---|---|---|---|---|---|
| R1 | Why AI hallucinates | `hallucination-reel.mp4` | `cover.jpg` | 27s | | |
| R2 | Why AI gives a different answer every time | `different-answers-reel.mp4` | `different-answers-cover.jpg` | 32.5s | | |
| R3 | The Experience Machine (philosophy + AI) | `experience-machine-reel.mp4` | `experience-machine-cover.jpg` | 45s | | |
| R4 | The Spotlight Effect (psychology + AI tie-in) | `spotlight-effect-reel.mp4` | `spotlight-effect-cover.jpg` | 55.5s | | |
| R5 | Guess Who · 01 (Fei-Fei Li, answer in pinned comment) | `guess-who-01-reel.mp4` | `guess-who-01-cover.jpg` | 77.5s | | |

Source files for each reel are in `learning/vox-collage-reel/reels/<name>/` (R1 at the folder root). How they are made: `learning/vox-collage-reel/README.md`.

### Carousels, "Essay" design (`learning/thinksafari-carousels/`)

| # | Title | Folder | Score | Verdict |
|---|---|---|---|---|
| E01 | Your scroll is cheap (Meta revenue per user) | `01-your-scroll-is-cheap/` | | |
| E02 | Your CV gets 7 seconds | `02-your-cv-gets-7-seconds/` | | |
| E03 | Socrates hated writing (AI + philosophy) | `03-socrates-hated-writing/` | | |
| E04 | Dostoevsky faced a firing squad (books + life) | `04-dostoevsky-firing-squad/` | | |
| E05 | A 99% test says you're sick (Bayes, made easy) | `05-the-99-percent-test/` | | |
| E06 | AI can do maths with words (word embeddings) | `06-ai-maths-with-words/` | | |
| E07 | Dr. Seuss and the 50-word bet (books) | `07-green-eggs-50-words/` | | |

Design system: `learning/thinksafari-carousels/README.md`.

## Known caveats to check before posting

- **R5 Guess Who:** the answer (Fei-Fei Li) goes in a pinned comment the next day, not in the video.
- **E01:** Meta stopped reporting revenue per user by region after Q4 2023, so the numbers are from that quarter. India's own figure was never published (it sits inside Asia-Pacific). Slide says so.
- **E02:** the 7.4-second figure is a vendor study (Ladders, 2018). The "75% rejected by bots" myth slide relies on Enhancv (2025), also a vendor.
- **E03:** the MIT study is small and was a preprint (not peer-reviewed). The bust is an illustration, labelled, not Socrates.
- **E04:** the letter quote varies by translation (slide says "English translation"). The Idiot scene is paraphrased (slide says so). Roulette claim checked: he gambled in Wiesbaden, Baden-Baden and Homburg from 1863 to 1871.
- **E05:** health topic. Numbers are a worked example, labelled as such, with "doctors order a second test".
- **E06:** the 2020 study shows the "king − man + woman = queen" demo excluded input words. Slide words it carefully ("often").
- **E07:** "Cerf never paid" is Seuss's own account, not independently verified. Slide says so.
- **Captions for R1-R4** were not saved. Write them during review.

## Captions and first comments (ready to paste)

### R5 · Guess Who · 01
> She ran a dry cleaner's counter every weekend. Then she gave AI its eyes.
>
> Arrived in the US at 15, barely speaking English. Restaurant shifts after school. A physics scholarship, and weekends running her parents' shop.
>
> Then one obsession: how do children learn to see? Her answer wasn't a smarter algorithm. It was more data. Millions of images, labelled by strangers around the world, a few cents at a time.
>
> Grants rejected. A poster in a corner. In 2012 it all paid off.
>
> Who is she? 👇 Answer in the pinned comment tomorrow.
>
> Send this to someone doing unglamorous work right now.
>
> Source: ILSVRC 2012 results.
>
> #guesswho #aihistory #computervision #artificialintelligence #storytelling #storiesyouneverheard #thinksafari

### E01 · Your scroll is cheap
> Your scroll is cheap. To Meta, at least.
>
> In one quarter, Facebook earned $68.44 from a single user in the US & Canada, and $5.52 from a user in Asia-Pacific. The same app and the same scroll, at 12 times the price.
>
> Why? Advertisers don't pay for your attention. They pay for what you might buy.
>
> Honest bit: Meta never published India's own number. India sits inside the Asia-Pacific average with Japan and Australia, so the real figure is probably lower.
>
> What's an hour of your scroll worth to you? 👇
>
> Send this to the friend who's on reels at 2am.
>
> Source: Meta, Facebook revenue per user by region, Q4 2023 (the last quarter it was reported).
>
> #meta #attentioneconomy #socialmedia #digitalindia #tech #storiesyouneverheard #thinksafari

First comment: "Guess: how much do you think you're worth to Meta in a year? 👇"

### E02 · Your CV gets 7 seconds
> Your CV gets 7 seconds. You spent 7 days on it.
>
> In 2018, a job site tracked recruiters' eyes as they screened CVs. The average first look was 7.4 seconds. Their eyes went to your name, your current title and company, and the bold headings. The rest got a skim.
>
> And the line you've heard everywhere, "75% of CVs are rejected by bots"? Nobody can find the study behind it. It traces back to a company that sold CV fixes.
>
> So the top third of your CV is your CV.
>
> What's on the top line of yours right now? 👇
>
> Send this to the friend who's applying everywhere. Save it for your next update.
>
> Sources: Ladders eye-tracking study (2018); Enhancv recruiter survey (2025).
>
> #resume #jobsearch #careertips #hiring #india #storiesyouneverheard #thinksafari

First comment: "Fresher or experienced? Reply in one word and I'll make the next one for you 👇"

### E03 · Socrates hated writing
> Socrates hated writing. We only know because someone wrote it down.
>
> Around 370 BC, Plato recorded Socrates warning that writing would "create forgetfulness" and make people "appear to be omniscient" while knowing nothing.
>
> In 2025, MIT researchers had people write essays with ChatGPT, with Google, or with nothing. 83% of the ChatGPT group couldn't quote a single line from the essay they had just written. (Small study, not yet peer-reviewed.)
>
> Socrates was half right. Writing didn't end thinking; it changed what we kept in our heads. AI will too. The question is what you hand over.
>
> What's one thing you've stopped doing yourself since ChatGPT? 👇
>
> Send this to the friend who asks ChatGPT everything.
>
> Sources: Plato, *Phaedrus* (Jowett translation); Kosmyna et al., "Your Brain on ChatGPT" (MIT Media Lab, 2025).
>
> #philosophy #socrates #chatgpt #ai #criticalthinking #storiesyouneverheard #thinksafari

First comment: "Socrates or ChatGPT: whose side are you on? 👇"

### E04 · Dostoevsky faced a firing squad
> Dostoevsky faced a firing squad. Then he wrote about the minutes he wasted.
>
> 22 December 1849, St Petersburg. He was 28, sentenced to death for joining a banned reading circle. The first three prisoners were tied to the posts. He was in the next group.
>
> Then a messenger galloped in. The Tsar's "pardon" had been planned all along. The fear itself was the punishment.
>
> That same day he wrote to his brother: "Life is a gift… each minute might have been an age of happiness."
>
> Years later he gave that morning to a character in The Idiot: a man who swears he'll never waste a minute if he lives. He doesn't keep the promise. Neither did Dostoevsky, who lost his money at German roulette tables in the 1860s.
>
> Maybe the lesson isn't "live like you're dying." It's that one near-death moment won't change how you live. Small daily choices will.
>
> What's the one thing you keep pushing to "someday"? 👇
> Send this to the friend who'll "start from Monday."
>
> Sources: Dostoevsky's letter to Mikhail Dostoevsky, 22 Dec 1849; The Idiot, Part I, Ch. 5.
>
> #dostoevsky #russianliterature #booktok #philosophy #lifelessons #bookstagram #storiesyouneverheard #thinksafari

First comment: "Ek word mein batao: tum kis cheez ko 'someday' par taal rahe ho?"

### E05 · The 99% test
> A 99% accurate test says you're sick. You're probably fine.
>
> A rare disease affects 1 in 1,000 people. The test is right 99% of the time. You test positive. Your gut says 99% doomed. The real answer is about 9%.
>
> Why? Imagine 10,000 people. 10 are sick. But 1% of the 9,990 healthy people also get a false alarm, which is about 100 people. So of 110 positives, only 10 are really sick.
>
> This is Bayes' theorem, from an 18th-century minister who never published it. Today your spam filter uses the same idea.
>
> Example numbers, rounded. Real tests differ, and that's why doctors confirm with a second test.
>
> What do you overthink the most? 👇 Send this to your most dramatic friend.
>
> #bayestheorem #mathsmadeeasy #probability #ai #learnoninstagram #overthinking #storiesyouneverheard #thinksafari

First comment: "Ek word mein: sabse zyada overthink kis cheez par karte ho?"

### E06 · AI can do maths with words
> AI can do maths with words. King − Man + Woman = Queen.
>
> Computers only understand numbers, so every word gets an address, like a pin on a map. Words used in similar sentences end up close together. Then directions start to mean something: the walk from "man" to "woman" is the same walk as "king" to "queen".
>
> Honest bit: the famous demo was a little rigged. More in slide 8.
>
> AI doesn't know what a queen is. It knows who "queen" hangs out with. Kind of like us.
>
> Which word would you put next to "Monday"? 👇
>
> Sources: Mikolov et al., Google (2013); Nissim, van Noord & van der Goot, Computational Linguistics (2020); J.R. Firth (1957).
>
> #ai #machinelearning #chatgpt #mathsmadeeasy #learnoninstagram #techexplained #storiesyouneverheard #thinksafari

### E07 · Dr. Seuss and the 50-word bet
> Dr. Seuss was dared to write a whole book with only 50 words. The bet was $50.
>
> His publisher didn't think it could be done. Seuss wrote Green Eggs and Ham: 50 words, only one longer than one syllable ("anywhere"). It became a classic.
>
> Did he ever get his $50? Seuss said no.
>
> The limit didn't kill the book. The limit was the book.
>
> What's your "50 words": the limit you keep blaming? 👇 Send this to the friend waiting for perfect conditions.
>
> #drseuss #books #bookstagram #creativity #writingtips #lifelessons #storiesyouneverheard #thinksafari

## Music notes (pick in Instagram's in-app library)

- AI / maths pieces (E05, E06, R1, R2): light ambient or minimal pulse; playful piano for E05.
- Story / philosophy (E03, E04, R3, R5): soft solo piano or strings, slow build.
- E07: playful ukulele or piano.

---

# Part B: content from other sessions (merged into this branch)

These were on separate `claude/*` branches. They are now all in this branch, so one fetch gets everything. Each folder has its own notes, captions and sources. Score them with the same sheet above.

| Session branch | Last change | What | Where |
|---|---|---|---|
| `bold-pascal-s2a3hg` | 4 Dec | ~20 carousel decks + carousel system (playbook, registry, attention-agent, topic scores). Some decks have cover/reel MP4s. | `carousels/` (see `carousels/REGISTRY.md` for one row per deck: facts, photos, closer) |
| `dune-thinking-machines` (inside bold-pascal) | 3 Dec | Reel script, fact-check, voice work (Dune / thinking machines) | `reels/dune-thinking-machines/` |
| `ai-data-heist-doc` | 2 Dec | AI Data Heist video: script, voice plan, scorecard, YouTube thumbnails and description | `reels/ai-data-heist/`, `video-scoring.md` |
| `magical-maxwell-e2w5ib` | 1 Dec | **LinkedIn** posts for December: briefs, PDFs, calendar, tracker. **Already scheduled in Metricool (11:00 IST)**, don't schedule again. | `thinksafari/` (`content-tracker.csv`, `calendar-dec-2026.md`) |
| `elegant-cori-xrwq2j` | 29 Nov | Tales of Kashmir Ep 01 (Lal Ded) reel, blueprint reel template, storytelling rulebook | `reels/tales-of-kashmir/`, `reels/blueprint/`, `reels/STORYTELLING.md` |
| `drive-carousel-cafe-format-lwk89i` | 28 Nov | Content studio: Last 24 Hours in AI, doodle explainers (AI rabbit holes), AI Andar Se ep 02, Stories You Never Heard ep 01 (The Turk) | `content-studio/` |
| `sharp-allen-xju7if` | 27 Nov | Beyond Intelligence Ep 001 (AlphaGo) video edit + cover; Last 24 Hours in AI day 03 carousel + story; profile grid audit; editorial design bible | `beyond-intelligence-ep001/`, `carousels/last-24-hours-in-ai-day-03*`, `carousels/PROFILE_*.png` |

## Overlaps found during the merge (decide before scheduling)

- **E06 "AI can do maths with words"** repeats `carousels/ai-words-part2` (king − man + woman ≈ queen, Mikolov 2013). `ai-class12-maths` also ends with "Follow, next: king − man + woman = ?". Post only one of these, or give E06 a different angle (E06's unique part is the "rigged demo" honest twist, Nissim et al. 2020).
- **E03 "Socrates hated writing"** uses the MIT "83% couldn't quote their essay" stat, which is also in `carousels/ai-user-types`. Fine to keep both, but don't post them in the same week.
- **R5 Guess Who (Fei-Fei Li / ImageNet)** and `carousels/ai-metro-map` both use the AlexNet 15.3% vs 26.2% result. Space them apart.
- **Karpathy** is the hero of three decks (see "Cross-deck repeats" in `carousels/REGISTRY.md`).

## Note on the merge

- `CLAUDE.md` gained an "Instagram reels (@thinksafari)" section and `tsconfig.json` now excludes `reels/` (both from `elegant-cori`). These keep reel code out of the Next.js build. Nothing else outside content folders changed.
- The original branches are untouched.

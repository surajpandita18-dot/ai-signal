# Taste playbook: the "taste director" (Suraj, 13 Dec 2026)

Every reel task reads this file before starting and runs the 3 checkpoints below while it builds. The goal is reels people genuinely like: they stop, watch to the end, share, save and follow. It is the single place where everything we learn is collected.

## What we know (read these too)
- `retention.md`: attention-span rules, targets, minimum sample.
- `design-lessons.md`: what top reels do visually (one hero object, contrast in frame 0, headline per sentence with an accent word, grey = wrong / colour = right, show don't tell, source card, chapter labels).
- `findings-*.md`: which themes and topics work (the newest file wins).
- `experiments.md`: constants and the active experiment.
- `log.md`: our own numbers.
- `../story-reels/topics.md` "Mix and formats": the content mix.
- The **Taste notes** at the bottom of this file: the newest lessons, which beat older rules.

## Suraj's taste (from his own words)
- Mostly AI. The rest is philosophy, psychology, an interesting true fact, a great quote, or an idea from a good essay, book or Substack.
- Always tied to a relatable everyday situation in the first line (exam results, office, family functions, rent, relationships, phone habits).
- Calm, honest, smart-friend voice. No hype, no fear, no hustle, no clickbait the reel doesn't pay off.
- Premium, made-with-care look. It must never look cheap or like AI slop. No photoreal fakes of real people.
- Every fact has a named source and year; contested research is called contested.
- Cheat sheet and GUIDE only on AI reels where they genuinely help.
- References he likes: @polymaths.unite storytelling (mimetic desire), the @rowancheung news format, and the clipcat "animation looks cheap" design (see design-lessons.md).

## The 3 checkpoints (score each line 1–5; every line needs 4+)
**T1: script and scene plan (before generating voice or art)**
1. The first line is a situation the viewer has lived, and the header text, first picture and first line say the same thing.
2. It would make an Indian 22–30 viewer stop within 1 second.
3. Every line earns its place, and the length fits the format (retention.md).
4. There is one hero character or object, and each scene shows the idea rather than just illustrating the words.
5. The re-hook at about 40% is fresh, and the ending loops back to the start with a "you" question.
6. Facts are sourced, and nothing here would fit the last 4 reels unchanged.
7. Suraj would post this under his name.

**T2: stills and contact sheet (before the full render)**
1. Frame 0 shows a face with emotion, motion or a contrast. It is never black or static.
2. The headline changes with each sentence and has one accent word; it is readable at phone size.
3. There is a visual change every 2–3 s (AI) or 3–5 s (life), and no slop (hands, faces, letters).
4. Captions never cover faces; nothing important sits in the bottom 300 px.
5. The cover reads in 3 words as a thumbnail and fits the grid.

**T3: final (before scheduling)**
1. The full contact sheet at 1 frame every 2 s has no dead stretch.
2. Sound: the voice is clear, music sits under it, and sound effects land on meaning.
3. The caption has its first line as a hook, the sources and the right CTA.

**If any line is under 4:** revise and re-score, at most 2 rounds. If it's still under 4, don't schedule; write what failed in the summary. Save the scores in `review/meta.json` as `taste: {T1:[…], T2:[…], T3:[…]}`.

## How this file learns
- Suraj sends a reference reel or feedback: study it, add a dated note below, and add design lessons to design-lessons.md.
- Mondays: the director adds what the numbers taught (only patterns seen in 3+ reels).
- A reel task discovers something (a style that failed or a trick that worked): add a one-line note.
- Notes are short, dated and say where they came from. When a note replaces an older rule, edit the rule above and say so in the note.

## Taste notes (newest first)
- 2026-12-20 (social-comparison reel): Chatterbox mangles Hindi honorifics ("Sharma ji's" heard as "Shama Jisun"); spell it "Sharma-jee's" for the voice, generate a few seeds and keep the take Whisper transcribes cleanly without a prompt. Also: a closing "you" question + Follow line easily holds one scene 9-10 s; cut back to scene 1 on the Follow line instead (breaks the hold and makes the loop visible).
- 2026-12-19 (director, first daily run): no scheduled reel so far has a `reels/<slug>/review/` hand-in (contact.jpg, cover.jpg, caption.txt, meta.json); the Spotlight effect reel (20 Dec 21:00) is also missing its source in the repo. Without it the director can score only the caption, so hook, art and retention go unchecked. Every lane task: commit the review/ folder in the same push as the scheduling (story-reels/README.md "Director hand-in").
- 2026-12-17 (Suraj: "isse mast reel bnaye the"): the r13 remake playbook (reels/growth/r13-playbook.md, made on the Mac) is a model for any reel. What transfers to the cloud reels:
  - Hook in frames 0–1 sits in the upper-middle third, big (about 100 px, weight 900) and names a person or product Indian viewers know (ChatGPT beats an unknown face).
  - Stakes inside 5 s. Name tags sit on dark plates so they stay readable on bright frames. Explain jargon on screen in 4 words.
  - No dead B-roll after the twist: put a question on screen. Show the payoff event, don't just say it.
  - Never more than 3 full-frame brightness swings a second. End on black, keep the logo card short so the loop works. Keep text left of x 888 (IG buttons).
  - Caption first line = story hook + a send request ("Send this to the friend who..."). Never a real face under "liar" or similar.
  - Plan once, get one combined judge pass (all levers >= 8), then build; a cold viewer-panel pass on the final finds drop points the maker misses.
- 2026-12-14 (Suraj): research wide, not limited. Read publications and Substacks/newsletters (list: reels/growth/sources.md) for ideas and angles; numbers still trace to the primary source with name + year; credit opinions by name.
- 2026-12-14 (Suraj): LinkedIn week = variety. Never 14 posts on one theme; max 1 series post a day, the other slot a different topic. Pick topics people like AND that matter (careers, everyday AI behaviour, India), not only engineering depth. Every post gets one clean stat card.
- 2026-12-14 (Suraj): be chill. No post (LinkedIn or Instagram) announces or promises what comes next, because plans change: no "Tonight:", "Next:", "Part 2 next", "1/14" counters, "two posts a day" or "this week's series". Each post stands on its own.
- 2026-12-14 (Suraj): when a reel is cross-posted to LinkedIn, never write "my Instagram channel" or pitch it in the post. Keep the post about the idea, and push the channel only subtly in the first comment ("I post short explainers like this on Instagram too: @thinksafari").
- 2026-12-13 (clipcat reference, Suraj): one hero object + the compressed headline per sentence makes explainers feel premium; adopt it for explainers and story reels.
- 2026-12-13 (ML explainer Insights): a black title frame 0 + 2:55 length lost about 80% of viewers in 2 s. Never again.
- 2026-12-13 (research): a concept name on its own doesn't pull; the same idea told as a story does (mimetic desire: 0/30 on YouTube search, 52K likes as a story reel on Instagram).

# @thinksafari feedback log

Rules:
1. The attention loop runs on **every** carousel, before Suraj sees it and again before it is posted. No exceptions.
2. Anything the loop missed and Suraj caught goes in this file **before the next task**, written as a check. Anything Insights proved wrong at 48h goes here too.
3. `attention-agent` reads this file first and runs every check below on every carousel. If a mistake logged here comes back, that's worse than the original: make the check stricter, don't just fix it once.

Format: `- [date · who caught it · carousel] check to run → what went wrong`

## Design
- [Dec 2026 · Suraj · mental models] Does every slide look different, and does the design fit this story? → One template repeated 7 times made it a "field guide" Suraj disliked.
- [Dec 2026 · Suraj · Erdős, technical bookshelf] Is there one bold concept (chalkboard, code editor, trading cards) that carries the whole deck? → These two decks were liked; keep improving on them.
- [Dec 2026 · Suraj] Are real, free-licence photos used wherever a real person, place or thing exists, and credited? Are illustrations labelled? → Suraj: real photos land better.
- [Dec 2026 · agent · mental models] Does the visual fill ≥60% of the slide? Are illustrations small or stock-like? → Small clip-art lost attention.

## Text & readability
- [Dec 2026 · agent · mental models] Is every slide ≤30 words? Is all body text ≥24px, and are labels or footers ≥22px? → About 85 words a slide and 17px sources.
- [Dec 2026 · agent · AI user cards] Does any one-word widow ("it.") sit alone on a line in a headline or key line? → Looks unfinished.

## Story & attention
- [Dec 2026 · agent · mental models] Does the cover withhold the answers (curiosity gap)? → The cover listed all 7 answers.
- [Dec 2026 · agent · mental models] Is the best surprise early (by slide 3–5), on its own plot-twist slide? → The −19% surprise was buried on slide 5 in a repeated layout.
- [Dec 2026 · agent · AI user cards] Is slide 2 strong enough to work as a cover (art + a number, never a rules or text-only slide)? → A "how to play" slide lost 22% of viewers.
- [Dec 2026 · agent · AI user cards] Is "you" in the big cover headline, not the small kicker? Does the cover say why to trust it ("6 real studies")?
- [Dec 2026 · agent · AI user cards] Do the numbers add up across slides ("7 cards" vs "score out of 6")?

## Closer
- [Dec 2026 · Suraj] Does the last slide have Save / Share / Follow plus a witty line that ties back to the content? → Asked for on every carousel.
- [Dec 2026 · agent · mental models] Is there any "swipe →" left on the last slide? → Leftover arrow.
- [Dec 2026 · agent · AI user cards] Does the closer give a specific reason to share ("compare scores with your team") and a real next-in-series promise?

## Facts & trust
- [Dec 2026 · self · technical bookshelf] Does every number have a named source + year? Are there any unsourced claims ("80% maths", "interviewers have read it")? → Cut before shipping.
- [Dec 2026 · agent · AI user cards] Is the verb exact? → "filed 6 cases" should have been "cited 6 fake cases" (Mata v. Avianca).
- [Dec 2026 · agent · AI user cards] Is the hero number a finding, not a sample size? Does the stat describe what the study actually measured? → "181 recruiters" was the sample, not the result.
- [Dec 2026 · self] Are small or not-peer-reviewed studies labelled (preprint, working paper, n=)?
- [Dec 2026 · agent · AI user cards] Are there any made-up quasi-stats in badges ("VERY COMMON", "RISING FAST")? → Removed.
- [Dec 2026 · self · technical bookshelf] Do code snippets on slides actually run? → `raise "str"` is invalid Python.

## Rendering (check the contact sheet AND each slide at full size)
- [Dec 2026 · self · metro map] Does any line, shape or route cross a text card?
- [Dec 2026 · agent · AI user cards] Is SVG art clipped at the top or bottom of its frame (`preserveAspectRatio slice` crops)? → "Z" and "10x!!" were cut off.
- [Dec 2026 · self · AI user cards] Does any long title collide with a badge or pill? → "The Applause Addict" ran into "HABIT 5/6".
- [Dec 2026 · self · mental models] Did the full build actually finish without errors before showing it?

## Insights (48h) — prediction vs reality
_Log here after each post: reach, sends/reach, saves/reach, follows, drop slide, and where the agent's prediction was wrong._

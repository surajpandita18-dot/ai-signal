# @thinksafari attention loop

One loop, run for every carousel. Each step names the behavioural principle it uses.

```
1 PICK  → 2 HOOK → 3 PULL → 4 KEEP → 5 SAVE → 6 SHARE → 7 FOLLOW → 8 GATE → 9 POST → 10 LEARN ─┐
  ↑                                                                                         │
  └─────────────────────────── lever weights updated from real Insights ─────────────────────┘
```

## The levers (what makes a thumb stop, swipe, save, share, follow)

| Stage | Lever | What it means on a slide | Source |
|---|---|---|---|
| Stop | **Curiosity gap** | Cover gives a surprising fact and withholds the explanation. | Loewenstein, "The Psychology of Curiosity", 1994 |
| Stop | **Pattern interrupt / isolation effect** | Cover looks unlike everything else in the feed (one odd visual, not a wall of text). | Von Restorff, 1933 |
| Stop | **Self-reference** | "You" and identity on the cover ("Which AI user are you?"). We remember and care about what is about us. | Rogers, Kuiper & Kirker, 1977 |
| Swipe | **Open loops (Zeigarnik)** | Every slide ends unfinished: a question, "but…", a number still to come. Never list all answers on the cover. | Zeigarnik, 1927 |
| Swipe | **Endowed progress** | Visible progress (3/10, a filled bar, "4 left") makes people finish. | Nunes & Drèze, 2006 |
| Keep | **Cognitive ease** | ≤30 words a slide, one idea, one big visual. Hard-to-read = less trusted and skipped. | Alter & Oppenheimer, 2009 (fluency) |
| Keep | **Rhythm** | Change layout every slide; one "plot twist" slide in a different colour. | Attention-agent finding, Dec 2026 |
| Save | **Practical value** | Lists, checklists, prompts, free links, numbers worth quoting later. | Berger, *Contagious* (STEPPS), 2013 |
| Save | **IKEA effect** | Give them something to fill in or tick (a checklist, "your score: _/7"). Things we work on feel more valuable. | Norton, Mochon & Ariely, 2012 |
| Share | **Social currency** | Sharing makes the sender look smart, early or funny. | Berger, 2013 |
| Share | **Identity / tag-a-friend** | "This is so you": personas, quizzes, "send to the friend who…" naming a specific person. | Berger, 2013 |
| Share | **High-arousal positive emotion** | Awe and amusement get shared more than low-arousal content. We use awe and humour, not anger. | Berger & Milkman, "What Makes Online Content Viral?", 2012 |
| Follow | **Reciprocity** | Give real value first; the ask comes last and is small. | Cialdini, *Influence*, 1984 |
| Follow | **Peak-end rule** | People judge the whole post by its best moment and its end: a witty closer. | Kahneman et al., 1993 |
| Follow | **Series + mere exposure** | Recognisable series ("Part 2 next Saturday") gives a reason to follow, not just like. | Zajonc, 1968 |
| Comment | **Commitment** | Low-effort reply ("drop the number") — people then stay consistent with it. | Cialdini, 1984 |

Instagram itself: sends per reach is the key signal for reaching non-followers; carousels can resurface showing slide 2, so slide 2 must also work as a cover (Adam Mosseri, public statements).

## What we never use
Fake urgency, fake numbers, rage-bait, fear, or "you're falling behind". They lift one post and cost trust and follows, and they break the voice rule (calm confidence, no FOMO).

## The 10 steps
1. **Pick.** Score the topic: shock gap 15 · practical value (save) 20 · identity/share 20 · visual potential 15 · series potential (follow) 10 · audience fit 10 · verifiability 10. Below 75: don't make it.
2. **Hook.** Cover = one surprising fact or a "you" question + one striking visual. Under 12 words. No list of answers.
3. **Pull.** Every slide ends open. Slide 2 also works as a cover.
4. **Keep.** ≤30 words (exempt: the screenshot slide, credit lines, and the closer up to 45), one idea, visual ≥50% of the slide (full-bleed art OK), layout changes every slide, one plot-twist slide.
5. **Save.** At least one screenshot slide (cheat sheet, checklist, prompts, links) and something to tick or score.
6. **Share.** One identity hook ("tag the friend who's #3") and one moment of humour or awe.
7. **Follow.** Witty closer that ties back to the content; one specific ask; say what's next in the series.
8. **Gate.** Every carousel, every time. Run `attention-agent`; it reads `FEEDBACK.md` first. Ship only when every FEEDBACK.md check passes and Stop ≥8, Save ≥7, Share ≥7, no slide losing >20%. Fix and re-run until SHIP. Re-run once more on the final files just before posting.
9. **Post.** First comment = one-word question. Reply to every comment in hour one. Story with poll sticker.
10. **Learn.** Anything Suraj catches that the loop missed goes into `FEEDBACK.md` as a check before the next task, along with the agent's `NEW CHECKS`. At 48 h log reach, sends/reach, saves/reach, follows, drop slide. Compare with the agent's prediction. Raise the weight of the lever the best post leaned on, and log the agent's misses in `FEEDBACK.md`.

**Geometry gate (before every review):** mark art containers with `data-art`, then run `node carousels/tools/measure.cjs <slides dir> <n>`. It must print ALL PASS (text inside x 72–1008, no clipped SVG, visual ≥50% per slide) before the attention agent sees the deck.

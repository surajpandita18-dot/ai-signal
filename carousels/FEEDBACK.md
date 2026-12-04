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
- [Dec 2026 · agent · mental models] Does the visual fill ≥50% of the slide (ruling Dec 2026)? Are illustrations small or stock-like? → Small clip-art lost attention.

- [Dec 2026 · Suraj] Photo sources, in this order:
  - **AI or tech story:** Unsplash, Pexels
  - **Historical event or person:** Wikimedia Commons
  - **Science or space:** NASA Image Library
  - **Psychology or human behaviour:** Unsplash
  - **Anything else:** Openverse (searches CC images, incl. Flickr)

  Search for the actual person, event, experiment or object in the story, never a generic image ("documentary, not stock deck"). Check each image's licence, and credit it on the slide.
- [Dec 2026 · Suraj] If a photo isn't on those sites, a general web image may only be used when its licence allows reuse: CC, public domain, or an official press/media kit that permits editorial use. Credit the source. Otherwise use a labelled illustration. Never a copyrighted photo without permission.
- [Dec 2026 · agent · free AI university v3] Is a real photo big enough to register on a phone (≥180px), not just an avatar?
- [Dec 2026 · agent · free AI university v3] For each real person, log which photo sources were searched, in Suraj's order (including secondary people), in NOTES.md, so "not available" can be verified.
- [Dec 2026 · agent · free AI university v5] Measure visual %: art bounding box ÷ 1,458,000 px² (50% ≈ 729k px², e.g. 1080×675 full-bleed). Background colour alone doesn't count. Report % per slide.
- [Dec 2026 · agent · free AI university v5] When a fix trades off with another check, re-check both. → Pulling s5 files inside the margins dropped visual 36%→31% though full-bleed was allowed.
- [Dec 2026 · agent · free AI university v5] When content leaves a sized block, re-balance the blocks. Unequal heights with no label imply unsourced proportions.
## Text & readability
- [Dec 2026 · agent · mental models] Is every slide ≤30 words? Is all body text ≥24px, and are labels or footers ≥22px? → About 85 words a slide and 17px sources.
- [Dec 2026 · agent · AI user cards] Does any one-word widow ("it.") sit alone on a line in a headline or key line? → Looks unfinished.

- [Dec 2026 · agent · free AI university v2] Do hyphenated compounds in headlines ("70-billion-parameter") break across lines? Use non-breaking hyphens (\u2011) or nowrap. text-wrap:balance doesn't catch these.
- [Dec 2026 · agent · free AI university v2] Does a "skip this" line for non-technical readers point them forward ("skip to your checklist →") rather than out?
- [Dec 2026 · agent · free AI university v3 · REPEAT of "17px sources"] Photo credits and licence lines are footers too: ≥22px on every slide. → A 16px Karpathy credit came back.
- [Dec 2026 · agent · free AI university v3] Count words the same way every round: all visible text except the running header, page number and text inside the art. Report the count per slide.
- [Dec 2026 · agent · free AI university v3] Is any label repeated on the same slide ("SEMESTER 3 OF 7" kicker + "3/7" stamp)? When trimming, cut duplicates first.
- [Dec 2026 · agent · free AI university v4] Word-count method: exclude stamps, badges and art labels (chart labels, code lines and inline comments, example sentences, "illustration" tags). Count message text inside art (chalkboard claims, diploma lines, info blocks).
- [Dec 2026 · agent · free AI university v5] Never break a quoted phrase across lines in buttons/pills (“learn / AI”) → nowrap on quoted phrases.
- [Dec 2026 · agent · free AI university v9] After any legend/caption change, recount the slide's words. → s4 legend took the slide to exactly 30.
- [Dec 2026 · agent · Class 12 maths v1] nowrap also applies to equations in buttons/pills ("king − man + / woman = ?").
## Story & attention
- [Dec 2026 · agent · mental models] Does the cover withhold the answers (curiosity gap)? → The cover listed all 7 answers.
- [Dec 2026 · agent · mental models] Is the best surprise early (by slide 3–5), on its own plot-twist slide? → The −19% surprise was buried on slide 5 in a repeated layout.
- [Dec 2026 · agent · AI user cards] Is slide 2 strong enough to work as a cover (art + a number, never a rules or text-only slide)? → A "how to play" slide lost 22% of viewers.
- [Dec 2026 · agent · AI user cards] Is "you" in the big cover headline, not the small kicker? Does the cover say why to trust it ("6 real studies")?
- [Dec 2026 · agent · AI user cards] Do the numbers add up across slides ("7 cards" vs "score out of 6")?

- [Dec 2026 · agent · free AI university] In a list deck (7 books/videos/courses), does EACH item get its own layout, rather than one frame with new art inside? → Six identical frames repeated the field-guide miss.
- [Dec 2026 · agent · free AI university] When the plot-twist slide breaks the template, does it keep the progress marker? → Slide 6 dropped "5/7".
- [Dec 2026 · agent · free AI university] Do the trust names (Karpathy, Stanford…) appear on the cover? → Arjun scrolls past a nameless list.
- [Dec 2026 · agent · free AI university v2] Does EVERY content slide end with a "next:" teaser, not just some of them?
- [Dec 2026 · agent · free AI university v2] Does the Follow promise name a topic that is clearly different from this deck? "7 free AI courses" read like a repeat of the YouTube deck.
- [Dec 2026 · agent · free AI university v4] Does every item slide in a list deck show the exact searchable title? Do the cover's promises ("7 titles, one per slide") still hold after edits? → Cutting a kicker removed s5's title.
- [Dec 2026 · Suraj · maths series] Every maths/technical concept gets three things, in this order: (1) what it MEANS in plain words (no symbols first), (2) where it sits inside AI, (3) a real-world example the reader already knows (phone, money, cricket, Maps…) so they see where the concept is used. A slide that only names or defines a concept fails.
- [Dec 2026 · Suraj · maths series] 3Blue1Brown style: picture first, intuition before formula; show a formula only if the picture already explained it, and translate every symbol on the same slide.
- [Dec 2026 · agent · Class 12 maths v1] IN LIFE must come from the reader's life, not a textbook exercise ("NCERT asks…" fails) and not a bare object name ("Your speedometer.").
- [Dec 2026 · agent · Class 12 maths v1] The concept picture must show the concept's ACTION (change, multiply, transform), not just the object (static speedometer, pixel grid with no transformation).
- [Dec 2026 · agent · Class 12 maths v1] Is the cover's self-reference true for most of the audience? "You studied Class 12 maths" excludes commerce/arts readers.
- [Dec 2026 · agent · Class 12 maths v1] Concept slides lead with a payoff headline, never a textbook title ("Functions" under a chapter chip read as an exam flashback: −30% at s2).
## Closer
- [Dec 2026 · Suraj] Does the last slide have Save / Share / Follow plus a witty line that ties back to the content? → Asked for on every carousel.
- [Dec 2026 · agent · mental models] Is there any "swipe →" left on the last slide? → Leftover arrow.
- [Dec 2026 · agent · AI user cards] Does the closer give a specific reason to share ("compare scores with your team") and a real next-in-series promise?

- [Dec 2026 · agent · Class 12 maths v1] The screenshot/save slide carries the @handle (screenshots travel without the post) and a next: teaser.
## Facts & trust
- [Dec 2026 · self · technical bookshelf] Does every number have a named source + year? Are there any unsourced claims ("80% maths", "interviewers have read it")? → Cut before shipping.
- [Dec 2026 · agent · AI user cards] Is the verb exact? → "filed 6 cases" should have been "cited 6 fake cases" (Mata v. Avianca).
- [Dec 2026 · agent · AI user cards] Is the hero number a finding, not a sample size? Does the stat describe what the study actually measured? → "181 recruiters" was the sample, not the result.
- [Dec 2026 · self] Are small or not-peer-reviewed studies labelled (preprint, working paper, n=)?
- [Dec 2026 · agent · AI user cards] Are there any made-up quasi-stats in badges ("VERY COMMON", "RISING FAST")? → Removed.
- [Dec 2026 · self · technical bookshelf] Do code snippets on slides actually run? → `raise "str"` is invalid Python.

- [Dec 2026 · agent · free AI university] Are editorial lines set in quotation marks under a real person's name? Quote marks are for verbatim, timestamped quotes only; our opinion is labelled "OUR TAKE". → Six lines looked like invented Karpathy and Sanderson quotes.
- [Dec 2026 · agent · free AI university] Are illustrative numbers inside drawn UIs (bars, %, scores) labelled "illustration" ON THAT SLIDE? → 62/18/11% read as real model output.
- [Dec 2026 · agent · free AI university · REPEAT, made stricter] Code on a slide: run the exact snippet in Python before render (statements valid, all names defined) and turn off font ligatures. → A class body referenced undefined q, k, v; "==" rendered as a ligature.
- [Dec 2026 · agent · free AI university] Is any claim about what a video or study "needs" accurate? → "Zero maths needed" for a video with weights and sigmoids.
- [Dec 2026 · agent · free AI university v2] Do code comments say exactly what the snippet is? "GPT's core in 8 lines" was one attention head.
- [Dec 2026 · agent · free AI university v2] Does any badge promise something we can't keep ("₹0 ALWAYS", "FOREVER")?
- [Dec 2026 · agent · free AI university v2] Does a paraphrase overstate the source? Dubois said architecture matters less than people think, not that it doesn't matter.
- [Dec 2026 · agent · free AI university v4] Run the Facts & trust checks on the caption and first comment too. → "better than most people who use it every day" was unsourced.
- [Dec 2026 · agent · free AI university v4] Does NOTES.md match the current render? → It still said "no real photos" after a photo was added.
- [Dec 2026 · agent · free AI university v5] NOTES.md states what was searched, never "no photo exists" ("none in Openverse; Commons rate-limited").
- [Dec 2026 · agent · free AI university v7] Do diagram arrows/arcs show a direction the technology allows? → s4 arcs from 'creature' to later words read as peeking ahead, which a causal model can't do.
- [Dec 2026 · agent · free AI university v9] Within one diagram, is the arrow/arc convention consistent (all arrowheads or none, same direction meaning)? → s4 grey arcs had arrowheads, red ones didn't.
- [Dec 2026 · agent · Class 12 maths v1] Read all the deck's claims side by side before render: do two slides contradict each other? → s2 "exactly one answer" vs s5 "answers vary".
- [Dec 2026 · agent · Class 12 maths v1] Does a diagram encode a known misconception? → antonyms (happy/sad) drawn as opposite vectors; in real embeddings they often sit close.
- [Dec 2026 · agent · Class 12 maths v1] Mechanism counts ("thousands of times", "billions of steps") are numbers too: source them or cut them.
- [Dec 2026 · agent · Class 12 maths v1] If the cover names a credential (Nobel, Stanford), the slide with that person states it next to the photo.
## Rendering (check the contact sheet AND each slide at full size)
- [Dec 2026 · self · metro map] Does any line, shape or route cross a text card?
- [Dec 2026 · agent · AI user cards] Is SVG art clipped at the top or bottom of its frame (`preserveAspectRatio slice` crops)? → "Z" and "10x!!" were cut off.
- [Dec 2026 · self · AI user cards] Does any long title collide with a badge or pill? → "The Applause Addict" ran into "HABIT 5/6".
- [Dec 2026 · self · mental models] Did the full build actually finish without errors before showing it?

- [Dec 2026 · agent · free AI university] Do overlay badges (duration, page number) collide with the art inside their frame? → A duration badge sat on the chalkboard frame.
- [Dec 2026 · agent · free AI university] Are placeholders (initials avatars, dashed boxes) consistent and actually carrying information? → The AK circle changed colour; dashed bars meant nothing.
- [Dec 2026 · agent · free AI university · REPEAT] Before rendering, set `text-wrap:balance` on every headline and list title, then check for widows. Keep the footer ≥22px. Do the same on the last slide.
- [Dec 2026 · agent · free AI university v2] Does a border or frame line cross any text on a stamp or seal ("PAID" struck through), or does a stamp straddle a window edge?
- [Dec 2026 · agent · free AI university v3] Does any art or text run past the 72px side margins?
- [Dec 2026 · agent · free AI university v6 · REPEAT of v5 trade-off check] After any resize or full-bleed change, run `carousels/tools/measure.cjs` before reporting: every text node inside x∈[72,1008], no SVG shape cut by its frame, visual % per slide. Never report a geometry fix as done without the measured output. → "Text inside 72px" was reported while s1/s2/s3/s5 labels sat outside and s3 node 0 was clipped.
- [Dec 2026 · agent · free AI university v6] Labels inside full-bleed art (chart, digit, file labels) are text: they stay inside 72px.
- [Dec 2026 · self · free AI university v6] Don't pass the 50% rule with a caption or hairline stretching the box: the main art itself must fill the area.
- [Dec 2026 · agent · free AI university v7] measure.cjs visual % = union of PAINTED descendants of each [data-art] (SVG shapes, img, filled/bordered boxes, text), skipping hairlines <3px; a container's own rect never counts. Test the tool against one hand-measured slide before trusting ALL PASS. → Transparent containers inflated s1/s3/s4 to 50–54% when the visible art was 44/48/38%.
- [Dec 2026 · agent · free AI university v7] Keep ≥16px between a stamp/badge and the nearest art. → s3 node 0 was 8px under the stamp.
- [Dec 2026 · agent · free AI university v8] measure.cjs also checks HTML text cut by a parent's overflow, and stamp clearance (`[data-stamp]` ≥16px from text, art and box edges). → s10 stamp sat 5px from the border; s1 '≈3.5h' half-cut; the tool caught neither.
- [Dec 2026 · agent · free AI university v8] When a visible card is added for visual %, does the art inside use the whole card (no empty half)? → s4 arcs filled only the left 45%.
- [Dec 2026 · agent · Class 12 maths v1] measure.cjs: a plain fill (kraft panel, dark band) counts only if its content really spans it (≥80% of its width and height); mark panels data-bg. Hand-measure every cover.
- [Dec 2026 · self · Class 12 maths v2] measure.cjs does NOT catch text sitting on top of shapes or other text (cover note over page numbers, s3 label running into the gauge, "joyful" on the wagon wheel all passed it). After ALL PASS, open every slide at full size and check each label's box against its neighbours; never ship on the tool alone.
- [Dec 2026 · self · Class 12 maths v2] Word-count fixes change the slide, never only the counter list. Trimming a word from `words=[...]` while the slide still shows it is cheating the gate.
- [Dec 2026 · agent · Class 12 maths v2] Every AI term (error, weights, "each number") is explained on that slide or an earlier one; never lean on a later slide.
- [Dec 2026 · agent · Class 12 maths v2] Each concept gets its own IN LIFE example; don't reuse one prop (chai) across slides.
- [Dec 2026 · agent · Class 12 maths v2] IN LIFE must match the picture's direction (a maximum example under a minimum picture fails).
- [Dec 2026 · agent · Class 12 maths v2] Maths in text matches the diagram exactly, including order (list × grid vs grid × list).
- [Dec 2026 · agent · Class 12 maths v2] Every slide fits its Act label; a slide that breaks the act's thread gets re-themed or moved.
- [Dec 2026 · agent · Class 12 maths v2] Scan headlines and rows for absolutes (every time, always, same…every time): each must be literally true and must not clash with another slide.
- [Dec 2026 · agent · Class 12 maths v2] Replica artefacts (contents pages, receipts, report cards) carry only real values or an "illustration" tag.
- [Dec 2026 · agent · Class 12 maths v2] A credential beside a photo must not imply the award was for this slide's topic (say "Nobel Physics 2024", not next to a claim it was for that).
- [Dec 2026 · agent · Class 12 maths v2] Zoom in on every SVG path end and join at full size for stray spikes or notches.
- [Dec 2026 · agent · Class 12 maths v2] Picture first means position too: on concept slides the art sits above the text rows.
- [Dec 2026 · agent · Class 12 maths v3] When trimming to a word cap, list the job each cut did. Never cut the slide's core idea (s4's 0.5 × 0.2 = 0.1), a label an arrow depends on, or bury the awe number in a tag.
- [Dec 2026 · agent · Class 12 maths v3] A word count at exactly the cap lists the counted words in NOTES so the method can be audited.
- [Dec 2026 · agent · Class 12 maths v3] A next-episode teaser never states the answer ("= queen"); keep the unknown.
- [Dec 2026 · agent · Class 12 maths v3] A worked example makes its label true for the whole thing labelled ("brighter" needs every pixel brighter).
- [Dec 2026 · agent · Class 12 maths v3] Connector/leader lines start and end on the objects they link; re-check after anything moves.
- [Dec 2026 · agent · Class 12 maths v3] (self) Name the measure file after the version (measure-v3.txt); never overwrite an older version's file.
- [Dec 2026 · self · Class 12 maths v4] A full-bleed panel directly under a headline can clip descenders (y, g, p) of the last line; after any headline edit, zoom on the headline/panel seam. measure.cjs doesn't catch it.
- [Dec 2026 · agent · Class 12 maths v4] When an example sentence is shortened or edited, re-check that its shown output still follows from the new input ("The cat sat on…" → "mat" was wrong).
- [Dec 2026 · agent · Class 12 maths v4] When a slide simplifies a technical term (token → "word"), log the simplification and the precise term in NOTES beside the source.
## Rulings (Suraj, Dec 2026)
- **≤30 words per slide**, with three exemptions:
  - one screenshot/checklist slide per deck (no cap)
  - mandatory photo-credit / licence lines (don't count)
  - the closer (cap 45 words)
- **Visual ≥50% of the slide** (was 60%). Deliberate full-bleed art may run to the edge; all text stays inside the 72px margins.
- **Photo order for a real person:** Wikimedia Commons → Openverse first. Use Unsplash/Pexels for scenes, objects and moods. Log the search in NOTES.md every time.
- **Delegated rulings (4 Dec 2026, Suraj: "jo tumhe best lage karo"; Claude's call):**
  - The screenshot/save slide (station board, cheat sheet) is also exempt from visual ≥50%, but only for one slide per deck, and only if every other slide passes honestly.
  - NEXT bars, page counters and line banners are chrome and don't count toward the 30 words.
  - Unnamed people in archival photos (before ~1980: operators, staff at a historic machine) are allowed. Modern unnamed bystanders must still be cropped out.
  - A "where are we now?" deck can stop at its last verified station if the slide says so; verified newer stops are better.
  - Small, unrecognisable distant people in a modern photo may be blurred instead of cropped. Anyone recognisable (face readable at full size) is cropped out or the photo is swapped.
  - A series-name Follow promise ("Follow for part 2 of The maths behind AI") is OK when the next topic or date isn't decided yet. Never promise a named next deck that isn't the next one on the posting calendar.
- **Music:** add it in the Instagram app only. vidIQ/Metricool auto-publish carries no music. Native Instagram scheduling (Advanced settings → Schedule) may or may not keep carousel music; check the first one after it goes live.


## Map / timeline decks (agent · metro map v2, Dec 2026)
- [Dec 2026 · agent · metro map v2] measure.cjs boxes a data-art root by its painted children's bounding box, so a long diagonal route "fills" the rectangle it spans. Report visual % twice: as measured, and with routes and text cards un-marked (the honest number). Ship on the honest number. → The s2 route alone "filled" ~55% while painting ~3%.
- [Dec 2026 · agent · metro map v2] Sign or text cards are not art, however they are styled. → Counting station cards pushed s2/s5/s9 over 50%.
- [Dec 2026 · agent · metro map v2] In a timeline/map deck, does every station card sit on its own dot, and does every dot have a label? → 1956 card sat on the 1950 dot; GPT, 1997, AlphaGo dots unlabelled.
- [Dec 2026 · agent · metro map v2] Does the route order match chronology? If not, does the slide say so? → 1986 Backprop drawn after the 1987 crash.
- [Dec 2026 · agent · metro map v2] Does each line/category hold only what its label claims? → Deep Blue (search, no learning) on "Learning Machines".
- [Dec 2026 · agent · metro map v2] A recurring map symbol (interchange, peak tag) means one thing every time, with one name. → Three interchanges with three meanings; "PEAK HYPE #1" vs "PEAK #2".
- [Dec 2026 · agent · metro map v2] Is the encoding legend (height = hype) printed on a slide, with "our sketch, not data" if editorial? → Never stated.
- [Dec 2026 · agent · metro map v2] Does the closer's art pre-answer its own poll? → s10 drew a fall at YOU ARE HERE, then asked peak/slope/winter.
- [Dec 2026 · agent · metro map v2] "Sources in X" pointers must resolve to an actual list, never a loop (slide → caption → slide).
- [Dec 2026 · agent · metro map v2] Year spans on cover and caption match the deck's range. → "75 years" for 1950 → 2026.
- [Dec 2026 · agent · metro map v2] After any crop or zoom, is the named person's face fully visible, and is nobody named in the text cropped to a body part? → Lee Sedol cut above the mouth; Hopfield reduced to an arm.
- [Dec 2026 · agent · metro map v2] Does text visible inside a photo (banner year, sign) contradict the slide? Is the captioned person the foreground face? → "1999" banner under a 1997 headline, Timman in front.
- [Dec 2026 · agent · metro map v2] Co-laureates and co-authors get equal billing; never "(and X)" for someone who shared the prize.
- [Dec 2026 · agent · metro map v2] Do separators ("·") in pills and next-bars render with even spacing in the chosen font? → "1950 ·A question" on 9 slides.
- [Dec 2026 · agent · metro map v2] A screenshot/map closer names its points (not bare years) so it works as a standalone save.
- [Dec 2026 · agent · metro map v2] A photo of "the machine that did X" must be that machine, or be captioned "same model". → A NACA Langley 704 captioned "the computer that ran it".
- [Dec 2026 · agent · metro map v1 baseline] Quotation marks on a cover are verbatim only; badge ordinals agree across the deck; no element is hidden under another; after two identical layouts the third changes; a meaning-carrying element that is hidden doesn't count.

- [Dec 2026 · agent · metro map v3] Callback words ("again", "still", "back") need an antecedent earlier in the deck and must not imply a false repeat. → "Hinton, again" with Hinton never shown before.
- [Dec 2026 · agent · metro map v3] No overlay text on top of printed text inside a photo or scan. → Headline over the Dartmouth proposal's author list.
- [Dec 2026 · agent · metro map v3] A gradient that is ≥70% dark across the photo is a text panel, not a photo: count it as text.
- [Dec 2026 · agent · metro map v3] In a height-encoded deck, heights keep their order across slides (biggest peak highest). → Peak #2 drawn below ELIZA; 2025 at the 2012 level.
- [Dec 2026 · agent · metro map v3] A line leaving a crash doesn't shoot straight back up; start a new line instead of faking a recovery.
- [Dec 2026 · agent · metro map v3] No unnamed private person as a foreground face; crop them out. → Bystander next to Lee Sedol.
- [Dec 2026 · agent · metro map v3] Caption photo credits are generated from the deck's own credit lines, never retyped. → v3 caption still credited v2's photos.
- [Dec 2026 · agent · metro map v3] Name the claimant, not only the outlet. → "says the NYT" when the claim was the Navy's.
- [Dec 2026 · agent · metro map v3] Money figures say what was lost. → "Nvidia loses ~$589B" → market value.
- [Dec 2026 · agent · metro map v3] A prize station sits on the line of the work that won, or on an interchange.
- [Dec 2026 · agent · metro map v3] A photo dimmed below ~40% brightness is texture, not a photo.
- [Dec 2026 · agent · metro map v3] A "where are we now?" timeline posted in year N needs stations from N−1 and N, or says why not.

- [Dec 2026 · agent · metro map v3 r4–5] After route heights change, re-measure ≥16px from every dot and line to the chrome (banner pills, page counters) on every slide. → Raising post-2022 put a dot 6px under "09 / 10".
- [Dec 2026 · agent · metro map v3 r4–5] After narrowing a card or text box, re-run hyphen-break and widow checks on its text. → "EXPERT-/SYSTEMS".
- [Dec 2026 · agent · metro map v3 r4–5] A fix that adds names or definitions re-runs that slide's word count, and checks it doesn't restore a duplicate. → s2 went 30 → 36.
- [Dec 2026 · agent · metro map v3 r4–5] Colour-only distinctions on a dark board need a clear hue difference or a legend entry.
- [Dec 2026 · agent · metro map v3 r4–5] In a height-encoded map, a line that runs "underneath" for layout keeps its height or is labelled; a dip reads as a drop.
- [Dec 2026 · agent · metro map v3 r4–5] After shortening a sentence, check every pronoun still points at the right subject. → "AlphaGo's move … It beats Lee Sedol".
- [Dec 2026 · agent · metro map v3 r4–5] After a brightness change, re-check light text over the photo's brightest area; a filter value is not a measured brightness.
- [Dec 2026 · agent · metro map v3 r4–5] Licence strings (CC BY-SA 4.0) are nowrap; a line's own label keeps ≥12px from its stroke.
- [Dec 2026 · agent · metro map v3 r4–5] The fact-table source must contain the exact figure shown. → $589B is Bloomberg's; Reuters said $593B.
- [Dec 2026 · agent · metro map v3 r4–5] Board/summary rows keep the qualifiers of the slide they summarise ("est.", "monthly").

## Insights (48h) — prediction vs reality
_Log here after each post: reach, sends/reach, saves/reach, follows, drop slide, and where the agent's prediction was wrong._

# Thinksafari carousels: "Essay" design system

Every new carousel uses this exact look. Start by copying the newest folder (`03-.../slides.html` + `shot.js`) and only change the slides.

## Look
- Size 1080×1350 (4:5). Cream paper `#F6F1E7` + paper grain (feTurbulence, multiply ~0.16).
- Ink `#1B1A17`, muted `#6B6355`, **one red** `#9E2B25`.
- Header on every slide: `THINKSAFARI · ESSAY NN` left, `NN/10` right. Footer: `@THINKSAFARI`. 96px side margins.
- **One red element per slide.** Visuals are black-and-white (hatched SVG drawn in code, or CC0 museum prints/cut-outs in grayscale) with a single red object: price tag, stopwatch, scroll, coins, pupil.

## Type (three voices, one job each)
| Role | Font | Use |
|---|---|---|
| Punch / cover | Archivo 900, width 62% (condensed), uppercase; key phrase on a red block | Cover, 12× slide, final slide |
| Story | Newsreader 500; the turn in *red italic* | Most slides |
| Body / labels | Inter 400 (body), Inter 700 letter-spaced uppercase (labels) | Supporting lines, section labels |
Big numbers: Archivo condensed ~300px, red for the shock number.

## Rhythm (10 slides)
1 cover (claim + red-block phrase + italic subtitle + hero visual) → 2 everyday setup → 3 one-line pause (text only) → 4 evidence setup → 5–7 the number(s) + source → 8 `§ The honest part / myth / irony` → 9 meaning in a red-left-bordered block → 10 punch line + boxed "Send this to the friend who…" + follow line.

## Rules
- Every number: named source + year on the slide (`.src` italic line). Small or vendor studies say so.
- Illustrations of real people/events are labelled "Illustration".
- Render: `NODE_PATH=$(npm root -g) node shot.js`, then check a contact sheet for overlaps, clipped red blocks, and text running off the 96px margin before sending.

## Published
| # | Title | Folder |
|---|---|---|
| 01 | Your scroll is cheap (Meta revenue per user) | `01-your-scroll-is-cheap/` |
| 02 | Your CV gets 7 seconds | `02-your-cv-gets-7-seconds/` |
| 03 | Socrates hated writing (AI + philosophy) | `03-socrates-hated-writing/` |
| 04 | Dostoevsky faced a firing squad (books + life) | `04-dostoevsky-firing-squad/` |
| 05 | A 99% test says you are sick (Bayes, explained easy) | `05-the-99-percent-test/` |
| 06 | AI can do maths with words (word embeddings) | `06-ai-maths-with-words/` |
| 07 | Dr. Seuss and the 50-word bet (books) | `07-green-eggs-50-words/` |

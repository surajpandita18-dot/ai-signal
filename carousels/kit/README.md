# Carousel speed kit

Shared helpers and gates so a new deck takes hours, not a day. The mistakes that keep coming back in review (FEEDBACK.md) are caught by `tools/lint.cjs` before any reviewer sees the deck.

| File | What it does |
|---|---|
| `kit/commons.py` | Finds and downloads free-licence Wikimedia Commons photos and writes CREDITS.md. Stdlib only. |
| `kit/deck.py` | Fonts, brand tokens, `photo_panel` (credit read from CREDITS.md), chrome, text helpers with `data-role`, `render`, `gates`, `alt_text`. |
| `kit/render.cjs` | Renders PNG slides, `contact.png` and `strip.png` (panorama or per-slide). |
| `kit/beforeafter.cjs` | Before/after sheet for Suraj: two rows of slides, each with a score line. |
| `tools/lint.cjs` | Content gate. Run it after `tools/measure.cjs` (the geometry gate). |
| `kit/example/` | 3-slide deck built only from the kit; passes both gates. |

## New deck in 6 commands (run from `carousels/`)
```
python3 kit/commons.py search "Alan Turing" --slug my-deck --n 8 --min 1200    # 1. find photos (free licences only)
python3 kit/commons.py get "File:Alan Turing (1951).jpg" --slug my-deck --as turing   # 2. download + CREDITS.md row (outside the repo)
mkdir my-deck && cp kit/example/build.py my-deck/build.py                        # 3. start from the example (it finds kit/ by itself)
python3 my-deck/build.py                                                          # 4. write HTML, render PNGs, run measure + lint
open my-deck/v1/contact.png                                                       # 5. look at every slide at full size too: the tools don't see everything
NODE_PATH=diffusion/node_modules node kit/beforeafter.cjs my-deck/v1 ex my-deck/v2 ex my-deck/before-after-v2.jpg "Stop 6 · Save 5" "Stop 8 · Save 7"   # 6. sheet for Suraj
```
In a deck folder, `sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kit'))`, then `import deck as K`.
Photos live in `~/Projects/ai-signal/series/carousels/photos/<slug>/`; override the root with `KIT_PHOTOS`. `commons.py` refuses to write inside the repo. If Commons answers 429 (rate limit), wait a few minutes and log "Commons rate-limited" in NOTES.

Gates by hand:
```
PAN=deck.html NODE_PATH=diffusion/node_modules node tools/measure.cjs my-deck/v1 10
PAN=deck.html NODE_PATH=diffusion/node_modules node tools/lint.cjs my-deck/v1 10        # per-slide decks: drop PAN=
```
`SKIP=widow,sep` skips checks; `SLIDES=2,5` lints only those slides.

## Roles
Kit helpers tag text with `data-role`: `headline`, `body`, `label` (a legend line that carries the message) and `closer` count toward the word cap. `art-label` (map stations, chart labels, badges, stamps), `chrome` (counter, banner, NEXT bar, kicker), `credit` (photo credits, source lines) and anything inside `screenshot` don't count.
A deck with no roles still lints: classes and font size decide the role, and the output says it used heuristics. In that mode, `ctr/ban/next/kick` are chrome, `cred/pcr/srcl` are credits, `ml/tag/pk/badge/stamp` are art-labels, `board/checklist` is the screenshot card and `cta` is the closer. "Name, 2019"-style 22px lines count as credits. Anything else is a headline at ≥44px, body at ≥24px, or a label below that.

## What each lint check means
| Check | FAIL when | FEEDBACK source |
|---|---|---|
| `words` | counted words > 30 (45 on a slide with closer text). Prints every counted word and what was skipped. A deck with two screenshot slides also fails. | ≤30 ruling; v3/v4 counting method |
| `font` | body/headline/closer < 24px; label/credit/chrome < 22px | "17px sources", "16px Karpathy credit" |
| `widow` | the last line of a wrapped block holds one word. A stacked title (one word per line) and nowrap text are skipped. Segments split by `<br>` are checked one by one. | "it." widow |
| `broken` | a hyphenated word, licence (CC BY-SA 4.0), number+unit (175 billion), ₹/$ amount, or quoted phrase of ≤4 words spans two lines | "70-billion-parameter", "EXPERT-/SYSTEMS", “learn / AI” |
| `sep` | `·` without a space on both sides; its glyph sits off-centre (uneven ink gaps); or the font gives it ~0 width. Overpass does this, so use `K.SEP` in Overpass text. | "1950 ·A question" |
| `clear` | any chrome element (pill/banner, counter, NEXT bar; not the kicker) is closer than 16px to an SVG dot, path or rect, or to other text. Measured on glyph ink and real path geometry, not bounding boxes. The output also prints the closest gap. | dot 6px under "09 / 10" |
| `overlap` | glyph boxes of two different text blocks intersect | measure.cjs misses text-on-text |
| `img` | an `<img>` has an empty src or did not load, or is shown at >1.6× its natural size | small Commons files |
| `credit` | a photo panel (≥120px; `[data-photo]` or the img's clipping parent) has no credit text inside it. Also fails when the credit's licence isn't public domain, CC0, CC BY x.x or CC BY-SA x.x. `data-credit-exempt` opts out (your own screenshot). | credit on every photo |

lint does **not** check facts, story, visual %, or text over busy photo areas. Run measure.cjs, the attention agent, and look at every slide at full size.

## Adding a check
1. In `tools/lint.cjs`, inside `pageLint`, add `C.mycheck = () => ({ fail: [...offending strings], info: 'optional summary' })`. Use the context that's already built:
   - `items`: visible text nodes, with `role`, `fs`, `rects`, `ink` and `block`
   - `vblocks`: text blocks, with `text` and `items`
   - `rangeRects(B, s, e)`, `tokens(B, re)`, `nLines(rects, tol)`
   - `chromeEls`, `imgs`, `gap(a, b)`
2. The driver prints it as `mycheck PASS/FAIL` on every slide, and counts its fails in the exit code. Nothing else needs to change.
3. Test it on a small fixture that breaks the rule (a `slide-1.html` in a scratch folder), then on a shipped deck to check for false positives.
4. Add a row to the table above, and log the FEEDBACK line the check enforces.

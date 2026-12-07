# THINKSAFARI — Visual Identity Guide (v1, Nov 2026)

**Premium technology editorial meets engineering research journal.** The look should say "someone measured this", not "someone prompted this".

## 1. Principles
1. **Information is the decoration.** Diagrams, tables and numbers carry the visual weight. No illustrations that don't explain something.
2. **One idea per page / slide.** If a page needs two headlines, it is two pages.
3. **Flat and honest.** Flat colour, hairline rules, no gradients, glow, fake textures, 3D, stock AI art, robots, brains or blue-purple.
4. **Precision you can see.** Mono numerals, labelled arrows, units on every number, a source under every chart.

## 2. Colour
| Token | Hex | Use |
|---|---|---|
| Paper | `#F5F2EA` | Default background |
| Ink | `#17191C` | Text, dark pages, diagram strokes |
| Forest | `#243B35` | Brand colour: covers, section bands, key diagram nodes |
| Grey | `#858780` | Meta labels, captions, secondary lines |
| Hairline | `#DAD6CB` | Rules, table lines, box strokes on paper |
| Code bg | `#ECE8DD` | Code and formula blocks |
| Lime | `#C7E36B` | Accent. **Only on Forest or Ink** (fails contrast on Paper). Max 1-3 uses per page: the key number, the active path in a diagram, the one highlighted cell |
| Alert | `#B4462F` | Failure paths / "wrong" marks in diagrams only |

Ratio guide: ~75% paper, ~15% ink, ~8% forest, ≤2% lime.

## 3. Typography
| Role | Font | Size (PDF A4) | Size (1080×1350 slide) |
|---|---|---|---|
| Display / H1 | Space Grotesk 500-600, tracking -2% | 28-34pt | 84-120px |
| H2 | Space Grotesk 500 | 15-17pt | 56-64px |
| Body | Inter 400/500, lh 1.5 | 10-10.5pt | 40-46px (floor 40) |
| Labels / kicker | JetBrains Mono 500, uppercase, +8% tracking | 7.5-8pt | 22-26px |
| Code / numbers in tables | JetBrains Mono 400 | 8.5-9pt | 30-34px |
| Big number | Space Grotesk 500 | 54-72pt | 240-320px |

Two families on any page, plus mono. Never italic Space Grotesk. Never all-caps body.

## 4. Layout
- **PDF:** A4 portrait, 18 mm margins, 12-column grid, 5 mm gutter. Running header (mono, grey): `THINKSAFARI · <series> · <title>`; footer: page number right, `thinksafari` left. Cover has neither.
- **LinkedIn document slides:** 1080×1350, margins 88/100/120 (sides/top/bottom), text starts at 300px on every slide, small `THINKSAFARI` mono label top-left; no slide numbers, no swipe arrows.
- Generous white space; align everything to the left edge; centre nothing out of habit.

## 5. Signature elements
- **Mono kicker** above every headline: `UNDER THE HOOD · 01`, `AI IN PRODUCTION`, `THE AI PM`, `RESEARCH`, `BIGGER PICTURE` (the five pillars).
- **Forest cover band:** covers are Forest with Paper text and a single Lime element (a number, a rule, or the active node of a diagram).
- **Stage diagrams:** rounded-2px boxes, 1.5px Ink strokes, mono labels, arrows labelled with what flows (tokens, chunks, logits). Failure path drawn in Alert, the fix path in Forest/Lime.
- **Source line:** every page with a number ends with `Source: <name, year>` in mono 7.5pt grey.

## 6. Do / don't
Do: real configs, real numbers with units, diagrams with labelled arrows, one accent.
Don't: icons for decoration, emoji on slides, gradients, drop shadows heavier than 0 1px, centred paragraphs, more than one accent colour per page, unsourced charts.

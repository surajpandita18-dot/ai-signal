# reelkit components

Every component is `fn(t, params, R)`: `t` is scene-local seconds, `params` come from timeline.json after anchors are resolved and `{"keys": [[t, v, ease], ...]}` values are evaluated at `t`. Every component that draws something a viewer must read calls `R.key(box)`. That box is what `reelkit check` tests at 8 Hz without rendering pixels.

**Params every component takes:** `in`, `out`, `fi`, `fo` (visible window and fades), `alpha`, `slot` (merges `style.slots[slot]`), `space: "screen"` (ignores the scene camera), `only: "ig"|"yt"` (one variant only), `guard: false` (no box check), `overlap: "ok"` (may overlap other text).

**Colours** are palette names from the style (`blue`, `ink`, `red`...) or hex. **Fonts** are roles (`caption`, `sans`, `sansBold`, `serif`, `math`, `pill`, `title`).

**Times** can be any anchor:
- `@s4~0.6`: 60% into sentence 4
- `@line`, `@line.end`, `@line:word#2`
- `@mark`, `@scene:id.end`, `@end`, with `+0.2` or `-0.2` offsets, and `max(...)` / `min(...)`

Roles below link to the `roles` table in each style file; the box column says what the check sees.

## Fields and effects
| type | use when | key params | box |
|---|---|---|---|
| `bg.grid` | navy maths field (graduate_ml) | `color, grid, step, camera, gridAlpha, lift {x,y,r}` | none |
| `bg.studio` | pale studio (studio-pale) | `center, edge, x, y, r, grain` | none |
| `bg.space` | black orbit beat | `color, grid, step, gridAlpha, stars` | none |
| `bg.night` | navy night gradient (robot-noir) | `top, bottom, vignette` | none |
| `bg.plate` | photo or video background with Ken Burns | `src` or `media, trim, rate, box, kb {from:{s,x,y}, to:{...}, ease}, dim, radius, fadeBottom` | none |
| `bg.fill` | flat colour | `color` | none |
| `fx.lift` | soft light pool | `x, y, r, color` | none |
| `fx.vignette`, `fx.grain` | finishing | `amount` | none |
| `fx.strobe` | alarm light locked to beats | `pulses [t...], side, reach, color, len, level` | none |
| `fx.smoke` | haze bands | `n, y0, y1, color, alpha, blur` | none |

## Maths
| type | role | key params | box |
|---|---|---|---|
| `formula.strip` | hook, concept | `swaps [{at, tex, src}]` (tex null = empty), `hide [[a,b]]`, `x, y, size, maxW, glow`; slot `strip` | the formula + source line |
| `formula` / `math` | label | `tex, x, y, size, align, maxW, color, glow` | text |

TeX subset: `\frac{}{}`, `\sqrt{}`, `^`, `_`, `\t{roman text}`, `\L( \R)`, Greek letters. Fonts are KaTeX.

## Diagram
| type | role | key params | box |
|---|---|---|---|
| `node` | concept | `id, x, y, r, stroke, fill, lw, glow, dash, label, labelSize (px or ×r), labelColor, labelGlow, tint {color,a}, sigma, scurve, draw:false` (geometry only) | circle (label px) |
| `wire` | concept | `id, from, to` (node ids) or `p0, p1`; `w` (sets the width), `width, widthPerW, label "w = {w:1}", labelAt, labelSize` | the label |
| `pulse` | process | `along` (wire id or list) or `path`; `k` (0..1, keyed), `runs [[t0,t1,ease]], loop {every, from, until, r, alpha}, r, color` | none |
| `layers` | process | `cols [{x, ys, r, stroke, labels}], appear, keep ["c:j"], keepR, keepEdges, flow {from, until, n}, nudges [t]` | every node |
| `layers.mini` | engine icon | `x, y, w, h, frame [x,y,w,h]` | frame |
| `heatmap` | matrix | `tokens, values` or `causal + lastRow, rows (keyed), labels, tokenAt, x, y, cw, ch, scale` | grid |
| `vector` | list | `x, y, dy, size, values, appear, mult {at, by}, bracketAlpha` | column |
| `scatter` | compare | `at, axes [x0,y0,x1,y1], points [[label,x,y]], note {text,x,y}` | the points |
| `typewriter` | reveal a word | `text, x, y, size, at, dur, dissolve {at, dur}` | the word |
| `path` | arrow or curve | `pts` or `bezier [8 numbers], k, color, lw` | none |
| `dot` | marker | `x, y, r, color` | none |

## UI and text
| type | role | key params | box |
|---|---|---|---|
| `chat` | dialogue | `bubbles [{box, side, at, dur, text` or `words [[w,t]], label, stroke, size}], chips [{text, chip, chipColor, x, y, at, out, slide}], flash {box, at}` | each bubble and chip |
| `counter` | number | `from, to, t0, t1, ease, format, x, y, size, color, sub [lines], subGap, subSize`; slot `counter` | number + sub lines |
| `bars` | compare | `x, base, bw, gap, hmax, show (keyed 0..1), sets [{at, topAt, grow, bars [[label, v]]}]` | the bars |
| `progress` | list, structure | `n, y, x0, x1, sweep [a,b], lit [t...], last {halves, labels, labelX}, race {from, home}, drain`; slot `progress` | the wire |
| `pill` | cta, source | `text, x, y, at, px, role, fill, color, align, maxW, radius` | pill |
| `source` | source | `text, x, y, size, role, color, align` | text |
| `brackets` | subject | `targets [{at, box}]` (8-frame expo snap with a 1.06 settle), `pad 28, arm 40, lw 5, color` | bracketed box |
| `figma.box` | key word or object | `box, at, label, color` (draws from the left in 5 frames) | box |
| `card` | checklist, number | `box, at, title, sub, subSize (28), icon {text, bg, color}, fill` | card |
| `image.card` | evidence | `src` or `media, trim, box, at, radius, border, shadow, caption, kb` | card |
| `footage` | evidence | `media, trim, rate, box, at, until, xfade, radius, dim, kb`. A media clip is declared in `timeline.media {id: {file, in, out, w, h}}` and its frames are extracted once. | clip box |
| `title` | hook, reveal | `text` (`*word*` gets the accent colour), `x, y, px, role, color, maxW, maxLines, plate, at, align` | each line |
| `text.parts` | coloured run | `parts [[text, colour]], x, y, size, role, glow` | run |
| `text` | label | `text, x, y, size, role, color, align` | text |

## Digital prison (dark CG world: `digital-prison`, any dark reel)
| type | role | key params | box |
|---|---|---|---|
| `orbs` | hook, setting, any world beat | `layout` single, grid, drift, flock, burst, stream, rain, ring, cluster, plane; `kind` orb, coin, key, folder, flag, streak, spark, block, boat, keyhole; `n, x, y, w, h, r, rv, seed, speed`; `base` gold, white, teal; `interior` auto, rings, net, dial; `red` 0..1, `redFrac`, `flip {at, dur, frac, spread}` (gold to red); `cells` true or `{size, vp, depth, hexA}` (glass cube, hex back wall), `rail`; `links {n, at, dur, color, curve, lw}` (threads); `appear {at, spread, dur, keep}`; `dim {at, dur, frac, to}`; `fog`; `backdrop {hex, color, alpha, box, crack {at, dur, x}}`. Grid: `cols, rows, dx, dy, rowScale`. Burst: `from, at, dur, dist, flat, fall, stagger`. Stream: `from, dir, len2, v, spread, len`. Ring: `R, tilt, spin`. Plane: `cols, rows, vp, dx, drop, v`. Positions are pure functions of t. | the hero orb (single, or `key: true`) |
| `terminal` | quote, agent voice | `box [x, y, w, h?], label, text, at, cps` (22), `size` (34), `labelSize` (28), `bar` amber or red, `labelColor, cursorColor`. Types on behind a block cursor that blinks at 2 Hz once typed. | the card (px = smaller of label and body) |
| `datetag` | date, place | `text, x, y` (top-left), `at, size` (28), `cps` (30; 0 = no typing), `dot, align`. Red dot plus mono caps in an outlined box. | the tag |

`title` also takes `mark: "underline"` (the `*word*` gets a short red bar that slides in over 8 frames instead of the accent colour; `ulW, ulH, ulColor`), `pop: true` (1.06 to 1 over 6 frames), `caps: true` and `lh`. `pill` also takes `typeCps` (types on), `pop: false` (fade only), `caps: true` and `minPx`. In digital-prison the headline is `title` with slot `headline`, and the label strip is `pill` with slot `strip`, role `mono` and fill `pillRed` for questions and turns.

## Line art (`lineart-black`; runtime/components/lineart.js)
Every drawing is a list of polylines. `drawOn` strokes the first k of their total length, so everything draws on along its path. `at` and `dur` set the draw-on window.

| type | role | key params | box |
|---|---|---|---|
| `stick` | figure | `x, y` (feet), `h` (260), `pose` stand, point, pointUp, cheer, think, shrug, hold, sad or write; `poses [[t, pose]]` (0.25 s blends), `face` smile, frown, flat or wow; `prop` paper or treat; `bob, flip, lw, label` | figure (shape) + label |
| `icon` | object | `name` (house mail shield cart truck pin check cross bank dog bone gamepad paper book bag question tree people person star clock chart magnifier bulb board trophy coin cluster forest target), `x, y, s, lw, color, label, labelGap, dots` | icon (shape) + label |
| `stroke` | arrow or line | `pts` or `arc {x, y, r, a0, a1}`, `dash, arrow, lw, color` | none |
| `caption.type` | caption | italic serif typed on per spoken word; cards ≤ `maxWords` (6–7); `size, y, maxW, hold, colors {word: colour}`; `**key**` turns purple | each row |
| `scatter.fit` | data | `box, xlabel, ylabel, points [[u, v, colour]], pointsAt, stagger, fits [{kind: line, curve or wiggle, a, b or c, over, at, dur, color, label, out, dim}], newPoint {u, v, at, label}` | plot (shape) + labels |
| `tree` | decision | `x, y, w, h, nodes [{t, c}]` (1, 3 or 7, BFS), `mini, edgeLabels, path {at, leaf, color}, mark {at, kind: check or cross}` | node texts + tree |
| `clusters` | data | `groups [{x, y, n, spread, color, label, lx, ly}]`, `mode` kmeans (centres glide, colours follow) or sort (dots fly from a mixed `box` to home), `centres {at, init, steps}, assign {at, dur}, rings {at}` | clusters (shape) + labels |
| `meter` | gauge | `x, y, w, v` (keyed 0..1), `left, right` | end labels |
| `chip` | word | `text, x, y, from [x, y]` (flies in), `color, box, size, strike {at}` | chip |
| `marker` | hook | `text` (a `*word*` gets a box; adjacent boxes merge), `px` (auto-shrinks to `maxLines` 3), `maxW, hi, hiText, band {color, pad, to}, shrink {at, to}` | text block |
| `bg.paper` | field | `step` (40), `color` (#1C1C1C), `lw` (2): faint graph paper | none |

## Captions
`captions` (slot `caption`; defaults come from `style.captions`).
- **mode `chunk`** (graduate_ml, robot-noir): DP chunks of 3 words or fewer. Params: `pairs` (word pairs kept together), `keys` / `keyColor`, `stroke {w, color}`, `shadow`, `pop "scale"|"fade"`, `skip [line ids]`, `from`, `until`, `replace {said: shown}`.
- **mode `glow`** (attention-doc look, r13; `upper: true` = all caps, r14): DP chunks of 1 to 3 words in RK Inter Bold with a two-pass soft black glow and no box. Defaults come from `style.captionsGlow`, never from `style.captions`.
  - Size and placement: `size` (84), `weight` (700), `x` (492), `y` (960, the vertical centre; keep it within 900 to 1000), `maxW` (760; the chunk shrinks to fit).
  - Italic words: a word marked `*word*`, or inside a multi-word `*his name*` span, is drawn in RK Serif italic at `serifSize` (size x 1.12).
  - Look: `color`, `glow` (1; 0 = off), `gap` (0.9 x space width).
  - `bloom [[t0, t1], ...]` (absolute seconds): white bloom for "glow on black" beats.
  - `hits {word: size | {size, y, color, weight, bloom, maxW}}`: a chunk that contains the word is drawn big, at 180 to 260 px.
  - `allSerif: true`: every word in RK Serif italic (r18 look). `hide [[t0, t1]]`: no caption in the window. `ink [[t0, t1, colour?]]`: dark words, no glow, at `inkSize` (size x 1.2), for white pages.
  - Timing and text: `reveal "word"` (words appear as spoken), `pop "none"|"fade"|"scale"`, `replace {said: shown}`.
  - Example: `{"type": "captions", "mode": "glow", "bloom": [[2.0, 3.0]], "hits": {"nominated??": {"size": 230, "y": 760}}}`.
- **mode `build`** (studio-pale): word-by-word blur-in, 8 px to 0 over 6 frames. Grey filler, black bold for `**key**`, Instrument Serif for `*serif*`, a blue box for `[word]`. A card holds 13 words or fewer and splits at punctuation. Two lines sit at `y2 [300, 382]`.

Markup in lines.json:
- `*serif italic*`, `**bold key**` and `[boxed]` change how a word looks. A multi-word span `*his name*` / `**two words**` marks every word in it: words after the first get `sp: 'i'|'b'` (glow mode reads it; other modes ignore it).
- `[[s4]]` starts sentence 4 for anchors.
- All markup is stripped before TTS, whisper and SRT.

## Doc look (`runtime/components/doc.js` + `docfx.js`; r13 @attentioncompound look)
Kit fonts load for every reel from `fontkit.js` under their own family names, so a style's fonts never change: `SANS(px, w)` = RK Inter 500/700/800/900, `SERIF(px)` = RK Serif (Instrument Serif italic), `MONO(px, w)` = RK Mono (JetBrains Mono 400/700).

**Additions to existing components.** All are new params; when they are not set, the output is unchanged.
| type | new params |
|---|---|
| `doc.media` | `look`: one of `invert`, `negative-bw`, `threshold` (`thr` 0..1, `hard` 24), `sepia`, `sepiaGlow` (sepia plus Sobel edge glow: `edge` 0.6, `edgeColor` #FFC070, `edgeBlur` 1.2), `bw`, `crush`, `cyan`, `red`, `green`. `vhs` (0..1): scanlines, static, rolling band, slice jitter |
| `doc.trans` | `kind: "whip"`: a directional motion-blur transition with a sin envelope. `amp` (170 px), `dir "x"\|"y"`, `travel` (px the frame slides), `color` (tint, e.g. cyan `#33E6FF`), `tint` (0.45), `n` (12 copies). Put it at the cut with `at`, `dur` ~0.4 |
| `doc.grid` | new layouts: `2x3` (540x640 tiles), `4row` (4 bands of 1080x480), `stack2` (two 16:9 crops, 6 px seam), `band` (a centred 16:9 band; takes `band {...}` params from `doc.band`). `enter "pop"\|"slide"\|"none"`. Per tile: `fx, fy, look, filter, bw` |
| `doc.wall` | `mode: "fisheye"` = `doc.fishwall` |
| `doc.word` | `sx` (horizontal squeeze, 0.8 = condensed), `weight` (RK Inter weight in place of the role font) |

**New components (docfx.js)**
| type | use when | key params | box |
|---|---|---|---|
| `doc.strobe` | 0.1–0.2 s photo/clip flips | `items [{src \| media+trim+rate, dur, kind "photo"\|"clip"\|"dark", look, filter, bw, fx, fy, s, push, kb, dim, tint, vhs, bright}]`, `dur` (default per item, 0.1), `at`, `loop`, `hold` (false = vanish at the end), `dark` (dark-frame brightness, 0.15), `box`, `bg`. A `dark` item with no src reuses the previous item's picture at 15% brightness, so the sequence never cuts to pure black | none |
| `doc.beamcard` | white paper, diagonal light beam, photo card | `src \| media, box [190,640,700,470], at, pop (0.28), out, border, rot, kb, look, handles (true \| {size, pad, color}), zoom [a,b]`. Beam: `beam {angle 34, x, y, w 820, soft 70, drift (deg/s) 0.6, shade #8F8F8C, light #F5F5F2, grain 0.22, second {offset, w, a} \| false}`. Card: `shadow, shadowBlur, shadowX, shadowY, sheen` | none |
| `doc.handlecard` | card on black with white corner handles | `src \| media, box [240,700,600,520], at, pop, out, bg (#040404; null = over the scene), glow, handles {size 18, pad 34, color, edge} \| false, border, kb, look` | none |
| `doc.torn` | torn aged-paper collage, one linear pan | `items [{src, w 620, h 800, y, x, rot, gap, fx, fy, look, bw, age, paper, edge, edgeSrc}]`, `dir "left"\|"up"`, `x0`, `speed` (420 px/s), `gap` (-60), `y`, `bg` (#0B0A09; null = over the scene), `edge {amp 16, rim 9}`, `age` (0.55), `paper`, `shadow`, `edgeSrc` (PNG alpha mask stretched to each card; procedural edges otherwise), `seed` | none |
| `doc.sticker` | devil horns / a PNG sticker that pops | `src \| shape "horns"`, `x, y, w` (360), `h, rot, at, out, spring {f 22, d 11}, wobble` (10 deg), `color` (#E3161B), `from` (start scale 0), `flip, shadow` | none |
| `doc.vhs` | VHS/noise over anything | `amount` (0.6), `box, static, roll` (0.35), `jitter` | none |
| `doc.money` | bill stop-motion | `bills [src...]`, `every` (0.1), `at, box, s` (1.08), `rot0` (90 = the bill stands up and fills the frame), `jitter {x 22, y 22, rot 6, s 0.05}`, `slide` (0.12), `bg` (photo src \| colour; default procedural dark fabric), `seed` | none |
| `doc.logo` | THINKSAFARI wordmark bloom | `text, star ("before"\|"above"\|false), x, y` (900), `size` (70), `spacing` (0.42 em), `weight` (800), `color, starColor` (#F5A623), `at, bloom` (0.55 s), `out, fo` (0.9), `shrink` (0.82), `tagline, tagSize, bg` (true = dark radial) | wordmark |
| `doc.records` | "same person" name rows merge into one record | `names [...]`, `sub [...]`, `conf [...]`, `at, stagger` (0.09), `merge` (local s), `x` (150), `y` (700), `w` (780), `rowH` (112), `color, accent` (#3FF2D0), `title, id, merged, fields [[k, v]...], bg` | names, merged name |
| `doc.ruler` | HUD tick ruler with numbers | `x, y, at, numbers [...], speed` (60 px/s), `spacing` (100), `size` (26), `vertical, cross, color, alpha, bg` | none |
| `doc.hudframe` | SCAN / NO MATCH frames | `kind "scan"\|"nomatch"`, `label, sub, box` ([150,560,780,800]), `at, color, rate, count, bg` | label |
| `doc.fishwall` | curved fisheye wall of tiles | `tiles [{src \| media, fx, fy}]`, `cols` (19), `rows` (23), `tw` (176), `th` (104), `gap` (30), `k` (barrel 0.35), `scale` (1.35), `zoom [0.92, 1.1]`, `spin, bg` (#F4F4F2), `shadow, dim` | none |
| `doc.band` | centred 16:9 band on a fill made of the same clip | `src \| media, trim, y` (960), `h` (608), `fx, fy, kb, look, fill ("blur"\|"dark"\|colour), dim` (0.65), `blur` (30), `vignette` (0.7), `line` | none |

**Global grade (post-render).** Set `"post_grade": "attention-doc"` in timeline.json, or a dict of overrides (`{"preset": "attention-doc", "strength": 0.8, "grain": 5}`). After the video renders and before the audio mix, `reelkit build` runs `py/grade.py` and writes `out/<name>_graded.mp4`. The result is cached by a key file. Drafts use crf 23 veryfast.
- Standalone: `python py/grade.py in.mp4 out.mp4 [--preset attention-doc|doc-soft] [--strength 1] [--crf 18] [--no-grain] [--set key=val ...]`
- One frame: `python py/grade.py --still in.png out.png`
- The ffmpeg chain, in order: saturation, toe/S-curve/shoulder, warm highlights, highlight bloom, oval vignette, a black floor lift (about 9/255), then luma grain.

Note: `fx.vignette` now reads `strength` as well as `amount`. Before this, `amount` was ignored and the strength was fixed at 0.15, so a reel that set `amount` will look darker if it is rebuilt.

## Loop
`seam`: `replay [scene ids], fade [a, b], clock "loop"|"zero"`. It replays the named scenes at their frame-0 state over the last half-second, so the last frame matches frame 0. The build reports SSIM(last, first).

## Box check (`reelkit check <reel>`)
Samples every `R.key` box at 8 Hz in measure mode (a 1-px canvas, so no pixels are drawn). It writes build/check.json.
- **Errors:** off-frame; right of x 888; below y 1248; above y 240; text smaller than 28 px; text overlapping text in another component.
- **Warnings:** text over a shape. A run of 0.25 s or less (a slide-in or camera move) is only a warning.
- **Not blocking:** a scene with `guard: false` (or keyed false) is skipped, for push-ins at the seam.
- **Retime:** `build` re-runs the check after every retime and stops on errors unless `--allow-check` is given.
- `fx.embers` (r29): drifting glowing sparks, additive. `n, speed, size, alpha, drift`

# Reel templates (series/ig-studio/templates)

A new reel in a proven format = fill `script.json` (lines + shots + numbers + asset paths) and drop the assets in;
no gen.py rewriting. Each format's `build.py` turns the script into `lines.json` + `timeline.json` and calls
reelkit. Each sample `script.json` is the source reel, ported 1:1: the template output was checked against the
original gen.py on the same word timings (`timeline.json` identical, 0 differences, all five).

| format | best example (ref likes) | what it is | best for | new reel takes |
|---|---|---|---|---|
| notebook-doc (Mac only, not copied) | r23 OpenEvidence $1B→$12B (@drharis.rana, 8.5K) | warm paper notebook: personnel file, polaroids, tapes, clippings with live highlights, red pen charts, 2 min | one founder + one product + a valuation run told slowly (founder bios, "how X got doctors/teachers to use it") | ~50–60 min |
| [money-ladder](money-ladder/TEMPLATE.md) | r15 Higgsfield −$10M→$5.4B (@founded, 6.8K; ours 1,390 views in 4 h, 9× median) | FOUNDED look: real footage full-bleed, cut every ~1.1 s, ticking money counters, white idea cards, amber chips | loss → turn → money ladder → twist founder stories, 60–80 s | ~40–50 min |
| deal-breakdown (Mac only, not copied) | r18 Nvidia buys Hugging Face $12.93B (@asylum_decoded, 81K) | keynote cuts every ~1 s, 1–2 word serif captions, white "pages", logo discs, typeset deal papers + stamps, source cards | one big deal/acquisition/valuation number explained (why would they pay that?) | ~45–60 min |
| scandal-explainer (Mac only, not copied) | r16 "Too valuable to fire" Jensen Huang (@prasoonnnnnnnn, 131K) | kinetic word-by-word sentences, colour acts, receipts with highlighter, cut-outs with echo trails, stock charts, attribution chips | "everyone thinks X, the real story is Y" power/scandal/politics explainers, 55–65 s | ~40–50 min |
| attention-doc (Mac only, not copied) | r13 Trae Stephens / Mafia (@attentioncompound, ~93K) | shot-for-shot remake on the reference's own clock: 149 cuts in 74 s, sync section in the subject's voice, special designed shots | remaking one specific viral doc reel at ≥90% match | ~75–90 min |
| tier-board (Mac only, not copied) | r28 thinking traps (jove fallacy tier list, 1.83M views / 41.1K sends) | dark ink-navy grid board, 4 tier keys, numbered warm-white tiles drop on the tier word, example panels (stamps, wheel, real court crop, verbatim chat), empty dashed S slot to ~80%, mirror reveal, board glides back to the cover | "N things, ranked" lists with a hidden S-tier twist (biases, fallacies, AI tools, habits) | ~60 min (voice ~12, board 0 now) |
| [explained-illustrated](explained-illustrated/TEMPLATE.md) | r29 DUNE EXPLAINED · 01 (@oddarchive_101, 31.7K; ours QA 8.4) | one 2D hand-inked chibi AI illustration per line, slow push + punch-ins, fixed header (@handle / TITLE / yellow EXPLAINED), red chips, karaoke captions, embers, dark drone bed, PART TWO IS NEXT end card | 2–3 min story recaps as a series: movies/books, AI founder/company stories, famous production bugs | ~100–120 min (~90 with a reused character sheet) |
| [painting-decode](painting-decode/TEMPLATE.md) | r37 Holbein, The Ambassadors: the skull forms on screen (r32 Harvesters parked); ref @bymuseum.gallery Falter decode, 7.0M views, ~98× median | one public-domain painting, eased camera over a 9000 px scan, crop lands on each word (`on: line.chunk:word`), calm am_michael narrator, white Montserrat captions, framed end card, 2.4 min | "what the painter actually painted" decodes: two lives in one frame, hidden details, a human question at the end | ~40 min (script + boxes; voice ~3 min, draft render ~1 min, final ~6 min) |
| [clips-only-story](clips-only-story/TEMPLATE.md) | r42 "Senator, we run ads" (WaPo hearing moments 6.06M, CNET supercut 10.5M; ours: QC pending) | NO narrator: real official clips in story order (call-and-response across years), word-timed captions of the verified quote, year stamps, lower-thirds, deadpan text beats, room tone + ducked bed, credits card | hearings, press conferences, keynotes, mission audio: a famous line + a callback years later | ~45–60 min once sources are cut (the cut + whisper queue behind mac-guard) |

**Merge check:** money-ladder and deal-breakdown use the same doc kit but different looks and rhythms (glow caps
+ counters + white cards vs serif 1–2 word captions + pages + papers/stamps), and scandal-explainer is built on
kinetic sentences instead of captions; attention-doc is the only ref-clock format. Kept as five.

## How every format builds

```
python3 templates/<format>/build.py <reel-dir> --init          # sample script.json + empty asset folders
# edit script.json: lines (voice text), shots per line, numbers, chips, sfx, cover; put the assets in <reel-dir>/assets
python3 templates/<format>/build.py <reel-dir>                 # inputs -> voice (Kokoro, cached per line) -> cover -> gen -> 540p draft
python3 templates/<format>/build.py <reel-dir> --stage gen --no-render   # only rewrite timeline.json (seconds, no voice)
python3 templates/<format>/build.py <reel-dir> --full          # 1080p 30 fps with all reelkit gates (whisper check, safe area)
```
deal-breakdown first runs `props.py <reel-dir>` (logo discs, deal papers, source cards, stamps); attention-doc runs the
`voicefit.py` loop before gen. Run renders one at a time (mac guard). Drafts: out/draft.mp4, out/contact.jpg (every 2 s).

**Timing anchors** (any `at`, `until`, span or sfx time in script.json): `"@p03"` line start, `"@p03.end"` line end,
`"@p03:word"` / `"@p03:word#2"` a spoken word (minus 0.06 s lead), `"@end"` reel end, with offsets `"@p03:word+0.4"`.
Inside a shot's components they become seconds from the shot start. Plain numbers are seconds.
**Pseudo components**: `@clip` / `@photo` / `@pic` (file + trim/fxp/s/push → doc.media with Ken Burns), plus per-format
ones (notebook `nb.*`, deal `@disc @stamp @card @word @ink`, attention `@base`). SFX names: WH, WHS, POP, CASH, SHUT,
STAMP, TYPE, CLICK, PING, BOOM, GLITCH, RISER, ERR, STATIC, SWIPE, TICK (Epidemic files, see `_lib/tk.py`).
**Covers**: `script.cover.recipe` = `split` (r15) or `face_number` (r16/r18) → out/cover.png via `_lib/cover.py`
(+ out/cover_check.jpg with the 3:4 grid crop); or `cover.comps` = components drawn over frame 0 (r23, r13).

Shared code: `_lib/tk.py` (engine), `_lib/cover.py`, `_lib/reelkit-snapshot/` (read-only copy of the reelkit component
docs/JS the templates were checked against; the live kit stays in tools/reelkit and is not modified by templates).
Official footage stays in this private folder; never copy it into ~/Documents/projects/ai_signal (public repo).

## How to add a new template after every new reference

1. **Pick the source.** A reel of ours that passed QC (or did well) and is a remake of a strong reference. Note: ref
   account, likes/comments, length, cut count; our numbers (views, non-follower %, saves, sends) if posted.
2. **Read its gen.py once and list what is format vs. content.** Format = colours, fonts, caption style/position, card
   types, cut rhythm, camera moves, music track + ducking, SFX palette, grade, cover recipe. Content = lines, which
   picture on which word, numbers, chips. Format goes in `build.py` PRESET + beat functions; content goes in `script.json`.
3. **Make `templates/<slug>/build.py`** from the closest existing template: `NAME`, `SAMPLE`, `ASSET_DIRS`, `PRESET`
   (style, lead/wlead, voice, post_grade, music, captions), beat functions (one per card/shot type, docstring = what it
   looks like + which ref moment it copies) and `gen(r)` returning `(scenes, extra)`. Use `tk.Reel` anchors, never seconds.
4. **Port the source reel into `script.json`** with a one-off converter (scratchpad), replacing every `at('word')`/`L0()`
   with an anchor string. Watch `at(word, n, after_seconds)` lookups: map them to `@line:word#k` using real word times.
5. **Prove equivalence:** run the original gen.py and the template on the same resolved.json (`_lib/eqtest.py`: fake
   word times spread inside the shipped SRT sentences) and diff the timeline.json files: target 0 differences.
6. **One 540p draft** from the template (copy `build/voice` from the source reel for cache hits), compare its contact
   sheet with the source render (SSIM per 2 s frame; look at the lowest frames). One heavy job at a time.
7. **Write TEMPLATE.md** (when to use; why it went viral with numbers; beat structure with timestamps; hook shape +
   3 hooks; cut pace; caption style/position; card types; cover recipe; voice; music track + sections; SFX cues;
   QC lessons with LEARNINGS.md rule IDs) and **assets.md** (per beat: what picture, size/length, where we got it,
   licence notes from SOURCE.tsv).
8. **Add a row to this INDEX** (best example, best-for topics, build time) and fold any new rule into LEARNINGS.md.

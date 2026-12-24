# painting-decode: one painting, decoded on camera (~40 min an episode)

**Format:** the camera travels over ONE public-domain painting (full view → tight crops on each detail → "cross the line" pan →
full-view reveal → framed end card) while a calm narrator says what is hidden in it. Short centred white captions (2–6 words),
calm piano/strings bed, an ending that asks a human question.
**Proven by:** @bymuseum.gallery "Gardening on Sunday" (Falter 1961), 13 Jun 2026: 7.0M views, 250.9K likes, 2.6K comments,
~98× the account's 71.4K median (481K followers). Teardown: `reels/r32-painting-decode-01/REF-TEARDOWN.md`.
**Episode 01:** `reels/r37-painting-decode-01-ambassadors/` (Holbein, The Ambassadors, 1533, National Gallery): copy its `episode.json` (also in `sample/`). `reels/r32-painting-decode-01/` (Bruegel, The Harvesters) is built and parked for a later episode.
**Topic rule (owner, 21 Dec):** a VERY famous painting with a hidden story the viewer can SEE revealed; the ending must make people think "I never knew there was this much thought behind it".

## Files
| file | runs in | does |
|---|---|---|
| `build.py` | system python3 | orchestrator; holds the mac-guard lock (`~/.cache/voice-job.lock`) for every heavy step |
| `pd_audio.py` | Kokoro venv `scripts/ai-data-heist/tts/.venv` | `voice` (reelkit `voice_kokoro.py`, cached per line), `timing` (caption chunks, `lines.json`, SRT), `mix` (bed 20 dB under, −14 LUFS, −1.5 dBTP) |
| `pd_render.py` | `tools/remake-venv` (cv2) | camera moves over the still (pyramid + eased boxes), captions, cover, end card; `--draft` 540p, `--stills t1,t2`, `--cover` |
| `pd_director.py` | python3 | `DIRECTOR-TABLE.md` (LEARNINGS §14): line, voice direction, the shot, the sync word's time vs the camera's arrival; exits 1 if any shot lands >0.30 s off its word or a glide starts before the last one landed |
| `pd_cbvoice.py` | python3 (+ uv faster-whisper) | **Voice 3** (Suraj's pick, 19 Dec): Chatterbox + Kokoro am_michael reference, per-line `ex`/`cfg` emotion. `job` → `tools/voice-clone` takes (under the lock) → `pick` (whisper word check) → `align` (word onsets snapped to the voice energy) → same manifest the Kokoro path writes. Used when `voice.engine` is `chatterbox` (default from r37 v2) |
| `pd_grid.py` | remake-venv | `build/grid_preview.jpg`: the painting with a 10% grid, to read crop boxes off |
| `fonts/` | | Montserrat Bold (captions, the ref's look), Montserrat Regular, Playfair Display Italic (end-card title) |

## Make an episode (target ~40 min hands-on)
| step | min | how |
|---|---|---|
| 1. Pick the painting | 6 | Public domain only (pre-1929 / CC0). Needs a **two lives / opposite meanings** reading AND 8+ zoomable details. Get the museum's own label/catalogue text (Met pages block bots: read them in the built-in browser). Write `WHY-THIS-TOPIC.md` (shortlist of 3, one-line angle each). |
| 2. Image | 3 | Highest res you can: Met API (`python3 -I tools/media_fetch.py get met <id> --out <reel>/assets`), or the Commons "Google Art Project" scan (often 20–30k px; download the original, downscale to ~9000 px with PIL `draft()`, delete the original; disk is tight). Set `trim` if the scan has edge strips. |
| 3. Script | 10 | Copy the reference's structure (below), original words. Every claim gets a row in `SOURCES.md`. Pace: ~300 words ≈ 140 s at the ref's ~2.1 words/s. `|` splits a line into caption chunks (2–6 words). `tts` respells names for Kokoro only (Bruegel → "Broygel"). |
| 4. Shots | 8 | `python3 build.py <reel> grid`, read boxes off `build/grid_preview.jpg`. One shot per caption chunk or two. Box = `[cx, cy, w]` in % of the painting (centre, frame width as % of painting width; the 9:16 height follows). `fit: true` for full views (letterbox). Then `build.py <reel> timing` + `build.py <reel> stills 1.2,5,…` (seconds, no lock) and look. |
| 4b. Direction | 4 | Per line in episode.json: `dir` (emotion · pace · stressed word) and `speed` (0.80–0.88 on am_michael; slower on turns and the question). Per shot: `"on": "l10.1:this"` = the camera ARRIVES (end of its glide) on that word's onset, so the detail is on screen as it is named; `glide` 0.45–0.9 s. Then `python3 pd_director.py <reel>` after timing. |
| 5. Voice | 15 | `voice.engine: "chatterbox"` (Voice 3): per line `ex` 0.45–0.5 tender (+`cfg` 0.45–0.5), 0.6 neutral, 0.75–0.85 reveals (+`cfg` 0.33–0.38); `takes` 3 on names, the hook and the reveal. `build.py <reel> voice` (waits for the lock; ~10–15 min for 30 lines). Kokoro (`engine` unset, `speed` per line) is the fast fallback: Suraj called Kokoro alone "too static". |
| 6. Draft | 4 | `build.py <reel> draft` → `out/<name>-draft.mp4` (540p) → `python3 pd_director.py <reel>` (sync check from the rendered timeline) + look at `build/sync_sheet.jpg` (one frame per shot at its sync word) → `python3 tools/preflight/preflight.py <reel> --draft`. Re-voice any line whose delivery misses its `dir`. |
| 7. Final | 6 | `build.py <reel> final` → `<name>.mp4`, `cover.png`, `-ig.mp4` (encoded in build/, then moved), `-yt.mp4` (copy). Then `preflight.py <reel>` (whisper large-v3) and fix every FAIL. |

## The structure (from the reference; keep the order, change the words)
| beat | ref time | ref line | rule |
|---|---|---|---|
| Hook: two lives in one frame | 0–5 s | "Two yards, one painting. Completely opposite lives." | H6, cover = frame 0 (full painting + hook text + series chip) |
| Credit | 5–11 s | "John Falter painted this for the Saturday Evening Post in 1961." | N4; plant the person the reveal needs (our merchant) |
| Myth flip | 11–16 s | "It looks like a joke about lawn care. It isn't." | H1, D1 |
| Detail tour, side A | 16–46 s | "On the left, perfection." + 6–8 detail crops, 2–4 words each | K1 every crop is a new reveal |
| Cross the line | 47–50 s | "Now cross the property line." | one long eased pan across the divider |
| Detail tour, side B | 50–80 s | short, funny, concrete details | P2 each detail beats the last |
| Reveal | 81–90 s | "But here's what Falter actually painted. Not the mess. The man who doesn't care…" | R4 answer only in the last third |
| Extra details that prove the reveal | 90–117 s | the dog critic, the TV nobody watches, the line dead centre "That was deliberate." | D2 |
| Full-view verdict | 117–132 s | "It's a visual argument, not a backdrop… isn't which yard looks better" | letterbox full view |
| Human question | 132–140 s | "It's which life looks better. If perfection costs your Sunday, is it still worth having?" | H3, D3: end ≤1 s after the last word, over the end card |

## Look (measured on the reference)
- Captions: Montserrat Bold 62 px, white, soft black shadow (blur 7, 75%), centred, last line's baseline y 1440 (2-line captions grow up), max width 920, no end punctuation except "?".
- Camera: continuous eased moves, almost no hard cuts (4 scene cuts in 144 s); a new crop every ~2–4 s; push-ins of 8–15% per shot; full-view letterbox on a dark background (#181716) for the reveal; framed painting end card with italic title.
- Voice: calm male, ~2.1 words/s overall (~2.5 inside phrases), pauses 0.4–0.9 s. Ours: Kokoro **am_michael** at ~0.9 (its median F0 115 Hz matches the ref narrator's 113 Hz; bm_george 143 Hz, am_onyx 86 Hz).
- Music: calm piano/strings, bed 18–22 dB under the voice, master −14 LUFS (the ref measures −14.1 LUFS).
- Follow layer: series chip "PAINTING DECODED · NN" (top band y 318, x 70, 42 px, amber number) on frame 0 and on the end card (chip loop). Name the next painting in the caption, never a NEXT chip until it is scheduled.

## Shot keys (episode.json `shots`)
- `on: "l12.2:Polisy"` camera lands on that word (glide/dissolve ends at its onset) · `glide` / `dissolve` s · `box` / `to` = `[cx, cy, w]` % · `fit` letterbox, no clamping · `frame_line` amber frame · `card: "end"`.
- `ring: [x%, y%, r%]` amber ring that fades in on landing, for a detail too small to name otherwise (broken string, inscription, globe label). Check it at 1080p: thin details vanish at 540p.
- `anam: {c, angle, k, from, morph, delay}` anamorphic squeeze along `angle` around `c`: the view goes from factor `from` to `k` over `morph` s, `delay` s after landing (r37: the floor smear becomes Holbein's skull; c [45.5, 86], angle −25, k 0.2). A shot after an `anam` shot must `dissolve`. Areas outside the painting fill with a dark, blurred copy.
- `roll: {from, to, dur, delay}` degrees: the frame tilts like a viewer's head (r37 "Tilt your head. A bit more.": −10 → −20 levels the squeezed skull). Works with or without `anam`.
- Captions get a soft dark plate automatically when the paint behind them is bright (white pages, pale wood; `look.plate_from` / `plate_alpha`), and two captions never overlap.
- `music.dips`: `[t, s, dB]` or `{"from": "l22.2:more@0.15", "to": "l23b.0:Holbein@-0.15", "db": -32}` (the bed drops out for the reveal). `music.sfx`: `[{"file", "at": anchor, "db": vs voice, "len"}]` (low boom as the skull forms). `music.loop_from` loops a short track. `look.end_chip_y` moves the end-card chip above the frame.
- IG encode is a 2-pass sized to ~88 MB (painting texture at crf 19 made 132 MB); `build.py <reel> ig` redoes only the encode.

## Rules that keep preflight green
- **Timing after every voice change.** `pd_audio.py mix` and `pd_render.py` refuse to run when `build/timing.json` is older than the voice (manifest or any line wav): run `build.py <reel> timing` (draft/final do it for you). The aligner also refuses word times that run past their clip. r37 v2: the Chatterbox aligner fed 24 kHz audio to faster-whisper as if it were 16 kHz, every word time came out ×1.5, and shots and captions trailed the voice by up to 3.3 s; `pd_director.py` passed it because it checks the camera against the same (wrong) words. Spot-check a few key words against `out/preflight_words.json` after preflight.
- **Names whisper can't spell** (Polisy, Dinteville): after someone has heard them right, list them per line in episode.json `names_ok`; it flows into lines.json and preflight K6 shows them as WARN "cleared by ear" instead of FAIL.
- Captions start `voice.cap_lead` (0.12 s) before their first word; that keeps the SRT in step with whisper (K6-srt).
- **No dead air in pauses:** `music.floor_db` (default 30) fills any spot where the bed rests with soft room tone at that many dB under the voice; the planned reveal drop-out stays silent.
- K5-holds: a crop change at least every ~2.5 s (glides count; slow drift alone does not).
- K4-blank: never hold a plain sky/wall crop ≥2 s (sky details: make the shot short, or include the horizon).
- Captions never under the cover text (`"hide": [0]` on line 1's first chunk) and never below y 1536.
- Bed level and loudness are set in `pd_audio.py mix` (20 dB under, −14 LUFS, −1.5 dBTP).
- Start no line with Then/And/The/In if preflight hears it clipped (Kokoro softens them; FAST-LANE r25).

## What worked (append after every episode)
- r37 (21 Dec 2026): independent QA caught (a) a 540p-invisible broken string, so ring it and zoom to w ≈3%; (b) cover text overlapping line 1's caption, so land shot 1 on line 1's second chunk; (c) slow/soft lines voiced too fast, so use speed 0.72–0.78 on am_michael for suspense lines and a 1.3 s gap before the reveal word; (d) music intros that are near silent (Dark to Light) fail K8, so start them 40 s in.
- r32 (21 Dec 2026): SIFT matching of the reference frames against its own full-view frame gave the ref's crop boxes per second automatically (`reels/r32-painting-decode-01/ref/boxes_2fps.json`).

## Locked voice (Suraj, 22 Dec 2026)
Suraj on r37 The Ambassadors: "painting ke liye yahi awaaz rakhna". Every Painting Decoded episode uses this exact voice, no new voice tests:
- `voice`: `{"engine": "chatterbox", "voice": "am_michael", "line_gap": 0.42, "lead": 0.12, "tail": 0.8, "takes": 2}` (Voice 3 = Chatterbox with the Kokoro am_michael reference)
- per-line emotion as in r37: `cfg` 0.33–0.38 on reveals, 0.45–0.5 on tender/reflective lines, with a `dir` note per line
- full reference episode: `VOICE-LOCKED-r37-episode.json` (copy its `voice` block and the per-line `ex`/`cfg` pattern)

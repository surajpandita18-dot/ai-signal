# character-beat-edit: a music-driven fast-cut character edit from official film stills (~20 min a reel)

**Format:** 9-10 s, ~45 cuts on the music grid: burst (16ths) → five holds on beats (the character's names, one per hold) →
second burst → rewind recap of the opening shots on 32nds → last frame loops into the first. Two alternating duotones
(orange / acid green) plus two natural-colour "film still" holds. Names live in the caption (the reference has no on-screen text);
an optional variant puts them on the holds.
**Proven by:** @keskin_bk Aragorn edit (DgqUFpQhGeD), 39.5K likes. Teardown: `reels/r38-paul-atreides-edit/REF.md`.
**Example:** `reels/r38-paul-atreides-edit/` (Paul Atreides: "Paul. Usul. Muad'Dib. The Kwisatz Haderach."). Copy its `edit.json`.
**Rules:** official stills only (Suraj OK 11 Dec 2026; log every file in `assets/stills/SOURCE.tsv`). No film clips, no film score,
no AI images. Music from `assets/epidemic/library` or none (the `nomusic120` cut for in-app trending audio).

## Files
| file | does |
|---|---|
| `build.py` | `edit.json` → picture (PIL/numpy: crop, push, punch-in + shake on hits, flash frames, gradient-map grade, grain, vignette, optional names) streamed into ffmpeg (no frame files), then one audio mux per music option (tempo-matched with `atempo`, dip = duck + low-pass, boom on the return, loudnorm -14 LUFS / -1.5 dBTP). Holds the mac-guard lock while it renders. |

Run with `tools/remake-venv/bin/python` (numpy + PIL). Set `CBE_SCRATCH` to your scratch dir (the encode happens there, then the file is moved to `out/`).

```bash
PY=~/Projects/ai-signal/tools/remake-venv/bin/python; T=~/Projects/ai-signal/series/ig-studio/templates/character-beat-edit
$PY -I $T/build.py <reel> --sheet          # out/shots_sheet.jpg: one frame per shot, check crops (5 s, no lock)
$PY -I $T/build.py <reel>                  # 540p drafts of every variant x music (~1 min)
$PY -I $T/build.py <reel> --final          # 1080x1920 finals (~3-4 min)
python3 ~/Projects/ai-signal/tools/preflight/preflight.py <reel>/out/<file>.mp4 --ref-cuts 44 --max-dur 15
```

## edit.json
- `unit` 8 = 32nd notes; a shot's `at` is in units, so seconds = `at * 60 / bpm / 8`. `length` = total units (155 = 9.45 s at 123 BPM).
- `shots[]`: `img` (in `assets/stills/`), `grade` (`orange` `green` `ember` `warm` `cool`), `f` [x, y] focus 0..1 in the still,
  `zoom` (1 = full height), `push` [start, end] zoom over the shot, `hit` (punch-in + shake), `flash` (1-frame light flash),
  `gp` grade params (`lo`/`hi` levels and `contrast`/`keep` for the duotones; `exp`/`sat` for warm/cool), `frames_at` to pin a frame.
- `texts[]`: `from`/`to` units + `text`, drawn only in variants with `"texts": true` (`text_style`: Futura, tracked caps, y 0.71).
  A text may set its own `y`/`size`: a line wider than ~840 px at y 0.71 runs into IG's button rail (x > 918, y > 1100), so put it at y ≤ 0.54.
- `look` {sat, black}: global finish after the grade. r38 uses sat 1.32 / black 0.03 = the reference's mean saturation (28.6) and
  10th-percentile luma (~24). Measure: `signalstats` SATAVG / YLOW at 270x480; no frame should average under luma 40 (lift dark stills with `gp.gamma` 0.6-0.8).
- `music[]`: `file`, `src_bpm`, `start` (s, put the drop on frame 0), `gain_db`, `head_lift_db`/`head_lift_s` (lift a soft first beat so the loop seam
  doesn't breathe; target: first 0.1 s within 2 dB of the last 0.3 s). `dip` {from, to, db, lowpass}, `boom` {at, file}.
- `variants[]`: `id`, `bpm` (the ref clock, e.g. 123; `120` for the even-BPM no-music cut), `texts`, `music` ids.

## Make a new character edit (~20 min)
| step | min | how |
|---|---|---|
| 1. Character + names | 2 | A famous character with 3-4 names/titles (Aragorn/Strider/Elessar; Paul/Usul/Muad'Dib; Bruce/Batman/The Dark Knight). Check canon spelling. |
| 2. Stills | 6 | TMDB backdrops page `themoviedb.org/movie/<id>/images/backdrops?image_language=xx` (textless), w300 thumbs → labelled sheet → pick ~22 (silhouettes, caped/back shots, one portrait, one face close-up, one hero-before-army). Download `original`, log in SOURCE.tsv. |
| 3. Shot list | 5 | Copy r38 `edit.json`; keep the `at` clock (it is the reference's), swap `img`/`f` per slot; same families in the same slots (portrait on hold 1, hero+army on the longest hold, face on the last hold, rewind = shots 2-14 again). `--sheet` until every crop shows the figure. |
| 4. Music | 3 | Pick 2-3 Epidemic tracks with a hard drop; set `start` to the drop transient; `src_bpm` from LIBRARY.md. Rank by taste (does it feel like the film?), not by a score. |
| 5. Draft → final | 4 | draft, watch the 540p files, `--final`, preflight. |
Then QA by a fresh agent + the sim (`research/sim_reel_2026-12-21.py`).

## Re-cut to a specific song (r38 Jack Loop, 22 Dec)
`build.py <reel> --edit edit-<song>.json --outdir out/<song> --final` renders from a second edit file into its own folder.
- Put a variant's cut points in `frames_at` on the song's measured onsets (librosa, voice venv). Measure them on the section the reference uses: cross-correlate the ref's audio against the song to find it.
- Set `"also_silent": true` on the variant to also write `-nomusic` (same picture, silent bed) for adding the song in the IG app.
- Leave `dip`/`boom` out when the song has its own dip.

Example: `reels/r38-paul-atreides-edit/edit-jackloop.json` + `out/jackloop/SONG.md` and `SYNC.md`.

## Known deviations from our reel rules (on purpose, for this format)
- **No cover hold.** Frame 0 is a 1-frame flash (the loop seam), as in the reference; preflight K2-cover will FAIL. Make frame 0 the strongest
  face still (r38: the Paul portrait), save it as `out/cover.png` and upload that as the IG grid cover.
- **The return after the dip needs a new image** (r38 QA 22 Dec): never reuse the previous hold's still there; use the biggest hero moment.
- No voice, so K6/K7/K9 are skipped; holds are under 1.4 s, so K5 never fires.

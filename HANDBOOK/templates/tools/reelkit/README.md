# reelkit: a @thinksafari reel remake in minutes

A reel is described by two files in its own folder:
- `lines.json`: the script
- `timeline.json`: scenes made of components, timed to the words of the script

There is no bespoke film.js. One command voices the script, aligns the words, retimes every scene to the voice, checks the layout, renders, mixes and writes the deliverables.

```
tools/reelkit/reelkit build <reel-dir> [--draft] [--allow-check] [--only voice,words,...] [--force-voice]
tools/reelkit/reelkit check <reel-dir>                      # box check only, no pixels (about 5-20 s)
tools/reelkit/reelkit teardown <video.mp4 | frames-dir> [--out dir] [--thresh 10] [--transcript]
```

- `--draft` (alias `--preview`): half resolution, every 3rd frame (10 fps). Writes `out/draft.mp4`, `out/review9.jpg` and `out/draft.log`. Skips the attention check and the yt variant.
- Full build writes:
  - video: `out/<name>-ig.mp4` (plus `-yt`)
  - audio: `out/mix.wav` and stems
  - text: `out/subtitles_en.srt`
  - images: `out/cover.jpg`, `out/contact.jpg`, `out/review9.jpg`
  - checks: `out/vsref.jpg` (when `ref/*.jpg` exists), `out/report.json`
  - log: `out/build.log`, with the wall-clock of every step
- The Mac guard runs before voice and render, as one heavy job at a time. It waits for clone.py, render.mjs and the Remotion compositor, and never kills anything.
- The render is cached by chunk. Each piece of up to 90 frames is hashed from the scenes active in it, so a fix to one scene re-renders only that scene's chunks.

## The remake flow (about 6 steps, 4 agent calls)

1. **Teardown the reference.** Run `reelkit teardown ref.mp4 --transcript`, or point it at a folder of screenshots named by seconds (`03.5.jpg`). You get:
   - `teardown.json`: beats from scdet cuts, cuts/min, beat lengths, words per second, the words in each beat
   - `beats.jpg`, `contact_1fps.jpg`, `cuts_dense.jpg` and `hook_6fps.jpg`

   URLs are never downloaded: save the file first.
2. **Write lines.json.** Write one line per idea. Optional fields:
   - `speed` (hook 1.05–1.1, complex 0.9–0.95)
   - `pause`, the gap after the line (0.5–0.6 s after a new idea)
   - `role`, `dir`

   Tag sentences with `[[s1]]`. Use `*serif*`, `**key**` and `[boxed]` for caption emphasis. Every sentence is voiced on its own and joined with the style's sentence gap (0.3 s).
3. **Write timeline.json from the template.** Copy `templates/timeline.template.json` and pick a style from `styles/`:
   - `graduate_ml`: navy maths
   - `robot-noir`: night and alarm
   - `studio-pale`: the princegupta.ai look
   - `digital-prison`: dark CG prison, gold/red glass orbs, condensed headline with a red underline, mono strips, terminal cards (Hinglish voice: Kokoro `h` + am_puck, whisper medium hi)

   For each teardown beat, take the style's `roles` component (or its fallback) and anchor it to a sentence fraction, such as `"@s4~0.6"`. Use slots (`"slot": "strip"`) instead of coordinates where you can. COMPONENTS.md lists every param.
4. **Check.** Run `reelkit check <dir>`. It works before any voice exists: timing is planned at 2.9 words per second. Fix every ERROR line it prints (component, time range and box are given).
5. **Draft.** Run `reelkit build <dir> --draft` and look at `out/review9.jpg`. Make at most one revision. Only changed scenes re-render.
6. **Full build.** Run `reelkit build <dir>`. It also runs these gates:
   - the attention check (frame 0 lit, no black frames, no freeze, −14 ±1 LUFS, true peak ≤ −1)
   - loop SSIM
   - music at least 18 dB under the voice on every line. The bed is lowered automatically when a line is short of that.
   - the vs-reference sheet (timeline `vsref {dir, pairs: [[ref frame, our anchor]]}` compares matching beats)

## What the build does, step by step
| step | what |
|---|---|
| plan | voice plan: per-line voice and speed (line → style `speeds[role]` → style speed), gaps (line `pause` / `gap` → idea / sentence / line gaps) |
| voice | Kokoro (style `voice.voice`, default `am_michael`; `voice.lang` is the lang_code, e.g. `h` for Hindi G2P; `voice.say_field` picks the spoken field, e.g. `say_deva`; `voice.speed_range` clips auto speed; `voice.gap_floor` sets minimum gaps after sentences, questions and group changes; timeline `voice.by_line {id: {role, speed, split, say_deva}}` overrides lines without editing lines.json) in **one warm process**, 2 lines at a time (`voice.threads`, default 2; G2P is serial, inference parallel). Each sentence is voiced alone, edges are trimmed to 30 ms and inner pauses capped at 0.45 s. Auto speed holds 3.0–3.4 words/s. Kokoro's own word times are saved with each line (`kw` in the manifest). Cached per line. Swap the voice with `voice.voice` and re-run `--only voice,words --force-voice`. |
| words | **Kokoro word times** (default `voice.timing: "kokoro"`, plain numpy, 0.2 s): English from Kokoro's token timestamps, other languages from its phoneme durations split at spaces; aligned to the script text. A line voiced before this change (no `kw`) falls back to whisper. `voice.timing: "whisper"` (or `--timing whisper`) keeps the old faster-whisper path. |
| vcheck | the whisper accuracy check, in the background beside the render (`uv run --offline`, niced, 4 threads; `voice.whisper {model, check_model, lang, min_acc}`; check_model defaults to `model`, the one min_acc was calibrated on). Cached per line by wav hash. Merges `acc`/`heard` into words.json; lines below `min_acc` are listed for re-voicing (`voice_check` in report.json). Off in drafts unless `--check-voice`; `--no-voice-check` skips it. |
| retime | assembles voice.wav (each line at −16 LUFS, breaths at commas), then resolves every anchor to seconds and writes `build/resolved.json` and SRT cues |
| check | box check at 8 Hz, as above |
| render | headless Chrome (3 workers, `timeline.workers`) draws `window.render(t)`; frames are grabbed over CDP as **PNG** (lossless; drafts use JPEG) and piped to x264 crf 14 preset faster, yuv420p, BT.709 matrix and tags, GOP = chunk. Chunks are cached per 90 frames: each piece's hash covers only the scenes and components active in it, the camera keys around it, the component files it uses and the lines on screen near it (`py/render_cache.py`). Runs at the same time as mix and the box check. |
| mix | voice compressed to −16 LUFS. The Epidemic music bed is cut into sections by bar, ducked 6 dB under speech and set `under_db` (about 20) below the voice. Code-made SFX cues are added. Then **mastered in numpy** (`py/loud.py`, BS.1770 gated loudness, matches ffmpeg ebur128 within 0.05 LU): gain to −14 LUFS and a look-ahead true-peak limiter at −1.5 dBTP (`mix.master: false` turns it off; `mix.lufs`, `mix.ceil_db`). `music.smooth` tames drum hits under the voice before ducking: highpass 150 Hz, lowpass 7 kHz, acompressor (−30 dB, 10:1, 0.5 ms / 250 ms, makeup 4), alimiter 0.7, run once over the whole file. On by default for the lineart-black and studio-dark styles; `"smooth": false` turns it off, a string replaces the filter. |
| mux | `py/mux.py`: picture stream-copied (never re-encoded), AAC 256k, faststart; loudness verified with ebur128; the yt variant is an APFS clone (never a hardlink, since 22 Dec), the ig file is muxed from its own IG-encoded picture (see below). About 1 s for 60 s. `--lemo-mux` keeps the old lemo `mux.sh` path. |
| srt, cover, sheets, attention, loop, vsref | deliverables and gates, run in parallel; every number lands in `out/report.json`. Build log lines show `(from X s)`: when each step started. |

## Layout
```
reelkit                 entry: build / check / teardown → py/reelkit.py; make → py/formats/make.py; cover → py/cover_frame.py
                        (lemo-opuscar/.venv python; Kokoro from the Kokoro venv; whisper check via uv --offline)
py/reelkit.py           orchestrator: build / check / teardown, step timings, guard
py/timeline.py          anchors, sentence fractions, voice plan, assemble, resolve, SRT
py/voice_kokoro.py      warm Kokoro, 2 lines at a time, per sentence, auto speed, Kokoro word times (kw), cache
py/words.py             word times from Kokoro (snapped to the audio); --check = whisper accuracy check; whisper fallback
py/mix.py               music sections, smooth, ducking, SFX, room tone, stems, mastering
py/loud.py              BS.1770 loudness, true peak, look-ahead limiter (numpy)
py/mux.py               stream-copy mux, AAC, loudness verify, cloned variants + the IG file from its own picture
py/render_cache.py      per-90-frame chunk hashes from what is on screen
py/cover_frame.py       reelkit cover: designed thumbnail on frame 0 (engine/cover.mjs draws it)
py/teardown.py          reference reel → teardown.json + sheets
py/attention_check.py   copy of series/story-lanes/tools/attention_check.py (its 3 ffmpeg passes run in parallel)
engine/render.mjs       video / still / boxes modes, CDP PNG capture, x264 crf 14 BT.709, chunk cache, workers, --yield-lock
engine/cover.mjs        cover PNG (title, sub, tag, handle) for reelkit cover
runtime/                page.html, boot.js (camera + drift floor, scenes, keys, seam replay), core.js (drawing, eases, KaTeX-mini)
runtime/components/     fields, math, graph, ui, captions, fx (index.js = registry)
styles/                 graduate_ml, robot-noir, studio-pale (palette, fonts, safe mask, slots, motion, captions, music, voice, roles)
templates/              timeline.template.json, lines.template.json
fonts/                  KaTeX (MIT), Inter (OFL), Instrument Serif italic (OFL, licence text still to add)
```

## Timeline cheat sheet
```json
{"style": "graduate_ml", "fps": 30,
 "marks": {"land": "@hook1:tiny+0.15"},
 "cameras": {"main": [[0, {"s": 1.45, "fx": 492, "fy": 720, "tx": 492, "ty": 760}], ["@s3~0.4", {"s": 0.62, "fx": 845, "fy": 810, "tx": 442, "ty": 775}, "expo"]]},
 "scenes": [{"id": "sum", "from": 0, "to": "@s3+0.5", "camera": "main",
             "alpha": {"keys": [["@s3+0.1", 1], ["@s3+0.5", 0, "lin"]]},
             "components": [{"type": "node", "x": 300, "y": 720, "r": 105, "label": {"keys": [[0, ""], ["@land", "0.4"]]}}]}],
 "music": {"file": "curious-explainer/ES_Fragment - Lennon Hutton.mp3", "bpm": 105, "sections": [{"at": 0, "until": "@s3", "bar": 0}]},
 "cues": [{"at": "@land", "type": "blip"}]}
```
Rules that keep quality:
- **No ghosting:** fade a scene fully out before the next one's text fades in.
- **Readable text:** keep labels at 30 px or more after the camera scale.
- **Safe zone:** keep key items inside x ≤ 888 and 240 ≤ y ≤ 1248.
- **Seamless loop:** end with a `seam` scene that replays the opening scenes.

## Camera drift floor (`float`)
Every scene with a named camera also floats on a slow circle: 3 px radius, 8 s period, so 2.4 px/s, about 4 px in any 2 s. A held shot
never stops, so it passes the attention gate's freeze check (n 0.003, 2 s) by construction. The offset is 0 at t = 0, so frame 0 and the loop
seam do not move. Scenes without a camera, `space: "screen"` parts and the HUD are not moved.
- timeline `"float": false` turns it off (the lineart generator writes this for `"look": "classic"`, which is meant to hold still);
  `"float": {"r": 4, "T": 10}` tunes it. Style `"motion": {"float": ...}` does the same per style; the timeline wins.
- Code: `runtime/boot.js` camAt(). The chunk cache hashes the setting.

## Cover frame (`reelkit cover <reel-dir>`)
Puts a designed thumbnail on frame 0 (1/30 s) of the finished reel; the video then plays as built. Run it after the build.
- Input: `<reel-dir>/cover.json`, e.g. `{"title": "5 *papers* every AI engineer must know", "sub": "explained in 2 minutes", "tag": "AI EXPLAINED", "bg_at": 2.2}`.
  `*word*` is highlighted. `bg_at` takes a dimmed frame of the reel at that second as the background (omit for pure black).
  Other keys: `dim`, `hi`, `subColor`, `handle`, `px`, `y` (see `engine/cover.mjs`). The layout stays inside the 4:5 grid crop (y 285–1635).
- `py/cover_frame.py` renders the PNG with `engine/cover.mjs` (playwright), overlays it on frame 0 of `out/<name>-ig.mp4` and `-yt.mp4`
  in place (video re-encoded x264 crf 18, audio copied) and writes `out/cover.jpg`.

## Speed (15 Dec rebuild of the build pipeline)
Measured on the M3 Air (8 cores, 16 GB), cold = nothing cached (voice, words, chunks), with other agents' jobs often running.

| step | before | after | what changed |
|---|---|---|---|
| voice (60 s reel) | 19.8 s | 18–20 s | 2 lines at a time (inference parallel, G2P serial); no model load at all when every line is cached (was 15 s). MPS fails in Kokoro (aten::angle), so CPU. |
| words | 36 s (whisper small) | 0.2 s | Kokoro's own word times, snapped to the audio edges; whisper only as a background check |
| vcheck | (was the words step) | 40–60 s, overlapped | beside the render, cached per line by wav hash, skipped entirely when every line is already checked |
| check | 5.5 s | 1–9 s, overlapped | runs beside the render; an error stops the render |
| render (60 s) | 33.5 s | 24–53 s, overlapped | PNG frames over CDP, one x264 encode (crf 14) that is final; per-90-frame chunk cache by what is on screen; 3 workers |
| mix | 10.7 s | 2–10 s, overlapped | numpy loudness (no ffmpeg passes), vectorised ducking, each file decoded once; mastered to −14 LUFS / −1.5 dBTP in the mix |
| mux | 21.9 s | 1.0 s | picture stream-copied, AAC only; ig/yt are hardlinks |
| cover, sheets, loop, attention | 17.4 s in a row | 7–9 s, parallel | parallel threads; attention runs its 3 ffmpeg passes at once |

| build | before | after |
|---|---|---|
| 50 s lineart reel (ml-types-v2), cold | 81 s with the voice already cached | 59.5 s from nothing (148 s with another agent's TTS at 300 % CPU) |
| same, rebuilt with nothing changed | about 60 s | 29 s (15 s of it was a needless Kokoro load, now gone) |
| 60 s ChatGPT remake, cold | 145 s | 62 s after the voice (82 s in all) |
| 60 s, all lines and chunks cached | about 45 s | about 12 s |
| 126 s five-papers, re-timed (render all) | — | 439 s, but the render waited on 3 production builds (yields to production) |
| 3 min Hinglish, cold | 750–830 s clean (voice 60, whisper medium 330–400, render 150, mux 110) | 749 s, of which vcheck (whisper medium, Hindi) was 683 s in the background; the picture was ready at 437 s |

Quality (60 s ChatGPT remake, 10 frames, each final against lossless PNG frames of its own timeline):
PSNR 44.79 → 44.92 dB, SSIM 0.9962 → 0.9974. The old path encoded twice (chunks, then the mux re-encoded); the new one encodes once from lossless frames.
Loudness −14.0 LUFS, true peak −1.3 to −1.5 dBTP on every build. Loop SSIM 0.93–0.99.

Camera drift floor: every scene with a named camera also floats on a 3 px circle every 8 s (2.4 px/s), so a held shot never reads as a
freeze to the attention gate (the old double encode hid such holds behind encoder noise). Timeline `"float": false` turns it off.

Flags: `--bench` (yields to production builds: /tmp/reelkit-prod.lock), `--check-voice` (vcheck in drafts), `--no-voice-check`,
`--lemo-mux` (old mux), render.mjs `--enc vt` (VideoToolbox: faster, 2 dB worse), `--frame jpeg|png`, `--crf`, `--preset`, `--workers`.
Config: `voice.timing` ("kokoro" | "whisper"), `voice.threads`, `voice.whisper.check` ("background" | "inline" | "off"), `voice.whisper.check_model`,
`mix.master` (false = no mastering), `music.smooth` (true / false / an ffmpeg filter; default on for lineart-black and studio-dark).

Held back: motion blur (costs a render per sub-frame); VideoToolbox as default (−2 dB); Kokoro on MPS (unsupported op).

## Cheap finals and gates (22 Dec 2026, PIPELINE-AUDIT C1–C3)
- **Cache keys v3** (`py/render_cache.py`, cache dir `build/chunks/<res>v3`): a piece hashes only the media entries its
  components use and only the style keys that reach the picture (not name/about/music/voice). A photo swap re-renders only
  the pieces that show it (r27: 95/98 reused, was 0/98; r26: 98/101, was 0/101). Pieces that read no absolute time (no R.abs /
  R.dur / R.RT component, no seam, no camera float drift) are keyed by scene-local time, so a re-voice that shifts later scenes
  by whole frames reuses them (r26 simulation: 41/101 reused, was 15/101). The first build after the change renders everything once.
- **Grade inside the chunks**: `post_grade` now runs in each chunk's ffmpeg (`render.mjs --grade build/grade_<res>.json`), so it
  is cached with the chunk; the separate whole-reel grade pass (~100 s on every final, even for an audio fix) is gone. Grain gets
  a per-chunk seed. `--grade-pass` restores the old pass.
- **IG file from the same pass**: a full build of a reel with an `ig` variant also encodes every chunk at IG settings
  (rules.json `encode_ig`: crf 19, maxrate 12M, medium) into `out/video_ig.mp4`; mux joins it with the same audio into
  `out/<name>-ig.mp4` (scratch file + rename; re-encoded to fit if over 90 MB). A cached chunk with no IG segment yet gets one by
  a 3 s transcode of its master segment. `--ig-copy` = the old way (ig = a clone of the final).
- **Gates on finals** (IG Studio reels only, i.e. under series/ig-studio): a non-draft build is refused unless
  `tools/preflight/lint.py` passed on these inputs (`out/lint.json`) and, for a reel's first final, `taste/APPROVED.json`
  exists (tools/tastegate). Waive `G-lint` / `T-taste` in the reel's `rules.local.json` with a reason. A draft build runs the
  lint at its end (`--no-lint` skips it).
- **Box check** (`reelkit check`, the build's check step): an IG Studio reel is checked against rules.json (bottom 1536, top 270,
  the button rail x 918 below y 1100, text ≥ 28 px); the style's narrower zone (888/1248/240) is only a warning there.

## Format templates: one script file, one command (`reelkit make`)
```
cp tools/reelkit/formats/script.template.json <reel-dir>/script.json   # edit: title, hook, beats (say + visual tags), end
tools/reelkit/reelkit make lineart <reel-dir>                          # no flags
```
`make` runs the format's generator (script.json → reel.json → lines.json + timeline.json), then `reelkit build` (voice, words, box check, render, mix, mux, cover, sheets, attention, loop). It prints and writes `out/make.json`: the ig/yt files, cover, review9, duration, the words-per-second range, whisper lines below 0.9, the attention verdict, frame-0 luma, LUFS, true peak, loop SSIM and seconds per step. It exits 1 if a gate fails. A long-form `reel.json` (explicit items and positions) is used when there is no script.json.

**lineart** (style `lineart-black`, generator `py/formats/lineart_explainer.py`, the "Every ML Algorithms Explained" look). Its script schema and tag list are in `formats/script.template.json` (`_help`). Gates are passed by construction:
- **Frame 0:** the big hook (white Inter on a purple band, with a white highlight box) over a drawing already in motion, since draw-ons start at −0.7 s. Frame-0 luma is about 45; the gate is 25 and our floor is 40.
- **Never black:** a #1C1C1C graph-paper grid (`bg.paper`) is on every frame, which is about 10% non-black pixels; blackdetect needs more than 2%. The header, the algorithm name and the typed caption are always on, and caption cards hold until the next one.
- **Never static:** every scene has a floating camera (±7 px sideways each second, and a push of 0.25% per second, capped at 3%).
- **Safe positions are fixed:**

  | element | y |
  |---|---|
  | header | 262 |
  | handle | 425 |
  | name | 520 |
  | stage | 600–1080 (x ≤ 850) |
  | caption | 1150 |
  | source | 1232 |

  The hook marker shrinks to fit within 3 lines and x ≤ 888.
- **Slots:**
  - re-hook (`"rehook": true`): a question mark and a thinking figure;
  - end loop: the names as a purple recap row plus the CTA pill, then a seam back to frame 0 (SSIM about 0.99).

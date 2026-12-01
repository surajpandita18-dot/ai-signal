# The AI Data Heist: handoff notes

Fern-style investigative YouTube documentary (~10:56) + 5 Shorts for @thinksafari. Branch `claude/ai-data-heist-doc`. Last updated 1 Dec 2026.

## Where things are

| What | In this repo | Only on the Mac (not pushed) |
|---|---|---|
| Final script (YouTube REC 01–07 + 5 Shorts + packaging) | `SCRIPT.md` | — |
| Visual style, transitions, music map, Epidemic shortlist | `PRODUCTION-PLAN.md` | — |
| Scores for every stage (topic → voice → visuals) | `SCORECARD.md`, rubric in `/video-scoring.md` | — |
| Sources for every claim (⟳ = re-check on publish day) | `factcheck.md` | — |
| Voice edit: retake cuts, pickup splices, English transcription | `audio/cut.py`, `audio/splice.py`, `audio/tx.py`, `audio/edl.json`, `audio/words-raw.txt` | Recordings `voice-raw.m4a`, `pickup-raw.m4a`, `voice-edit2.wav`, `voice-clean.wav` in `~/Projects/ai-signal/scripts/ai-data-heist/audio/` |
| Remotion video (1920×1080, 30 fps) | `video/src/` (kit.tsx = Evidence Room design kit, timeline.json = locked line/word times, sections/S1–S4) | `node_modules` (symlinked from the blueprint reel), fonts, `public/audio`, renders in `out/` |
| Music + SFX | — (licensed, never commit) | Epidemic Sound, Personal plan, YouTube + Instagram connected |

Voice recordings and Epidemic files are deliberately not in this public repo.

## Status

- Done: script v2.1 (QC round 2 + fact-check), voice cut + pickups + clean (stage 6 scored), visuals for all 4 sections built by 4 builder agents and fixed by 4 reviewer agents (every D/E category ≥ 8), full silent render.
- Next: download the 14 Epidemic tracks + 8 SFX (shortlist in PRODUCTION-PLAN.md), pick A/B per section against the voice, build the music bed + SFX, mix to −14 LUFS (voice 18–22 dB over music; silence on "Nobody put up a sign." and the ending), final render, final QC on full motion.
- Waiting on Suraj: 3 screen recordings (ChatGPT Data controls on phone, YouTube Studio third-party training on laptop, Instagram account privacy) to replace the recreated settings screens.
- Before publish: re-check ⟳ rows in factcheck.md (ANI appeal hearing 5 Dec 2026, NYT ruling, Anthropic statement wording, Proof News headline).
- Then: the 5 Shorts (scripts ready in SCRIPT.md; record each separately).

## Latest (v4, 1 Dec 2026 evening)

Final cut is v4 (11:11). Pipeline, in order:
- `audio/v2/build4.py`: cuts 2 repeats from the v3 voice and re-paces 29 lines with PSOLA (±5%, pitch kept). Writes `f34.json` (v3→v4 time points).
- `audio/v2/process4.py`: voice chain → `voice-stem-v4.wav`.
- `video/src/warp.json`: final picture time map (warp3 ∘ f34, linear). Rendered with `node render.mjs Final`.
- `music/bed_v4.py` + `audio/v2/sfx3.py`: re-time the bed and SFX.
- Mix as in SCORECARD.md "v4".
- `audio/v2/srt.py` → `.srt` → `video/src/captions.json` → `node render-captions.mjs` (ProRes 4444 alpha) → ffmpeg overlay at crf 16.
- `audio/v2/verbatim.py`: catches repeats that normal Whisper drops. Always cross-check with the waveform.

Still open: 5 Shorts (Suraj records tonight), 3 bonus clips, the Humanizer QC pass, and the ⟳ re-checks on publish day.

## How to run (from `video/`)

- Stills: `node stills.mjs S2 182.5 190` (global seconds) → `stills/S2/`
- Section render: `node render.mjs S3` ; full: `node render.mjs Doc` → `out/Doc.mp4` (silent)
- Remotion needs node_modules (copy/symlink from `reels/reward-hacking`) and the Playwright headless shell (see `browser.mjs`).
- Timeline is locked to the edited voice: never re-cut the audio without regenerating `src/timeline.json` (sections use `L(id)` and `wordAt()`, plus a few hard-coded times noted in SCORECARD.md).

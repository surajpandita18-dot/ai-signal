# preflight: catch QC's usual mistakes before the final render

One command runs the measurable part of FAST-LANE.md's preflight (#1–11) and QC-MISTAKES.md's check kit (K1–K15)
on a render, so the independent QC only has tone and story left to judge.
Built 20 Dec 2026 (FREE-PIPELINE-RESEARCH.md, adoption #1 "preflight as code").

```bash
# the 540p draft: picture, captions, zones, stems, text; no whisper (~10–20 s)
python3 ~/Projects/ai-signal/tools/preflight/preflight.py reels/<reel> --draft
# the final: everything, including whisper large-v3 vs lines.json (~40–60 s for 65–120 s reels)
python3 ~/Projects/ai-signal/tools/preflight/preflight.py reels/<reel>
python3 ~/Projects/ai-signal/tools/preflight/preflight.py reels/<reel>/out/<name>.mp4 [--lines lines.v1.json] [--srt x.srt] [--voice stem_voice.wav]
```

- A reel folder picks the newest IG render in `out/` (skips `*full*`, `video.mp4`, `old-*`, `-yt`; with `--draft` it picks `*draft*`).
- Defaults come from the reel folder: `lines.json` (or the `lines.v*.json` that best matches the audio), `out/subtitles_en.srt`,
  `out/stem_voice.wav`, `out/stem_music.wav`, `CAPTION.md` (the `## Instagram` part), `timeline.json`, `FACTCHECK.md`/`SOURCES.md`.
- **Writes next to the video:** `PREFLIGHT.md` (one PASS/FAIL/WARN row per check, then evidence with timestamps),
  `preflight_contact.jpg` (1 frame/s with the words being said, safe-zone guides, red frame = FAIL second, amber = WARN),
  `preflight_thumbs/` (zone crops for every WARN), `preflight_words.json` (what whisper heard).
- **Exit code** 1 on any FAIL, 0 otherwise (2 = bad path). Fix every FAIL; open the thumbnail of every WARN.
- `--outdir DIR` and `--name X` keep outputs elsewhere / side by side (`PREFLIGHT-X.md`). Use `--outdir` for a reel someone else is building.
- `--words preflight_words.json` reuses an earlier transcript of the same audio (picture-only fix), `--ref-cuts N` compares the cut count with the reference,
  `--max-dur` (default 75 s), `--debug` writes per-frame metrics (`preflight_frames.tsv`) for tuning.

Needs only ffmpeg/ffprobe and stdlib Python. Whisper runs through `uv run --offline --with faster-whisper`
(the uv cache reelkit already uses; nothing is installed) with the cached `Systran/faster-whisper-large-v3`
on the Apple GPU (ctranslate2 MPS, float16, ~4x faster than 8 CPU threads; falls back to CPU int8). No ggml/mlx model is on the Mac.
Whisper starts first and runs beside the picture checks.

## Checks

| ID | Check | How | FAIL / WARN | Rules |
|---|---|---|---|---|
| K1-spec | 1080x1920, ≤90 MB, h264/yuv420p, 30 fps, duration | ffprobe | FAIL: wrong size, >90 MB, >180 s, no audio · WARN: codec/fps, over `--max-dur` | QM34, FL#9 |
| K1-loud | -14 LUFS, true peak ≤ -1.5 dBTP | `ebur128=peak=true` | FAIL: off by >2 LU or TP > -1.0 · WARN: off by >1 LU or TP -1.5…-1.0 | QM34 |
| K2-cover | frame 0 lit and has text, held to 0.9 s | luma + edge cells, no cut in 0–0.9 s | FAIL | QM15 |
| K4-black | black frames | luma < 12 with no edges, ≥0.2 s | FAIL | QM3 |
| K4-blank | mostly-empty stage | edge cover < 2.5% of y 270–1536 (caption line masked) on a near-uniform field (luma spread < 22); text on a dark card is allowed | FAIL: ≥3 s, or ≥2 s with ≥1 s of nothing moving · WARN: ≥0.5 s (typing beats land here) | QM3, FL#5 |
| K5-holds | no change > 2.5 s | 10 fps, 30 px luma blocks, caption line masked: a change = ≥1% of blocks jump >15 levels in 0.1 s (card swap, pop, punch-in, cut). Slow drift does not count. The final CTA hold is exempt | FAIL: > 4 s · WARN: > 2.5 s | QM6, FL#4 |
| K5-reveal | gap > 6 s with no reveal | reveal = hard cut (mean block change > 25 ≈ ffmpeg scene 0.25) or a new element over ≥5% of the frame | FAIL: gap > 6 s · WARN: a run > 12 s with no hard cut, cut count off the ref by >20% | QM6, QM19 |
| K10-luma | brightness | mean luma | WARN: mean < 55 or < 45 for > 3 s | QM29 |
| K3-captions | caption line in the safe zone | pixel scan: the row band (y ≥ 900) that holds text in most frames is the burned-in caption line; compared with the `captions` y in timeline.json | FAIL: line below y 1536 · WARN: off the 1400–1440 baseline, or no line found | QM13, FL#1 |
| K3-top / rail / bottom | text in the top 270 px, right 15% (x ≥ 918, y ≥ 1100), bottom 20% | vertical-stroke edges (horizontal derivative, so ruled lines, sheet edges and axes don't count) in 10–70 px bands with near-empty rows and a plain backing above and below (text lines have air; photo texture doesn't). Runs ≥0.6 s, up to 4 thumbnails each | WARN (heuristic) | QM12, QM13 |
| K6-words | every word heard as written | whisper large-v3 (mix, beam 1, no prompt) diffed with lines.json `say`. Ignored: number/digit forms, joined words (OpenEvidence), same-sound spellings (Bret/Brett) | FAIL: a confidently changed or missing first word of a line (clipped onset), a changed name, any other changed word · WARN: an unclear word (p < 0.5), a small word, a contraction, an extra low-confidence word (an SFX heard as speech) | QM7, QM35, FL#3 |
| K6-srt | subtitles match the take | SRT text vs lines.json; cue starts vs heard words | WARN: < 90% text match, cues after the end, timing > 0.4 s off (an SRT from another render) | QM32 |
| K7-onset | no clipped line starts | voice stem, 5 ms windows: ≥100 ms of digital zero, then > -45 dB within the first 10 ms (a take with pre-roll goes zero → ~-80 dB for 20–80 ms → speech) | FAIL | QM35, FL#3 |
| K7-air | air before question lines | heard gap before a line ending in "?" | WARN: < 0.3 s | FL#7 |
| K8-air | dead air and tail | mix < -45 dB for ≥0.4 s; speech gaps > 0.8 s; tail after the last word | FAIL: digital silence in the mix, tail > 1.5 s · WARN: gaps > 0.8 s (confirm planned), tail > 1.2 s | QM27 |
| K9-bed | music 18–22 dB under the voice | stems, per voice phrase, voiced windows only | FAIL: any phrase < 8 dB · WARN: median outside 18–22 | QM25 |
| K13-abs | absolutes | always / never / every… / first ever / only / nobody / no one / biggest / largest in lines and on-screen text (timeline) | WARN when not hedged or in FACTCHECK | QM1 |
| K13-quotes | quotes verbatim and sourced | quoted text in lines, on screen and in the caption must appear in FACTCHECK.md/SOURCES.md (the reel quoting its own line is fine) | FAIL | QM8 |
| K14-caption | caption ≤2,200, ≤5 hashtags, one CTA | `## Instagram` part of CAPTION.md + the last 6 lines | FAIL: > 2,200 chars, two CTAs in the voice · WARN: > 5 hashtags, more than one CTA type across voice + caption | QM18, QM23 |

**Stems from another render.** The voice stem is matched to the video by envelope correlation (> 0.6) and length.
If it doesn't match (r23's `out/stem_*.wav` are v3's, so they don't fit v1), K7-onset and K9-bed are skipped with a WARN
and K6's first-word check stands in for the onset check. K6-srt flags an SRT from another render the same way.

**Not automated** (still by eye on `preflight_contact.jpg`, or QC): picture matches the word (QM5), repeated assets (QM26),
text size (QM2), text over text (QM4), contrast (QM14), on-screen numbers = voice (QM24), cover spoilers (QM17), SFX masking (QM37).

## Calibration (20 Dec 2026)

| Render | Result | What it found |
|---|---|---|
| r23 v1 `out/r23-openevidence.mp4` (119.8 s) | **FAIL**, 4 FAIL / 13 WARN | captions at y 1580–1620 (bottom 20%; timeline says 1425 → video is from an older build) · blank sheet 23.9–27.5 s · holds 72.5–77.4 and 88.1–92.4 s (> 4 s) + 5 more > 2.5 s · clipped "Then" 23.5 s (heard "And"), "(So) a" 51.5 s, "Then" 78.8 s · 3 runs > 12 s without a hard cut (9.9–23.9, 72.3–86.4, 87.8–100.1) |
| r23 v3 `out/r23-openevidence-v3.mp4` (119.7 s) | **PASS with warnings**, 0 FAIL / 14 WARN | captions at y 1410–1440 · onsets clean · "So" at 54.4 s unclear (p 0.41; also missing on a stem re-listen) · bed 16.6 dB · TP -1.4 · 7 hashtags · 2 CTA types · top-zone text incl. the cover's "A FREE AI FOR DOCTORS" at y ~230 · chart labels below y 1536 |
| r23 v3 as a 540p draft, `--draft` | PASS with warnings, 11 s | the same picture findings as the full-size run |
| r24 `out/r24-instinct.mp4` (65.4 s, run with `--outdir`, nothing written in r24) | FAIL, 1 FAIL | "So what did investors…" heard confidently as "But" at 15.9 s |

Every FAIL matches a QC finding; every WARN on v3 is a real rule hit that QC judged minor.
The onset rule was checked on 22 reels' voice stems (0 hits on r11–r23; r23 v1's own stem was overwritten by v3, so a synthetic
trim of v3's b5 pre-roll was used: flagged at 25.7 s).

**Speed** (M3 Air, with another reel rendering): picture checks 9–30 s, whisper 39–52 s on the GPU, total 41 s for 120 s (v3) and
53 s for 65 s (r24). `--draft` 10–20 s.

**Known false alarms left:** the zone scan still calls some photo detail text (a shoulder against a blue wall, bookshelves) in
the narrow right rail; typing beats on a blank card show as WARN under K4-blank; whisper mis-hears soft first words at p < 0.5
(WARN, listen once). All are WARN, never FAIL.

## Tuning

Run with `--debug --words preflight_words.json` to re-score in seconds without re-transcribing, and read
`preflight_frames.tsv` (per frame: luma, edge cover, block change, cut/reveal/change flags, zone scores).
Thresholds sit at the top of each check in `preflight.py`. When QC finds a new measurable mistake, add it as a check and add a
row to the calibration table.

# Fast reel pipelines: research and a 7–8 minute remake lane

Written 14 Dec 2026, from reading only (no installs, downloads or clones).
Goal: Suraj sends a reference reel, and a high-quality @thinksafari remake is ready in **7–8 min end to end** (today it takes hours).

Our measured costs: full 1080x1920 36 s canvas render = **18 s** on the M3 Air. Kokoro-82M for 12 lines = **~20 s**.
So machine time is under 1 min. The hours go to agent work: teardown, scripting, a hand-written ~48 KB `film.js` per reel, and several review rounds.

**Main finding.** Every fast system in this survey does two things. It stops writing new animation code per video: it fills templates, props, a registry or a style file instead. It also replaces most screenshot critique with deterministic checks. The best-measured example is EcoVid. In native VLM-agent traces it found that **75% of model calls and tokens went to bookkeeping** (screenshot critique, frame probing, timestamp parsing) and only ~15% to animation code. Moving that bookkeeping into code cut calls from ~30 to ~12 per video and time to ~10–12 min, even though EcoVid still *writes code from scratch*. If we fill `timeline.json` rather than writing code, those 10–12 min should fall to the 7–8 min we want.

---

## 1. Survey table

| Name | URL | Approach (ref → template; reuse; QC) | Speed claims (as reported) | Licence | What we should steal |
|---|---|---|---|---|---|
| **reelmimic** | github.com/edenfunf/reelmimic | Closest to our goal: clones a reference video. `analyze.py` is a script, not an agent: yt-dlp download → `report.json` (shot count and lengths, BPM/beats, transitions, framing, palette, camera moves), plus `sheet_1fps.jpg` and `sheet_scenes.jpg` contact sheets. `fingerprint.py` measures cut/beat phase, cadence, tension peaks. faster-whisper is used "only as a ruler" to align known lyrics. A styling agent writes `STYLE.md` + `route.json` (picks one of 7 engines), and a planner writes `plan.json` + `STORYBOARD.md`. `fingerprint.py plan-check` tests whether the plan cuts as often as the reference, and `compare.py` gives a shot-by-shot diff. Styles are one Markdown file each, with no code. QC: a separate reviewer agent in a fresh context; only `blocker` issues loop; every "fixed" claim needs before/after crops; round limits (fast mode 2/2/1). Up to 6 parallel builder agents. | 30 s, 9-shot film: **79 min fast mode, 222 min fine mode** (after plan approval). Most of that is agent build work (its painted engines are slow). | MIT (third-party assets keep their own) | (a) Teardown as a **script, not an agent**: report.json + 1 fps sheet + per-scene sheet. (b) `plan-check`: compare our cut rhythm with the reference by number. (c) A reviewer that never grades its own work, blockers-only loop, before/after crops as proof. (d) Fast mode = fixed low round limits that list what is left rather than loop. Its 79 min shows that agents *building* shots is the bottleneck, so we must not build. |
| **HyperFrames** (HeyGen) | github.com/heygen-com/hyperframes | HTML + GSAP/CSS/Lottie compositions with `data-*` timing attributes. Headless Chrome seeks each frame and FFmpeg encodes it (deterministic). **~450-block registry** (`npx hyperframes add <name>`): transitions, captions, charts, maps, 3D. CLI: `lint`, `inspect`, `check`, `diff`. | No render-speed claims. Deterministic output. | Apache 2.0 (`reverse start` needs HyperFrames Pro) | The registry idea: components installed as editable source, chosen by name. `lint`/`inspect` before render. `diff <ref> <out> --at t,…` compares moments without a full render. |
| ↳ **/reverse-any-video** skill | same repo, `skills/reverse-any-video` | Probe → set exact fps/size → `measure cuts` (catches jump cuts and punch-ins that ffmpeg's scene score misses) → cut time = **frame ÷ fps, rounded down** → read consecutive frames around each cut/entrance (sparse sheets miss 1–3-frame flashes and dissolves) → rebuild text/graphics as code → `diff` at a few timestamps during build → render → diff once more, fix, **stop** → `REVERSE.md` (what is exact, what is approximate). | none | Apache 2.0 | Frame-accurate cut times (floor to frame). A "dense look" only around cuts, sparse elsewhere. One fix round after the final diff, then stop. A short `REVERSE.md`-style note per remake. |
| ↳ **/style-sampling** skill | same repo | A series = a pulled template + `series/<name>/REMIX.md`. Per episode only the topic, voice and (sometimes) face change. Structure, pacing, look, graphics and sound stay fixed. Pulled templates are checked against verified files and never rebuilt from memory. Two human gates: storyboard and draft. One retry on a failed job, then ask. | none | Apache 2.0 | **Style = frozen kit + REMIX recipe.** The agent never re-derives the look. "One retry, then ask" as our failure rule. |
| ↳ **faceless-explainer** skill | skills.sh/heygen-com/hyperframes/faceless-explainer | Text/brief → `BRIEF.md` → `frame.md` (design system) → `STORYBOARD.md` + `SCRIPT.md` (user-gated) → `audio_meta.json` (TTS) → per-frame HTML, **one sub-agent per frame in parallel** → render (user-gated). Gate after every step. Sweet spot 30–90 s. | none stated | listed as part of the Apache 2.0 repo (verify) | Parallel per-scene workers once timings are locked. Design system written once, before any scene. |
| **Remotion** (+ templates) | remotion.dev; github.com/remotion-dev/template-tiktok | React compositions driven by **props JSON**. The common Claude Code pattern: make the composition read text and colours from props, then batch-render one props file per video (`--props file.json`). `template-tiktok` makes word-timed captions with whisper.cpp (`sub.mjs`). A practitioner (Level Up, "HyperFrames vs Remotion") ran a daily reel series on Remotion past Day 17, one reel at 1.1 M IG views. | No per-video minutes published. | Remotion licence: free for individuals and companies of **≤3 people**, commercial use OK. Otherwise a company licence. | We already have the equivalent (`timeline.json` = props). Steal the rule **"one composition, many props files"**: an LLM writes only JSON. Steal word-timed caption JSON as a standard output of the audio step. |
| **Motion Canvas** | github.com/motion-canvas/motion-canvas | TypeScript generator-based scenes, an editor with live preview, built to sync animation to a voice-over. | none | MIT | The idea of naming time events in the voice-over and binding animations to them (see EcoVid anchors below). No need to adopt the tool. |
| **EcoVid** (arXiv 2611.40472) | arxiv.org/abs/2611.40472 · github.com/yuriYanZeXuan/EcoVid | Agent harness for narrated explainers on Remotion, HyperFrames and Manim. Three deterministic mechanisms. **(1) Symbolic TTS binding:** narration carries `[[s1]]…[[sN]]` sentence anchors (and optional `[[hl:name]]` sub-anchors), checked by a syntax gate *before* TTS. Animations are written as (sentence, φ∈[0,1]). After TTS the measured times are bound: t = start + φ·(end − start). No drift, no re-timing by the LLM. **(2) Geometry feedback:** read layout bboxes at **8 Hz without rasterising**, then check pairwise overlap (intersection / smaller area), out-of-canvas > 0, contrast and minimum font size. Merge violations per anchor into a text residual and use a text-only repair loop. Then render once with a **9-frame contact sheet** and allow **at most one** holistic revision. **(3) Cache-aware context:** compact only at fixed epochs so the prompt prefix stays byte-identical (KV-cache hits). | Per video: **10.3–11.6 min, 11–13 LLM calls, $0.21–0.28**, versus their own VLM agent at 14–20 min and 30–36 calls. Community Remotion skills: anything2explainer 55 min / 115 calls, video-shotcraft 87 min, DataMagic 13 min / 23 calls; Reels-RSI (HyperFrames) 26–30 min. Geometry at 8 Hz: **2.1 s, 94% defect recall**, versus VLM stills: 14.5 s, 34% recall. Layout defects 2.8–6.8%. | MIT (code), CC BY 4.0 (paper) | **The most important source.** Steal all three: sentence anchors + φ in `timeline.json`; a bbox lint for every component (8 Hz, no pixels) before any render; one contact-sheet VLM pass, max one revision; stable cached prefix (style + catalogue) for every agent call. |
| **VibeVideoBench** (arXiv 2610.35864) | arxiv.org/abs/2610.35864 | 239 code-driven video tasks, 9 agent systems, 1 h budget, no gen-video models. Agents build custom pipelines (ffmpeg in 96–100% of runs; Claude favours cairo; others use PIL or browser canvas). Most failures are **delivery**: 169 of 224 failed runs started the final render too late or rendered too slowly (browser capture 5–35 min). Other failures: actions/state (9.9%), timing (9.8%), continuity (10.4%), versus facts (3.7%). Spotting a defect did not reliably lead to a fixed video. | Opus finished a median 24 min early. Best strict success 76.3%. | paper CC BY-NC-SA 4.0 | Render early and often: our 18 s render is a real advantage, so render a draft by minute ~5, not at the end. Timing and continuity are the main risks, so check them by number. A "found it → fixed it → re-verified" loop must be enforced by the harness, not trusted to the agent. |
| **Code2Video** (arXiv 2510.01174, NeurIPS DL4C '25) | github.com/showlab/Code2Video | Planner → storyboard; Coder writes Manim per section **in parallel**; **ScopeRefine** debugging: line-level fix → block-level → regenerate the section. Critic (Gemini 2.5 Pro) uses a **6×6 visual anchor grid** and an occupancy table tracing each element to its code lines. | Per topic 8.8 min (GPT-5) to 15.5 min. Claude Opus 4.1: **13.8 min**. Ablation: no parallelism 5.6× slower (86.6 min); plain retry instead of scoped fixes 2.8× slower. | MIT | Parallel per-scene work, and **scoped fixes** (fix one scene's params, never regenerate the whole timeline). Anchor grid: our style files can define named layout slots (`top-title`, `mid-hero`, `lower-caption`) so the LLM picks slots, not pixels. |
| **TheoremExplainAgent** (ACL 2025) | github.com/TIGER-AI-Lab/TheoremExplainAgent | Planner (scene outline + per-scene plans) → coder (Manim) with optional RAG over Manim docs, `--max_retries`, `--use_visual_fix_code` (VLM fixes from rendered frames), **Kokoro TTS**, scene concurrency flags. 5–10 min long-form videos. | Not reported by the authors. A later paper estimates ~2–5 min per figure, Manim re-render included. | MIT | Confirms Kokoro is fine for agent pipelines. Shows that RAG over a library's docs is what writing new code costs. We avoid it by giving the agent a small catalogue, not an API. |
| **Kubrick** (arXiv 2408.10453) | arxiv.org/abs/2408.10453 | Director / Programmer / Reviewer agents writing Blender scripts. The programmer **grows its own function library** over time. | — | paper | Offline library growth: when a remake needs a visual we lack, build it *after* the lane, as a new component. |
| **MoneyPrinterTurbo** | github.com/harry0703/MoneyPrinterTurbo | Topic → LLM script → TTS (Edge free; Azure/ElevenLabs/MiniMax/Fish) → subtitles from **TTS timestamps (`edge`) or local faster-whisper (`whisper`)** → stock footage (Pexels/Pixabay) → FFmpeg. `config.toml`, batch JSONL up to 100 tasks; a failed task doesn't stop the batch. | "One click". No numbers. | MIT | Take subtitle timing from the TTS engine's own timestamps and fall back to whisper. Batch file + per-task overrides. Validate all inputs before the first heavy step. |
| **ShortGPT** | github.com/RayVentura/ShortGPT | `EditingEngine` = an "LLM-oriented video editing language": editing steps as JSON blocks; MoviePy render; TinyDB state. | none | MIT | Proof that a small JSON editing vocabulary is enough for an LLM to edit. Our `timeline.json` should stay that small. |
| **n8n reel-cloning templates** | n8n.io/workflows/6104, /9863, /19399, /2993 | 6104: Apify download → **Gemini 2.5 Pro watches the video** → a "Generative Manifest" prompt. 9863: Gemini 2.0 Flash at **1 fps** with retry logic → MiniMax regeneration. 19399: Apify **scene-detect actor finds each hard cut, one keyframe per shot → all keyframes in ONE Gemini Flash call** → per-shot framing/angle/motion/lighting + new prompts → each clip trimmed to the original shot length and joined in order. Tunable `scene_threshold`. | ~$0.03 per reel (download + split), ~$0.002 per Gemini analysis. Cost scales with cut count. | n8n Sustainable Use Licence; templates are community-made | **One keyframe per shot, all shots in one vision call.** **Keep the original shot durations** as the remake's skeleton. Poll long jobs; don't block. (We don't need gen-video. The pattern is what matters.) |
| **PySceneDetect** | scenedetect.com · github.com/Breakthrough/PySceneDetect | `AdaptiveDetector` (rolling-average content change). Official benchmark: on **AutoShot (short-form clips) 3.5 s/video**, F1 74. On BBC, F1 92. `HashDetector` is fastest. | 1–4 s per short clip, CPU | BSD-3-Clause (verify) | Use AdaptiveDetector as the main cut finder, and add an `ffmpeg scdet`/frame-diff pass for punch-ins and jump cuts (HyperFrames' warning). |
| **ffmpeg `scdet` / `select=gt(scene,x)`** | ffmpeg.org | `scdet` writes `lavfi.scd.score` per frame. Threshold default 10; good values 8–14. `sc_pass` outputs only cut frames. | real-time or faster | LGPL/GPL | A zero-dependency backup, and the per-frame score curve doubles as a "visual energy" timeline. |
| **mlx-whisper / faster-whisper** | github.com/ml-explore/mlx-examples · github.com/SYSTRAN/faster-whisper | Word timestamps of the reference audio. On Apple Silicon, mlx-whisper large-v3-turbo is reported ~2× whisper.cpp. A community M4 test: mlx ~1 s versus faster-whisper CPU int8 ~7 s for a short clip. | see left | MIT / MIT | We keep faster-whisper (already installed, language forced to `en`). Consider mlx-whisper turbo if reference transcription takes > 20 s. Benchmark both once on the M3. |

Not found anywhere: published minute-by-minute budgets for *reference → remake*. reelmimic (79 min fast mode) and EcoVid (~11 min with no reference) are the best real numbers we have.

---

## 2. Why we are slow today, mapped to fixes

| Where the hours go now | Fix (source) |
|---|---|
| An agent watches/describes the reference and writes a teardown | Script teardown: cuts + per-shot keyframes + transcript + stats in < 60 s, no LLM (reelmimic, n8n 19399) |
| Hand-writing a ~48 KB `film.js` | Fill `timeline.json` from the reelkit catalogue only. No new code in the lane (Remotion props, HyperFrames registry, style-sampling) |
| Re-timing animation to the voice by hand | Sentence anchors + φ, bound after TTS (EcoVid) |
| Screenshot review rounds that find overlaps | 8 Hz bbox lint, text-only fixes, no pixels (EcoVid) |
| Open-ended review loops | One cold VLM pass on a contact sheet, max one revision, blockers only (EcoVid, reelmimic fast mode) |
| Long prompts rebuilt each call | A frozen, cached prefix: style + catalogue + rubric (EcoVid cache policy) |

---

## 3. Target design: the 7–8 minute remake lane

### 3.1 Shape

```
ref.mp4 ──► [teardown.py: no LLM] ──► teardown.json + sheets
                                          │
                     ┌────────────────────┴─────────────────────┐
                     ▼                                          ▼
           A1 MAP (1 call): beats→roles→components   (Suraj's angle/topic, already known)
                     │                                          │
                     └──────────► A2 SCRIPT (1 call) ◄──────────┘
                                   lines.json with [[sN]] anchors
                     ┌────────────────────┼───────────────────────┐
                     ▼                    ▼                       ▼
               Kokoro TTS          A3 FILL (1 call)        fact-check (only if claims)
              + word times    timeline.json in (sN, φ)
                     └────────────────────┼───────────────────────┘
                                          ▼
                     bind times → bbox lint (8 Hz) → text-only fix (≤2)
                                          ▼
                     render 18 s → mux/music/loudness → tech checks
                                          ▼
                     A4 COLD QC (fresh context): contact sheet + numbers → pass / ≤1 revision
                                          ▼
                     final render → schedule (QC pass = approved) or "Your call" → Suraj
```

Four agent calls in the happy path (map, script, fill, QC), plus one optional fix call. EcoVid needed ~12 calls because it writes code. We should need 4–6.

### 3.2 Minute-by-minute budget (30–45 s reel)

| Clock | Step | Who | Budget | Notes |
|---|---|---|---|---|
| 0:00–0:20 | Get the reference into `inbox/<id>/ref.mp4`, ffprobe | script | 20 s | Suraj drops the file or link. If a download is needed, that happens outside the clock or is pre-fetched. |
| 0:20–1:10 | **Teardown** (parallel, see 3.3): cuts, keyframes, sheets, transcript, audio stats → `teardown.json` | script | 50 s | Whisper on the reference is the long pole, ~15–30 s. |
| 1:10–2:10 | **A1 MAP**: reads `teardown.json` + `sheet_shots.jpg` (+ the cut-zoom sheet). Labels each beat with a role from a fixed vocabulary and picks the closest reelkit component per beat → `skeleton.json` (beats, roles, durations, component ids, layout slots, transition per cut) | agent | 60 s | Output is JSON against a schema. Unknown visual → `fallback` component + a `gap` note. Never new code. |
| 2:10–3:10 | **A2 SCRIPT**: our lines for our topic in the same beat structure. Word budget per beat = ref beat duration × voice WPM (precomputed). Each sentence tagged `[[sN]]`; anchor gate checks count/order. | agent | 60 s | Suraj's angle and topic are inputs, not invented here. Hook line follows the ref hook's *mechanism*, not its words. |
| 3:10–3:40 | **Kokoro TTS** per line (parallel workers, or one warm process), then word/sentence times | script | 30 s | Kokoro English pipeline exposes token start/end timestamps (verify on our version). Otherwise run faster-whisper on our VO (~5 s). |
| 3:10–4:10 | **A3 FILL** (in parallel with TTS): fills component params, keyed in (sN, φ). Never seconds. | agent | 60 s | Can start before TTS ends because it only uses anchors. |
| 3:10–4:10 | Fact-check (parallel, only if the script has factual claims) | agent | ≤60 s | A failed claim triggers one line rewrite + re-TTS of that line (~3 s). |
| 4:10–4:25 | **Bind** anchors to measured times. **bbox lint** at 8 Hz: overlap, safe-zone, min font, contrast, off-canvas, text overflow, and "every beat has something moving within 0.4 s of its start" | script | 15 s | Violations are listed as text per anchor. |
| 4:25–4:55 | Text-only fix (≤2 rounds) by A3, re-lint | agent | 30 s | Usually 0 rounds once the catalogue is mature. |
| 4:55–5:25 | **Render** (18 s) + mux VO + style music bed (ducked) + loudness to target | script | 30 s | One heavy job at a time (Mac guard); nothing else heavy runs here. |
| 5:25–5:40 | **Tech checks**: ffprobe size/fps/duration, `blackdetect`, `freezedetect`, `silencedetect`, LUFS, caption-vs-VO word match | script | 15 s | Hard fail → back to the step that owns it. |
| 5:40–6:40 | **A4 COLD QC**: fresh context. Sees a 12–16 frame contact sheet (one per beat + hook frames at 0.0/0.5/1.0/1.5 s), the script, the rhythm diff (our cut times vs ref), and the lint report. Scores against the rubric; returns `pass` or blockers with beat ids. | agent | 60 s | Never the agent that filled the timeline. |
| 6:40–7:30 | If blockers: one scoped fix (params of named beats only) → re-lint → re-render (18 s) → tech checks. No second QC round: list leftovers. | agent + script | 50 s | Code2Video: scoped fixes are 2.8× faster than plain retries. |
| 7:30–8:00 | Write `REMAKE.md` (what was copied structurally, gaps, scores). Then schedule (QC pass = approved) or send to Suraj when it is a "Your call" item. | script | 30 s | |

Slack: if the fix round isn't needed, it finishes in ~6:45. The plan only holds if the four agent calls stay ≈ 1 min each: short JSON outputs, a cached prefix, and no file-reading tours of the repo.

### 3.3 What runs in parallel

- **Teardown (0:20–1:10), all at once:** PySceneDetect AdaptiveDetector + ffmpeg `scdet` score curve; keyframe extraction (mid-shot frame per shot, plus ±2 frames at each cut); faster-whisper word timestamps on the reference audio; audio stats (loudness curve, silences, optional BPM/beat grid); optional on-screen-text OCR on the keyframes. Only whisper is heavy, so this obeys the one-heavy-job rule.
- **3:10–4:10:** TTS ∥ A3 FILL ∥ fact-check. This works because FILL writes in anchor time (sN, φ), not seconds (EcoVid).
- **Kokoro lines:** per-line synthesis can be pipelined. For 12 lines the gain is small (20 s); run it as one warm process rather than 12 cold ones.
- **Sequential, never parallel:** render, and anything heavy during render. A1 → A2 (the script needs the beat skeleton). QC after render.
- **Across reels:** while reel N is in render/QC, reel N+1's teardown can run (light), but its whisper must wait for N's render to finish.

### 3.4 What to precompute once per style (not inside the 8 minutes)

1. **`styles/<style>.json`**: palette, fonts, type scale, line-length limits, **named layout slots** (Code2Video anchor-grid idea), IG safe zones, motion defaults (ease names, entrance/exit durations, transition per cut type), caption style, background treatment, music bed choice + duck level, loudness target.
2. **Component catalogue card** (`catalogue.md` or `.json`, < ~6 KB): for every component, its id, one-line "use when", param schema with defaults, which roles it can play (hook / reveal / list-item / compare / number / quote / CTA), a thumbnail, and a **`bbox(params, t)` function** so the lint never rasterises. This card + the style is the **frozen cached prefix** of every agent call.
3. **Role → component table:** for each beat role and each reference shot type (talking-head, text-slam, list-reveal, B-roll, screen-record, diagram), the default component and the fallback. A1 mostly looks up this table.
4. **Golden examples:** 2–3 approved reels as `skeleton.json` → `timeline.json` pairs (few-shot, inside the cached prefix).
5. **Voice profile:** words per minute and pause lengths for Kokoro (and for the Fish Audio clone if that voice is used, since its speed differs), measured once, for A2's word budgets.
6. **Music beds:** pre-cut loops with known beat grids and LUFS, so mux is a fixed ffmpeg command.
7. **QC rubric + lint thresholds:** overlap ratio limit, minimum font px, contrast ratio, safe zones, max seconds without motion, hook-frame rules. Version these with the style.
8. **Warm processes:** a resident Kokoro worker and a resident whisper model (load once per session), and a renderer that keeps fonts and KaTeX loaded. Cold-start costs add up across 4–5 invocations.
9. **Gap backlog:** when A1 marks a `gap`, the remake ships with the fallback. A component is built later, offline (the Kubrick idea of library growth), never inside the lane.

### 3.5 Automatic teardown: scene cuts + frame grid + transcript → timing-table draft

`py/teardown.py ref.mp4 → teardown.json, sheet_shots.jpg, sheet_cuts.jpg, sheet_1fps.jpg` (proposed name; the kit owner decides).

1. **Probe:** fps (keep fractions like 30000/1001), size, duration, audio present.
2. **Cuts:** PySceneDetect `AdaptiveDetector` (default params; ~3.5 s on short-form clips per the official AutoShot benchmark). Union it with `ffmpeg scdet` peaks ≥ ~10 to catch punch-ins and jump cuts that HyperFrames says scene scores miss, and drop cuts < 4 frames apart. **Cut time = floor(frame) ÷ fps.** Keep the per-frame score as `energy[]`.
3. **Frames:**
   - `sheet_shots.jpg`: one mid-shot keyframe per shot, 4 columns, ~270 px wide, each tile stamped with shot number + start time. This is the n8n 19399 pattern: all shots, one vision call.
   - `sheet_cuts.jpg`: −2/0/+2 frames around each cut, to read transitions (dissolve/whip/flash).
   - `sheet_1fps.jpg`: 1 fps overview (reelmimic), only if the reel has few cuts (long held shots with internal motion).
   - Hook strip: frames at 0.0, 0.33, 0.66, 1.0, 1.5, 2.0 s. The hook is where remakes win or lose.
4. **Transcript:** faster-whisper, `language="en"`, `word_timestamps=True`. Group words into sentences, then into **beats**: a beat boundary goes at each cut or sentence end; merge pieces < 0.6 s.
5. **Optional OCR** on keyframes, to get on-screen text verbatim (text-slam reels carry the message on screen, not in the VO).
6. **Stats:** WPM, mean/median shot length, cuts per 10 s, time to first cut, hook length (first sentence end), silence gaps, loudness curve, optional BPM, and whether cuts land on beats.
7. **Emit `teardown.json`** = the **timing-table draft**:

```json
{
  "ref": {"fps": "30/1", "dur": 34.2, "wpm": 182, "cuts_per_10s": 4.1, "hook_end": 2.3},
  "beats": [
    {"i": 0, "t0": 0.000, "t1": 2.300, "shots": [0, 1], "words": "Most people think…",
     "onscreen": "MOST PEOPLE THINK", "energy": 0.82, "cut_in": "hard", "role": null, "component": null}
  ]
}
```

A1 fills only `role` and `component` (plus slot and transition), looking at `sheet_shots.jpg`. Everything numeric comes from the script, so the agent cannot get timings wrong. This replaces the hand-written teardown.

**Rhythm check (reelmimic `plan-check`):** after binding, compare our beat count, cut count and time to first cut with the reference's. Flag anything > ±20% before render.

### 3.6 Where a human and the cold QC still fit

- **Suraj, before the clock starts:** picks the reference and gives the topic/angle (his gyan). Optional 20-second check of A1's beat map against the reference sheet at ~2:10, only for a new reference *type*. Off for known types.
- **Suraj, after the clock:** "Your call" items still go to him (memory rule). Everything that fully passes QC is scheduled (QC pass = approved).
- **Cold QC (A4):** always a fresh context, never the filler. It reviews only what code can't check: hook stop-power, whether each beat's visual says the line, taste/brand, "AI-look" or cheap feel, reading speed. Code already checked overlaps, safe zones, sync, loudness and black/frozen frames, so QC doesn't spend tokens on them (EcoVid: 75% of tokens were going there).
- **Fact-checker:** in parallel at 3:10, only when the script has claims.
- **Weekly, not per reel:** spot-watch 2–3 shipped remakes in full. Turn any repeated QC blocker into a new lint rule or a style default, and any repeated `gap` into a new component (keep-learning loop).

### 3.7 Guard rails so the 8 minutes stay 8

- Each agent call gets a fixed JSON schema, a word/size cap, and a timeout. A timeout uses the previous valid file + the fallback component, never a re-think.
- Retries: one, then ask (HyperFrames style-sampling). Fix scope is always named beats (Code2Video ScopeRefine).
- The harness, not the agent, enforces "found → fixed → re-verified" (VibeVideoBench gap): QC blockers carry beat ids, and the re-lint/re-render/tech-check run automatically after a fix.
- Render the first draft by ~5:00 (VibeVideoBench: late renders were the top failure).
- Log per-step wall time to `REMAKE.md` (reelmimic `timeline.py`), so we can see which minute slips.

---

## 4. Requirements this puts on reelkit (for the kit owner; not edited here)

1. Every component exposes `bbox(params, t)` and a declared param schema. Without them, the lint and FILL cannot work.
2. `timeline.json` accepts **anchor time** `{"s": "s3", "phi": 0.4}` as well as seconds. The build step binds it after TTS.
3. Named layout slots per style, and an IG safe-zone mask in the style file.
4. A `fallback` component per role, so a gap never blocks a reel.
5. One command: `teardown → (agents) → bind → lint → render → checks`, with each stage resumable from its file.

---

## Sources

- reelmimic: https://github.com/edenfunf/reelmimic and docs/ARCHITECTURE.md
- HyperFrames: https://github.com/heygen-com/hyperframes; skills `reverse-any-video`, `style-sampling`; faceless-explainer: https://skills.sh/heygen-com/hyperframes/faceless-explainer
- Remotion licence FAQ: https://www.remotion.dev/docs/license/faq; template-tiktok: https://github.com/remotion-dev/template-tiktok; props-batch pattern: https://beginnersinai.org/youtube-shorts-factory-claude-remotion/, https://apidog.com/blog/claude-code-remotion
- Practitioner, daily reels on Remotion: https://levelup.gitconnected.com/hyperframes-vs-remotion-cdb76ed7cd22 (403 when fetched; search excerpt only)
- Motion Canvas: https://github.com/motion-canvas/motion-canvas
- EcoVid: https://arxiv.org/abs/2611.40472, https://arxiv.org/html/2611.40472, https://github.com/yuriYanZeXuan/EcoVid
- VibeVideoBench: https://arxiv.org/abs/2610.35864
- Code2Video: https://arxiv.org/abs/2510.01174, https://github.com/showlab/Code2Video
- TheoremExplainAgent: https://arxiv.org/abs/2502.19400, https://github.com/TIGER-AI-Lab/TheoremExplainAgent
- Kubrick: https://arxiv.org/abs/2408.10453
- MoneyPrinterTurbo: https://github.com/harry0703/MoneyPrinterTurbo
- ShortGPT: https://github.com/RayVentura/ShortGPT
- n8n templates: https://n8n.io/workflows/6104, https://n8n.io/workflows/9863, https://n8n.io/workflows/19399-rebuild-product-focused-reels-shot-by-shot-with-apify-gemini-and-falai/
- PySceneDetect benchmark: https://raw.githubusercontent.com/Breakthrough/PySceneDetect/main/benchmark/README.md
- ffmpeg scdet: https://ffmpeg.org/doxygen/8.0/vf__scdet_8c_source.html
- Whisper on Apple Silicon: https://github.com/anvanvan/mac-whisper-speedtest, https://simonwillison.net/2024/Aug/13/mlx-whisper

Unverified here, check before relying on them: the PySceneDetect licence (believed BSD-3), Kokoro token timestamps on our installed version, the faceless-explainer licence (repo is Apache 2.0), and the full text of the Level Up write-up.

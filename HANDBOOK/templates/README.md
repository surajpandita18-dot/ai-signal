# templates/: the code behind the reels (copies, 24 Dec 2026)

These are copies (`cp`, nothing moved) of the build code on Suraj's Mac.

**Left out on purpose:**
- all media: video, audio, images over 200 KB, fonts
- Epidemic music, the voice-clone references
- `__pycache__`, `.bak` files, `.pre-2026-12-22` rollbacks, `node_modules`, venvs

The originals live under `~/Projects/ai-signal/` (see THINKSAFARI-HANDBOOK.md §18).

## What is here
| path | what | original |
|---|---|---|
| `explained-illustrated/` | Dune-style illustrated "Explained" builder: `build.py`, TEMPLATE.md (16-beat spine, steps, header/caption/chip specs), STYLE.md (the image prompt block), CHARACTERS.md (consistency rules), IMAGES.md (Canva recipe), `sample/` (Dune characters/lines/shots) | series/ig-studio/templates/explained-illustrated |
| `painting-decode/` | Painting Decoded builder: `build.py`, `pd_cbvoice.py` (Chatterbox job/pick/align), `pd_audio.py` (timing, captions, mix: bed, dips, sfx, master), `pd_render.py` (camera boxes, captions, cover, end card), `pd_director.py`, `pd_grid.py`, TEMPLATE.md, **VOICE-LOCKED-r37-episode.json** (the locked voice), `sample/episode.json` | series/ig-studio/templates/painting-decode |
| `clips-only-story/` | no-narrator story from real clips (r42), TEMPLATE.md + build.py + sample | series/ig-studio/templates/clips-only-story |
| `money-ladder/` | r15 founder "loss → turn → money ladder → twist" builder: TEMPLATE.md, assets.md (what footage to fetch per beat), build.py, `script.json` (the r15 sample; its asset paths point at r15's local footage, which is not included) | series/ig-studio/templates/money-ladder |
| not copied | notebook-doc, deal-breakdown, scandal-explainer, attention-doc, tier-board, character-beat-edit: described in TEMPLATES-INDEX.md; the code stays on the Mac | series/ig-studio/templates/ |
| `cover-v2/` | cover option generators and panel sheets (`clib.py`, per-reel scripts, README) | series/ig-studio/templates/cover-v2 |
| `_lib/` | `cover.py` (frame-0 covers, `split` / `face_number` recipes, writes cover_check.jpg with the 3:4 crop), `tk.py`, `eqtest.py`, a reelkit snapshot | series/ig-studio/templates/_lib |
| `tools/reelkit/` | the reel engine: `reelkit build/check/teardown/cover`, Python steps in `py/` (voice_kokoro, words, timeline, mix, loud, mux, render_cache, teardown, ml_cuts, grade, attention_check, remake_lib), the JS renderer in `runtime/` + `engine/`, `styles/`, COMPONENTS.md (every component param) | tools/reelkit |
| `tools/preflight/` | `lint.py` (pre-QA lint, `--gate` exits 4), `preflight.py` (K1–K14 checks + whisper), `rules.py`, `whisper_words.py`, README with every check | tools/preflight |
| `tools/tastegate/` | `tastegate.py` (3 style frames + a voiced animatic, `--approve "words"` writes taste/APPROVED.json), `cards.py`, `tb_stills.py` | tools/tastegate |
| `rules.json` | THE rules file: safe zones, text px, read time, sync, bed, loudness, SFX clearance, air, cover hold, spec, caption, IG encode | series/ig-studio/rules.json |
| `TEMPLATES-INDEX.md` | all templates with build times and the 8-step "how to add a template" | series/ig-studio/templates/INDEX.md |
| `agents/` | QC and planning agent briefs: reel-qc, yt-final-qc, yt-showrunner, yt-taste-picker, fact-checker, ig-stranger-panel, reel-director. Put them in `.claude/agents/` to use them as subagents | ~/.claude/agents, .claude/agents |
| `voice-tools/` | `pick.py` (best take by words + similarity + pitch), `score.py`, `deblip.py` (cuts Chatterbox's onset blip), `script_job.py` (Chatterbox job JSON) | tools/voice-clone |
| `fastvid-README.md`, `fastvid-STORY-RULES.md` | the YouTube fastvid engine docs and script rules (the code stays on the Mac at ~/Pojects/Thinksafari/tools/fastvid) | — |

## Paths to edit on a new machine
The code assumes the Mac layout. Search for these and replace them:

| Hard-coded | Used by | Replace with |
|---|---|---|
| `~/Projects/ai-signal` and `/Users/surajpandita/Projects/ai-signal` (repo root; `series/ig-studio/...`, `tools/...`) | almost everything | your checkout root |
| `/Users/surajpandita/lemo-opuscar/.venv/bin/python` (`REELKIT_PY` default in `tools/reelkit/reelkit`) | reelkit orchestrator | any Python 3.11+ venv with numpy, soundfile, Pillow, opencv; or set `REELKIT_PY` |
| `~/Projects/ai-signal/scripts/ai-data-heist/tts/.venv` | Kokoro + Chatterbox (voice_kokoro.py, pd_audio.py, clone.py) | a venv with `kokoro>=0.9`, `chatterbox-tts`, torch, soundfile (+ espeak-ng) |
| `tools/remake-venv` | teardown (TransNetV2/PySceneDetect) | a venv with scenedetect, transnetv2, opencv |
| `tools/voice-clone/refs/kokoro_michael_ref.wav` | painting voice | make your own 10 s Kokoro am_michael clip (VOICE.md §B). **Never use Suraj's real recordings or speaker_avg** |
| `tools/voice-clone/jobs/`, `run_until_done.sh`, `clone.py` (not copied) | Chatterbox batch runner | call `ChatterboxTTS.generate(text, audio_prompt_path=ref, exaggeration, cfg_weight, temperature=0.8)` per take yourself |
| `~/Projects/ai-signal/assets/epidemic/library/...` | music beds and SFX in episode.json/shots.json | your own licensed music and SFX paths (Epidemic files are licensed to Suraj; never redistribute) |
| `~/.cache/voice-job.lock`, mac-guard (`tools/mac-guard/queue_lock.py`) | one-heavy-job lock | remove, or keep a simple file lock |
| `uv run --offline --with faster-whisper` + cached `Systran/faster-whisper-large-v3` | preflight, pd_cbvoice align | `pip install faster-whisper`; the model downloads on first use (CUDA or CPU int8) |
| Headless Chrome via CDP (reelkit render) | reelkit | install Chrome/Chromium; Node is needed for the runtime |
| Fonts (not copied): Futura, Helvetica Neue, DIN Condensed (macOS system fonts), Montserrat + Playfair Display (OFL, Google Fonts), Inter | headers, captions, covers | install Montserrat/Playfair/Inter from Google Fonts; substitute Futura → Jost, DIN Condensed → Barlow Condensed, Helvetica Neue → Inter if the macOS fonts are missing |
| macOS-only helpers: `sips`, Swift tools (`tools/cutout`, `tools/depth`, `docclips/ocr.swift`) | image conversion, cut-outs, OCR | `ffmpeg`/Pillow for conversion; rembg for cut-outs; Tesseract for OCR |
| ffmpeg without drawtext (Homebrew build) | text is drawn with Pillow PNGs | any ffmpeg works |

## Minimal commands (once the paths point at your machine)
```bash
# illustrated Explained
python3 explained-illustrated/build.py reels/<r> --init         # scaffold from sample
python3 explained-illustrated/build.py reels/<r> --stage gen --no-render
tools/reelkit/reelkit build reels/<r> --draft                    # 540p draft + review9.jpg
python3 tools/preflight/lint.py reels/<r> --gate                 # errors block the final
tools/reelkit/reelkit build reels/<r>                             # final (-ig.mp4, cover, srt, report.json)

# painting decode
python3 painting-decode/build.py reels/<r> --init
python3 painting-decode/pd_cbvoice.py reels/<r> job|pick|align
python3 painting-decode/build.py reels/<r> timing && python3 painting-decode/build.py reels/<r> mix
python3 painting-decode/build.py reels/<r> render                # see TEMPLATE.md for draft/final flags

# taste gate + final preflight
python3 tools/tastegate/tastegate.py reels/<r> [--approve "words"]
python3 tools/preflight/preflight.py reels/<r>
```
Check each template's TEMPLATE.md for its exact flags. These copies are a snapshot, and the Mac versions may move ahead.

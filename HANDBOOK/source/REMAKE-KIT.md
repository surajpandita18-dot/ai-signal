# Remake kit: copy any reference reel, shot for shot (built on r11, 16 Dec 2026)

> Speed plan and time teardown (17 Dec, target 92% match in ~75 min heavy / ~45 min normal): REMAKE-SPEED-PLAN.md. Voice word-lock tool: tools/reelkit/py/voicefit.py.

Suraj's ask: "aise ache cheeze reusable bnao, agli baar bhi chal jaye". Target is 30–40 min for a heavy reel like r11 (70 shots, half real footage) and 15–20 min for a normal one.

## 0. Before starting (2 min, avoids the r11 stalls)
- **Disk.** `df -h /` must show more than 3 GB free. If it doesn't, delete `build/chunks` of reels that already have `out/*.mp4`, plus `~/.npm`. This cleanup is auto-approved.
- **yt-dlp.** Run `yt-dlp --version`. If YouTube gives 403, `brew upgrade yt-dlp` fixes it (Suraj approved this on 16 Dec).
- **Credits.** vidIQ credits are not needed anywhere in this kit.

## 1. Teardown, about 10 min (one agent)
- **Prompt.** Copy the teardown agent prompt from r11. The method and table format are in `reels/r11-ref-DclpjyxhKF6/REF-SHOTLIST.md` (and r10's).
- **Frames.** Open the reel in the built-in browser (Instagram is logged in, read-only). Sample the page's `<video>` into a canvas every 0.1 s and diff neighbouring frames to find cuts (±0.05 s). Save one keyframe per shot to `ref/shotNN_*.png`, plus 0.5 s contact sheets.
- **Audio.** Capture it in the page: `video.captureStream()` + MediaRecorder, saved as `ref/audio.webm`. Transcribe with `whisper-cli -m ~/whisper-models/ggml-large-v3-turbo.bin -l auto -ojf`, which gives word timings and the full transcript at no cost.
- **Output.** A shot table, the voice lines, and a "Remake recipe".

## 2. Script + facts, about 5 min (fact-checker in parallel)
- **Copy the ref's lines beat for beat** into `lines.json`, with `[[sN]]` marks at every cut-worthy sentence.
- **Always run the `fact-checker` agent.** Remakes copy the ref's mistakes. r11's ref had 3 false lines (he "came out of Palantir", "instead of apologizing", "Playboy").
- **Voice.** `reelkit build . --only voice,words`. Style `metro-doc` (Kokoro am_michael ~1.25, tight gaps) lands within ~0.5 s of a fast doc ref's timing.

## 3. Assets, about 10 min (one agent, in parallel with step 2)
- **Photos.** Wikimedia Commons; `tools/media_fetch.py` covers PD/CC0. For CC BY-SA use `curl https://commons.wikimedia.org/wiki/Special:FilePath/<File>?width=1600` and credit it.
- **Film stills.** TMDB backdrops (official stills are OK; clips need an ask).
- **Official clips.** `yt-dlp -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]" --download-sections "*A-B"`, 2–6 s each, **1080p**, because the 9:16 crop makes 720p soft.
  - Name each clip `assets/footage/sNN_<what>.mp4` after the shot it serves.
  - Log every file in `assets/SOURCE.tsv`.
- **A quote in the person's own voice.** Download the audio of the official upload, run whisper, find the line, then cut it as video plus a wav.
- **Cut-outs.** `tools/cutout/cutout photo.jpg outdir` (mkdir outdir first).
- **Busy scenes.** `tools/depth` + `tools/parallax --depth`.
- **3D props.** `assets/3d/fluent`. Copy the ones you use into the reel's `assets/3d/`: the renderer only loads files inside the reel folder.

## 4. Timeline, about 10 min
- **Start from r11's `gen.py`.** It's the template for fast documentary edits.
  - `vis(clip, photo)` uses the clip if it exists, else the photo with a Ken Burns move. So you can write the timeline and draft it before the clips arrive.
  - `shot(a, b, comps, sfx, cap, tr)` builds a shot; `tr` is the transition drawn over the shot's end.
  - `word()` is the big keyword pop. `wt('word', after)` gives word-level anchors from the voice.
  - Captions: one word at a time, automatically skipped while a big keyword is on screen.
- **Components (`tools/reelkit/runtime/components/doc.js`):**
  - `doc.media`: full-bleed photo/clip with kb, bw, blur, filter, tint, halftone
  - `doc.halftone`, `doc.word`
  - `doc.trans`: blocks, flash, glitch, bars, wipe
  - `doc.grid`: 2x2, diag3, v2, plus a pill
  - `doc.pill`, `doc.wall` (tilted 3D tile wall fly-through), `doc.hud` (drone, target, map)
  - `doc.pay` (payment screen), `doc.photo` (pinned/flying photo card), `doc.paper`, `doc.feed` (social post card), `doc.frame` (gilded painting frame for zoom-out reveals)
- **Draft.** `reelkit build . --draft --allow-check` takes about 10 s. Then make 1 fps contact sheets (`ffmpeg -vf "fps=1,scale=180:-1,tile=10x2"`) and compare them with `ref/sheet_*.png`.

## 5. Final + QC, about 10 min
- **Render.** `reelkit build .` (full render about 2–4 min for 75 s).
- **QC.** One cold QC agent judges our frames side by side with the ref keyframes.
- **Schedule.** Free slots, IG + YT, as in IG Studio.

## Lessons from r11 (why it took 3 h)
1. The yt-dlp 403 needed an update, and waiting for the OK cost about 1.5 h. Now step 0 checks it first.
2. Disk dropped to 1 GB because of other sessions' renders. Check it first.
3. 13 effects the ref used did not exist yet. They are now in `doc.js`.
4. Icon paths outside the reel folder don't load.
5. `R.key(x, y, w, h, label, px)` takes separate arguments, not an array.
6. A 16:9 ref puts text anywhere. In 9:16, keep big words inside the IG safe zone: centre at x≈500, width under ~780, y between 240 and 1248. The draft check flags every miss, so fix them in one pass.
7. Clips arrive with whatever names the downloader picks. Map them in `gen.py`'s `ALIAS` table (`shot name → clip stem, trim, focus x, keep filter`). Make a mid-frame contact sheet of all clips first (`ffmpeg -ss <dur/2> ... tile=5x4`) to set focus x, so the 9:16 crop lands on the person.
8. Fallback photos must not imply false facts. Example: Zuckerberg/Bezos used as "YC startups". Use the real subject, or a neutral shot (logo, NASA earth).

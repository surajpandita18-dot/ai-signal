# Tales of Kashmir · Ep 01 · Lal Ded (reel, 2:07)

Talking head (Suraj's own 5.5-min recording with retakes) + real/archival photos + an original Kashmiri instrumental.
Scheduled on @thinksafari for Mon 30 Nov 2026, 8:30 PM IST. Caption: see the caption draft on the Mac (`~/Projects/ai-signal/tales-of-kashmir-lal-ded-caption.txt`).

Pipeline (run from this folder; Remotion deps come from `../blueprint/node_modules` via a symlink):
1. `data/edl.json`: the best take for each line (raw in/out seconds) + the pause after it. `lead` = cinematic intro length.
2. `python3 data/cut.py`: cuts + grades the takes from the raw recording into `public/media/talk.mp4` and `data/voice-edit.wav` (frame-exact, so sound never drifts).
3. `python data/words.py medium.en`: word timings of the cut (faster-whisper, Python <= 3.13).
4. `python3 data/build.py`: subtitles (with fixes for what Whisper mishears), photos placed on spoken phrases, cards, music curve -> `data/timeline.json`.
5. `node render.mjs` (prints progress), then `bash data/mix.sh`: cleans/levels the voice, ducks and EQ-carves the bed, two-pass loudnorm to -14 LUFS.

Rules learned on this one: cut every Hindi aside and retake; keep natural pauses ("thehraav"); voice ~20 dB above the bed while speaking,
music ~10 dB under in pauses and swelling only in silences; photos only where the script calls for them; no AI or fake historical images.
Suraj's family album photos are used in the reel but are NOT in this public repo (`public/img/family/` is ignored).
Photo credits: CREDITS.md. The vaakh is Grierson & Barnett's 1920 translation (public domain).

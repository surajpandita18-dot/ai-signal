# Weekly AI briefing reel (@thinksafari)

A dark "news briefing" reel, 90–110 s, 1080x1920. Synthetic narrator, a mono-type header per scene,
serif body text with red highlights, a dated day strip, a small source line per scene, and one
minimal line-art visual per scene. Reference: `example/lines-2026-w49.json` (week 49, 2–10 Dec 2026).

All commands run from `reels/weekly-briefing/`.

## 0. One-time setup (fresh container)
    sh setup.sh                                     # fonts (npm), .cbenv (TTS), .wenv (ASR + audio)
    (cd .. && nohup python3 -m http.server 8765 >/dev/null 2>&1 &)   # serves reels/ for Playwright

## 1. Research (the part that matters)
- Window: the last 7 days, Monday to Sunday.
- Pick 4 AI stories that are concrete, surprising and checkable: security incidents, government
  action, chips and money, a strange agent behaviour. No product-launch hype, no rumours.
- Every number, date and quote needs a named source (agency, company filing, AP or Reuters, the report
  itself), backed by at least two independent reports. If a fact can't be confirmed, cut it.
  Mark approximate dates with "~". The hook must not overclaim.

## 2. Script → `lines.json`
`[["sentence", pause_after_seconds], ...]`, about 14–16 lines, at most 60 s (see `../growth/retention.md`):
- Hook: 3 one-line teasers + "All in one week." Frame 0 moves and shows the biggest story; never a static title card.
- Only the 3 biggest stories.
- Then each story in date order ("Wednesday, December second. …").
- Then 3 open questions ("So: who …?").
- End with "We'll be watching."
- Write numbers as words ("fifty-four hours") so the voice reads them right.

## 3. Voice
    ../.cbenv/bin/python gen.py                     # l_XX.wav per line (seed 7, voice_ref.wav)
    ../.wenv/bin/python build_vo.py                 # vo.wav + tok.json (word timings, pauses)
    ../.wenv/bin/python voicefix.py                 # voice_fix.wav
    ffmpeg -y -i voice_fix.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 voice_clean.wav

Check each line by transcription. Re-generate only the bad lines with `gen.py 3,7`, then re-run
`build_vo.py`.

## 4. Visuals: edit `stage.html`
- `S` (the "scene specs" block) has **one entry per line of lines.json**: header (`h`), meta (`m`), day index (`d`), source (`src`, built from `SRC`),
  visual and red-highlight words. Rewrite it for the new week; keep the count equal to the lines.
- Reuse the existing visual types: portal, log, chip, lock, week, doc, redact, rack, dais, quote, cal,
  states, spike, case, bars, grid, dots, onevs, end.
- Also update the day strip (`DAYS`) and the week header (`WEEK nn · d–d MON YYYY`).

To preview:

    node drender.js stills 1 10 30 60 90             # writes st/

Look at the stills. Nothing may overlap, and text must stay out of the bottom ~300 px.

## 5. Render + mix
    node drender.js video                           # video_raw.mp4
    ../.wenv/bin/python dmix.py                      # mix.wav (drone/pulse/ticks; music ~-24 dB under voice)
    mkdir -p out && ffmpeg -y -i video_raw.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 256k -shortest out/raw.mp4

QA:
- ebur128 should read about -14 LUFS.
- blackdetect should find no black runs over 1.5 s.
- Make a contact sheet and check it.

## 6. Cover (frame 1)
- Edit `cover/c.html`. Option `b` is the big-number hook, for example "54 HOURS".
- Run `NODE_PATH=$(npm root -g) node cover/shot.js` to write cover_a.jpg and cover_b.jpg.
- Run `sh add_cover.sh out/raw.mp4 cover_b.jpg out/briefing-wNN.mp4` to make the cover the first
  frame (1/30 s).

## 7. Schedule (vidIQ)
- Upload with `vidiq_video_upload` using localFile, then run the returned command.
- Create the draft with `vidiq_social_post_draft_create`: Instagram account 29363811309927443, an
  English caption, and sources listed in the caption.
- Slot: list the scheduled posts with `vidiq_social_post_list`, then take the first free slot on
  **Monday** (09:00 IST preferred; the usual daily slots are 13:00 and 21:00 IST). If Monday is
  full, use Sunday evening.
- Publish the draft.

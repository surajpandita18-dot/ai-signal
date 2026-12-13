# Weekly AI explainer reel (@thinksafari)

One explainer reel a week, in the multi-agent style: black stage, a white headline, an animated line-art diagram for each idea and typed serif captions.
Template: `../multi-agent-architectures/`. Copy it and rewrite the content; keep the look.

## 0. Setup (fresh container)
    cd reels/weekly-briefing && sh setup.sh && cd ..          # npm fonts+icons, .cbenv (TTS), .wenv (ASR+audio)
    git clone --depth 1 https://github.com/wyzowl/sfx-kit.git sfx-kit    # CC0 SFX
    curl -sL -o music-curiosity.mp3 https://assets.mixkit.co/music/480/480.mp3   # Mixkit "Curiosity", Mixkit Free License
    W=weekly-explainer/work-$(date +%G-W%V); mkdir -p $W && cp multi-agent-architectures/{stage.html,render.js,cover.js,audio.py,gen.py,build_vo.py} $W/ && ln -s ../../node_modules $W/node_modules
    # gen.py's voice path: change ../weekly-briefing/voice_ref.wav to ../../weekly-briefing/voice_ref.wav

## 1. Topic
- Read `topics.md`. Don't repeat a topic, and do any part 2 that was promised first.
- Score the candidates from 1 to 5 on curiosity, usefulness to builders and how well the idea can be drawn. Take the highest.
- Good topics have 3 parallel "types" or "steps" (a 4–6 item list becomes part 1 and part 2), and each gets a real-world analogy (newsroom, hospital reception, writer and editor).

## 2. Script, written to `lines.json` (`[["sentence", pause], ...]`, 12–18 lines, 50–70 s; see `../growth/retention.md`)
- **Hook (line 1):** frame 0 is a moving scene with big hook text, never a black title card (the ML explainer lost ~80% of viewers in 2 s that way). Name the topic and the promise ("Here are the five ways AI agents work together.").
- **For each type (2–4 lines):** the name, the analogy, how it works. Keep only one of pro/con or where it's used. Re-hook before the second type ("but the third one is the strange one").
- **Facts:** at most 1–2 hard numbers, each with a named source and year. Show the source tag on screen. If a number can't be confirmed, cut it.
- **Ending:** "That's five." Then the comment CTA (see `cta.md`) if it's set up. Then "Follow, so you don't miss part two." if there's a sequel.
- **Writing for the voice:** numbers as words, short sentences, English only.

## 3. Voice
    ../../.cbenv/bin/python gen.py            # ~2–3 min per line on CPU
    ../../.wenv/bin/python build_vo.py        # vo.wav + tok.json
- Transcribe the 4 lines with the lowest match ratio and check them. Regenerate a line if a word is wrong.

## 4. Visuals in `stage.html`
Design method: read `../growth/design-lessons.md` (one hero object, contrast in frame 0, a compressed headline with one accent word that changes with each sentence, grey = wrong / colour = right, show don't tell, a source card, chapter labels).
- Keep the head, the caption code, the helpers (AG, ed, arr, pkt, tagSrc, check, cross, doc), `defs` and the init/frame code.
- Rewrite `ALG` (the list of types), `mini()` (the small graph for each type), the scenes keyed by cue words, and the header text.
- Add any new Tabler icon names to `render.js`'s list.
- Preview with `node render.js stills $(seq 0.8 3.6 170)` and make a contact sheet. Nothing may overlap, captions must stay readable, and no near-empty frames may last over 1.5 s.

## 5. Render, mix, cover
    node render.js video
    MUSIC=../../music-curiosity.mp3 SFX=../../sfx-kit/sounds/ ../../.wenv/bin/python audio.py   # edit the SFX cue words first
    ffmpeg -y -i video_raw.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest reel.mp4
    node cover.js && ffmpeg -y -i cover.png -q:v 2 cover.jpg
    sh ../../weekly-briefing/add_cover.sh reel.mp4 cover.jpg final.mp4
- **QA:** about −14 LUFS (ebur128), no blackdetect run over 1.5 s, a contact sheet of the final file, and frame 0 = the cover.

## 6. Schedule
- Upload with vidIQ (`vidiq_video_upload` localFile, then run the command, then poll).
- Instagram account 29363811309927443.
- Slot: **Thursday 13:00 IST**. If it's taken, use Thursday 21:00, then Friday 13:00. Never put 3 posts on one day.
- Caption: the hook line, the types as a numbered emoji list, the sourced stat, the CTA keyword line (if active), part-2 or follow, a "you" question, then 8–10 hashtags.
- Create the draft, then publish it. Add a row to `topics.md` and commit it.

# Weekly story reel: psychology, philosophy, AI ideas (@thinksafari)

One reel a week in the ELIZA-effect format (`../eliza-effect/`, first episode 18 Dec 2026). It's a ~40 s illustrated mini-story that ends on a named idea people can use.

## Structure (12–16 lines, 35–50 s)
1. **Micro-story hook (lines 1–5):** a tiny, concrete scene: a kid with toys, a secretary with a chatbot, a gambler at a table. Real people and real dates when it's history. Open a question before you answer it.
2. **Name the idea:** "In psychology, this is called ___." Then a plain one-line definition.
3. **2–3 everyday examples** the viewer has lived: phone, work, money, relationships. End on a "you" moment.
4. **The turn:** "Most people go their whole life without knowing this." (or similar). Then one honest, useful line.
5. **Close:** "Follow for more ideas like this." Add the GUIDE CTA line only when there's a cheat sheet (see below).

## Topics
- Psychology, philosophy, behavioural economics, thinking tools, AI ideas. Read `topics.md` and don't repeat one.
- **Facts:** every claim needs a named source (study or book + year). If the research is contested or failed to replicate, say so in one honest line, or pick another topic. Never present a weak study as settled.
- Don't reuse a topic a big creator just did as their signature reel (for example, the "mimetic desire" reel this format came from).

## Cheat sheet: only when it earns it
- AI-related topic: add a sheet to the hub (`../weekly-explainer/sheets/index.html`, same layout as `#eliza`), republish the hub artifact, and add the GUIDE line to the voice, the end card and the caption.
- Non-AI topic: no sheet and no GUIDE line, unless a genuinely useful extra exists (a checklist or a prompt). When in doubt, skip it.

## Look
- **Frame:** a black header band (red "ts" avatar, "Think Safari", "@thinksafari", and a 2-line hook question), with the illustration below it. Inter Black captions, white with a black stroke; the spoken word turns yellow. Centred mid-frame.
- **Illustrations:** 8–11 scenes made with Canva `generate-image` (PORTRAIT_9_16). All scenes in one reel share ONE style prompt. The style can change from reel to reel to fit the topic: red gothic gouache (ELIZA), muted watercolour, 1950s linocut, dark ink with one accent colour. Always say "no text, no letters", and add any words yourself afterwards (like the ELIZA sign).
- **Full resolution:** for each image, run `create-design` (brief "Photo-only page… Just the photo, nothing else.", format "Instagram Story", references [media id]), then `export-design` (png, 1080x1920, pro). Download from export-download.canva.com into `full/NN.png`. Check a contact sheet for extra text, odd hands and repeated faces; regenerate any that fail.
- **Never:** photoreal fakes of real people, robots, glowing brains or neon.

## Pipeline (same tools as the weekly explainer: see `../weekly-explainer/README.md` §0 for setup)
    W=story-reels/work-$(date +%G-W%V); mkdir -p $W/full && cp eliza-effect/{render.py,audio.py,gen.py,build_vo.py} $W/
    # lines.json, then: gen.py, then build_vo.py (transcribe the 4 lowest-match lines; fix spellings like "Eliza"/"guide")
    # render.py: edit SC (line → scene), the header hook text, the source tag and card() calls, and the GUIDE card (only with a CTA)
    python render.py 1 5 10 ... (stills, check them) → python render.py (full) → audio.py (edit the cue words) → mux with noise=alls=3:allf=t → add_cover.sh
- **Cover:** the strongest scene, with a 2-line title in the top third (white + yellow, Inter Black). Don't cover faces.
- **QA:** about −14 LUFS, no black run over 1.5 s, a contact sheet of the final file, and the cover as frame 1.

## Schedule: two reels a day (Suraj, 13 Dec 2026)
8 AI + 6 life reels a week. Instagram 29363811309927443.

| Day (IST) | Slot 1 | Slot 2 |
|---|---|---|
| Mon | 09:00 AI week briefing (briefing task, runs Sun) | 21:00 life story |
| Tue | 13:00 AI story | 21:00 life story |
| Wed | 13:00 AI story | 21:00 life story |
| Thu | 13:00 AI explainer, 3D (explainer task, runs Tue) | 21:00 AI story |
| Fri | 13:00 AI story | 21:00 life story |
| Sat | 13:00 AI story | 21:00 life story |
| Sun | 13:00 AI story | 21:00 life story |

- "AI story reel" task runs Mon–Sat and fills tomorrow's AI story slot. "Life story reel" task runs every day except Wed and fills tomorrow's 21:00 life slot.
- If the slot is already taken (by a reel made by hand), the run skips. It does not move to another time.
- Suraj's own reels (made manually): schedule them whenever he asks, in any free slot. A third post on a day is fine for these (use 17:00 or 09:00).
- Topic order: take the first unused topic of your lane from "Next up" in `topics.md`, then the ideas queue.

- **Caption:** the hook line, the GUIDE line (only with a sheet), the story in 2–3 short lines, the idea in one line, a "you" question, follow line, sources, "Illustrations are AI-generated.", 7–9 hashtags.
- Add a row to `topics.md`, commit the source (lines.json, render.py, audio.py) as `reels/<slug>/`, and push.

## Illustration routes (quality bar stays the same)
Figma is the main route since 13 Dec 2026 (richer texture, more expressive faces, follows the scene closely, one call per image). Try in this order. Never ship flat placeholder art.
1. **Figma** `generate_image` (tested 13 Dec 2026, model gpt-image-2.5-flare, good quality). Use Figma file `AJtXAXheV9nOu5CMMytmGl` ("Reel backup illustrations", call create_session first), width 1152 / height 2048, the same shared style prompt. Download `image.url` with `curl -f -L` (www.figma.com is allowlisted; the link expires in 7 days). It returns 864x1536: upscale to 1080x1920 with Lanczos plus a light unsharp mask. Uses Figma AI credits; say so in the summary.
2. **Canva** generate-image (full-res via create-design + export-design, as above).
3. **Public-domain art** (life lane especially): real paintings and engravings from Openverse (`api.openverse.org`, filter `license=pd0,cc0` or `license_type=commercial`), Wikimedia Commons or Flickr (`live.staticflickr.com`). Only public domain / CC0 / CC BY (credit it in the caption). Grade every image to one look (crimson tint, grain, vignette) so the reel feels like one piece. "Classical painting + captions" is a proven philosophy format.
4. **3D stage** (AI lane): the three.js pipeline from `reels/p-vs-np/` needs no credits.
5. If none of these give top-quality art for this topic, don't schedule: write lines.json and the scene list, commit, and say which backups failed.

## Top-quality gate (every reel, before scheduling)
Design method: read `../growth/design-lessons.md` (one hero object, contrast in frame 0, a compressed headline with one accent word that changes with each sentence, grey = wrong / colour = right, show don't tell, a source card, chapter labels).
First read `../growth/retention.md` (attention-span rules: the first second, length, a change every 2–3 s, a re-hook at 40%, a looping end).
Score each 1–5 from the contact sheet and a full watch of the stills; anything under 4 gets fixed or the reel isn't scheduled. Write the scores in the task summary.
1. **Hook:** scene 1 is an illustrated face with a clear emotion; the first line is a situation the viewer has lived; header text, first frame and first line say the same thing.
2. **Story:** each line moves the story; the idea's name lands by line 5; the last line is a "you" question that loops back to the opening.
3. **Art:** one consistent style; no AI slop (extra fingers, melted faces, garbled letters, random symbols); no photoreal real people; captions never cover a face; nothing important in the bottom 300 px.
4. **Facts:** every claim has a named source + year in the caption; contested research says so on screen or in the voice.
5. **Sound:** about -14 LUFS, music ~20 dB under the voice, no misread words (check the lowest-match lines by transcription).
6. **Grid fit:** the cover reads in 3 words at thumbnail size and matches the other covers' look.

## Director hand-in (every reel, committed with the source)
The daily "Reel director" task scores every scheduled reel from these files, so commit them in `reels/<slug>/review/`:
- `contact.jpg`: every scene still with captions as rendered (the QA contact sheet), under 1.5 MB
- `cover.jpg`: the cover at 540x960
- `caption.txt`: the exact caption as scheduled
- `meta.json`: `{"slug","lane","experiment","slot_ist","postId","publicationId","uploadId","illustration_route","gate_scores":{"hook","story","art","facts","sound","grid"},"sources":[...]}`

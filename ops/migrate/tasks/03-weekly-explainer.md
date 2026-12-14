# AI in 60 reel (Tue + Thu) — was "Weekly AI explainer"
- Schedule: `CRON_TZ=Asia/Kolkata 22 14 * * 1,3` (Mon + Wed 14:22 IST; posts Tue + Thu 13:00)
- Run in: a fresh session, repo surajpandita18-dot/ai-signal
- Connectors: vidIQ
- Notifications: push on

> Updated 14 Dec 2026. The prompt below is the old weekly one. Use it with these changes (the live prompt in the old account has them written in):
> - Make TOMORROW's episode at 13:00 IST; the topic is the first episode in reels/ai-in-60/README.md not in its log (Tue = ML algorithm, Thu = AI idea).
> - Series mark "AI IN 60 · #NN" on the cover and top band; same cover layout each time.
> - Also read reels/growth/sources.md. Frame 0 is the everyday problem in motion. One idea, 50-70 s. Never promise the next episode.
> - FIRST CHECK: stop if anything is scheduled within 1 hour of tomorrow 13:00.
> - Log to reels/ai-in-60/README.md, reels/weekly-explainer/topics.md and reels/growth/log.md.

## Prompt (paste exactly)
Make and schedule this week's @thinksafari AI explainer Instagram reel, plus its free cheat sheet.

Style: use the premium 3D look of the P vs NP reel (reels/p-vs-np/). That reel is a three.js WebGL stage in headless Chromium with SwiftShader, with glowing tiles and orbs, a reflective floor, bloom, slow camera moves, a 2D overlay for cards and karaoke captions, and a 3D cover rendered with cover.js. Read reels/p-vs-np/README.md for the render flags and the known pitfalls: keep glow sprites, dust and letter sprites on layer 1 so the floor mirror skips them, and clamp shader output. Build new 3D rigs that fit the topic. Never fall back to flat 2D line drawings.

Everything is in the repo surajpandita18-dot/ai-signal, branch claude/funny-fermat-80olwr. Follow reels/weekly-explainer/README.md for the pipeline steps (voice, alignment, audio mix, QA, upload). Read these first:
- reels/growth/taste.md
- reels/growth/retention.md
- reels/growth/design-lessons.md
- reels/weekly-explainer/topics.md (topic log and ideas queue)
- reels/weekly-explainer/cta.md (comment call-to-action and cheat-sheet hub)

TASTE DIRECTOR (Suraj, 13 Dec 2026). taste.md holds everything learned so far, and its Taste notes are newest first; the newest note wins. Run its 3 checkpoints while you build:
- T1 on the script and scene plan, before voice;
- T2 on the stills, before the full render;
- T3 on the final, before scheduling.
Revise until every line scores 4 or more, with at most 2 rounds. If a line is still under 4, don't schedule and say why. Save the scores in reels/<topic-slug>/review/meta.json. If you learn something new, add a dated one-line Taste note.

DESIGN (from design-lessons.md):
- One hero 3D object carries the whole reel; each type is a change to that object.
- Frame 0 shows a contrast (wrong vs right, before vs after) with motion.
- The headline is the spoken sentence compressed to 3-6 words, with one accent-coloured word, and it changes with each sentence.
- Grey means wrong; the accent colour means right.
- Show each claim on the object; don't just say it.
- Use small chapter labels ("01 — NAME") and a source card for any number.

RETENTION (Suraj, 13 Dec 2026): our 2:55 ML explainer lost about 80% of viewers in the first 2 seconds because frame 0 was a black title card. So:
- 50-70 s, 12-18 lines, at most 3 types. A bigger list becomes part 1, ending with "Follow for part two".
- No intro.
- Something changes every 2-3 s.
- Re-hook (fresh wording) before the third type.
- The ending loops back to the hook.

FIRST CHECK: if the vidIQ tools are available, call vidiq_social_post_list for the next 4 days. If an explainer reel (one not from the weekly briefing) is already scheduled for this Thursday or Friday, stop and do nothing.

Rules:
- Topic: pick one that is not in the topics log, and do any promised part 2 first. Each type gets a real-world analogy.
- English only. Write numbers as words in lines.json. Use at most 1 hard number, with a named source and year, shown on a source card. Cut anything you cannot confirm.
- Cheat sheet, every week:
  1. Add this topic's sheet as a new <main> section at the top of reels/weekly-explainer/sheets/index.html. Use the same layout as the P vs NP, RAG and ML sections: kicker, title, lede, rows with a small SVG, analogy and good/watch out, a sourced stat or a copyable artifact, and a "which one" or "words to know" table. The sheet may list all the types.
  2. Add a nav pill.
  3. Check it at 390 px with no horizontal overflow.
  4. Republish it to the hub artifact URL given in cta.md (read it with the Artifact tool first). If the Artifact tool is not available, just commit the HTML and say so.
- Comment CTA, only if cta.md says "live: yes":
  - the second-to-last voice line is "Comment GUIDE and I'll send you the free cheat sheet.";
  - the final scene shows GUIDE big;
  - the caption's second paragraph is "💬 Comment GUIDE and I'll DM you the free <topic> cheat sheet."
  With "live: no", leave the CTA out of the reel and the caption.
- QA before scheduling:
  - the taste checkpoints;
  - about -14 LUFS;
  - no black run over 1.5 s;
  - the lowest-match voice lines checked by transcription;
  - a contact sheet checked for overlaps, framing and glow, and that frame 0 is not black or static;
  - duration of 70 s or less;
  - the cover as frame 1.
- Schedule on Instagram account 29363811309927443: Thursday 13:00 IST, else Thursday 21:00, else Friday 13:00. Never 3 posts on one day. Upload with vidiq_video_upload localFile, create the draft, then publish it to schedule. Suraj asked for this weekly reel to be auto-scheduled.
- Then add the row to topics.md. Commit and push the work folder's source (stage.html, lines.json, audio.py, render.js, cover.js) as reels/<topic-slug>/ on the same branch, with review/ (contact.jpg, cover.jpg, caption.txt, meta.json). Leave generated files out.
- IF THE vidIQ TOOLS ARE MISSING but the reel passed QA, do not stop. Hand it off instead:
  1. Re-encode the final MP4 to under 60 MB if needed (-crf 22 -maxrate 9M -bufsize 18M).
  2. Force-add it as reels/handoff/<YYYY-MM-DD>-<topic-slug>.mp4, plus reels/handoff/<YYYY-MM-DD>-<topic-slug>.txt (line 1: "explainer"; line 2: the target slot in IST; then the full caption).
  3. Commit and push to claude/funny-fermat-80olwr.
- If any other step fails, do not schedule anything. Commit what you have and leave a short summary of what blocked you.

At the end, give a short summary:
- the topic;
- the duration;
- the taste scores;
- whether the CTA was used;
- whether the cheat sheet was published;
- either the scheduled time in IST and the vidIQ postId, or the handoff file path.

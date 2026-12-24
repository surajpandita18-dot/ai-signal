# explained-illustrated: image recipe (Canva, full resolution)

Figma `generate_image` first if the plugin is signed in. On 21 Dec it refused the sign-in, so r29 and r31 used Canva.
Canva's generate-image job returns only a 112 px thumbnail, so full resolution takes a three-call recipe.
r29: 30 images at 1620x2880 (about 6.6 MB png each), all on the first pass except one regen.

## Per image
1. `generate-image` {prompt: shots[i].prompt from out/PROMPTS.md, aspect_ratio: PORTRAIT_9_16} gives a **job id**.
2. `get-generate-image-job` {job id}: poll until done, then take the **media id** (e.g. `MAHeXoG4Fzw`) of the first result.
   Ignore the thumbnail URL (112 px).
3. `create-design` {design_type: "Instagram Story" (1080x1920), brief: "Full-bleed only the referenced illustration,
   edge to edge, no text, no other elements", references: [media id]}: poll `get-create-design-async-job` for the
   **design id**.
4. `export-design` {design id, type png, width 1620, export_quality pro} gives a URL. Then
   `curl -L -o assets/img/sNN.png "<url>"`, then
   `sips -s format jpeg -s formatOptions 92 assets/img/sNN.png --out assets/img/sNN.jpg`.
   The timeline uses the .jpg (smaller, faster render); the cover uses the .png.
5. Log `shot <tab> job id <tab> media id` in `assets/img/JOBS.tsv`, so a regen or a re-export needs no new generation.

## Speed (owner note, 21 Dec: "taking too long")
- Fire `generate-image` for **all** shots in parallel batches of 8–10 calls in one message, then poll them in one
  batch, then run create-design for all, then export all. Do not go one image at a time end to end.
- About 30 images take ~15–20 min in batches (r29 one-by-one took far longer).
- Image work is not a heavy Mac job: run it while the voice is being made.

## Check before building (5 min)
- Contact sheet of all images (`ffmpeg -pattern_type glob -i 'assets/img/s*.jpg' -vf scale=216:384,tile=10x3 sheet.jpg`).
  Check for: text baked into the art (regen), extra fingers or melted hands, the character drift pass (CHARACTERS.md §3),
  a busy top fifth (the header must stay readable), and a subject in the lower two thirds.
- The cover image (shot 1, `.png`) must keep its subject inside y 240–1680. `--stage cover` writes
  out/cover_check.jpg with the 3:4 crop on the left. Look at it.

## Backup when Canva is out of credits or down
Same prompts in another image model that allows commercial use. Keep the base style block, and redo the test shots
(CHARACTERS.md §2) before mixing models, because the look shifts.

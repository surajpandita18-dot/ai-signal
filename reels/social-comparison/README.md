# Social comparison: "Sharma ji ka beta" (life story reel, exp1-A)

- Script: `lines.json` (13 lines, 51 s). Sources: Festinger, Human Relations (1954); Medvec, Madey & Gilovich, JPSP (1995), with the McGraw et al. (2005) caveat in the caption.
- Art: 10 Figma generate_image scenes (gpt-image-2.5-flare), one shared red gothic gouache style prompt, one hero (Indian boy in a mustard kurta, older in scenes 8-10). Committed as `art/NN.jpg`; copy them to `full/NN.png` before rendering.
- Pipeline: mimetic-desire template. gen.py → each l_XX.wav sped up with ffmpeg atempo=1.07 → build_vo.py (shorter pauses) → render.py (per-line shot list `SH` and headline `HL` with *accent* words) → `audio.py 0.4` → mux with noise=alls=3:allf=t → cover.py → ../weekly-briefing/add_cover.sh.
- Scheduled: Instagram, Mon 21 Dec 2026 21:00 IST (vidIQ postId 25218b9c-6f7e-4509-a1b8-43030d2939a8).

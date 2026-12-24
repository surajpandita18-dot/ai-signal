# cover-v2: cover options made with PIL (step 6b, 22 Dec 2026)

Every script here is self-contained: run it with the remake venv from any folder.
`~/Projects/ai-signal/tools/remake-venv/bin/python templates/cover-v2/<script>.py`

## Where the source images come from
- **Video frames** are copied into each reel's `out/covers-v2/src/`. The scripts read them from there, so nothing depends on the scratchpad any more (changed 22 Dec).
  - r32 `r37_98.5.jpg`: r37 IG video at 98.5 s
  - r30 `s30_poster.jpg`: assets/footage/senate_poster.mp4 at 1 s
  - r28v5 `s28_shocked.jpg`, `s28_phone.jpg`: assets/clips/*.mp4 at 2 s
  - r33 `s33_ap_910.jpg`, `s33_px_5858.jpg`: assets/clips/*.mp4 at 1.5 s
- **Everything else** comes from files already in the repo: the reels' own `assets/` folders and the official Dune stills in r38-paul-atreides-edit/assets/stills.

## Files
- `clib.py`: helpers for fill/crop, grade, gradients, vignette, grain and the text layout.
- `r32.py`, `r30.py` + `iter.py` (r30 A2/B2), `dune.py` (r29 + r31), `rest.py` (r36, r28v5, r33; pass one reel as an argument, e.g. `rest.py r36`), `r33a2.py`, `r33a3.py`: each writes `out/covers-v2/<option>.png` into its reel.
- `sheets.py`, `sheets_fn.py`, `panel2.py`, `round3.py`: build the stranger-panel boards (feed mock, 3:4 grid tile, profile mock). They write into the current folder.

Re-running a script overwrites that reel's covers-v2 PNGs. The output is deterministic: a 22 Dec re-run gave byte-identical files.

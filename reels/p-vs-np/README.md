# P vs NP reel (dark 3D glowing explainer style)

This reel is our own take on a dark-background math explainer style. It has:
- real 3D, built with three.js (WebGL) in headless Chromium using SwiftShader
- glowing tiles, glass orbs, dominoes and a prize cube
- a reflective floor, with bloom and fog
- a 2D overlay canvas for the cards, chips and karaoke captions

v1 (flat 2D canvas) felt cheap next to the reference, so v2 moved to real 3D.

Things to know:
- Rendering takes about 1 s per frame.
- `render.js` launches Chromium with `--use-angle=swiftshader --enable-unsafe-swiftshader --allow-file-access-from-files`.
- `node cover.js` renders `cover.jpg` from the same scene.
- Glow sprites, dust points and letter sprites live on layer 1, so the floor mirror skips them (they caused square artifacts). The orb shader also clamps its output.
- Needs: `npm i three@0.170.0 @fontsource-variable/archivo @fontsource-variable/fraunces`.

## Scenes

| Lines | Visual |
|---|---|
| 0 | Title over a line fountain, then a keypad lock for "bank login" |
| 1–3 | A 3D Sudoku that is solved, then guessed, then scanned |
| 4–5 | P and NP spheres; P moves inside NP |
| 6–8 | The grid grows from 9 to 16 to 25 ("check < 1 s"), then an exponential wall of guesses |
| 9 | Cook 1971 and Levin 1973 cards, with a dashed shortcut line |
| 10–11 | Karp 1972: 21 dominoes in an arc, which then fall |
| 12–13 | P = NP?, the poll bars (88 / 12), and the $1,000,000 prize |
| 14–15 | The lock cracks; years turn into seconds |
| 16 | A loop back to P = NP? |

## Pipeline

1. Run `gen.py` (Chatterbox Turbo) to make the voice lines.
2. Run `build_vo.py` (faster-whisper) to build `vo.wav` and `tok.json`.
3. Run `node render.js stills ...` and `node render.js video`.
4. Run `audio.py 0.35`, then mux and `../weekly-briefing/add_cover.sh`.

- Fonts come from `@fontsource-variable/archivo` and `fraunces`, which are in `node_modules` next to `stage.html`.
- The music is Mixkit t609 (Mixkit Free License). The sound effects come from wyzowl/sfx-kit (CC0).

## Facts

| Claim | Source |
|---|---|
| Cook's 1971 paper and Levin's 1973 paper posed the question | Cook (1971), Levin (1973) |
| 21 problems linked | Karp, "Reducibility Among Combinatorial Problems" (1972) |
| $1M prize, offered since 2000 | Clay Mathematics Institute, Millennium Prize Problems |
| 88% think P ≠ NP | Gasarch, "The Third P =? NP Poll", SIGACT News (2019) |

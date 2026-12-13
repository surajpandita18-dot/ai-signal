# P vs NP reel (dark glowing-diagram explainer style)

This reel is our own take on a dark-background math explainer style: glowing teal and blue pseudo-3D diagrams, a gold handle at the top right, and bottom-left karaoke captions with gold keyword boxes.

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

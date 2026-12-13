# Multi-agent AI architectures explained (reel)

A 2:50 explainer reel in the same style as the ML-algorithms reel: black stage, a white headline, an animated diagram per idea and typed captions underneath.

It covers five patterns, each with a real-world analogy:

1. **Sequential pipeline** (newsroom)
2. **Router** (hospital reception)
3. **Parallel agents** (code review, voting)
4. **Orchestrator + workers** (project manager), including Anthropic's research-agent numbers. Source: Anthropic Engineering blog, June 2025.
5. **Evaluator + optimizer** (writer and editor)

It ends with a teaser for part two: hierarchical teams, agent networks and blackboard.

## Files
| File | What it does |
|---|---|
| `lines.json` | The script: 30 lines, one TTS call each |
| `gen.py` | Chatterbox Turbo TTS, which writes `l_XX.wav` (voice ref `../weekly-briefing/voice_ref.wav`) |
| `build_vo.py` | Joins the lines with pauses into `vo.wav`, then aligns the script with faster-whisper into `tok.json` |
| `stage.html` | All scenes as SVG, keyed to cue words in `tok.json`; exposes `init` and `frame(t)` |
| `render.js` | `node render.js stills 10 20 …` writes `st/`; `node render.js video` writes `video_raw.mp4` (1080x1920, 30 fps) |
| `cover.js` | Writes `cover.png` (the timeline of all 8 patterns) |
| `audio.py` | Music bed (ducked) + SFX on cues, mixed to `mix.wav` at −14 LUFS. Needs `MUSIC=` (Mixkit "Curiosity") and `SFX=` folder |

## Run
```
cd reels && npm i && cd multi-agent-architectures && ln -s ../node_modules node_modules
python gen.py && python build_vo.py
node render.js video && MUSIC=… SFX=… python audio.py
ffmpeg -i video_raw.mp4 -i mix.wav -c:v copy -c:a aac -b:a 256k -shortest reel.mp4
sh ../weekly-briefing/add_cover.sh reel.mp4 cover.jpg final.mp4   # cover as frame 1
```

# Blueprint reel: design system

Suraj approved this as the house style for explainer reels on @thinksafari (Nov 2026).
Inspired by a reel's *format* (grid paper + step timeline + UI cards). The character, copy and scenes are our own.
Never reuse another creator's avatar, script or handle, and never show invented numbers (fake "live" counters, follower counts).

## The look

| Token | Value | Use |
|---|---|---|
| bg | `#F8F8F9` + 1.5px grid lines `#ECECEF`, 54px cells | every frame |
| ink | `#111114` | bold words, titles |
| grey | `#8B8B92` | normal caption words, meta |
| blue | `#2F62E9` / soft `#E9EFFD` | rail, pills, highlights, "yours" |
| red | `#E5484D` / soft `#FDECEC` | "before", wrong, struck-out |
| green | `#1F9D57` / soft `#E6F6EC` | saved, "after", done |
| claude | `#D97757` | Claude mark |
| beige | `#EFE3CC` | "board" cards (what Claude knows, taste) |

Fonts: **Inter** (UI + captions), **Instrument Serif italic** (emphasis words), **JetBrains Mono** (kickers, files, code).
Cards: white, radius 26, 2px `#E5E5EA` border, soft drop shadow.
CTA scene: bottom fades to blue (`#DCE6FD` → `#C3D4FB`) with twinkling sparkles.

## The four layers (top to bottom)

1. **Kinetic captions** (y≈250): the spoken words appear one by one (blur → sharp). Chunks of 2-6 words; break at `|`.
   - normal word: grey Inter 500
   - `*word*`: bold black Inter 700
   - `_word_`: Instrument Serif italic in a light-blue box with a thin blue border (box wipes in left→right)
2. **Progress rail** (x=62): a vertical blue/grey line with the **doodle character** on it and a blue step pill (`03 Prompt 01`).
   On each new step the doodle walks down with a dashed trail, then the world scrolls back up and a ring pulses.
   No rail on the hook, promise, summary and CTA.
3. **Stage** (y≈640-1450): one UI scene per line of script (cards, folders, editors, hub-and-spoke, before/after).
   Each scene enters with a spring and exits with blur + lift. Every reveal is cued to a spoken word.
4. **Doodle character**: original hand-drawn face (side-swept hair, stubble, no glasses), black-and-white,
   SVG with a turbulence "boil" every 4 frames, blinks, mouth flaps while a word is being spoken.

## Story shape that works (from outlier research, Nov 2026)

- Line 1 = **pain + tool**, spoken from frame 0 ("Sabko pata chal jaata hai ki tumhari post AI ne likhi hai").
  Frame 0 must show the same thing (here: a generic post that gets an AI-WRITTEN stamp).
- Line 2 = the promise ("Claude ko sikhate hain…") with a big title card. No "₹X course for free" angles: Suraj rejected them.
- Then numbered steps, one visual idea per line, a **before/after payoff**, a **summary checklist**, and a CTA (save + follow).
- The creator's own voice beats AI voices for this account. Hinglish narration, English UI.

## Scene library (src/scenes.tsx)

`hook` generic post + stamp + comments · `promise` tear + big title + chips · `why` row of "same" cards + beige board ·
`folder` folder + tree + files flying in · `code` Claude Code card (Cloud/Local) + prompt dropped into a "Running" circle ·
`voice` hub-and-spoke rules with n/4 counter · `keyline` code editor, highlighted line + red/green diff ·
`topic` prompt card typing + serif topic + Sent · `result` before (struck) / after (glow) · `feedback` phone card + voice-note bubble + saved chip ·
`summary` vertical checklist with the doodle walking down · `cta` caption card + Save bookmark + profile Follow → Following.

Reference-reel ideas not built yet: 3D isometric stacked layers, corkboard with pinned polaroids + red strings, "same vs yours" magnifier line-up, DM keycaps CTA.

## How to make a new reel

1. Write `data/script.json`: one entry per line `{scene, text}`, with `|` chunk breaks and `*bold*` / `_serif_` markup.
2. Add or reuse scene components in `src/scenes.tsx`; cue reveals with `c('word')` (the frame that word is spoken).
3. Timing: `python3 data/estimate.py` writes placeholder timings to `data/timing.json`.
   With a real voice recording: clean it gently (keep it human; no voice changers), then
   `python data/align.py data/voice-clean.m4a` (needs `faster-whisper`, Python ≤ 3.13) writes real word times to `data/timing.json`.
   Script words must match what was said; cue words in `scenes.tsx` and `audio.py` must exist in the script.
   Voice clean used for "Write like me" (28 Nov): `highpass=f=75,afftdn=nf=-52:nr=8:tn=1,agate=threshold=0.012:ratio=3:range=0.12:attack=4:release=180,`
   `equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3500:t=q:w=1.5:g=2,highshelf=f=10000:g=1.5,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=2`, then gain to −16 LUFS + `alimiter`.
4. `npm i`, then `node stills.mjs <frames…>` to check, `node render.mjs` to render, `python3 audio.py` for music + SFX bed,
   then mix voice + bed with ffmpeg: bed at `volume=0.22`, ducked under the voice with `sidechaincompress`, then `loudnorm=I=-14:TP=-1.5`.
   On a Mac, `browser.mjs` picks up Playwright's cached headless Chromium (Remotion's own download crashed).

Retakes: cut them from the raw take first (28 Nov: `atrim=3.9:59.45` + `atrim=70.05:78.7` → `data/voice-edit.m4a`), then clean that.

"Write like me" (28 Nov 2026) is now in **English** with Suraj's own voice (`data/voice-raw.m4a` → `data/voice-clean.m4a`, 52 s).
   Pauses: copy `data/timing.json` to `data/timing-voice.json`, then `python3 data/pace.py` adds silent holds after key lines
   (writes `data/voice-paced.m4a` + shifted `timing.json`; mix that voice). During each hold a hand-written **nudge card**
   (`NUDGES` in `src/Reel.tsx`: "screenshot this", "save this"…) pops in at y≈1515 so the pause has a reason.
5. Check every scene still for overlaps, phone-size legibility and that captions match the spoken words exactly.

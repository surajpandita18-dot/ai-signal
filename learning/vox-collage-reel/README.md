# Vox-style collage reel — learning + template

A free, repeatable way to make a 9:16 explainer reel for AI, Basically: archive cut-outs on paper, 2.5D camera, natural voiceover, music. First reel: **"Why AI hallucinates"** (27s) → `output/hallucination-reel.mp4`, cover `output/cover.jpg`.

Built 2026-12-06. Total cost: ₹0.

---

## 1. The reference we studied

Pinterest pin → Instagram reel by `@growithdanibiz` ("Could AI make a Vox-style explainer?"), 19.4s, 9:16. Made with Seedance (video), GPT Image (visuals), ElevenLabs (voice) in Flova.

**How it's built**

| Layer | What they did |
|---|---|
| Background | Crumpled cream paper, torn newspaper on the edges, tape on corners, ragged black strip at the bottom. Never changes. |
| Images | B&W vintage photos cut out as stickers with a white border. |
| Colour | Cream, black, one yellow highlighter stroke, red hand-drawn marker. Nothing else. |
| Type | Heavy rounded all-caps, 1–3 words at a time, synced to voice; key word gets a red underline. Black tape labels for names. |
| Motion | A new element about every second: pop-ins, arrows drawing themselves, scribbled circles. |
| Pacing | 12 captions in 19s. Hook question in second one. |

**Why it works:** the look stops the scroll; strict colour rules make AI images feel handmade; every abstract word gets a picture (works sound-off); red marks tell the eye where to look; opens on a question.

**Where it falls short:** teaches nothing (a trailer for YouTube); off-platform CTA; captions at 85–90% height sit under Instagram's UI; unreadable software screenshots; collage and captions fight for attention; the style is becoming a template; AI-looking presenter and McDonald's logos hurt trust.

**What we took / changed / skipped**
- Keep: paper texture, cut-out stickers, one marker colour, one picture per idea.
- Change: yellow → oxblood `#9C4A2E`; captions mid-screen (top 1170px of 1920); ~2s beats, calm not frantic; teach one whole idea, no "watch on YouTube".
- Skip: brand logos, AI presenter, software screenshots.

---

## 2. What makes it feel like Vox (learned the hard way)

v1 was flat 2D drawings + captions only → read as a "paper collage reel", not Vox. v2 closed the gap with five things:

1. **Real archive objects**, cut out cleanly (not drawings).
2. **2.5D depth** — slow camera push-in + pan per scene; each layer has a `data-z` and moves at its own speed (parallax).
3. **Texture** — film grain, vignette, a warm drifting light leak.
4. **Narration** that carries the story; captions follow it.
5. **Music** under the voice, ducking when the voice speaks.

Concept tip: give the AI a *character*. Here it's a bronze bust of Cicero — a confident orator who never checks the bookshelf. The callback ("same confident voice") is the punchline.

---

## 3. The free toolchain

| Job | Tool | Notes |
|---|---|---|
| Voice | **Kokoro-82M** (ONNX, Apache-2.0) via `kokoro-onnx` | Voice `af_heart`. `voice.py` renders line by line and saves exact timings. |
| Voice QA | `faster-whisper` `base.en` | Transcribe the final mix to confirm every word is clear. |
| Cut-outs | **BiRefNet_lite** (ONNX, MIT) | `cutout.py`. Plain flood-fill fails on studio gradient backgrounds. |
| Archive images | Cleveland Museum of Art open access (CC0) | `search-cleveland.py "query"`. The Met API is dead (HTTP 410). Wikimedia blocks automated downloads. |
| Animation | One HTML page + `render(t)` function | Every element: `data-in / data-out / data-a (pop, drop, stamp, draw, wipe, fade) / data-z`. |
| Frames | Playwright (Chromium), 30 fps screenshots | ~800 frames in ~80s. |
| Music + SFX | `audio.py` (numpy synthesis) | Pluck arps over a pad, Cmaj7–Am7–Fmaj7–G6 at 92 bpm. Pops, stamp thuds, marker scribbles, key clicks. |
| Mix + encode | ffmpeg | Sidechain ducking, loudnorm −14 LUFS, x264 CRF 24 (grain makes CRF 18 ~50 MB). |

Rebuild everything: `./build.sh`. New topic: edit `voice.py` lines → run it → copy the timings from `segs_af_heart.json` into `caps`, `cams` and each element's `data-in/out` in `reel.html` → render.

---

## 4. Mistakes and blockers (don't repeat)

- **Check paid credits before promising AI video.** vidIQ had 2 credits; a clip costs 20. Have a free path ready.
- **WebFetch doesn't use the session network.** Allowlisting `pin.it` didn't help it; `curl` through the proxy did. Pinterest short links redirect via `api.pinterest.com`; the video lives on `v1.pinimg.com`.
- **Wikimedia blocks bulk downloads** (robot policy) after a couple of files. Use museum open-access APIs instead.
- **The Met's collection API returns 410 Gone.** Use Cleveland (CC0, `openaccess-cdn.clevelandart.org`).
- **Same-colour collisions:** an oxblood "?" on an oxblood halo vanished. Marks go in ink when they sit on an accent fill.
- **Highlight reveal:** white headline text before its colour block draws in = invisible for half a second. Keep text ink until the block is >50% drawn.
- **Edge clipping:** stamps and big numbers near the right edge get cut when they scale in. Keep ~120px clear.
- **Check stills before the full render.** Render 6–9 key timestamps into a contact sheet, fix, then render all frames.
- **I can't hear audio.** Verify voice with speech-to-text; music still needs one human listen.
- **Kokoro fp16 silently returns empty audio on some lines. Root cause found in reel 4: the fp16 model itself.** Use the full-precision `model.onnx` (325 MB; `build.sh` downloads it) and the silences go away. Earlier workaround, e.g. "You'll get two different answers." and comma lists like "Goa, forty percent; Paris, thirty". Fix: generate sentence by sentence (the reel 2 `voice.py` does this and fails loudly), write "You will", use colons in lists.
- **Homographs and names get mispronounced.** Kokoro said "let it *laiv*" (as in a live broadcast) instead of "liv", and "NAH-zik" for Nozick. Whisper caught it ("lie for you"). Fix: phonemize, patch the phonemes, pass `is_phonemes=True` — see the `FIX` list in `reels/experience-machine/voice.py`. Same fix gave "Gilovich" a hard G (`dʒaɪlˈoʊvɪtʃ` → `ɡˈɪləvɪtʃ`, see `reels/spotlight-effect/voice.py`). Always transcribe the final mix and read the last line twice; it's the one people remember.

---

## 5. Credits / licences

- Guess Who · 01 images (Cleveland Museum of Art, CC0): Vuillard, *Woman Ironing* (1892, 2020.119); *Eye* portrait miniature (1961.327); *Peasant Girl with Dog* (1949.551); *Dog* (1983.1); *Teapot* (1940.228); *Bill Poster* (1966.352). Fact: ILSVRC 2012 top-5 error, 15.3% (winner) vs 26.2% (runner-up).

- `src/cake.jpg` — "Birthday at Barbagallo's farm, 1952", State Library of Queensland, public domain.
- `src/crowd.jpg` — George Bellows, *The Crowd*, 1923, Cleveland Museum of Art, CC0.
- `src/cicero.png` — Bust of the Ludovisi Cicero, 1600s, Cleveland Museum of Art, CC0 (background removed).
- `src/shelves.png` — Pair of Bookcases, c. 1720, Cleveland Museum of Art, CC0 (background removed).
- `src/netsuke.png` — "Man with Dice", netsuke, 1800s, Cleveland Museum of Art, CC0 (background removed).
- `src/twins.jpg` — "Twin Babies", photograph, c. 1870, Cleveland Museum of Art, CC0.
- `src/jazari.jpg` — Peacock-shaped hand-washing device, from al-Jazari's *Book of Knowledge of Ingenious Mechanical Devices*, 1315, Cleveland Museum of Art, CC0.
- `src/thinker.png` — Auguste Rodin, *The Thinker*, c. 1880, Cleveland Museum of Art, CC0 (background removed).
- `src/endymion.png` — *Sleeping Endymion*, 1716, Cleveland Museum of Art, CC0 (background removed).
- `src/cassatt.jpg` — Mary Cassatt, *After the Bath*, 1901, Cleveland Museum of Art, CC0.
- `src/lovers.jpg` — *The Lovers*, 1872, Cleveland Museum of Art, CC0.
- Voice: Kokoro-82M (Apache-2.0). Music, SFX, paper, illustrations: made in this repo.

---

## 6. Reels made with this template

| # | Topic | Files | Length |
|---|---|---|---|
| 1 | Why AI hallucinates | `reel.html`, `voice.py`, `audio.py` → `output/hallucination-reel.mp4` | 27s |
| 2 | Why AI gives a different answer every time | `reels/different-answers/` → `output/different-answers-reel.mp4` | 32.5s |
| 3 | The Experience Machine (philosophy story) | `reels/experience-machine/` → `output/experience-machine-reel.mp4` | 45s |
| 4 | The Spotlight Effect (@thinksafari, male voice `am_fenrir`, all visuals drawn in code, ends with an AI analogy: "your brain is a model trained on n = 1") | `reels/spotlight-effect/` → `output/spotlight-effect-reel.mp4` | 55.5s |
| 5 | Guess Who · 01 (mystery: Fei-Fei Li, answer withheld; Vox collage look) | `reels/guess-who-01/` → `output/guess-who-01-reel.mp4` | 77.5s |

Reel 3 notes: Robert Nozick's thought experiment, *Anarchy, State, and Utopia* (1974). No survey stat used — "Nozick bet you wouldn't" is his argument, not a poll. Style shift for a story: serif sentence-case captions, voice at 0.92 speed, A-minor music at 72 bpm that swells at the mother scene, and every image black-and-white except the Cassatt — the emotional turn is the only colour in the reel.

Reel 2 fact basis: next-word sampling with odds is how chat models pick words; always taking the top word makes text repetitive; "ask twice" — SelfCheckGPT (Manakul et al., 2023) found inconsistent repeat answers signal made-up content. Odds on screen (40/30/20) are illustrative and labelled "example odds".

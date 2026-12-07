# AI Metro v2: real photos + attention loop (4 Dec 2026)

Build:
```
METRO_PHOTOS=~/Projects/ai-signal/series/carousels/photos/metro python3 metro2.py
NODE_PATH=../diffusion/node_modules node renderpan.cjs metro2 metro 10
cd .. && PAN=metro.html NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-metro-map/metro2 10
```
Photos live outside the repo (`series/carousels/photos/metro/`, with CREDITS.md). All are Wikimedia Commons, public domain / CC0 / CC BY / CC BY-SA.

## What changed from v1
- Real photos on 9 of 10 slides: IBM 704, Turing, Weizenbaum, a Lisp machine behind the "winters" slide, Kasparov and Deep Blue, Lee Sedol, Altman, Hinton at the Nobel lectures.
- Cover quote is now verbatim NYT 1958 ("conscious of its existence"), sourced in the photo band.
- Slide 3 matches the Cornell Chronicle account: an IBM 704 simulation, cards marked left or right, 50 tries.
- Visual ≥50% on every slide (measured). Route segments are split at slide seams so each slide counts only its own piece of line.
- Slide 7 squares are still drawn to scale (area 1,496×).
- Slide 10 is a full-width map of the whole line with the "where are we now?" tick under it.
- The v1 "SPOILER" stamp was removed (stamps must not sit on photos).

## Fact gate
| Claim | Source |
|---|---|
| NYT, 8 Jul 1958: the Navy expects the machine to "be conscious of its existence" | The New York Times, 8 July 1958 |
| Demo ran on an IBM 704; learned left vs right marks after 50 trials | Cornell Chronicle, 25 Sep 2019 |
| Lighthill Report, 1973, UK review critical of AI | Lighthill, "Artificial Intelligence: A General Survey", SRC 1973 |
| Deep Blue 3½–2½ Kasparov, May 1997 | IBM / contemporary press |
| AlexNet 15.3% top-5 error vs 26.2% (ILSVRC 2012) | Krizhevsky, Sutskever, Hinton 2012 |
| Move 37, game 2; AlphaGo won 4–1 | DeepMind; match records, March 2016 |
| GPT-1 117M (2018), GPT-3 175B (2020) | OpenAI papers |
| ChatGPT ~100M monthly users about two months after launch (estimate) | UBS note via Reuters, 2 Feb 2023 |
| 2024 Nobel Physics: Hopfield & Hinton; Chemistry: Baker, Hassabis & Jumper | nobelprize.org |
| DeepSeek, Jan 2025: Nvidia lost ~$589B market value in a day (27 Jan) | Reuters, 27 Jan 2025 |

## Music (add in the Instagram app at upload, not vidIQ)
Carousels with music must be posted from the Instagram app: vidIQ's API has no music field. Pick: search **"Experience" Ludovico Einaudi** (slow build, fits a 75-year ride). Fallback: search "cinematic build" or "time lapse" and pick a calm instrumental with no vocals.

## Caption (draft)
The AI hype train has crashed twice. Ride the whole line, 1950 → 2026. 🚇

Where do you think we are now: peak, slope or winter? One word in the comments.

Sources: The New York Times, 8 Jul 1958 · Cornell Chronicle, 25 Sep 2019 · Lighthill Report, 1973 · Krizhevsky et al., 2012 · OpenAI GPT-1 & GPT-3 papers · UBS via Reuters, 2 Feb 2023 · nobelprize.org, 2024 · Reuters, 27 Jan 2025.

Photos (Wikimedia Commons): IBM 704 at NACA Langley, NASA, public domain · Alan Turing, Elliott & Fry, public domain · Joseph Weizenbaum, RIT, public domain · MIT CADR Lisp machine, Daderot, CC0 · Garry Kasparov 1999, Fotopersbureau De Boer, CC0 · Deep Blue, Erik Pitti, CC BY 2.0 · Lee Sedol, LG Electronics, CC BY 2.0 · Sam Altman, Village Global, CC BY 2.0 · Geoffrey Hinton, Jay Dixit, CC BY-SA 4.0. Card and bar graphics are illustrations.

#AI #ArtificialIntelligence #AIHistory #ChatGPT #MachineLearning #thinksafari

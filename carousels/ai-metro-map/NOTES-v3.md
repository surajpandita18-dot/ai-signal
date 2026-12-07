# AI Metro v3 round 5: photo-first (4 Dec 2026)

Build:
```
METRO_PHOTOS=~/Projects/ai-signal/series/carousels/photos/metro python3 metro3.py
NODE_PATH=../diffusion/node_modules node renderpan.cjs metro3 metro 10
cd .. && PAN=metro.html NODE_PATH=diffusion/node_modules node tools/measure.cjs ai-metro-map/metro3 10
```
`metro3.py` writes `metro3/credits.txt` from every `panel()` credit line; the caption's photo credits below are pasted from it. Photos live outside the repo (`series/carousels/photos/metro/`, with CREDITS.md).

## Slide order
1 Cover: NYT 1958, the Navy's "conscious of its existence" claim · 2 What Rosenblatt's Perceptron actually learned (left or right card, 50 tries on an IBM 704; pictured: its 1960 Mark I hardware) · 3 ELIZA and Weizenbaum's secretary · 4 Boom and bust (Lighthill, expert-systems boom, 1987 crash; the grey line ends there) · 5 A new green line: backprop (Rumelhart, Hinton & Williams) + Deep Blue on a separate purple "side line: no learning" spur (board legend: purple dot = no learning) · 6 AlexNet (Krizhevsky, Sutskever & Hinton) + Move 37 · 7 Transformer + GPT-1 → GPT-3 squares to scale · 8 ChatGPT 100M · 9 Nobel interchange ("Green line returns" and meets red) + DeepSeek · 10 Fork (slope / peak / winter) + station board + CTA

Hype after 2022 is drawn still rising slightly (y 152 → 136, 2022 → 2026), so the fork's three answers are all open: slope rises, peak stays level, winter falls. All dots and lines keep ≥16px from banner pills and page counters.

## Honest visual % (route, signs, text cards and the ≥70%-dark part of each gradient not counted)
Formula per photo panel: w × (h − 0.495 × grad × h) / (1080 × 1350). The .grad overlay reaches .70 opacity at about 49.5% of its height.
s1 51.0 (grad .22) · s2 53.1 (.45) · s3 51.4 (.50) · s4 dimmed photo, brightness filter .62 (was .45; agent measured ~15% luminance at .45), full bleed minus three cards · s5 51.4 (diptych, .50) · s6 53.1 (.45) · s7 ~50.8 (scale squares) · s8 53.1 (.45) · s9 52.1 (.48) · s10 board = text card, ~3% honest (46% if the board counts).
**Open ruling for Suraj:** is the screenshot slide (s10) exempt from visual ≥50%? Do NEXT bars count toward the 30 words?

## Words per slide (headline, body, station explainer lines; station names/years, credits, source lines, NEXT bars not counted)
s1 18 · s2 29 · s3 26 · s4 25 · s5 27 · s6 27 · s7 ~25 · s8 10 · s9 27 · s10 closer 45 (CTA 36 + fork 9; board = screenshot, exempt).
s2 list: "↑ Line = AI hype (our sketch)" 5 · "a neural net: brain-inspired maths" 5 · "What it actually learned:" 4 · "Mark on the left, or the right? Learned in 50 tries, on an IBM 704." 15.
Open for Suraj: do NEXT bars count? (+3–5 a slide if yes.)

## Simplifications
"Reads every word at once" (s7) = tokens. "Neural net: brain-inspired maths" (s2). Route height = editorial sketch of hype, labelled on s2.

## Fact gate
| Claim | Source |
|---|---|
| NYT, 8 Jul 1958: the Navy expects the Perceptron to "be conscious of its existence" | The New York Times, 8 July 1958 |
| Demo on an IBM 704; learned left vs right marks after 50 trials | Cornell Chronicle, 25 Sep 2019 |
| Perceptron by Frank Rosenblatt; Mark I hardware built 1960 | Cornell Chronicle; Mark I Perceptron records |
| ELIZA, 1966; Weizenbaum's secretary asked him to leave the room | Weizenbaum, *Computer Power and Human Reason*, 1976 |
| Lighthill Report, 1973 | Lighthill, "Artificial Intelligence: A General Survey", SRC 1973 |
| Backprop, 1986 | Rumelhart, Hinton & Williams, *Nature*, 1986 |
| Deep Blue 3½–2½ Kasparov, May 1997; ~200M positions a second | IBM |
| AlexNet (Krizhevsky, Sutskever, Hinton; U. Toronto) 15.3% vs 26.2% top-5 error, ILSVRC 2012 | Krizhevsky et al., 2012 |
| Move 37, game 2; AlphaGo won 4–1 | DeepMind, March 2016 |
| GPT-1 117M (2018), GPT-3 175B (2020) | OpenAI papers |
| ChatGPT ~100M monthly users about two months after launch (estimate) | UBS note via Reuters, 2 Feb 2023 |
| 2024 Nobel Physics: Hopfield & Hinton; Chemistry: Baker, Hassabis & Jumper | nobelprize.org |
| DeepSeek, 27 Jan 2025: Nvidia lost ~$589B market value in a day (Reuters reported ~$593B) | Bloomberg, 27 Jan 2025 |

Route heights are an editorial sketch of hype, labelled "our sketch" on slide 2. No stations after Jan 2025: none added without a verified fact, and slide 10 says so on the board.

## Music (add in the Instagram app at upload, not vidIQ)
Carousels with music must be posted from the Instagram app: vidIQ's API has no music field. Pick: search **"Experience" Ludovico Einaudi**. Fallback: a calm instrumental with no vocals ("cinematic build").

## Caption
In 1958 the Navy said its machine would be “conscious of its existence.” It learned to tell left from right. 🚇 Ride the whole AI hype line, 1950 → 2026.

Where are we now: slope, peak or winter? One word in the comments.

Sources: The New York Times, 8 Jul 1958 · Cornell Chronicle, 25 Sep 2019 · Weizenbaum, Computer Power and Human Reason, 1976 · Lighthill Report, 1973 · Rumelhart, Hinton & Williams, Nature, 1986 · IBM, 1997 · Krizhevsky et al., 2012 · DeepMind, 2016 · OpenAI GPT-1 & GPT-3 papers · UBS via Reuters, 2 Feb 2023 · nobelprize.org, 2024 · Bloomberg, 27 Jan 2025.

Photos (Wikimedia Commons): an IBM 704, the model the demo ran on (NACA Langley, 1957) · NASA · public domain · the Mark I, its 1960 hardware · US Navy · public domain · Joseph Weizenbaum, ELIZA’s creator, 1982 · RIT · public domain · MIT CADR Lisp machine, late 1970s · Daderot · CC0 · Garry Kasparov, 1988 · Rob Bogaerts / Anefo · CC0 · Deep Blue · Christina Xu · CC BY 2.0 · Lee Sedol, May 2016 · LG Electronics · CC BY 2.0 · Sam Altman, OpenAI CEO, Nov 2022 · Village Global · CC BY 2.0 · Geoffrey Hinton (left) and John Hopfield, Dec 2024 · Jay Dixit · CC BY-SA 4.0. The route, cards and squares are illustrations; route height is our sketch of hype, not data.

#AI #ArtificialIntelligence #AIHistory #ChatGPT #MachineLearning #thinksafari

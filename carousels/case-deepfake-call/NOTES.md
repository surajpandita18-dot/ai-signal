# Case file: the $25M deepfake video call (@thinksafari)
Design (v2, current): Saul Bass-style thriller title language — cut-paper shapes, red/black/cream + mustard/teal/olive tiles, masked silhouettes, Bebas + Courier Prime. Original work. Picasso v1 kept in picasso-v1/.
Format: mystery carousel. Cover (8s MP4: window builds, headline reveals, then the masks slip on every face except his) -> email -> the call -> 4 clues, each decoded into one AI concept -> "Solved it?" board -> reveal -> company -> protocol -> close.

## Fact gate (all cross-checked across 3+ outlets)
- Hong Kong police briefing, early Feb 2024 (Senior Supt. Baron Chan): finance worker at a multinational's HK office; message from "UK-based CFO" about a secret transaction; he suspected phishing; joined a multi-person video call; 15 transfers to 5 local bank accounts, HK$200M (~US$25.6M); found out when he checked with head office. Sources: CNN (via WRAL), SCMP, HKFP, The Register, Gizmodo.
- Quote: "(In the) multi-person video conference, it turns out that everyone [he saw] was fake." (Chan, via CNN/Gizmodo)
- He was asked to introduce himself; no direct conversation with the deepfakes; "the fraudster downloaded videos in advance and then used AI to add fake voices" (Chan). Publicly available footage used.
- Company confirmed as Arup in May 2024 (Dezeen, CNN); Arup said internal systems were not compromised. Arup = structural engineers of the Sydney Opera House.
- VALL-E (Microsoft, Jan 2023): voice imitation from a 3-second enrolled recording.
- Illustrations: all faces, the email text (paraphrased), the waveforms.

## Reel version (case-reel.mp4, built by reel2.py)
Carousel-inside-a-Reel: 1080x1920, ~39s, no audio (add music in-app). Opens at the moment the headline is complete (hook on frame 1), masks slip at ~0.3s and ~2.1s, then slides 2-12 with a swipe-left transition and carousel dots on top so it reads as a carousel. Slides are deliberately short (2.5-4s) so readers pause or rewatch. Reel copy: "WATCH" instead of "SWIPE", "before the reveal", slide 8 = "Pause. Comment your guess before the reveal."

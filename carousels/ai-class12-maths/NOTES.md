# You can understand ChatGPT with Class 12 maths (v3)

Series opener: "The maths behind AI". Next episode (promised on the closer): king − man + woman = ? (word vectors).

## Design v2: two acts, one artifact per slide
Every concept slide follows Suraj's rule: MEANS (plain words) → IN AI → IN LIFE, picture first (3Blue1Brown style).
1. **Cover:** NCERT contents page (no invented page numbers), chapter names scribbled out; Ch 1, 3, 5, 6, 10, 13 circled. H1 "You can understand ChatGPT with Class 12 maths." Sub "7 ideas from 6 NCERT chapters. Pictures first, formulas later."
2. **Act 1 · Functions (Ch 1):** "ChatGPT is one giant f(x)." Art first: PIN 110001 → New Delhi (the IN LIFE lives in the art); "The cat sat on the" → "mat" 62% (illustration).
3. **Derivatives (Ch 5):** distance-time curve, tangent, a nudge/change triangle, speedometer.
4. **Plot twist · chain rule (Ch 5):** "How ChatGPT learns: the chain rule." Petrol ×0.5 truck ×0.2 sabzi; run backwards = backprop. Hinton photo, "Hinton · Nature 1986" (Nobel left off the slide so it doesn't imply it was for backprop).
5. **Maxima & minima (Ch 6):** full-bleed dusk valley, height = error, dots step downhill. IN LIFE: shower knob.
6. **Act 2 · Vectors (Ch 10):** graph paper, happy/joyful close, car and pizza apart (no antonym, avoids the misconception), wagon-wheel inset (illustration · 2D).
7. **Matrices (Ch 3):** chai photo → real pixel grid; the first two real pixels × a filter grid = second pixel doubled (brighter).
8. **Probability (Ch 13):** "Same question, new answer. Here's why." Index card "Monday is ___" with bars (illustration) + die; rows outside the card.
9. **Screenshot slide:** AI maths map by act, honest line, comment prompt.
10. **Closer:** report card, Save / Share / Follow, next: why king − man + woman = queen.

Fonts: Newsreader, Inter, JetBrains Mono, Kalam. Gate: measure-v2.txt ALL PASS + full-size eye check.

## Fact gate (Dec 2026)
| Claim | Source |
|---|---|
| Chain rule in Ch 5; maxima/minima in Ch 6; Bayes' theorem in Ch 13 | CBSE Mathematics syllabus 2025-26 (cbseacademic.nic.in; read via search, because the PDF host is blocked from this environment) |
| Chapter numbers: 1 Relations & Functions, 3 Matrices, 5 Continuity & Differentiability, 6 Application of Derivatives, 10 Vector Algebra, 13 Probability | NCERT Class 12 textbook, 13 chapters (secondary listings: esaral, learncbse). **Suraj: glance at your NCERT copy once** |
| GPT-3 used 12,288 numbers per token (d_model) | Brown et al. 2020, "Language Models are Few-Shot Learners", Table 2.1 |
| GPT-3 = 175 billion parameters | Brown et al. 2020, Table 2.1 |
| Backpropagation, 1986 | Rumelhart, Hinton & Williams, "Learning representations by back-propagating errors", Nature 323, 533–536 (1986). Honest note: the idea had earlier versions (Linnainmaa 1970, Werbos 1974); the 1986 paper is what made it famous. This is in the caption |
| Hinton = Nobel winner | Nobel Prize in Physics 2024 (with John Hopfield) |
| ChatGPT samples the next word, so answers vary | Sampling with temperature (OpenAI API docs) |
| Pixel numbers on s7 (and 51 63 in the multiplication) | Real 0–255 grayscale values from the photo crop |
| "Monday is ___" %, "mat 62%", the 2D arrows | Illustrations, labelled on the slide |

## Caption
You can understand ChatGPT with Class 12 maths. Nobody told you what it was for.

7 ideas from 6 NCERT chapters, and where each one lives inside AI:

How AI learns:
1. Functions (Ch 1): ChatGPT's core model is one giant function. Your words in, next-word chances out.
2. Derivatives (Ch 5): nudge one number, see if the error goes up or down.
3. Chain rule (Ch 5): backpropagation, the 1986 Nature paper (Rumelhart, Hinton & Williams) that made neural networks learn. The idea had earlier versions; this paper made it famous.
4. Maxima & minima (Ch 6): training is walking downhill to a low error.

How AI talks:
5. Vectors (Ch 10): every word becomes a list of numbers (GPT-3: 12,288 each). Similar meanings point the same way.
6. Matrices (Ch 3): a model is billions of numbers in grids (GPT-3: 175 billion). Every word passes through them.
7. Probability (Ch 13): it picks the next word by weighted chance, which is why the same question gets different answers.

Honest note: this is enough to understand AI. Building it needs more (linear algebra, statistics, code).

Which chapter did you hate most in school? 👇
Send this to the friend who asked "maths kab kaam aayega?"

#maths #learnAI #machinelearning #chatgpt #ncert #class12 #mathsbehindai #thinksafari

## First comment
Which chapter did you hate the most? 1, 3, 5, 6, 10 or 13 👇

## Music
- **Instagram in-app library (carousel):** nostalgic, light, no lyrics. Search "school days lofi" or "nostalgic piano". Start at the build.
- **Epidemic Sound (Reel version):**
  - Search: "nostalgic lofi" or "curious piano"
  - Mood: Nostalgic + Curious
  - Genre: Lo-fi / soft piano
  - 80–95 BPM, no vocals
  - A small lift on the slide 4 plot twist

## Photo search log (Suraj's source order)
| Subject | Searched | Result | Used |
|---|---|---|---|
| Geoffrey Hinton (real person) | Wikimedia Commons via Openverse; Commons API rate-limited (429) | Several CC files (Collision 2023 CC BY 2.0; UBC CC BY-SA 3.0) | "Geoffrey Hinton at UBC (cropped)", Eviatar Bach, CC BY-SA 3.0, Wikimedia Commons (the Collision file kept returning 429) |
| David Rumelhart, Ronald Williams | not searched; the photo slot goes to the Nobel-winning co-author, and all three are named in the byline | — | text credit |
| Chai (object for the pixel grid) | Openverse (Unsplash/Pexels need keys) | "Masala Chai" by h0lydevil, CC BY 2.0, Flickr | used on s7 |

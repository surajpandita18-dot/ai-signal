# You can understand ChatGPT with Class 12 maths (v5 · SHIP)

Series opener: "The maths behind AI". Next episode (promised on the closer): king − man + woman = ? (word vectors). The answer stays off the closer.

## Design v2: two acts, one artifact per slide
Every concept slide follows Suraj's rule: MEANS (plain words) → IN AI → IN LIFE, picture first (3Blue1Brown style).
1. **Cover:** NCERT contents page (no invented page numbers), chapter names scribbled out; Ch 1, 3, 5, 6, 10, 13 circled. H1 "You can understand ChatGPT with Class 12 maths." Sub "7 ideas from 6 NCERT chapters. Pictures first, formulas later."
2. **Act 1 · Functions (Ch 1):** "ChatGPT is one giant f(x)." Art first: 110001 → New Delhi; IN LIFE "Delivery form: PIN → city."; "The cat sat on the" → "mat" 62% (illustration).
3. **Derivatives (Ch 5):** distance-time curve, tangent, a nudge/change triangle, speedometer.
4. **Plot twist · chain rule (Ch 5):** "How ChatGPT learns: your chain rule." Petrol ×0.5 truck ×0.2 sabzi, box 0.5 × 0.2 = 0.1, arrow "backprop: chain run backwards" (the IN AI lives in the art; only MEANS row). Hinton photo, "Hinton · Nature 1986" (Nobel left off the slide so it doesn't imply it was for backprop).
5. **Maxima & minima (Ch 6):** full-bleed dusk valley, height = error, dots step downhill. IN LIFE: shower knob.
6. **Act 2 · Vectors (Ch 10):** graph paper, happy/joyful close, car and pizza apart (no antonym, avoids the misconception), wagon-wheel inset (illustration · 2D).
7. **Matrices (Ch 3):** chai photo → real pixel grid; the first two real pixels [51 63] × filter [[2,0],[0,2]] = [102 126] (both brighter).
8. **Probability (Ch 13):** "Same question, new answer. Here's why." Index card "Monday is ___" with bars (illustration) + die; rows outside the card.
9. **Screenshot slide:** AI maths map by act, honest line, comment prompt.
10. **Closer:** report card, Save / Share / Follow, next: king − man + woman = ? (one line, nowrap).

Fonts: Newsreader, Inter, JetBrains Mono, Kalam. Act 2 is "inside the model" (s6–s9). Gate: measure-v5.txt ALL PASS + full-size eye check of every slide.

Word counts (art text included; s9 exempt): 25 · 30 · 30 · 30 · 30 · 30 · 30 · 30 · 66 · 43. s10 counted: Report Card / Mathematics / TEACHER'S REMARK / “You will use this one day.” / Your maths teacher was right. It just took ChatGPT to prove it. / SAVE your AI maths map / SHARE to your friend who asked “maths kab kaam aayega?” / FOLLOW next: king − man + woman = ? (form labels CLASS XII, SUBJECT, GRADE and the stamp not counted, like axis labels; with them 50).

## Fact gate (Dec 2026)
| Claim | Source |
|---|---|
| Chain rule in Ch 5; maxima/minima in Ch 6; Bayes' theorem in Ch 13 | CBSE Mathematics syllabus 2025-26 (cbseacademic.nic.in; read via search, because the PDF host is blocked from this environment) |
| Chapter numbers: 1 Relations & Functions, 3 Matrices, 5 Continuity & Differentiability, 6 Application of Derivatives, 10 Vector Algebra, 13 Probability | NCERT Class 12 textbook, 13 chapters (secondary listings: esaral, learncbse). **Suraj: glance at your NCERT copy once** |
| GPT-3 used 12,288 numbers per token (d_model). Slide simplifies "token" to "word"; if challenged: a token is a word or word-piece | Brown et al. 2020, "Language Models are Few-Shot Learners", Table 2.1 |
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

Inside the model:
5. Vectors (Ch 10): every word becomes a list of numbers (GPT-3: 12,288 per word). Similar meanings point the same way.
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

## Attention loop
| Round | Verdict | Scores (Stop/Swipe/Save/Share) | Main fixes |
|---|---|---|---|
| v1 | FIX FIRST | 7/5/8/6 | restructure into two acts, twist to s4, payoff headlines |
| v2 | FIX FIRST | 7/6/8/7 | cover "you", s2 art first, absolutes, overclaims, s7 acts on pixels |
| v3 | FIX FIRST | 8/7/8/7 | s10 nowrap teaser, s4 equation back, Act 2 = inside the model, 2I filter |
| v4 | FIX FIRST (1 line) | 8/7/8/7 | s2 "The cat sat on the" restored |
| v5 | SHIP (fix verified, measure ALL PASS) | — | — |

## 48h predictions
s2 exit about −14%; s9 map drives saves; follows after s10. Log the actual numbers under Insights in FEEDBACK.md.

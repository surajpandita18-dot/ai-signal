# Diffusion v2: photo-first (4 Dec 2026)

## Brief (5 lines)
1. **Learning goal:** after the last slide, the viewer can explain how Stable Diffusion makes a picture: it was trained to spot the noise in deliberately ruined photos, then starts from pure static and removes noise step by step, steered by the prompt. They also know what steps, seed, guidance and negative prompt do.
2. **Who it's for:** Riya (24, uses AI daily, has seen AI images everywhere, has never had them explained). Meera is the second reader, served by the plain analogies.
3. **Save reason:** slide 9 is the "use it" slide: 4 knobs in Stable Diffusion apps, decoded, with typical values (steps 20–50, guidance 7–8, sourced per app), a try-it task and a score out of 4.
4. **Share reason:** "Send this to the friend who thinks AI copy-pastes from Google."
5. **Series:** "AI, explained". Next: how AI turns your words into numbers (embeddings).

## Story engine: Watch it happen
One real photo (a sunrise over a hill) is ruined and un-ruined step by step through the whole deck: 4 noise steps (s3), "what it sees" vs the hidden noise (s4), static developing into a picture (s5), every 10th of the 1,000 steps (s6), the same static steered two ways (s7), half picture and half static (s10). The plot twist is s4, in oxblood.

## Hook lab (10 hooks, ≤12 words; reviewer's tap test)
1. Before Stable Diffusion draws your sunset, it looks like this.
2. **Type "sunset" into Stable Diffusion. Step one looks like this. ← PICKED (#1)**
3. This TV static is step one of an AI sunset.
4. 1,000 tiny clean-ups turn this static into a picture.
5. Stanford asked in 2015: can a machine un-spill ink?
6. How does static become a sunset? Watch one, step by step.
7. **The AI image you saw today may have started as this. ← runner-up (#2)**
8. Stable Diffusion turns this static into your picture. Watch how.
9. Your sunset, 1,000 steps before Stable Diffusion finished it.
10. Ask an image AI for a sunset. First it makes static.

Reviewer's pick and why:
- **#2** is a concrete action plus the static photo, a clean curiosity gap. It's true for text-to-image and gives nothing away. Its "you" is an instruction, so it doesn't assume the reader uses Stable Diffusion. Tap test: Arjun y, Riya y, Meera maybe; the kicker that defines Stable Diffusion helps her.
- **#7** is the only "you" that holds for nearly everyone, and "may" keeps it honest, since not all AI images are diffusion. It needs a bridge to Stable Diffusion on s2.
- Rejected:
  - #1 "draws" contradicts s4.
  - #4 and #9 use 1,000 steps, which is the 2020 paper's count, not Stable Diffusion's default of 50.
  - #5 drops Berkeley.
  - #6 "watch one" implies a real model run.
  - #8 assumes the reader uses Stable Diffusion.
  - #10 is an absolute about all image AIs.

Slide 2 doubles as a cover: the ink photo plus "2015".

## Build
```
cd carousels/diffusion
export DIFF_PHOTOS=~/Projects/ai-signal/series/carousels/photos/diffusion   # photos + CREDITS.md live here, outside the repo
NODE_PATH=node_modules node noise-v2.cjs        # computes the noise frames into $DIFF_PHOTOS/derived
python3 build-v2.py                             # writes v2/slide-N.html and v2/credits.txt
NODE_PATH=node_modules node render-v2.cjs       # v2/diffusion-slide-N.png + v2/contact.png
cd .. && NODE_PATH=diffusion/node_modules node tools/measure.cjs diffusion/v2 10   # → v2/measure-v2-r3.txt (earlier rounds: measure-v2.txt, measure-v2-r2.txt)
```
v1 files (`build.py`, `render.cjs`, `diffusion-slide-N.png`) are untouched.

## The noise is real maths, not a filter
- `noise-v2.cjs` runs the DDPM forward process on one real photo: x_t = √ᾱ_t·x0 + √(1−ᾱ_t)·ε.
  - Linear β from 1e-4 to 0.02 over T = 1,000 steps (Ho, Jain & Abbeel 2020).
  - One fixed, seeded Gaussian noise field, drawn in 3×3 px blocks so the static reads on a phone.
- ᾱ at t = 50 / 100 / 200 / 250 / 300 / 500 / 1000 is .971 / .897 / .659 / .524 / .396 / .079 / .00004.
- s10's "about half picture, half static" = step 250, where ᾱ ≈ 0.52 (signal share of the variance).
- s5's "backwards" picture is these forward frames, mirrored and played in reverse. The slide says a real model ends on a picture nobody took.
- s6's mosaic runs in clean-up order: t = 1000 → 10, left→right, top→bottom.

## Slides, words, visual
Words = all visible text except the running kicker, page counter, NEXT bar, credit/source/"illustration" lines and art tags (Noise step 150, What it sees, "sunrise over hills", the START/END labels).
Honest visual = measure.cjs minus paper gutters between panels and minus the ≥70%-dark part of each credit gradient (≈0.495 × grad × panel height).

| # | Slide | Words | Visual: measured → honest |
|---|---|---|---|
| 1 | Cover: Type "sunset" into Stable Diffusion. Step one looks like this. + a real analogue TV showing static | 10 (+7 in the kicker) | 62.7 → 58.3 |
| 2 | Ink never un-spreads; 2015 Stanford–Berkeley team: could a machine run it backwards? | 25 | 51.9 → 51.9 (dark credit on the white of the photo, no gradient) |
| 3 | Part 1: Ruin a photo on purpose (noise steps 0 / 150 / 400 / 1,000) | 26 | 54.2 → 52.2 |
| 4 | Part 2, the twist (oxblood): it never learns to draw, it learns to spot the static. What it sees = hidden photo + noise | 27 | 51.9 → 50.6 |
| 5 | Part 3: run it backwards, static → picture in 5 bands | 25 | 53.3 → 53.3 |
| 6 | 1,000 clean-ups (DDPM 2020) · Stable Diffusion's original default 50 · SDXL Turbo (2023) one | 24 | 51.9 → 51.9 (credit moved under the panel, no gradient; the clean last row is uncovered) |
| 7 | Your prompt is a compass: same static → "sunrise over hills" / "moonrise over hills" | 27 | 53.8 → 52.1 |
| 8 | It learned from us: a subset of LAION-5B (5.85B links); makers weren't asked | 27 | 84.1 → 66.7 (text sits on the gradient) |
| 9 | USE IT: 4 knobs (steps · typical 20–50, seed, guidance · typical 7–8, negative prompt), try-it, score __/4, Carlini fine print | screenshot slide, exempt | 0 (exempt: the one screenshot slide, 4 Dec ruling) |
| 10 | Closer: Stable Diffusion doesn't create from nothing. It cleans up static until it looks like us. + send / save / follow + next topic | 44 (cap 45) | 54.8 → 50.5 |

measure.cjs: text-out 0 and clipped 0 on every slide. The one "FAIL" is s9's visual %, which is the exempt screenshot slide.

Counted lists for slides at or near the cap:
- **s4 (27):** It never learns to draw. It learns to spot the static. (11) · Ask: which part is noise? It guesses, gets corrected, repeats. Your phone camera removes noise too. (16)
- **s6 (24):** 1,000 (1) · clean-ups per picture in the 2020 paper that made it work. (11) · Stable Diffusion's original default: 50. (5) · SDXL Turbo, a faster version (2023): one. (7)
- **s10 (44):** Stable Diffusion doesn't create from nothing. It cleans up static until it looks like us. (15) · Send this to the friend who thinks AI copy-pastes from Google. Save the knobs. Follow @thinksafari for the next "AI, explained": how AI turns your words into numbers. (29)

## Alt text (paste into Instagram, one per slide)
1. An old analogue TV on a shelf showing black-and-white static, under the words "Type 'sunset' into Stable Diffusion. Step one looks like this."
2. Dark ink sinking and spreading through clear water, with text about the 2015 idea of running diffusion backwards.
3. Four copies of the same sunrise photo with more and more coloured static added, until the last one is pure noise.
4. On a red slide, a noisy sunrise photo next to the clean photo and the noise that was added: the model's job is to guess the noise.
5. One picture that changes from pure static on the left to a clear sunrise over a hill on the right.
6. A grid of 100 small frames going from pure static to a clear sunrise, above the number 1,000.
7. A strip of static above two real photos, a sunrise over hills and a moonrise over hills, showing how different words steer the same static.
8. A woman, seen from behind, photographing a pink sunset on her phone, with text about the 5.85 billion web pictures behind Stable Diffusion's training data.
9. A checklist of four Stable Diffusion settings (steps, seed, guidance, negative prompt) with tick boxes and small example images.
10. A sunrise half hidden in static, with the closing line "Stable Diffusion doesn't create from nothing. It cleans up static until it looks like us."

## Simplifications (logged)
- **TV static:** really Gaussian noise. Stable Diffusion adds and removes it in a compressed "latent" space, not on pixels; the slides show pixel noise.
- **Clean-up:** one denoising step.
- **"It learns to spot the static":** it is trained to predict the noise that was added (ε-prediction, DDPM).
- **"Your prompt is a compass":** text conditioning plus classifier-free guidance.
- **"Free image AI" (cover kicker):** its weights were released free to download (Aug 2022). Apps that run it may charge.
- **Cover scope:** scoped to text-to-image Stable Diffusion on purpose. Not every AI image is diffusion: OpenAI's 4o image generation (Mar 2025) is widely reported as autoregressive. img2img and inpainting start from your photo plus noise. v1's "Every AI image starts as TV static" was too absolute.

## Fact table
| Claim (slide) | Source |
|---|---|
| Stable Diffusion text-to-image starts from random noise ("initial noisy tensors"); the seed controls it; same seed is repeatable but not guaranteed across hardware (s1, s9) | Hugging Face diffusers docs, "Reproducibility" |
| Stable Diffusion public release (weights downloadable), Aug 2022 (s1, s8) | Stability AI, "Stable Diffusion Public Release", 22 Aug 2022 |
| 2015 idea "inspired by non-equilibrium statistical physics": slowly destroy structure with a forward diffusion process, learn a reverse process. Sohl-Dickstein, Maheswaranathan, Ganguli (Stanford) and Weiss (UC Berkeley) (s2) | Sohl-Dickstein et al., "Deep Unsupervised Learning using Nonequilibrium Thermodynamics", ICML 2015 (arXiv 1503.03585) |
| DDPM used T = 1,000 steps; Ho, Jain & Abbeel, UC Berkeley (s3, s6) | Ho, Jain & Abbeel, "Denoising Diffusion Probabilistic Models", NeurIPS 2020 (§4: "We set T=1000 for all experiments") |
| Original defaults 50 steps, guidance 7.5 (s6 "original default: 50", s9) | CompVis/stable-diffusion scripts/txt2img.py; Hugging Face diffusers docs, StableDiffusionPipeline.__call__ (num_inference_steps 50; guidance_scale 7.5) |
| App defaults: 20 steps / CFG 7 in AUTOMATIC1111; 20 steps / cfg 8 in ComfyUI → s9 "typical 20–50", "typical 7–8" | AUTOMATIC1111 stable-diffusion-webui (modules/processing_scripts/sampler.py; modules/ui.py); ComfyUI nodes.py (KSampler); checked by the round-2 reviewer |
| SDXL Turbo: "reducing the required step count from 50 to just one" (s6) | Stability AI, "Introducing SDXL Turbo", 28 Nov 2023 |
| Trained on a subset of LAION-5B (s8) | Hugging Face diffusers docs ("trained on 512x512 images from a subset of the LAION-5B dataset"); CompVis/stable-diffusion-v1-4 model card (LAION-2B(en) and subsets) |
| LAION-5B = 5.85 billion CLIP-filtered image-text pairs, distributed as URLs, collected automatically from Common Crawl alt-text, with no consent step → "makers weren't asked" (s8) | Schuhmann et al., "LAION-5B", NeurIPS 2022 Datasets & Benchmarks (arXiv 2210.08402) |
| Knob meanings: more steps "usually lead to a higher quality image at the expense of slower inference"; higher guidance is "closely linked to the text prompt at the expense of lower image quality"; negative prompt = "what to not include" (s9) | Hugging Face diffusers docs, StableDiffusionPipeline.__call__ |
| From Stable Diffusion: 350,000 prompts × 500 = 175 million generations; 94 extracted, 109 near-copies in total (s9) | Carlini et al., "Extracting Training Data from Diffusion Models", USENIX Security 2023 (arXiv 2301.13188) |
| Phone cameras apply noise reduction (s4, everyday example) | general camera knowledge, editorial analogy; no number claimed |

## Photo search log
- **4 Dec, Wikimedia Commons API:** first call hit HTTP 429 (rate limit). Later calls worked:
  - "television static": TV noise.jpg (Mysid, public domain) → used on the cover. Also Static viewed on a cathode ray tube… and Television static.gif.
  - "ink in water": Ink in the Water, Fluorescent ink in water 1–4.
  - "sunrise hill silhouette": Sikunir Hill and others.
  - "photographing sunset smartphone": Person capturing a sunset on a smartphone; Sunset view at Jiya bhoroli, Assam (a backflip, not photography).
- **Openverse** (also indexes Commons):
  - TV static: Rollcloud close-up, CC BY 3.0. Used in round 1, replaced by Mysid's whole TV set because it reads as a "TV" at a glance.
  - Ink: Leonardo Aguiar, CC BY 2.0 (used).
  - Sunrise over hill: Umberto Nicoletti, CC BY-SA 2.0 (used for every noise frame).
  - Moonrise: Dawn Ellner, CC BY 2.0 (used).
  - People photographing a sunset: Susanne Nilsson, CC BY-SA 2.0 (used; woman from behind, no face).
  - Polaroid shots rejected: one is an unnamed modern face, the other shows no development.
- **Unsplash / Pexels:** both returned HTTP 403 to automated search on 4 Dec, so neither could be searched. Every pick is a scene or object, so the Commons/Openverse picks stand.
- Full licence table: `~/Projects/ai-signal/series/carousels/photos/diffusion/CREDITS.md`.

## Caption
Type a prompt into Stable Diffusion and your picture starts as pure TV static. Here's how it cleans its way to a sunset. 📺→🌅

We ruined a real photo on purpose to show each step. Save slide 9: the 4 knobs in Stable Diffusion apps, decoded.

Which knob have you touched? One word below: steps, seed, guidance or negative.

Sources: Sohl-Dickstein et al., ICML 2015 · Ho, Jain & Abbeel, NeurIPS 2020 · Stability AI (Stable Diffusion release, 22 Aug 2022; SDXL Turbo, 28 Nov 2023) · Schuhmann et al., LAION-5B, NeurIPS 2022 · Hugging Face diffusers docs · Carlini et al., USENIX Security 2023.

Photos (pasted from v2/credits.txt): An analogue TV showing static, 2006 · Mysid, Wikimedia Commons · public domain; Ink in water · Leonardo Aguiar (Flickr) · CC BY 2.0; “Absolute Sunrise”, the photo behind every noise frame (noise computed by ThinkSafari: illustration) · Umberto Nicoletti (Flickr) · CC BY-SA 2.0; “Moonrise Over Santa Teresa” · Dawn Ellner (Flickr) · CC BY 2.0; “Photographing the Sunset” · Susanne Nilsson (Flickr) · CC BY-SA 2.0. Noise frames are our illustration of the 2020 DDPM recipe, not model output.

#AI #StableDiffusion #AIArt #GenerativeAI #MachineLearning #thinksafari

First comment: "One word: which knob have you touched? steps · seed · guidance · negative"

## Music (add in the Instagram app at upload, never vidIQ)
Search **"Comptine d'un autre été, l'après-midi" – Yann Tiersen** (solo piano, calm, no vocals). Fallback: any calm instrumental piano with no vocals.

## Review log (attention-agent, fresh general-purpose reviewer, same one re-used for re-checks)
- **Round 1 (old gate):** Stop 7 · Swipe 7 · Save 6 · Share 7 · Follow 6 · Design 8 → FIX FIRST. 16 FEEDBACK checks failed (cover absolutes and self-reference, twist leaked by the subline, "subset" missing, Carlini figure misattributed, pronoun, widow, art below text, s5 tags on band seams, "halfway" label, mosaic direction, search log, duplicate handle, co-author billing). All 16 fixed in round 2.
- **Hook lab:** reviewer picked #2 (used) and #7.
- **Round 2 (system v2 gate):** Stop 8 · Swipe 8 · Save 7 · Share 7 · Follow 7 · Design 8 → FIX FIRST on one P0: s9's "default 50 / 7.5" are the original code's defaults, not the apps'. Fixed: "typical 20–50" / "typical 7–8", with per-app sources in the fine print and the fact table. s6 now says "original default".
- **P2s fixed anyway in round 3:**
  - s6 credit moved off the mosaic.
  - Cover NEXT now reads "2015: a Stanford–Berkeley drop of ink" (trust signal).
  - s5 "run it backwards".
  - s4 drops "just once".
  - s3 tag "Noise step 1,000".
  - s6 word count corrected.

## P2 backlog (non-blocking)
- s6: the top 4 mosaic rows read as a grey slab on a phone (honest: that's what the linear schedule does).
- s7: the moonrise is upscaled 1.7× from a 1024px source and looks soft at full size; fine at phone size.
- Cover kicker says "free"; "free to download" is more exact, but it doesn't fit beside the counter.
- s2 is still the biggest estimated drop (physics opener).

## Round 3 (final, verify-only) → **SHIP**
- Reviewer's first line: "Loaded 142 checks from carousels/FEEDBACK.md".
- P0 s9 defaults: closed. All 6 P2 fixes verified. No new P0s.
- **Scores:** Stop 8 · Swipe 8 · Save 7 · Share 7 · Follow 7 · Design 8.
- **Learning gate:** pass. The viewer can say that it was trained to guess the noise in ruined photos, then builds a picture by removing noise from static step by step, steered by the prompt. They also learn the 4 knobs and their typical values.
- **v1 baseline:** Stop 6 · Save 4 · Share 6, scored by the same reviewer from the v1 contact sheet.
- **Rounds used:** 3 of 3.
- **Before posting:** re-run the reviewer once on the final files (PLAYBOOK step 8).

## NEW CHECKS proposed (for FEEDBACK.md; not added by this agent)
**Round 2/3:**
1. A default or setting value on a save slide says whose default it is (library/original code vs the apps people open), or gives the range across the top apps.
2. A credit or gradient band never covers the end frame (the payoff) of a sequence visual.
3. When a fix removes a cover element, name the job it did (e.g. the trust signal) and put that job somewhere else on the cover.

**Round 1:**
4. An act label must not reuse a diagram's counter word.
5. A sequence visual reads in the direction of the slide's verb.
6. When the cover narrows its subject, re-scan the closer, CTA and caption.
7. A multi-model paper's figure must be the one for this slide's model.
8. A dataset hero number is the training subset, or is labelled as the parent set.
9. Fraction words must hold in plain arithmetic.
10. In a band composite, the subject lands in the clean band and tags stay inside one band.

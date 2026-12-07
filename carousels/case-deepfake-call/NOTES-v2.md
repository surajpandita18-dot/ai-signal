# Case File Nº1 v2 (photo-first): the $25M deepfake call (4 Dec 2026)

## Brief (CAROUSEL-SYSTEM.md §0)
1. **Learning goal:** after the last slide, the viewer can explain the three AI tricks behind the call (pre-recorded deepfake video, cloned voices, faces learned from public footage, made believable by social proof) and use a call-back check before moving money.
2. **Who it's for:** Meera (33, non-technical, shares things that make her look smart; her parents are the share target). Riya second.
3. **Save reason:** slide 11, a 4-item "don't be the only real person on the call" checklist with a family score (__/4).
4. **Share reason:** "send this to your parents" (and to the person in your family who handles money).
5. **Series:** Case File, Nº1 of the series; next is Case File Nº2 (topic open: the alignment-faking paper scored DROP at the topic gate, so the closer no longer names it).

**Story engine:** Case File (mystery, reveal late): hook → email → the call → 4 clues, each decoded into one AI term → evidence board ("Solved it?", comment your guess) → plot-twist reveal in red → the company → the save slide → closer. Kept from v1; the change is photo-first panels and tighter words. The masked video-call grid stays as the series motif (cover, slide 3, reveal).

## Build
```
cd carousels/case-deepfake-call
CASE_PHOTOS=~/Projects/ai-signal/series/carousels/photos/case-deepfake-call python3 build2.py
NODE_PATH=../diffusion/node_modules node render2.cjs v2 12      # v2/case-slide-N.png + v2/contact.png
NODE_PATH=../diffusion/node_modules node count2.cjs v2 12       # word count + honest visual % (v2/count-v2.txt)
cd .. && NODE_PATH=diffusion/node_modules node tools/measure.cjs case-deepfake-call/v2 12   # geometry gate (v2/measure-v2.txt)
```
- Photos live outside the repo in `~/Projects/ai-signal/series/carousels/photos/case-deepfake-call/` (CREDITS.md there). `build2.py` writes `v2/credits.txt` from every `panel()` credit; the caption credits below are pasted from it.
- **Fonts:** this worktree's `diffusion/node_modules` has no `@fontsource/bebas-neue` or `courier-prime`. `build2.py` uses them automatically if installed; otherwise it falls back to a local Bebas Neue TTF (`BEBAS_TTF`, default: the OFL copy inside Filmora.app) and IBM Plex Mono for the typewriter text. To restore the v1 typewriter exactly: `cd carousels/diffusion && npm i @fontsource/bebas-neue @fontsource/courier-prime`, then rebuild.
- Old files (case2.py, case-slide-*.png, case-reel.mp4, case-cover.mp4, picasso-v1/) untouched.

## Slides (words = all visible text except header, counter, NEXT bar, photo credits, source lines, art labels/stamps; exact counted words per slide in v2/count-v2.txt)
| # | Slide | Main visual | Words | Honest visual % | measure.cjs |
|---|---|---|---|---|---|
| 1 | Cover: "He saw his CFO. He heard his team. He still sent $25M." | Hong Kong night photo + masked call window | 12 | 59.1 | 65.2 |
| 2 | "A $25M scam started with one email." + paraphrased email note (tagged ILLUSTRATION) + "He suspected phishing." | City of London photo | 19 | 51.9 | 57.8 |
| 3 | The call: CFO and colleagues he knew, looked and sounded right; 15 transfers · 5 accounts · HK$200M ≈ US$25.6M | Full-bleed masked call + HK Central at night | 21 | 74.0 | 81.3 |
| 4 | Clue 1 "Nobody talked with him." (pre-recorded, no dialogue, no interaction) → DEEPFAKE | DigiDoug at TED2019 | 25 | 53.3 | 53.3 |
| 5 | Clue 2 "The voices sounded right." (police believe AI added fake voices) → VOICE CLONING (VALL-E, 3 s) | Studio microphone | 29 | 52.9 | 71.1 |
| 6 | Clue 3 "Their faces came from YouTube." (public videos of senior staff) → TRAINING DATA, defined | TV cameras, G8 2011 (faces cropped out) | 27 | 54.8 | 72.7 |
| 7 | Clue 4 "He had already doubted once." "He doubted one email. Who doubts a whole meeting?" → SOCIAL PROOF | Empty boardroom inside a call window | 26 | 52.0 | 55.6 |
| 8 | Evidence board: "Solved it? Which clue gives it away? Comment 1–4 before you swipe." | 4 pinned clue photos + red string | 27 | 55.3 | 71.9 |
| 9 | Plot twist (red): "Everyone on the call was fake. Except him." + Baron Chan quote | Stamped FAKE/REAL call + HK Police HQ | 22 | 52.8 | 56.1 |
| 10 | "The victim: Arup." Engineers behind the Opera House; no internal systems compromised; OUR TAKE bridge to families | Sydney Opera House at night | 29 | 60.7 | 60.7 |
| 11 | USE-IT / save slide: 4-step protocol with tick boxes + "Your family's score: __/4" + @thinksafari | text (screenshot slide, exempt) | 67 (exempt) | 0 (exempt) | FAIL (exempt) |
| 12 | Closer (red): "Seeing is no longer believing. Calling back is." + send + safe word + follow for Case File Nº2 | Rotary phone photo (white-background print on red) | 37 (cap 45) | 50.7 | 50.7 |

Honest visual = union of photo/illustration panels minus text cards ([data-card]: email note, DECODE cards, quote card, CTA), minus the NEXT bar, minus call-window title bars (count2.cjs). Gradients/scrims are all ≤50% opacity, so no photo area is a ≥70%-dark text panel. s12's phone photo now sits on a red slide, so its white background reads as the print, not as the page. Geometry gate: ALL PASS except s11, the one exempt screenshot slide (`v2/measure-v2.txt`).

## Fact gate
| Claim on a slide | Claimant · source (exact figure/wording there) |
|---|---|
| "He saw his CFO. He heard his team." (cover): the CFO and other staff on the call looked and sounded like colleagues he recognised | Chan, via CNN, 4 Feb 2024 |
| Finance worker at a multinational's Hong Kong office; message from the "UK-based CFO" about a "secret transaction"; he suspected phishing | Hong Kong police (Senior Supt. Baron Chan), via CNN, 4 Feb 2024 (phishing, UK-based CFO) and SCMP, 4 Feb 2024 ("secret transaction") |
| Video call with the CFO and colleagues who looked and sounded like his colleagues; doubts put aside | Chan, via CNN, Feb 2024 |
| 15 transfers, 5 local bank accounts, HK$200M (~US$25.6M) | Hong Kong police, via CNN (HK$200M ≈ US$25.6M) and The Register, 5 Feb 2024 ("15 transfers into five local bank accounts"); slide tag: "VIA CNN, THE REGISTER" |
| Found out after checking with head office | CNN; The Register, Feb 2024 |
| Videos pre-recorded; no dialogue with the victim (he was only asked to introduce himself) | Hong Kong police, via HKFP, 5 Feb 2024 ("pre-recorded and did not involve dialogue or interaction with the victim"); SCMP/The Star (self-introduction) |
| Police believe AI added fake voices to downloaded videos | Chan, via The Register, 5 Feb 2024 ("I believe the fraudster downloaded videos in advance and then used artificial intelligence to add fake voices"); hedge kept as "Police believe" |
| Scammers used public videos of senior staff, found on YouTube | Hong Kong police, via HKFP, 5 Feb 2024 ("publicly available video and audio of the impersonation targets via YouTube"; the call came from "someone posing as senior officers of the company") |
| Quote: "(In the) multi-person video conference, it turns out that everyone [he saw] was fake." | Senior Supt. Baron Chan Shun-ching to RTHK, via CNN, 4 Feb 2024 (verbatim, CNN's brackets) |
| Company identified as Arup, May 2024; "none of our internal systems were compromised" | Arup statement, via CNN, 17 May 2024; Fortune, 17 May 2024 |
| Arup = engineers behind the Sydney Opera House | Arup (structural engineers of the Opera House); CNN/IBTimes, May 2024 |
| OUR TAKE (s10): the same trick is used on families, as a cloned voice on a phone call | FTC consumer alert, "Scammers use AI to enhance their family emergency schemes", 20 Mar 2023 ("a short audio clip of your family member's voice… and a voice-cloning program"); NPR, 22 Mar 2023. Labelled OUR TAKE. |
| VALL-E (Microsoft research, Jan 2023) imitates a voice from a 3-second recording; slide tag "ARXIV, JAN 2023" | Wang et al., "Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers", arXiv 2301.02111, 5 Jan 2023 ("3-second enrolled recording") |
| "$25M" on cover/slide 2 | rounded down from US$25.6M (CNN) |

Simplifications: "Voice cloning" (s5) is our name for what police called "fake voices" / "deepfake technology to emulate their voices". "AI copies a voice from a short clip" (s5) = zero-shot TTS with a 3-second acoustic prompt (VALL-E is prompted, not trained, on the clip). "Training data" (s6) is defined on the slide ("the examples an AI learns from"); here it means the public footage the fakes were built from. Police did not describe the model or a training step. "DigiDoug" (s4) is a real-time digital human, shown as an example of an AI-made copy of a real face, captioned as such, not as the Hong Kong fakes. Illustrations: the call grid, masks, names on tiles, FAKE/REAL stamps (labelled "illustration" in the window bar); the email is paraphrased (labelled). Editorial lines are labelled OUR TAKE (s10) or are advice (s11).

## Photo search log (FEEDBACK: log searches per real person)
- **Baron Chan Shun-ching (HK police):** Wikimedia Commons "Baron Chan", "Hong Kong police cyber security superintendent": no photo. Openverse not reached (Commons first; nothing licensable expected for a serving officer). Used: Hong Kong Police HQ building (Commons, WiNG, CC BY 3.0).
- **Doug Roble (Digital Domain):** Commons "DigiDoug" found the TED2019 photo (Steve Jurvetson, CC BY 2.0). Roble himself is on the right of that frame; the crop keeps only the projected digital double, which is the point of the slide.
- **The Arup finance worker, the real CFO and colleagues:** never named by police or Arup; no photos exist or should be used. Shown as masked illustrations.
- **Arup:** Commons "Arup office building", "Arup Fitzroy Street": small geograph street shots and ARUP Docklands (Dublin). Not used on s2 (the company is the s10 reveal); the Sydney Opera House carries the identity instead.
- Full file list and licences: ~/Projects/ai-signal/series/carousels/photos/case-deepfake-call/CREDITS.md.

## Alt text (paste into Instagram's alt-text field, one per slide)
1. Red poster: "He saw his CFO. He heard his team. He still sent $25M." over a foggy Hong Kong skyline at night, with an illustrated video call of six masked faces.
2. "A $25M scam started with one email." above a photo of the City of London; an illustrated paper note reads "From: the CFO (UK). We need a secret transaction." and "He suspected phishing."
3. An illustrated video call of five masked colleagues and him; below, Hong Kong at night with the numbers 15 transfers, 5 bank accounts, HK$200 million, about US$25.6 million.
4. Clue 1, "Nobody talked with him": a giant digital face projected on stage at TED2019; police said the videos were pre-recorded; decoded as "deepfake".
5. Clue 2, "The voices sounded right": a studio microphone; police believe AI added fake voices to downloaded videos; decoded as "voice cloning", Microsoft's VALL-E needed 3 seconds.
6. Clue 3, "Their faces came from YouTube": TV cameras on tripods at the 2011 G8 summit; decoded as "training data", the examples an AI learns from, here public videos of the bosses.
7. Clue 4, "He had already doubted once. He doubted one email. Who doubts a whole meeting?": an empty boardroom inside a video-call window; decoded as "social proof".
8. An evidence board of four pinned photos joined by red string, one per clue, and the question "Solved it? Which clue gives it away? Comment 1 to 4 before you swipe."
9. Red reveal slide: "Everyone on the call was fake. Except him." The call grid is stamped FAKE on five faces and REAL on his, beside a Hong Kong police quote and a photo of police headquarters.
10. The Sydney Opera House at night with "The victim: Arup", the engineers behind it; Arup said no internal systems were compromised; our take: the same trick reaches families as a cloned voice on a phone call.
11. A checklist titled "How not to be the only real person on the call": urgent plus secret plus money means stop; hang up and call back; set a family safe word; ask what only they'd know. Family score out of 4.
12. Red closing slide: a grey rotary phone under "Seeing is no longer believing. Calling back is." with a prompt to send this to your parents and follow for Case File Nº2.

## Hook lab (10 cover hooks, ≤12 words; reviewer's pick below)
1. On a video call with his CFO, he sent $25 million.
2. His CFO asked for $25M on video. Would you have paid?
3. He doubted the email. The video call cost $25 million.
4. A $25M video call. Spot what was wrong in 4 clues.
5. Your boss video-calls, asking for money. Is it really them?
6. Hong Kong, 2024: one video call, 15 transfers, $25 million gone.
7. Would you trust your CFO's face on a video call?
8. He checked the faces. He checked the voices. He still lost $25M.
9. The firm behind the Sydney Opera House lost $25M on one call.
10. One video call. Six faces. $25 million. What was wrong?

Reviewer's top 2 (round 1, fresh attention-agent):
- **#8, reworded "He saw his CFO. He heard his team. He still sent $25M."** (now the cover). Pure curiosity gap: he did the sensible things and still lost; promises a mechanism, not a PSA, so Arjun taps too; gives no answer away. "Checked" overstated what he did; "lost" became "sent" (exact verb: he sent it, the company lost it).
- **#9 "The firm behind the Sydney Opera House lost $25M on one call."** Social currency and a trusted name (no "dumb victim"), but it spends the s10 reveal, so it stays on s10.
Rejected: #10 "Six faces" is unsourced (reports say four to six other participants).

## Review log
- **Round 1 (fresh attention-agent, full review):** Stop 7 · Swipe 7 · Save 7 · Share 6 · Follow 6 · Design 8 → FIX FIRST. Fixed: cover → ≤12 words (#8); s4 "talked to" → "talked with" (he was asked to introduce himself); s5 "perfect" → "sounded right" + "Police believe" hedge + source The Register; s3 source → CNN, The Register; VALL-E dated (arXiv, Jan 2023); s6 "people they faked" (pre-spoiled the twist) → "senior staff", training data defined; s7 third phishing repeat → "Who doubts a whole meeting?"; s8 vague "your guess" → "Which clue gives it away? Comment 1–4"; s10 family bridge (OUR TAKE, FTC-sourced); s12 one ask, widow fixed, red slide so the photo's white background no longer blends into the page; credit lines on dark pills, scrims on s3 stats, top gradient on s10; email note tagged ILLUSTRATION and invented "RE: Confidential" line removed; call-window title bars no longer counted as art (s7, s9 visual re-measured without them); photo search log added.

## Caption (first line = keyword sentence for Instagram search)
Deepfake video call scam: how a Hong Kong finance worker sent $25 million after a video call with the company’s “CFO”. 🕵️ 4 clues. Would you have caught it?

Which clue gives it away: 1, 2, 3 or 4? Comment it, then send this to your parents and pick a family safe word tonight.

Sources: Hong Kong police (Senior Supt. Baron Chan) via CNN, 4 Feb 2024 · HKFP, 5 Feb 2024 · SCMP, 4 Feb 2024 · The Register, 5 Feb 2024 · The Standard (HK), 5 Feb 2024 · Arup statement via CNN, 17 May 2024 · Microsoft VALL-E paper (arXiv 2301.02111), Jan 2023 · FTC consumer alert on voice-clone family scams, 20 Mar 2023 · Kerala deepfake WhatsApp call (₹40,000, Kozhikode): Onmanorama, 17 Jul 2023; Business Today, 17 Jul 2023.

Photos (Wikimedia Commons): Hong Kong, where he worked (2013) · Wilfredo Rodríguez · CC0 · London. The real CFO was UK-based · Colin and Kim Hansen · CC BY-SA 4.0 · Hong Kong Central at night · Lawrence W.K. Ho · CC BY-SA 3.0 · DigiDoug, Doug Roble’s AI-driven digital double, TED2019 · Steve Jurvetson · CC BY 2.0 · a studio microphone · Will Fisher · CC BY-SA 2.0 · TV cameras at the G8 summit, Deauville, 2011 · Guillaume Paumier · CC BY 3.0 · a boardroom · Benjamin Child (Unsplash) · CC0 · Hong Kong Police HQ · WiNG · CC BY 3.0 · Sydney Opera House, 2016 · Thomas Adams · CC BY-SA 4.0 · a rotary phone · Wilfredo Rodríguez · CC BY-SA 4.0. The video-call grid, masks and stamps are illustrations; the email is paraphrased.

#Deepfake #AIScams #VoiceCloning #CyberSecurity #ArtificialIntelligence #thinksafari

First comment: "Which clue gave it away? 1, 2, 3 or 4?"

## Music (add in the Instagram app at upload; never vidIQ)
Pick: **"Time" by Hans Zimmer** (Inception soundtrack), slow instrumental build, no vocals. Fallback: **"Saman" by Ólafur Arnalds** (calm piano, no vocals).

## Round 2 result (same reviewer, ship gate system v2) — SHIP
"Loaded 142 checks from carousels/FEEDBACK.md". Scores: Stop 8 · Swipe 7 · Save 7 · Share 7 · Follow 6 · Design 8. Open P0: none. Open P1: none. Fact gate passes. Measure: ALL PASS except s11 (exempt screenshot slide). Cover tap test: Riya y · Arjun y · Meera y.
**Learning gate (reviewer):** the viewer learns the Arup Hong Kong call was a meeting of pre-recorded deepfakes built from public YouTube videos of senior staff, with AI-added voices, that felt safe because everyone senior was "there"; a recording can't answer back; the defence is to hang up and call back on a number you already have. Match with the brief: YES.

### P2 backlog (does not block)
- s9: add the SCMP line "Earlier deepfake scams were one-on-one. This faked the whole meeting." so the twist adds a new sourced fact.
- s3: darker scrim behind the stats row and source line; keep "TRANSFERS" off the tower outline.
- s10: darken the header band over the city lights.
- s2/s7: real-object photos if a usable one turns up (Arup office) instead of mood stock.
- s6: source tag breaks "HKFP, / FEB 2024" across lines → nowrap.
- s8: "you swipe." wraps alone onto line 2 → keep on one line.
- s12: three asks; consider dropping the safe-word line (it's on s11).
- Cover "He heard his team": sources say "colleagues he recognised"; slight stretch, fine for a hook.

## India hook + closer (4 Dec 2026, after SHIP, from the topic gate)
- s10 card "OUR TAKE" → "IN INDIA TOO": "They hacked trust, not computers. Kerala, 2023: a deepfake “ex-colleague” took ₹40,000 from a retiree." Source: Onmanorama 17 Jul 2023 (P.S. Radhakrishnan, Kozhikode; WhatsApp video call, face of a former colleague, ₹40,000 via Google Pay); Business Today 17 Jul 2023. Reports differ on his age (68–74) and call date (9 or 15 Jul), so the slide gives neither. The FTC family-scam point moved to the caption.
- s12 follow line: "Follow @thinksafari for Case File Nº2: another AI mystery, solved in slides." (alignment-faking scored 19/35, DROP).
- Re-gated: s10 30 words (cap), s12 31; geometry ALL PASS except the exempt s11.

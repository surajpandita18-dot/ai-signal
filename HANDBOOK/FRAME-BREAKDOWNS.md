# FRAME-BREAKDOWNS.md: copy the rhythm, second by second

How to use this file:
1. Watch the reel or open its contact sheet.
2. Read the table next to it.
3. Copy the rhythm, not the content: beat length, when chips and SFX land, where the camera moves, where the music drops.

Contact sheets show one frame every 2.5 s with the timestamp burned in. They are in `refs/sheets/`, with 540 px key stills in `refs/stills/` (cover frame 0, ~20%, ~50%, end). Every frame in them is our own work: AI illustrations (Canva AI) or public-domain paintings, plus our code-made text.

**Excluded from images (rights):**
- r36 Interstellar: official film stills (TMDB backdrops) and a StarTalk clip.
- r13, r15, r30: third-party interview footage, news photos, company footage and recorded web pages.

Those reels are described in text below, with links. The reference creators' reels (@oddarchive_101, @bymuseum.gallery, @founded, @attentioncompound) are links plus our own text teardown. None of their frames are copied.

Where to watch the finished reels: `refs/LINKS.md`.

---

## 1. Dune "Explained" (illustrated caricature): r43 *Dune Messiah Explained* (QC 8.8, sim 205)

Sheet: `refs/sheets/sheet_r43_dune-messiah.jpg` · stills `refs/stills/r43_*.jpg` · also `sheet_r29_dune-p1.jpg`, `sheet_r31_dune-p2.jpg`, `sheet_r41_tenet-illustrated-draft.jpg` (the same template on Tenet, a 540p draft).

**Constants for the whole reel:**
- 1080×1920, 30 fps, 175.8 s, 32 lines, 522 words, Kokoro am_fenrir 1.02 (VOICE.md §A).
- Header from 1.0 s: `@thinksafari` grey 30 px, then `DUNE MESSIAH` in Futura Medium ~100 px with wide tracking, then `EXPLAINED` in DIN Condensed Bold 42 px, #F7CF46.
- Captions: 1–3 words, 70 px white with a 9 px dark stroke, centred at x 500, y 1226, max width 740. **Karaoke**: the spoken word turns #F7CF46.
- Finish over everything: vignette 0.35 and grain 0.05.
- Bed: Epidemic "Signs" (Lennon Hutton, 88 BPM) at 19 dB under the voice, duck 2 dB.
- Whoosh (−22) on the cut into lines l03, l08, l12, l19, l23, l29.
- Low boom (−8/−9) on l20 "burns out his eyes", l25 "Chani dies", l32 "Paul won".
- Stamp (−24) on the warning-label gag at 167.7 s.

**Picture rule:**
- One AI illustration per line (29 images, some reused from r29/r31 because the Canva quota was cooling down).
- Each still has a slow Ken Burns: kb `[s0, s1, x0, y0, x1, y1]`, typically scale 1.00→1.08 or 1.06→1.06 with a y drift of 0.62→0.42.
- Any still held more than 3.9 s gets 1–3 **punch-ins**: a hard reframe to ×1.17–1.35 that lands on a word start.
- Result: a visual change every 2–3.5 s, but only about 29 real image changes in 176 s.

| time (s) | line / words (voice) | shot (image) | motion | on-screen text | sound |
|---|---|---|---|---|---|
| 0.00–1.35 | l01 "The hero of Dune killed…" starts at 0.20 | **Cover = frame 0**: hooded Fremen crowd, one blue-eyed kid in front (s06 art) | still, held 1.35 s | header ×1.35 from y 125 · `61 BILLION DEAD. / IN HIS NAME.` (white + amber) · `DUNE EXPLAINED · 03` chip at y 680 | bed fades in 0.05 s, voice under the cover |
| 1.35–4.45 | "…sixty-one billion people. And he saw it coming." | Paul on a throne before planets on fire (s01_b), embers 40 | kb 1.30→1.00 (a pull **out**, the only one) | karaoke "billion **people**." | — |
| 4.45–10.29 | l02 "That's his own count, in Dune Messiah… And he couldn't stop it." | Paul at a window over an endless army (s02) | 1.04→1.10, then punch to 1.32 at 7.8 s | "own count," / "Part Three" / "couldn't stop **it**." | whoosh 9.9 |
| 10.29–15.99 | l03 "Twelve years after he won, Paul rules the known universe…" | Paul on a throne in a gothic hall (r31 art) | 1.00→1.08, punch 1.25 at 13.6 s | red chip **12 YEARS LATER / EMPEROR. AND GOD.** (x 55, y 395) | — |
| 15.99–26.23 | l04 "And Paul hates it… Genghis Khan… Hitler… Not very impressive." | Paul + Stilgar at a lamp-lit map table | tilt y 0.62→0.42, then 3 punch-ins (1.14, 1.27, 1.23) on "He tells", "Genghis", "six million" | "Genghis Khan **killed**" | — |
| 26.23–31.79 | l05 "Then Paul gives his own number. Sixty-one billion. Ninety planets sterilized." (slow 0.96, 0.7 s gap after) | crowd of Fremen kids with knives, ships burning behind (s06), embers 60 | 1.00→1.08, punch 1.30 | chip **THE JIHAD / 12 YEARS OF HOLY WAR** | the first big beat |
| 31.79–34.97 | l06 "So why doesn't the most powerful man alive just stop it?" | Paul alone under a light shaft on stairs | hold 1.06 | — | **re-hook question at 32 s** |
| 34.97–39.54 | l07 "Because Paul has seen that even his death won't stop it." | armies under a red sky, fire falling | 1.00→1.10, punch 1.19 | — | embers |
| 39.54–43.80 | l08 "But his enemies want him gone. They meet in secret." | four hooded figures, crown on the wall | hold, punch 1.27 | — | whoosh 39.2 |
| 42.77–49.92 | l09 "Four of them. The Bene Gesserit. The Spacing Guild. The Tleilaxu… And his own wife." | the four plotters at a candle-lit table | 1.00→1.07, punch 1.24 | chip **THE CONSPIRACY / FOUR ENEMIES** (enters on "Bene") | — |
| 49.92–55.70 | l10 Irulan / "He loves Chani." | Irulan kneeling, Paul beside her | 1.04→1.10, punch 1.19 | "Princess **Irulan**." | — |
| 55.70–62.06 | l11 the contraceptive | NEW art: Irulan tipping glowing powder into a bowl | 1.00→1.08, punch 1.30 | "into **Chani's** food," | whoosh 61.7 |
| 62.06–68.24 | l12 "Duncan Idaho… brought back from the dead." | Duncan with sword among soldiers, sparks (r29 art) | tilt 0.62→0.42, punch 1.23 | "Duncan **Idaho**," | — |
| 68.24–79.45 | l13–l15 metal eyes / "He takes the gift anyway." (slow) / "Kill the emperor." | NEW art: Duncan close-up, steel eyes, green lab tanks | 1.00→1.08, then 3 punch-ins | chip **THE GHOLA / A DEAD MAN, REGROWN** | — |
| 79.45–86.89 | l16 "Here's the cruellest part…" l17 "giving birth will kill her." | Irulan's bowl again (callback), then the s02 window crop at ×1.42 on "And" | tight holds, `no_punch` | — | the mid-reel re-hook at 80 s |
| 86.89–94.61 | l18 Chani's fertility diet, "She gets pregnant." | Chani crying, Fremen kids behind | ×1.45→1.49 + punches | — | — |
| 94.61–101.22 | l19 "Then the trap springs… stone burner, an atomic weapon." | NEW art: white-violet blast behind Paul, arm over his eyes, embers 70 | 1.04→1.10, punch 1.28 | chip **STONE BURNER / A WEAPON THAT BLINDS** | whoosh 94.3 |
| 101.22–113.44 | l20 "But the blast burns out his eyes." (slow) l21–l22 the blind are left in the desert / "how does he see without eyes?" | NEW art: blindfolded Paul in a smoking street, whispering crowd, embers 40 | 4 framings on one image | — | **boom 100.8** on "burns" |
| 113.44–120.39 | l23 "Until the day Chani gives birth." (0.6 gap) l24 "Twins…" | NEW art: cave, candles, Chani with two newborns, Paul kneeling | tilt then 2 punches | — | whoosh 113.1 |
| 120.39–127.24 | l25 "Chani dies… Paul is truly blind." (slow, **1.2 s gap**) | NEW art: dying candles, Paul holding her hand | 1.00→1.08 + punches | — | **boom 120.7** |
| 127.24–136.36 | l26 "And the order in Duncan's mind fires… the real Duncan comes back." | NEW art: Duncan, hand on knife, crack across his metal eyes | 3 framings | "**mind** fires." | — |
| 136.36–143.74 | l27 Tleilaxu offer: "Chani, regrown… Paul says no." | NEW art: shape-shifter beside a green tank with a floating silhouette | 1.00→1.10 + punches | — | — |
| 143.74–150.76 | l28 the knife throw | NEW art: Paul throws a white knife; babies in a basket | ×1.70 close → wide 1.00→1.07 on "And" | — | whoosh 150.4 |
| 150.76–162.44 | l29 "…walks alone into the desert." (**1.4 s gap**) l30 "The man who could see the future couldn't escape it." (slow) | NEW art: golden dunes, a small far figure, footprints, Alia in the foreground, embers 35 | 4 framings, slow | "into the **desert**." | the emotional low |
| 162.44–170.60 | l31 Frank Herbert's warning label | Paul before a crowd of candles (r31 art), held crop ×1.25 | hold | **hazard sticker** "WARNING · MAY BE DANGEROUS TO YOUR HEALTH" pops in 3 frames (130%→112%→100%) at 167.7 | **stamp 167.7** (the comic gag) |
| 170.45–172.80 | l32 "Paul won. That's the tragedy." (slow) | Paul on a red cliff over an army (r31 art), embers 50 | 1.00→1.08 | "That's the **tragedy**." | **music OUT** (section gap) + boom 170.2 |
| 172.80–175.84 | "So be careful who you'd follow into the desert." | same, punch to 1.15 at y 0.38 | — | end chip **FOLLOW CAREFULLY · DUNE 01–03** (from 173.9) | music back over 0.4 s, fades out 1.2 s |

**What to copy:**
1. **Cover hold**: frame 0 is a designed cover with the voice already speaking under it; it dissolves at 1.35 s.
2. **One image per line**, punch-ins on word starts. No hold over 3.9 s without a change.
3. **Chips mark chapters**: 5 chips in 176 s (one every ~30 s). Red #E04848 chip, white bold name, sub-line at 32 px or more.
4. **Re-hook questions** at ~32 s and ~80 s. **Twist and death lines are slowed** and followed by 0.7–1.4 s of air.
5. **3 booms** only, on the three blows. **Music drops out under the verdict.**
6. **One visual gag** near the end (the warning sticker plus a stamp SFX). This is the "fun element" (G4).
7. **End chip** that names the series, plus a follow driver. The voice line *is* the CTA ("So be careful who you'd follow").

Earlier episodes:
- r29 (sheet `sheet_r29_dune-p1.jpg`): one image per line, chips ARRAKIS / BENE GESSERIT / THE FREMEN / SARDAUKAR. The hook "trap" lands at 2.4 s. End card "DUNE EXPLAINED · 02 NEXT".
- r31 Part Two: the same rhythm with a twist drop.

---

## 2. Painting Decoded: r39 *Ivan the Terrible and His Son Ivan* (Repin, 1885) (final delta PASS 8.8, sim 192)

Sheet: `refs/sheets/sheet_r39_painting-ivan.jpg` · stills `refs/stills/r39_*.jpg` · Ep 01: `sheet_r37_painting-ambassadors.jpg`.

**Constants for the whole reel:**
- 125.5 s, 29 lines, Chatterbox Voice 3 (VOICE.md §B).
- **One public-domain painting** (Commons high-res), plus one real 1913 photo of the slashed canvas (PD).
- The camera is a crop box `[cx, cy, w]` in % of the painting that moves between holds:
  - `glide` 0.3–0.9 s eased (default)
  - `HARD CUT` (glide 0) for shock
  - `dissolve` 0.15–0.6 s for sorrow and time jumps
  - inside a hold, a slow push of 5–10% (`to` box)
  - `fit` = whole painting, letterboxed on a blurred, darkened copy (blur 40, dark 0.4)
- Captions: the line's ` | ` chunks, Montserrat Bold 62 px white with a soft shadow, centred, baseline y 1420, max width 920. No karaoke. Each chunk starts 0.12 s before its first word.
- Vignette 0.1.
- Bed: Epidemic "Finding Melody" (Gavin Luke, story-emotional) at 14.5 dB under the voice, lifted +2.5 dB in gaps, +4.5 dB during l19–l21.
- Two **dips to −32 dB** (l14 "Tsar swung" → l15, and l22 "years" → l23).
- Two low booms (−4 and −5) on "swung" and "over".

| time (s) | voice (chunk) | crop / what we see | move | notes |
|---|---|---|---|---|
| 0.0–~1.0 | l01 "He just struck his son." (caption hidden: the cover says it) | **cover**: both figures, the father's eyes. `He's not the victim. / He's the KILLER.` (amber "killer.", 96 px, y 720) | hold 1.0 s | cover = frame 0, voice from 0.12 s |
| 1.92 | "It will kill him." | the son's face and the wound | dissolve 0.15, push 17→15.5% | — |
| 3.00 | "Look at his eyes." | the father's eyes | glide 0.6 | hook complete by 3.6 s |
| 5.05 | l02 "That's Ivan the Terrible." | Ivan, upper body | glide 0.7 | — |
| 6.11 | "The most feared man in Russia." | **full painting** (fit) | glide 0.8 | the credit beat |
| 8.97 | "Right now, just a father." | father holding son | glide 0.8 | — |
| 11.10 | l03 "Repin didn't paint the blow." | the staff on the floor | glide 0.8 | the myth flip |
| 12.51 | "He painted the second after." | the two faces | glide 0.8 | 0.8 s gap after |
| 14.67 / **16.41** | l05 "Those eyes." / "Wide open." | eyes 12% → **eyes 7.5% (HARD CUT)** | — | the tightest crop = shock |
| 18.77–25.46 | l05–l07 "his own hand" / "presses the wound" / blood / "His lips are on his son's hair." | hand → fingers on wound (**cut**) → blood → mouth on hair (**cut**) → father's face | glides 0.5–0.6 with hard cuts on the key nouns | detail tour A, one detail per word |
| 27.80 | l08 "On the floor, the staff he swung." | the staff | **pan along it** to the iron tip | — |
| 29.26 / 31.52 | "The rug kicked up." / "It all took one second." | the rucked rug / full painting | — | — |
| **34.09** | l11 "So what could make a father do this?" | back to the two of them, then closer on "do" | glide 0.7 / 0.3 | **re-hook question at 34 s** |
| 37.4–44.3 | l12–l13 the pregnant wife / "He hit her." | the room → son's face → the empty side of the room → Ivan's face → the iron tip | — | backstory over empty space (no fake faces) |
| 46.22 / **47.56** | l14 "His son stepped in to protect her. / And the Tsar swung." | son in his father's arms → **the staff, full length** | dissolve 0.3 | **boom on "swung", music dips to −32 dB**, 1.0 s gap |
| 49.83–51.15 | l15 "Within hours, she lost the baby." (ex 0.45) | the empty side of the room → overturned cushion | dissolves 0.5 | grief = dissolves, empty frame |
| 53.78–58.67 | l16–l17 "He was twenty-seven." / "No anger. / His hand still reaching…" | son's face → his hand on the floor → son → close → **his hand gripping the robe** (a `ring` highlight) | glides | the emotional turn |
| **61.87** | l18 "But that blow killed more than a son." | **pull back** to the whole room (box 100→104%) | glide 0.8 | second re-hook at 62 s |
| 64.5–72.4 | l19–l21 heir / Feodor "gentle" / "died in 1598, with no heir" | jewelled collar → Ivan → red cushion (**cut** on "gentle") → the dropped staff → limp hand → dying heir | — | the consequence chain |
| 73.64–77.48 | l22 "A dynasty… for over seven hundred years / was over." (ex 0.8) | full painting → slow push 44→34% → **father and son, dissolve 0.5** on "over" | — | **the reveal (~62%)**: boom (−5) + second −32 dB dip, 1.0 s gap |
| 79.4–82.4 | l23 famine / fake tsars / invasion | full → dark left side → window light → the rug (**hard cut** on "invasion") | — | a brisk list, weight on each word |
| 85.0–86.4 | l25 "All of it started here. / With one swing." | the two of them → the staff | — | callback |
| 88.61 | l26 "What about the painting? / It never found peace either." | **the painting as a framed object** (frame line, 112% box) | dissolve 0.6 | the third act: the painting's own life |
| 91.4–95.9 | l27 "1885: another Tsar banned it" | framed → full → wider | glides | year = its own sentence in the voice |
| 95.93 → **97.64** | l28 "1913: a man slashed it / three times with a knife." | painted faces (**hard cut**) → **the real 1913 photo of the slashed canvas**, same framing = a match cut → push into the three cuts | inset zoom 1.0→1.45 | real proof in a painting reel |
| 100.5–105.6 | l29 "2018: …smashed the glass… right across the son." | figures (**cut**) → framed painting → son's body → across the son | — | escalation |
| 107.5–108.4 | l30 "He said the painting lied about the Tsar." | the Tsar's face → his eyes | — | — |
| 110.8–112.2 | l31 "…people are still swinging at it." | full → the staff | — | the callback verdict |
| 114.1–119.1 | l32 "Maybe that's what Repin painted in those eyes. / Not rage. / The second you know / it can never be undone." (slowest, ex 0.5) | the two of them → eyes 13% → 10.5% → **9% on "never"** | glides get shorter (0.8 → 0.3) | ends on the tightest eyes, like the hook = a loop |
| 119.52–125.5 | (on "undone" +0.45 s) l33 spoken tease, no caption: "Next time, another secret hiding in plain sight." | **END CARD**: framed painting on dark; *Ivan the Terrible and His Son Ivan* / by Ilya Repin, 1885 / "01: the skull nobody saw" / "03: another secret in plain sight" | dissolve 0.25 | the series ladder as the follow driver |

**What to copy:**
1. A **new crop every 1–3 s**. The camera is the editor; there are no other visuals.
2. A **hard cut** to the tightest crop for shock words ("Wide open", "wound", "gentle", "invasion", "1913").
3. **Dissolves for grief and time**. Glides for everything else.
4. A **question re-hook at ~34 s and ~62 s**. The reveal at about 60–65%, with the music out and a boom.
5. A **third act about the object itself** (banned, slashed, smashed), with one real archival photo.
6. **End on the same detail as the hook** (the eyes), then the framed painting as the end card with the episode ladder.

Ep 01 r37 *The Ambassadors* (QA 8.3) follows the same shape:
- Hook "You've seen this painting. But you missed the skull."
- Credit (Holbein, 1533) → "Look again." → left/right tour (dagger "Twenty-nine", book "25")
- Heavens/earth shelves → broken lute string, Lutheran hymn book, half-hidden crucifix
- **The anamorphic skull reveal**: an `anam` un-stretch effect, "It's a skull.", ex 0.85, music dip −32 dB, boom −3
- Verdict + human question → framed end card

---

## 3. Our reels described in text only (third-party material, so no frames here)

| reel | what it is | rhythm worth copying | rights note |
|---|---|---|---|
| **r15** "$10M gone → $5.4B" (Higgsfield / Alex Mashrabov), 75.4 s, our winner: 1,390 views in 4 h, 9× our median | remake of @founded's look (warm interview frames, glow captions, white idea cards, logo cards, counters) with a stronger hook + twist | 0–1.0 s cover "$10M GONE. / $5.4B IN 16 MONTHS" + red counter −$1M→−$10M under the voice · a reveal every ≤5 s (3.8 $5.4B, 7.6 founder, 13.4 TWICE, 16.7 AI FACTORY, 21 Snap, 26.7 he quit, 32.2 Higgsfield, 38 −$10M, 41.2 change of course) · 36.7 s "And at first, it didn't work." (the turn) · 47–63 s **money ladder**: cards shorten to 0.6–1 s as the numbers climb (15M users → $100M → $200M → $400M round → Nvidia → $15B) · 64.3 s "But the strangest part of this story isn't a number." · 71.3 s music drops on "By decree" (a president made him a citizen) · 72–75 s verdict on the flag, no end card, loops to the cover · colour acts: warm interview → red loss → cyan money → white cards → teal ending | interview frames and photos belong to third parties: see the IG link |
| **r13** "Trae Stephens / the Mafia game" (remake of @attentioncompound De9yb6rMm2s), ~71.5 s, 92% match | doc kit: real interview clips, the game's own footage, Anduril's film, real photos; red MAFIA title; strobe roll calls; calm low US doc narrator | **cut lock** on the reference's 151 cut times (±0.05 s, ~2.1 cuts/s) · about 30 anchor words within ±0.1 s of the reference's word times · grade preset attention-doc (toe 0.11, sat 1.2, mid 0.15, vignette 0.58) · music 11 dB under, duck 4 | all third-party clips: link only |
| **r30** "OpenAI agents' message board" | doc reel with recorded web pages and highlight sweeps (docclips `page`) and clips | Suraj: "sahi hai but clips recording kam hai … documentary wali feel kam" → ≥50% real material rule | recorded third-party pages |
| **r36** "Interstellar Explained: 3 hours = 23 years", 157 s, QA 8.3 | official film stills (TMDB textless backdrops) + EHT M87* photo (CC BY 4.0) + NASA Goddard black-hole simulation + GPS satellite art (PD) + a 6 s Kip Thorne StarTalk bite + the CQG paper as a docclips `doc` close-up | the illustrated-explainer rhythm, but with real stills and a science "receipt" chain; "the cruellest scene in Interstellar is real physics" hook | film stills + StarTalk = excluded |

---

## 4. Reference creators: links plus our text teardowns (watch the link, copy the rhythm, never the frames)

### 4a. @oddarchive_101 "DUNE EXPLAINED" (Dune Part One recap): the style source for the illustrated series
- Link: https://www.instagram.com/reel/Dg2-nkLKv9p/ (posted 12 Dec 2026, 31.7K likes, 224 comments, 174.9 s)
- **Look**:
  - 29 shots, one still illustration per narration beat, average 6.0 s (1.2–8.6 s). Cuts land on sentence starts.
  - Every still has a 4–8% push or drift, warm grain and soft lens glow. Orange embers drift over the desert shots.
  - Header fixed top-centre: grey handle (y≈155, ~30 px) → "D U N E" thin geometric caps (y≈245, ~95 px) → yellow "EXPLAINED" (y≈320).
  - Red chip top-left (x 55–305, y 375–480, #E04848) on ARRAKIS / BENE GESSERIT / THE FREMEN.
  - Captions: 1–3 words, ~80 px, white with a stroke, y≈1245, karaoke yellow.
  - Frame 0 is just shot 1 with the header (no designed cover; we added one).
- **Voice**: deep male, wide range, 2.77 w/s, sentence gaps ~0.25 s, a pause before each twist ("He doesn't.", "But it's a trap.").
- **Music**: a dark drone/pulse, F minor, building ~5 dB to the end, cut on the last word. No SFX beyond soft whooshes.
- **Beat map** (ref seconds):

| ref seconds | beat | chip |
|---|---|---|
| 0–6.3 | noble family on a storm cliff | |
| 6.3–14.9 | dunes | ARRAKIS |
| 14.9–22.5 | spice | |
| 22.5–28.8 | Paul's dream | |
| 28.8–35.9 | the sisterhood | BENE GESSERIT |
| 35.9–49.1 | the gom jabbar test ("and he dies / He doesn't") | |
| 49.1–62.1 | Arrakis, the Baron | |
| 62.1–69 | the sandworm | |
| 69–76 | | THE FREMEN |
| 76.1–77.4 | 1.2 s snap on "trap." | |
| 77–104 | the betrayal | |
| 104–122 | escape, visions | |
| 122–158 | Kynes, Stilgar, Chani, Jamis | |
| 158–175 | Paul alone on a ridge | |

- **Our changes in r29**: a designed cover on frame 0, punch-ins inside stills over 3.9 s (our hold gate), the bed at 19 dB under (theirs ~5 dB), an end card with "02 NEXT", and the hook payoff "trap" moved to 2.4 s after the sim.

### 4b. @bymuseum.gallery "Gardening on Sunday" (John Falter, 1961): the style source for Painting Decoded
- Link: https://www.instagram.com/reel/DZgWX3XFOs-/ (13 Jun 2026, **7.0M views**, 250.9K likes, 144.4 s, about 98× the account median)
- **Camera**:
  - ONE camera moving over the still. Only 4 hard cuts in 144 s (83.1, 104.0, 140.4 s + the end card).
  - 30 holds, mean 4.1 s (median 3.5). Glides 0.5–1.0 s eased.
  - Pushes inside holds of 3–11%. Widest crop 62% of the width; tightest 7%.

| ref seconds | beat | what happens |
|---|---|---|
| 0–11 | setup | "Two yards, one painting. Completely opposite lives." + the credit (painter, magazine, year) |
| 11–16 | turn | "It looks like a joke about lawn care. **It isn't.**" |
| 16–47 | detail tour, side A | 6 crops, one detail in ≤6 words each |
| 47–50 | cross-over | "Now cross the property line." (pull back + glide across) |
| 50–83 | side B | the opposite in the same rhythm, funnier ("Weeds winning") |
| 83–117 | reveal | hard cut to a letterboxed full view: "But here's what Falter actually painted. Not the mess." + 3 proof details |
| 117–140 | verdict + human question | an 18.5 s full-view hold: "If perfection costs your Sunday, is it still worth having?" |
| 140–144 | end card | framed painting, title, "Which painting should we cover next?" |

- **Voice**: calm, warm documentary male, 1.80 w/s overall, median pause 0.66 s, F0 113 Hz (closest Kokoro: am_michael).
- **Music**: one soft instrumental bed ~18–19 dB under, no drops, no SFX. Mix −14.1 LUFS.
- **Captions**: 2–6 words, Montserrat-like Bold ~60–64 px, centred, baseline y≈1420–1440, soft shadow, no box, no word pop.
- **Our additions in r37/r39**: a designed cover hook, music dips and booms on the reveal, a third act (the painting's own history), real archival proof, and an episode-ladder end card.

### 4c. @founded "Higgsfield" (the r15 source)
- Link: https://www.instagram.com/reel/DgSLDcQO5Gj/ (6.8K likes).
- **Its weak spot, which we fixed**: no question in the hook, a 35 s stats dump, no twist.
- **The look we copied**: warm interview close-ups, 1–3 word glow captions (Helvetica Condensed Black + Didot italic), white idea cards, logo cards, counters.

### 4d. @attentioncompound "Trae Stephens / Mafia" (the r13 source)
- Link: https://www.instagram.com/reel/De9yb6rMm2s/
- **Look**: 151 cuts in ~72 s; real interview + game + company footage; a red MAFIA title; strobe roll calls; a low, calm US doc narrator; a warm doc grade.
- **Its weak spot**: a slow career-bio middle. Our retention critic predicted only ~24% reach the end. A remake copies the reference's weak spots, so pick references whose middle holds.

### 4e. YouTube channels we study (long-form craft): watch on YouTube
Jacob Geller, Nerdwriter1, Folding Ideas, Johnny Harris, Defunctland, Like Stories of Old (angles: `fastvid-CREATOR-ANGLES` in ~/Pojects/Thinksafari/tools/fastvid/CREATOR-ANGLES.md on the Mac); Veritasium (Type I curiosity titles), Kurzgesagt (payoff at ~73%), LEMMiNO (mini-reveal before 90 s), Wendover (a human at eye level), Vox (a design system per video).

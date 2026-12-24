# money-ladder — founder money story (FOUNDED look)

Source: `reels/r15-ref-DgSLDcQO5Gj` ("This AI startup burned $10 million…", Higgsfield / Alex Mashrabov) — our best
founder reel; `winner/WINNER.md` has the full teardown. Reference: @founded DgSLDcQO5Gj — 6,825 likes, 55 comments.

## When to use
A founder story with a real loss or low point, then a turn and a fast money ladder (round after round), and one
non-money twist to end on. 60–80 s. Startups, AI labs, founders with public numbers (raises, run-rate, valuation).

## Why it works (numbers)
- Ours: **1,390 views in ~4 h** (account median ~150, so ~9×), **98.4% non-followers**, 14 saves, 2 follows, 0 sends,
  1.25 views per viewer (rewatch/loop). Best start we have recorded.
- The hook states loss and payoff together ("burned $10 million" → "worth $5.4 billion"): a gap the viewer must close.
- Every money number ticks up on screen (counters), every claim has a source chip, white idea cards land the
  one-word punches ("TWICE.", "SO HE QUIT."), and the music drops out on the twist word.

## Beat structure (r15 timings, 75.7 s; 59 shots: 40 pic, 6 money, 6 card, 5 logo_card, 2 black)
| t (s) | lines | beats | what happens |
|---|---|---|---|
| 0–7.6 | p01–p02 | pic, money (red), counter `$0→$5.4 BILLION` | loss + payoff gap; cover (split) held 1.0 s |
| 7.6–24 | p03–p05 | pic (ICPC footage), card "TWICE.", logo_card Snap, counter | credentials in punchy beats; first exit |
| 24–32 | p06–p07 | pic, logo_card | why he left: the bigger thing coming (video) |
| 32–41 | p08–p09 | pic (Kazakhstan), money (red), counter `-$10M OF A $16M SEED` | the low point |
| 41–46 | p10 | riser into the turn, fast pics | "Then he changed course" |
| 46–60 | p11–p13 | counters (USERS, $100M→$200M), logo_cards (Goldman, Intel, Nvidia), money (green) | the money ladder, 0.6–1 s cards |
| 60–64 | p14 | counter `$15B REPORTED`, chip BLOOMBERG | the newest number |
| 64–66 | p14b | card / black | pattern break: "the strangest part isn't a number" |
| 66–75.7 | p15–p16 | pic (president photo), card | twist that calls back to the loss; verdict line; music out on "by" |

## Hook shape + 3 hooks
Shape: *[company] burned/lost [$A]* on *[the wrong idea]*. *[Short time]* later it was worth *[$B]*.
1. "This AI startup burned $10 million on an idea that didn't work. Sixteen months after launch, it was worth $5.4 billion." (r15)
2. "[He] lost [$X] of his [$Y] seed before anything worked. [Two] years later, [company] is worth [$Z billion]."
3. "[Company]'s first product failed. Its second made [$X million] a month. Here's what changed."

## Look + pace
- Cut on a spoken word every ~1.0–1.3 s; slow Ken Burns on everything (clips push 4%, clamp trims to clip length − 1.8 s).
- Captions: glow, UPPER, size 54, weight 800, y 960, maxW 720, glow 1.3, max 3 words; off on white cards, counters, `hide`.
- Name tags (`tag` on a shot): amber #F5A623 40 px at y 1105 on a dark plate. Source chips (`chips`): #F5B800 44 px at y 1196.
- Counters (`counters`): values tick every 0.09 s (`vals`, `fmt`, optional `sub` label under), captions off while they run.
- Money shots (`beat: money`): a real US $100 bill photo (`money_photo`), 4 crops × 3 scales, look red/cyan/green.
- Cover: recipe `split` (red loss | green win halves of the bill, `-$10M LOST FIRST` / `$5.4B 16 MONTHS LATER`, founder
  cut-out, "HIGGSFIELD AI FOUNDER", "SAME FOUNDER.", Didot "What changed?"), held 1.0 s, fade 0.04.
- Grade: attention-doc preset (toe .11, sat .95, mid .15, vignette .35).

## Voice, music, SFX
- Voice: Kokoro `am_fenrir` 1.2× (r15 winner voice), start 0.1, hold 0.8; spell numbers in `say` ("ten million dollars").
- Music: `curious-explainer/ES_Fragment - Lennon Hutton.mp3` atempo 0.95 + bass lift, under 11 dB (min 8), duck 4,
  one section ending 0.1 s before the twist word (`until: "@p15:by-0.1"`).
- SFX (23): CASH on money, SHUT on chips/logo cards, WH on cuts into cards, BOOM on the low point, RISER 2.3 s before the turn.

## QC lessons (r15, LEARNINGS.md R/N/C rules)
- Real US dollars only under "$" (no euros/zloty stock); no stand-in people: real founder footage/photos only.
- First 3 s stay above ~15% brightness; frame 0 = the cover, held ~1 s with voice under it (no 1-frame flash).
- Use a pattern-break line before the twist; source chip on every number (N4).

## Time for a new reel
Script 15 min + assets 15–20 min (footage cuts, bill photo, logos, cut-out) + shots 10 min + voice/draft ~5 min → **~40–50 min**.
Equivalence: template vs r15 gen.py on the same word timings → 0 differences (111 scenes, 22 clips, 23 cues).

## What worked (r25 Palantir, 20 Dec 2026: ~45 min to a 0-FAIL final)
- **Primary numbers fast:** SEC XBRL company-concept API (`data.sec.gov/api/xbrl/companyconcept/CIK…/us-gaap/NetIncomeLoss.json`) gives every 10-K year in one call; cite form + filing date.
- **Receipts typeset in code** (PIL, r25 `make_receipts.py`): a 10-K table and a dated headline clipping, labelled "Source: …". Shown with `raw` + `kin.receipt` at box width 904, then a white card swap after ~2 s so the receipt never holds >2.5 s.
- **Anchors use the TEXT words** (`@p01:$2`, `@p08:in-q-tel`, `@p15:$4.5`), never the `say` spelling ("two"); punctuation other than `.,?!:;"` stays in the word.
- **Logos/seals on a pre-composited 1080×1920 dark frame** (photo beat) keep them above y 1140, so the caption never sits on them; a small PNG at `s<1` drifts.
- **Mix:** `under_db 20, min_under_db 18, ride true, duck 3` → K9 bed 20.5 dB. Master ceiling: put `"mix": {"master": {"ceil_db": -2.0}}` in timeline.json after gen (the template doesn't pass `mix` yet; r25 `patch_mix.py`) → −1.9 dBTP after AAC.
- **Voice onsets:** `pre` 0.12 (0.18 on S/F/Th lines) passes K7. But Kokoro softens line-initial "Then / And / The / In-…" and "It's" after a full stop; whisper large-v3 hears "and / in / — / he's". Start lines with a hard consonant or the subject ("Karp then got…", "Next came…", "Your smartest…"). CASH/BOOM tails >0.7 s mask the next line's first word.
- **Chips ≤25 characters** at 44 px; card words ≤150 px for 9+ letters; reelkit render-check flags anything right of x 888.
- **Reuse beats search:** r11/r13/r15 + remake-lib gave all Karp/Thiel/CIA/money assets in ~1 min.

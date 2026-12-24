# clips-only-story: a story told only by real clips (no narrator)

First reel: **r42 "Senator, we run ads"** (22 Dec 2026), 2018 Facebook hearing → 2023 AI hearing → 2024 callback,
all from the U.S. Senate's own committee video. Research and the 4 story shapes: `research/CLIPS-ONLY-STORY-FORMAT-2026-12-22.md`.

## When to use it
A story the real people already told out loud: hearings, press conferences, mission audio, keynotes, interviews.
Best when the audience half-knows one famous line and the twist is in the ORDER (call-and-response across years,
a promise ladder, a callback). Shapes (research §2.1): T1 promise vs reality · T2 "they said it was impossible" ·
T3 call-and-response (r42) · T4 slow-reveal minute-by-minute (Apollo 13).

## Why it works (proof)
WaPo "5 awkward moments at the Facebook hearing" 6.06M · CNET hearing supercut 10.5M · NBC "We run ads" 393k ·
a small channel's Jensen Huang supercut 35k (T2). Nobody owns the short, designed clip-chain with a callback ending.

## Beat structure (r42, ~62 s)
| t | beat | job |
|---|---|---|
| 0–1 s | cover = frame 0, held 1.0 s, the first clip's audio already playing (C4) | the question in big type |
| 0–6 s | the famous exchange, the pause left in (the pause IS the joke) | laugh by ~5 s |
| ~6 s | top text: "That was 2018. Then the Senate got to AI." | opens the real question before the first one is spent (D1, H5) |
| 6–22 s | escalation: a confused question, then the CEO's go-to answer with a counter ×1…×5 (cuts speed up) | E2, P3 |
| ~22 s | plant the recurring character ("Remember him.") | sets up the callback |
| ~24 s | year jump, stamped on the next clip's first frame (no silent card) | re-hook before 25 s (D5) |
| 24–48 s | the same shapes, new tech: the senator says Congress doesn't get it; the CEO is asked to run the rules; the counter returns (×6) | call-and-response, the "wait" cut ~70% |
| 48–60 s | the callback: same senator, same CEO, same question, years later | payoff answers the hook |
| last 2 s | one held beat of text, then the credits card | D3: end within ~1.5 s of the payoff |

## Our layer (the only "voice" we add)
- **Year stamp** top-left of the panel at all times (amber, condensed heavy 92 px); a TICK in the gap before each new year.
- **Lower-third** for 2.4 s at each speaker change: name (50 px) + date · venue (30 px mono), amber bar, ends x ≤ 880.
- **Source chip** top-right of the panel: "OFFICIAL U.S. SENATE VIDEO" (30 px mono). Series chip top-left: "CLIPS ONLY · 01".
- **Karaoke captions** of the VERIFIED quote (never whisper's guess): 60 px, centred in x 60–918 (off the button rail),
  baseline ≈ 1420; the word being said is amber, the next words 45 % white.
- **Beats**: big comedic text above the panel (80–96 px condensed heavy, one amber word in *stars*). Max ~8 words.
  The joke comes from juxtaposition; a beat states a true fact or a deadpan observation, never a made-up quote.
- **Cards**: optional full-frame text; prefer stamping the year on the next clip (the r42 sim: silent cards leak viewers).
- **Holds**: freeze the last frame 0.6–0.9 s (room tone under it) for "Remember him." / the final beat.

## Sound
- Each bite: high-pass 80 Hz, one shared presence EQ (+2 dB at 3 kHz, −1.5 dB at 250 Hz), loudness-matched to −16 LUFS.
- Gaps and holds: room tone looped from the quietest 0.5 s of the neighbouring clip (never digital silence).
- Bed: one sneaky/light track, 19 dB under the voice while anyone speaks, +5 dB in gaps (rules.json bed 18–22 dB).
  r42: Quartet Pizzicato (Trevor Kowalski); alt: Vivace Waltz in A Minor (Megan Wofford) via `--stage remux`.
- SFX: sparse. TICK in the gap before a year change (lint: never on a first word). No comedic stings over real people.
- Final: −14 LUFS, true peak ≤ −1.5 dBTP (2-pass loudnorm in stitch).

## Cover recipe (C1–C7)
`cover.json`, 3 options from the reel's own frames (`--stage cover` → out/covers/A|B|C.png + grid crops + board.jpg).
r42 options: A = the hook question over the CEO's face in the pause; B = the senator's line that says Congress doesn't
get AI; C = the AI-CEO-runs-the-rules question. Blind ig-stranger-panel on board.jpg, winner ≥ 8, logged in COVER-PICK.md.

## Sourcing + rights (research §2.3–2.4)
- Tier 1 first: the committee's own archive feed. `docclips cut "https://www.senate.gov/isvp/?comm=judiciary&type=arch&filename=judiciary051623" S E --fit src`
  (yt-dlp's senate.gov:isvp extractor; the filename ends in MMDDYY). The hearing pages themselves block bots (Akamai 403):
  we do not try to get past that; the ISVP player feed is the public embed the committees publish.
- C-SPAN is NOT public domain (its own edits/graphics). News uploads are Tier 3. YouTube full-hearing uploads are only
  used to FIND times (their auto-captions via `docclips find --in`), never cut.
- How r42 found the seconds: YouTube full-hearing auto-subs (`find --in`) give a time on that upload; one 24 s probe of
  the official feed (faster-whisper) gives the offset; the 2024 feed also has official WebVTT captions (`master/text_1.m3u8`).
- Bites ≤ 8 s (most 2–5 s), each credited on screen (chip + lower-third) and on the end card + caption.
- Every quote verbatim, with date and context, in FACTCHECK.md; never cut a quote so its meaning changes.
- No synthetic voice anywhere: no "AI voice" label; the caption says "Every voice is real. No narrator."

## Build
```bash
T=templates/clips-only-story
python3 $T/build.py reels/<r> --init          # sources.json, timeline.json, cover.json
python3 $T/build.py reels/<r> --stage cut     # source windows (official feeds), queued behind mac-guard
python3 $T/build.py reels/<r> --stage words   # whisper large-v3 per source (cached <clip>.whisper.json)
python3 $T/build.py reels/<r> --stage plan    # bites located by text, match % per bite (<80 % refuses)
python3 $T/build.py reels/<r> --stage cover   # 3 options -> panel test -> set "winner"
python3 $T/build.py reels/<r> --stage draft   # out/draft.mp4 (540p) + stems + lines.json + build/{words,boxes,sfx_cues}.json
python3 ~/Projects/ai-signal/tools/preflight/lint.py reels/<r>      # pre-QA lint (errors block the final)
python3 $T/build.py reels/<r> --stage final   # lint --gate, 1080p to scratch -> mv -> out/<r>-ig.mp4 + -yt hard link
python3 $T/build.py reels/<r> --stage remux --music <alt.mp3> --label waltz   # same picture, another bed
```
Timeline keys: see the docstring of `tools/docclips/stitch.py`. A bite is `{"type":"clip","src":…,"text":"verbatim | next speaker"}`;
`in`/`out` are optional (found from the text; tune with `pre`, `post`, `in_adj`, `out_adj`). Anchors: `"w:word"`, `"w:word#2+0.3"`, numbers.

## QC lessons (LEARNINGS IDs)
R1/H6 the cover question + the famous line in 0–5 s · D1/H5 open the second question at ~6 s · P3 the ×N counter ·
E2 montage cuts speed up · S4/R5 the callback ending · D3 end ≤ 1.5 s after the payoff (the credits card is the waived tail) ·
RC1–RC4 100 % real material, credited twice · C1–C7 cover step.

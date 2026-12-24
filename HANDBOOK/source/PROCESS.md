# How we make a reel (fast, then right)

Set on 21 Dec 2026 after Suraj said: "process fast aur sahi hona chahiye humesha, hum check karenge". This is the standing pipeline for every IG reel. Each reel logs how long each step took in `TIMES.json` in its folder. Every Sunday we read those times, fix the slowest step, and update this file.

> **22 Dec 2026 update:** the build/QC half of these steps now runs through four tools: `rules.json` (one rules file), the **taste gate** (`tools/tastegate/tastegate.py`, Suraj signs off on 3 style frames + a voiced animatic before any full build), the **pre-QA lint** (`tools/preflight/lint.py`, errors block the final render) and the single **`reel-qc`** agent (replaces list-reel-qa + retention-critic + stranger panel, runs on the 540p draft beside the final render). Commands and target times (45 s reel ≈ 40 min, 175 s remake ≈ 95 min) are in FAST-LANE.md → "The pipeline since 22 Dec 2026".

## The 8 steps

| # | Step | Who | Gate to pass | Target time |
|---|---|---|---|---|
| 0 | **Resource check**: credits (Canva, vidIQ), disk ≥ 10 GB, mac-guard queue | maker | All present, otherwise choose the fallback **before** starting | 2 min |
| 1 | **Topic + evidence**: WHY-THIS-TOPIC.md (outlier proof, fame, twist) | maker | Famous or proven topic with a real twist | 10 min |
| 2 | **Script first**: hook, story arc, ending with a follow driver | maker | Interesting when read aloud, nothing that reads like a lecture | 15 min |
| 3 | **Early sim on the script + cover**: 4-viewer panel + sim1000 | someone other than the maker | Hook holds, no early drop. If it fails, fix the script now, while fixing is cheap | 10 min |
| 4 | **Voice direction + picture per line**: DIRECTOR-TABLE (LEARNINGS §14) | maker | Every line has a matching real clip, image or diagram within ±0.3 s | 15 min |
| 5 | **Source real material**: tools/docclips (find/cut/page/doc/archive), media_fetch | maker | Doc and investigation reels are ≥50% real, with every item credited | 20 min |
| 6 | **Build from a template + preflight**: templates/<lane>, render through mac-guard | maker | Preflight 0 FAIL | 20–40 min |
| 6b | **Cover is its own step**: 3 truly different options, blind stranger-panel test in feed + grid crop + our profile grid (LEARNINGS C1–C7) | maker makes, panel judges | Winner ≥8/10 "would tap", logged in COVER-PICK.md | 25 min |
| 7 | **Final QA + final sim** | a fresh checker | QA ≥ 8 and the sim's weakest moment fixed | 15 min |
| 8 | **Board preview**: tools/review/board.py :8823, one batch message to Suraj | main | Suraj comments or gives OK → schedule (check post_list first) | — |

Target: about 2 h for a new design, about 1 h for a reel made from an existing template.

## Rules that save the most time
- **Check credits and fallbacks first.** On 21 Dec, Canva AI credits ran out and blocked 2 reels.
- **Run the sim on the script before building.** A weak topic or hook caught at step 3 costs 10 minutes. Caught after the render, it costs hours. On 21 Dec, the S-tier ending and the less-famous painting were both caught too late.
- **Never show Suraj a draft.** Only reels that pass QA and the sim go to the board, and they go in batches.
- **Templates over one-offs.** Every new design that works becomes templates/<slug> with a build script.
- **One heavy job at a time.** Queue renders. While a render runs, the maker does the light steps (script, sourcing, captions) for the next reel.
- **The checker is never the maker.**

## Logging
`reels/<id>/TIMES.json`: `{"step": minutes}` for steps 0–8, plus `rework_rounds` and `blocked_by`.

The Sunday process review reads all TIMES.json files from the week and does three things:
- names the slowest step and the most common cause of rework
- changes one thing here
- adds the lesson to LEARNINGS.md

## Suraj's taste checklist (gate at steps 3 and 7)
Built from his board comments on 21 Dec. A reel fails this gate if any line is "no":
1. **Famous or proven topic** with a real "I never knew that" twist. A niche topic is not enough (Harvesters → Ambassadors).
2. **Documentary reels use real material.** Real clips, recordings and documents make up at least 50% (r30).
3. **Looks premium.** One accent colour, generous space, no clutter or neon (r34 v2).
4. **Music is catchy and fits.** Offer 2–3 options from the start, and trust taste over the earshot score (r34 v2, "Break the Fast").
5. **Interesting and fun all the way to the end**, never a lecture. The ending has to land (r28 S-tier).
6. **Voice and picture in sync** on every line (§14).

## Batch rules (from the 21 Dec retro)
- **At most 3 reels in build at once.** On 21 Dec, 7 builds ran in parallel and every one queued behind mac-guard; Dune Part Two waited about 7 h. Scripting, sourcing and captions can run in parallel; renders cannot.
- **Queue priority: closest to done first.** A final render or IG encode goes ahead of a new draft.
- **Drafts at 540p.** Make one 1080p render, only after QA passes.
- **Build tools before the batch, never during it.** On 21 Dec, the r30 v2 maker sat waiting for tools/docclips.
- **Retro in the same session.** After any big batch (5+ reels, or when Suraj asks), run the retro there and then: what was slow, what got reworked and why. Make 1–3 changes in this file. Don't wait for Sunday.

## Retro 22 Dec (night batch, 10 reels)
What slowed us: the disk filled up 4 times (renders, voice and whisper all stopped for about 2.5 h); the aligner fed 24 kHz audio as 16 kHz, so the picture trailed the voice (cost one full QA round); 3 reels needed 2–3 QA rounds.
Changes:
- **Disk is step 0, every time.** Below 10 GB free, no new render starts. After a reel's final passes preflight, its `build/chunks` and draft files are deleted the same day (needs Suraj's OK on rm; until then, give him the one-line command before the batch, not mid-batch).
- **Timing guard.** Mix and render refuse to run if timing.json is older than the voice, and the aligner checks the sample rate (painting-decode has this; copy it to explained-illustrated and attention-doc).
- **Re-QA by the same checker.** For a fix round, resume the checker who scored it (fast diff check). A fresh checker only for a new version.

## Change log
- 2026-12-22 (later): Suraj found several covers weak. The cover is now step 6b: 3 options, a panel test, ≥8 to pass (LEARNINGS C7).
- 2026-12-21: First version, then same-session retro: added the taste checklist, max 3 parallel builds, closest-to-done queue priority, 540p drafts, tools before the batch.
- 2026-12-22: Night-batch retro: disk is step 0 with same-day cache cleanup, timing guard in every template, re-QA by the same checker.
- 2026-12-22 (16:30 pipeline-improve run): `tools/voice-clone/clone.py` now prepares the voice reference once per process instead of on every take (original Chatterbox; Turbo and speaker_avg unchanged). A/B on r35v2 lines: bit-identical audio, ~13% less time per take (39.1 s → 33.7 s for 4 takes). To use the old path, set `CB_REF_EACH_TAKE=1`. Backup: `clone.py.bak-2026-12-22`.

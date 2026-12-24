# Fast lane: a cinematic founder/company reel in ~35 min, right first time

Written 20 Dec 2026 after r23 (OpenEvidence), which took ~1.5 h: a 38 min build, then 2 fix rounds of ~17 min each.
Every fix in those rounds was predictable, so they are now rules the builder follows BEFORE the first render.
Suraj wants many reels, made fast, with no drop in quality, and they must look cinematic.

## The pipeline since 22 Dec 2026 (read this first; the 20 Dec budget below is history)
Why: the 21 Dec audit (PIPELINE-AUDIT-2026-12-21.md) found most of our time went on **whole extra rounds**: a look
rejected after a full build (r28: 3 looks), checks done by eye that a script could do, three QC agents run one after
another, and full re-renders for a 2 s fix. The fix is four tools. Quality checks did not get weaker: every old check
is still there, it just runs earlier and once.

| # | Step | Tool / command | Gate | 45 s reel | 175 s remake |
|---|---|---|---|---|---|
| 0 | Rules | `series/ig-studio/rules.json` is the ONE rules file (safe zones, text px, read time, bed 18–22 dB, loudness, SFX clearance). Per-reel changes go in `<reel>/rules.local.json` (`override` / `waive` with a reason). Never copy numbers into other docs. | — | 0 | 0 |
| 1 | Evidence + facts + script | WHY-THIS-TOPIC.md, SOURCES.md, lines.json + direction sheet (one line each: emotion, shot, sound) | reel-qc `mode: script` if unsure (3 min) | 10 | 25 (footage agents in parallel) |
| 2 | **Taste gate** | `python3 ~/Projects/ai-signal/tools/tastegate/tastegate.py reels/<r>` → `taste/sheet.jpg` (3 style frames) + `taste/animatic.mp4` (stills + the final voice) + TASTE-GATE.md. Pick frames with `--frames 0,21.5,48` or `style_frames` in direction.json. No look yet? `--storyboard`. | **Suraj signs off before any full build**: `--approve "his words"` writes taste/APPROVED.json | 5 (+ his reply) | 8 (+ his reply) |
| 3 | Build + 540p draft | the template's build (`--stage …` / reelkit draft) | — | 12 | 30 |
| 4 | **Pre-QA lint** | `python3 ~/Projects/ai-signal/tools/preflight/lint.py reels/<r>` (runs draft preflight inside; ~0.5–2 min) → out/LINT.md + lint.json | **errors block the final render** (`lint.py --gate`, exit 4). Fix or waive in rules.local.json with a reason | 2 | 3 |
| 5 | Final render ‖ **reel-qc** | start the final render AND, at the same time, the `reel-qc` agent (`~/.claude/agents/reel-qc.md`, brief: `mode: draft`, the reel folder). It reads LINT/PREFLIGHT, never re-measures, and lists every issue in one ranked pass incl. the G4 "fun / easy to watch" gate | reel-qc PASS = no BLOCK/FIX, every gate ≥7, avg ≥8, G4 ≥4 | 6 | 12 |
| 6 | One fix round | fix the whole REEL-QC list at once; re-render only the changed beats (cheap finals, step 2 of the audit); reel-qc `mode: delta` checks only the fixes + regressions | delta PASS | 4 | 12 |
| 7 | Final preflight + IG encode | `preflight.py <final>` (whisper large-v3, bed, loudness) | 0 FAIL | 1 | 5 |
|   | **Total (hands-on + machine, excl. waiting for Suraj)** | | | **≈ 40 min** | **≈ 95 min** |

Rules that go with it:
- **No full build without taste/APPROVED.json** (a re-final of a reel Suraj already OK'd is exempt). One look, chosen on
  3 frames + the animatic, not three looks chosen on three full builds.
- **The music bed must be there.** Preflight K9 now FAILs on a missing music stem, on any 5 s+ stretch where the bed is
  more than 26 dB under the voice, or a phrase where it masks the voice (< 8 dB under). A planned silence goes in
  `rules.local.json` → `{"override": {"bed": {"drops": [[80.0, 83.5]]}}}`; a reel with no bed on purpose sets
  `"bed": {"required": false}`.
- **SFX never sit on a first word.** Lint L-sfx-onset measures the SFX file's speech-band level under each line's first
  word; a soft start (Then/And/The/It's…) gets a stricter limit.
- **One QC, one round.** reel-qc replaces list-reel-qa → retention-critic → stranger panel. Those three agents stay for
  other lanes (YT, MIND × MACHINE). The checker is never the maker.
- **Never encode onto a hardlink.** Encode to a scratch file, then `mv` (r27 lost its final this way).
- Log every reel in the speed log below with the step times above, so we can see which step is slow.

Measured on 22 Dec (tests on copies of finished reels): taste gate 1.5 min (r26, scandal-explainer, voice reused) and
3.6 min (r28, tier-board); lint 0–26 s without the draft preflight, ~1.5 min with it; old reelkit zone check gave
27–60 false "errors" per passed reel, the new lint gives 0–5 real ones (r29/r31/r35/r36/r37 PASS).
Cheap finals (reelkit, installed 22 Dec; tested on a clone of r26, 67.7 s): a one-word fix final took **31 s** (render
17.7 s, 96/101 chunks from cache, no grade pass, IG file written in the same pass), was ~4.5–6.5 min (render + a ~100 s
whole-reel grade + a ~90 s IG encode). A cold final with grade + IG: 288 s. Cached fix vs a fresh render of the same inputs:
SSIM 0.99993 / PSNR 66.9 dB, the changed word right in both. Grade vs the old pass: SSIM 0.994 at 270 px (grain differs, look
identical). A photo swap now re-renders only the pieces that show it (r27 95/98 chunks reused, was 0/98). Final 118 MB,
IG file 75 MB (graded chunks encode at crf 18). Rollback copy: tools/reelkit/.pre-2026-12-22/.

## Time budget, 20 Dec version (history; superseded by the table above)
| Step | Time | How |
|---|---|---|
| Facts + script | 8 min | Web-check every number while writing. Follow STORY-MECHANICS.md (SM rules) + IG-ALGO-2026.md. Max 75 s. |
| Assets | 8 min | Official photos/clips + reuse ~/Projects/ai-signal/assets/remake-lib and earlier reels' assets. 1080p only where cropped tight. |
| Voice | 3 min | Kokoro am_fenrir 1.2x (r15 settings). Every line starts with ≥80 ms pre-roll (never trim to digital silence). |
| Build | 10 min | Reuse r23 gen.py + notebook.js / r13 doc kit / r15 money ladder. Copy, don't rewrite. |
| Draft render 540p + preflight | 3 min | Run the preflight checks below on the 540p draft. Fix before the final render. |
| Final render | 3 min | One render. |
| QC (independent agent) | 5 min | Runs on the final. Only real problems come back. |

## Preflight: must pass BEFORE the final render (these caused r23's v2 and v3)
**Run it:** `python3 ~/Projects/ai-signal/tools/preflight/preflight.py reels/<reel> --draft` on the 540p draft (~10–20 s), then without `--draft` on the final (~40–60 s, adds whisper large-v3). Fix every FAIL before the final render or QC; look at each WARN's thumbnail and `out/preflight_contact.jpg`. It automates checks 1, 3, 4, 5, 7, 9 and parts of 11 (see `tools/preflight/README.md`); 2, 6, 8 and 10 stay by eye.
1. **Captions:** baseline y ≈ 1400–1440 on 1920. Nothing important below y 1536 (the bottom 20%) or right of x 918 (the right 15% button rail). Lower thirds anchored left.
2. **No caption on top of on-screen text.** Hide the caption where a card, tape or source line already shows the same words, and on black question cards.
3. **Voice onsets:** no line starts with a clipped first word. Transcribe the final mix with Whisper large-v3 and diff it against lines.json. Every word must be there.
4. **Pace:** no shot or card holds more than ~2.5 s without a cut, punch-in or card swap. No gap over 6 s without a new reveal. Re-hook before 25 s.
5. **No empty frames:** no blank sheet, empty card or placeholder on screen, ever. Check a contact sheet every 1 s.
6. **Numbers on screen agree with the voice:** chart headers, labels and captions say the same number at the same moment.
7. **Air before a question card:** ≥0.3 s before "And the …?" type lines.
8. **Contrast:** no thin, light text on a light background. Use bold weight or a tape behind it.
9. **IG spec:** 1080x1920, ≤90 MB, about -14 LUFS, caption ≤2,200 chars. Frame 0 = cover held ~1 s with the voice under it.
10. **Facts:** every number has a source in SOURCES.md. Mark uncertain ones "reported" or "the company says".

11. **Also run every check in QC-MISTAKES.md's PREFLIGHT block** (43 mistakes from 67 past QC reports). FAST-LANE was missing these:
    - nothing important in the top 270 px
    - rendered text ≥28 px and chips ≥40 px
    - quotes verbatim
    - no absolutes or stale claims
    - the picture matches the word being said
    - no ghost crossfades
    - nothing clipped at the edges
    - brightness OK
    - no repeated assets
    - music bed 18–22 dB under the voice
    - no dead air, and a tight tail
    - one CTA, at the right time
    - the cover doesn't spoil the payoff
    - true peak ≤ −1.5 dBTP
    - **use Whisper large-v3, not small** (small mis-hears names)

## Cinematic look (no AI art)
- Real photos/footage. Slow push or drift on every still. Grain + subtle vignette. Warm paper / dark doc looks from r13/r23.
- Use the dark photo + yellow word design for hooks: 3 of 3 of our reels with it went over 1k.
- Use the split-money cover from r15.
- Music from the Epidemic library under the voice. SFX on the reveals only.
- Cut on the voice's stressed words.

## Speed goal and the after-every-reel loop (Suraj, 20 Dec 2026)
- **Goal:** cut build time step by step, from ~35 min to 10 min, then 5 min, with no drop in quality.
- Speed comes from **templates** (templates/INDEX.md), **reused assets** (assets/remake-lib), and **prevention** (QC-MISTAKES.md + the preflight above). It never comes from skipping QC.
- After EVERY reel, the builder appends one row to the speed log below and does two things:
  1. Adds any **new mistake** QC found to QC-MISTAKES.md as a new QM row with a prevention rule, so it never happens again.
  2. Adds anything that **worked well** (a design, hook, card or timing that QC or Suraj praised) to the template it came from, under "What worked".

| Date | Reel | Template | Minutes to QC-ready | QC score | Fix rounds | What made it faster/slower |
|---|---|---|---|---|---|---|
| 20 Dec | r23 OpenEvidence | (none, from scratch) | ~90 | 7.6 → 8.4 | 2 | No preflight; captions, clipped words and holds were fixed after QC |
| 20 Dec | r26 Anthropic IPO | scandal-explainer | ~52 wall (~42 excl. ~10 min waiting on r25 + Mac guard; hands-on build to first draft ~17) | not QC'd yet; preflight 0 FAIL / 5 WARN | 2 draft rounds + 1 final fix | Faster: template + script.json written in Python, receipts and price charts generated in code, preflight on the 540p draft caught the silence/text-over-text before the final. Slower: a GLITCH SFX across a line onset (re-render 3 min, incl. a needless re-grade), IG encode overwritten by the re-render, waiting behind r25 |
| 20 Dec | r26 fix round (QC 7.0 → FIX) | scandal-explainer | ~27 wall (0 wait; 2 full renders ~8, 2 encodes ~5, 2 preflights ~2.5) | preflight 0 FAIL / 8 WARN; re-QC pending | 6 lines re-voiced (w1 fact, r1, f1, h2, t1, v1), 1 draft + 2 finals | Faster: script.json edits in Python, voice only re-voices changed lines (16 s), punch-ins as word cards. Slower: line-start SFX still on onsets (−0.32 s + 0.4 s dur) and a plain-black dip card → a 2nd final render. Rule now: line-start SFX end 0.15 s before the line |
| 20 Dec | r26 fix round 2 (re-QC 7.8) | scandal-explainer | ~30 wall (~26 = one slow 1080p render on a busy Mac; hands-on ~4) | preflight 0 FAIL / 8 WARN | verdict split into 2 takes + 2 placements, 1 final | Check takes alone with large-v3 before rendering (1.5 min). The mix can still blur a small word the take alone gets |
| 20 Dec | r26 fix round 3 (re-QC 8.5) | scandal-explainer | ~6.5 wall (render 3.2, encode+preflight 1.9) | preflight 0 FAIL / 8 WARN | timeline-only caption patch (patch_captions.py in regen.sh): verdict chunk starts at "from", no caption overlaps | Timeline patch after gen = no re-voice; render cache reused 19/101 chunks |
| 20 Dec | r24 Instinct | r23 gen.py + r15 story/cover/voice | ~40 build + ~25 fix | 6.8 → re-QC pending | 1 | Faster: tools/preflight caught air/bed/peak before the final. Slower: a wrong number (14M Muse downloads, unsourced), bed set to 13 dB under, captions at 40 px over cards, punch-ins with no edge clamp. gen.py now clamps every camera key so no world edge shows. |
| 20 Dec | r25 Palantir | money-ladder (script.json only) | ~44 (17:56→18:40), ~25 of it after the first draft | 7.7 FIX → fixes applied, re-QC pending · preflight 0 FAIL | 3 + 1 QC round (~10 min) | Faster: template + r11/r13/r15 asset reuse (assets in ~2 min), SEC XBRL API for numbers, draft preflight caught black/peak/chips in 2 rounds of ~1 min. Slower: 4.2 min final render + whisper large-v3 FAIL on the final (Kokoro softens line-initial Then/And/The/In-…, SFX tails mask first words) → 3 re-voice loops (5.5 min) + a 2nd final. Next time: run large-v3 (`preflight.py out/draft.mp4 --outdir …`, 25 s) on the DRAFT, and never start a line with Then/And/The/In. See reels/r25-palantir/TIMING.md. QC round: date label vs chip mismatch, SFX on a soft first word, third-party stage logo, our verdict over the founder's face, dark run, two "But" openers. |
| 21 Dec | r27 Traitorous Eight (remake, 92 shots) | attention-doc | ~3 h wall (footage agents 12 + 30 min in parallel; 2 fix rounds ~45 min) | 6.8 → 7.6 → 8.3 PASS, ~82% match | 2 | Faster: two footage agents in parallel, merged SHOTMAP, preflight caught black tail/bed/crops. Slower: brief numbered shots 6 off after 58 (check keyframes before splitting lanes); first build skipped the reference title cards (terrible/1957/TRAITOROUS) → copy every big-word card from the ref in the first build; Kokoro "Traitorous" needs ≤0.9 speed; -ig.mp4 was a hardlink of the final, so ffmpeg overwrote the final (encode to scratch, rm, mv) |
| 21 Dec | r28 thinking traps tier list (v1 board → v2 doc look → v3 craft pass) | tier-board (new) + doc look | ~5 h 20 wall (17:12 → ~18:40 next pass incl. waits for go): voice ~22, assets ~15, board v1 ~35, doc look + 3 style frames ~45, craft pass code ~55, renders 95 s each (5 finals/drafts), encodes ~2.5, preflight 25 s × 4 | preflight 1 FAIL (K6 whisper long-form, segments heard right) / 8 WARN | 1 voice, 3 looks | Faster: scene_doc shots in script.json, stills sheets (0.4 s/frame) before each render, 95 s 1080p renders. Slower: v1 look rejected (premium doc look should be the default for list reels), Commons search busy (1024 px photos), stage_mix had to learn doc cues. Rule: run large-v3 on the cut segment before re-voicing a K6 hit; duck the bed −9 dB under a line-start name |
| 21 Dec | r28 v5 "Guess the tier" (comedy-sketch game, 2 voices, real clips) | none fit (custom PIL compositor in reels/r28v5-guess-the-tier/scripts: tl/render/mix; board ideas from tier-board) | ~40 to the 540p draft (19:24→20:04), ~75 to the final | preflight on the final (see out/PREFLIGHT.md) | 1 draft fix round (coordinator notes + preflight) | Faster: clip agent in parallel (8 clips in ~12 min), PIL frame renderer = 540p draft in 15 s and 1080p in ~60 s, mix separate from picture so audio fixes need no re-render, guard.py holds the mac-guard flock only for the render. Slower: ~25 min on Kokoro respellings (letters, "Steal yaar", "Chat GPT", "Ay tier") with large-v3 — whisper on one long concatenated test file drops/merges words; transcribe each take on its own (scripts/wsep.py, one model load). Rules: voice tier letters as Bee/See/Ess + "A-tier" and accept whisper's single letters via a check-lines file (build/lines_check.json); unsplit Kokoro sentences (`split: false`) fixed "Says"/"due"; "Aad hominem" fixes "Ed homonym"; stereo duplicate of a mono master is +3 LU (master mono at −17); keep ticks/booms ending ≥0.2 s before a line start |
| 22 Dec | r43 Dune Messiah Explained (PARTIAL, blocked) | explained-illustrated | ~95 hands-on to blocked (script+facts+sim ~45 incl. 2 independent agents; voice 0.9 min run + ~10 lock wait; images ~35 for 4 new) | early sim 211 (v2); QA not run | 0 | Faster: r31 image reuse (4 shots), template build.py stages, fact-checker on the book's full text caught 3 plot-order errors before voicing. Slower: Canva generate-image quota_cooldown, gap growing 5 → 15 min per image on the shared account, so 26 images are ~4–6 h. Rule: check Canva quota for the whole batch (not one test image) before starting several illustrated reels at once; stagger illustrated reels |
| 22 Dec | r34 One-page list v4 (Route), rounds 4-4c under the new pipeline | own (gen.py page_C + reel.py) | ~75 wall for rounds 4-4c (3 renders 28/7/6 min, the first with ~22 min Mac-guard queue; lint 0.1-0.4 min each; reel-qc 6 + 4 + 3.5 min) | reel-qc 7.2 → 7.8 → 8.3 PASS; cover panel 6.75 → 7.0 (gate 8, waiting on Suraj) | 2 (4b, 4c) | Faster: lint on the draft takes seconds for a picture-only reel, and one reel-qc listing everything let 10 fixes land in one round. Slower: the first QC missed 3 text styles under 28 px (masthead, badges, tags), costing a 3rd round; a cross-dissolve loop seam re-created the ghost that fix #3 had just removed. Rule: never blend two frames at different scales; sequence the text out, then in. |

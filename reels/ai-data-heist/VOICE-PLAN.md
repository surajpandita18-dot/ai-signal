# "The AI Data Heist": voiceover improvement plan (from the director)

The four specialist reports are merged and their disagreements resolved below. All times are seconds on the **voice-edit2.wav timeline**, before any warp. After each insertion, remap every later time through the warp map.

I checked the pause points against detected silences (`ch_sil40.txt`). Three had no silence at the anchor, so I moved them to the lowest-energy point nearby: 340.40, 459.64 and 583.50.

## 1. Verdict

The voice is moderately flat, and the flatness comes from delivery habits plus processing, not from a lack of range.

**Pitch range is acceptable but low.**
- The median range within a sentence is 7.2 st, the lower half of the 6–12 st documentary band.
- 26% of sentences are under 6 st.
- The voice has the range; it is just not being used where it matters.

**The real causes, measured:**
1. **Every line sits at the same pitch level.** Line-to-line median f0 SD is 0.84 st, against 2–3 st for a pro. Of 206 phrases, 84% start high and slide down, and 81% peak in the first third. That repeated tune is the "same tone" he hears.
2. **Sentence endings don't land.** The median final fall is −1.6 to −1.8 st, against 3–5 st for a pro. Only 38% of sentences fall by 2 st or more. r06-05 rises +2.9 st, and the last "Impossible" rises.
3. **Energy fades over the film.** Line range drops from 9.4 st in the cold open to 6.4 st in the ending. The final callback r07-13 is the flattest line in the film at 3.7 st; the same words had 7.5 st in the cold open.
4. **The pace is backwards.** Overall rate is 169 wpm (190 wpm while actually speaking), and silence is only 11% of runtime. The punchlines are the fastest lines: r07-03 at 4.52 w/s, r06-09/10 at about 4.5, r07-13 at 4.55, against a 3.06 average.
5. **Pauses are all the same length.** The median pause is 0.36 s and 90% are under 0.53 s. The script's "//" pauses (about 1 s) came out at 0–0.55 s, and the Ch3 break is 0.06–0.5 s.
6. **The cleaning chain halves his emphasis.**
   - LRA drops from 5.2 to 2.8 LU.
   - Word-peak spread drops from 6.6 to 3.3 dB.
   - Sibilance rises by 5 dB (the deesser was probably running at i=0, which does nothing).
   - Breaths are lifted to about −21 dB under speech.
   - The voice is delayed 25 ms against the locked visuals.

**What will fix it most, in order:**
1. Re-record 12 key lines. This is the only fix for melody and sentence endings.
2. Insert the 25 pauses (the biggest "storytelling" gain without re-recording).
3. Swap the cleaning chain. This is free and restores about half of the lost emphasis.
4. Small word emphasis and line gain riding.

Pitch processing is ruled out.

## 2. Processing changes (replaces the current chain)

The chain was built and measured on `/private/tmp/claude-501/voice-panel/v-final19.wav`:

| Metric | New chain | Now |
|---|---|---|
| LRA | 4.0 LU | 2.8 |
| Word-peak spread | 5.7 dB | 3.3 |
| Sibilance | −11.6 dB | −4.3 |
| Delay | 0 ms | 25 ms |
| Breath-to-speech, median | −34.6 dB | −21.4 |

**Order of operations:**
1. Splice the re-records, lengthening each slot. Do not squeeze them with atempo.
2. Insert the pauses on the unprocessed voice, filled with room tone. This produces the warp map.
3. Run the breath step.
4. Run the chain in three stages (A, B, C below).

**Step 3: breath and gap attenuation.**
```
uv run --python 3.12 --with praat-parselmouth --with numpy python /private/tmp/claude-501/voice-panel/breath.py voice-warped.wav voice-br.wav -18
```
If the pauses sound gated or dead, use −12 instead of −18.

**Stage A (ffmpeg): EQ, gentle compression, split-band de-esser.** This stage has no makeup gain and no limiter.
```
ffmpeg -i voice-br.wav -filter_complex "[0:a]highpass=f=75:poles=2,afftdn=nr=6:nf=-72:tn=1,atrim=start_sample=1200,asetpts=N/SR/TB,apad=pad_len=1200,equalizer=f=280:t=q:w=1.1:g=-3.5,lowshelf=f=120:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-18dB:ratio=2:attack=15:release=200:knee=6:detection=rms:makeup=1,acrossover=split=5500:order=4th[lo][hi];[hi]acompressor=threshold=-40dB:ratio=4:attack=1:release=50:knee=3:detection=peak[hid];[lo][hid]amix=inputs=2:normalize=0[o]" -map "[o]" -c:a pcm_f32le voice-pre.wav
```
- The atrim/apad pair cancels afftdn's 1200-sample (25 ms) delay. Keep it.
- If S sounds start to lisp or turn dull, raise the high-band threshold from −40 dB to −36 dB.

**Stage B (Python/numpy): emphasis gain envelope** on voice-pre.wav, using the list in section 4.
- Apply the boost over the word span plus 20 ms, with 25 ms raised-cosine ramps.
- Apply line gain riding in the same pass, with 150 ms ramps.

**Stage C (ffmpeg): makeup gain and peak limiter.**
```
ffmpeg -i voice-emph.wav -af "volume=11dB,alimiter=limit=-1.5dB:attack=3:release=60:level=false:latency=true" -c:a pcm_s24le voice-stem.wav
```
- The stem lands at about −19 LUFS. Do not push the stem to −16; the limiter then eats the emphasis (LRA falls to 3.5).

**Removed from the old chain:**
- dynaudnorm
- the single-pass (dynamic) loudnorm
- the 3:1 compressor
- the old deesser

**Optional pickup tone match**, applied before Stage A on the old pickup slots. Remap the times after the warp, and confirm by ear because the values are a whole-file estimate:
```
lowshelf=f=250:g=-4:enable='between(t,231.23,234.05)+between(t,264.35,266.30)+between(t,413.40,415.62)+between(t,532.48,533.95)',highshelf=f=2500:g=-3:enable='<same>'
```

**Final mix:**
- Use two-pass linear loudnorm on the full mix only, never on the voice stem:
  - Pass 1: `print_format=json`.
  - Pass 2: `loudnorm=I=-14:TP=-1:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true`.
- Do not compress the voice again in the mix.
- Duck the music with the sound engineer's 3-band sidechain:
  - Key on the voice, running 40 ms ahead, band-limited to 150 Hz–4 kHz.
  - Mid band (300 Hz–4 kHz): about −10 dB. Lows and highs: about −5 dB.
  - Release 800 ms.
- Add music swells (+4 dB) in the inserted pauses. Keep the music silent or near-silent at 110.08, 313.73, 522.90 and 653.34.
- Remap all `bed.py` times (SEG, DIPS, SWELLS) through the warp map. The music keeps playing through the pauses; it does not freeze with the picture.

**Check after rendering:** re-run `/private/tmp/claude-501/voice-panel/evalc.py`. Targets:
- LRA 4–6 LU
- word-peak spread ≥5 dB
- delay 0 ms
- sibilance ≤ −9 dB

## 3. Pause insertions

How to insert:
- Cut at the given time (the middle of the silence, or the lowest-energy point).
- Fill with room tone looped from that same gap. Never use digital zero.
- Use 20–30 ms equal-power crossfades.
- Never split a breath; put the extra time before the inhale.
- The visuals freeze via the time-warp.

**R** in the last column means: drop this row if that line is re-recorded, because the new take carries its own pause.

| # | Line | After word | Time (s) | Add (s) | Why | R |
|---|---|---|---|---|---|---|
| 1 | r01-04 | "file." | 16.46 | 0.50 | "//" pause before "Nobody else" | R |
| 2 | r01-07 | "trained…" | 29.86 | 0.55 | "//" pause, suspension before "couldn't agree" | R |
| 3 | r02-06 | "do." | 78.88 | 0.45 | "//" pause before the cold "It collected them" | |
| 4 | r02-07 | "law." | 85.60 | 0.40 | Lets the thesis sentence sink in before "Hold on to that sentence" | |
| 5 | r03-04 | first "Impossible." | 110.08 | 0.60 | "//" pause; first big beat (music silent) | R |
| 6 | r04-04 | "shortcut." | 207.63 | 0.55 | "//" pause before "Pirate libraries" | |
| 7 | r04-14 | "books?" | 277.44 | 0.55 | "//" pause, verdict | R |
| 8 | r04-17 | "legal." | 313.73 | 0.65 | "//" pause, twist core (music silent) | R |
| 9 | r04-17 | "wasn't." | 315.54 | 0.40 | Beat before the "I read that part twice" aside | R |
| 10 | r04-20 | "law." (end of quote) | 331.77 | 0.50 | "//" pause, callback | |
| 11 | r04-21 | "settlement." | 340.40 | 0.70 | "//" pause; no silence here, so cut at the energy minimum with a crossfade | R |
| 12 | r04-21 → r05-01 | "nothing." | 345.15 | 1.30 | Emotional low plus the Ch3 break (total about 1.8 s; the plan calls for hit, then card) | keep, cap the total gap at 2.0 s |
| 13 | r05-09 | "photos." | 390.02 | 0.45 | "//" pause before "Different rights" | |
| 14 | r05-18 | "everyone." | 459.64 | 0.60 | "//" pause, first-person reveal; energy minimum | R |
| 15 | r06-03 | "OpenAI." | 483.02 | 0.55 | "//" pause before "For now" | |
| 16 | r06-07 | "robots.txt." | 509.41 | 0.50 | "//" pause before "ANI hadn't" | |
| 17 | r06-09 | "open." | 521.33 | 0.75 | "//" pause, thesis (now 0.25 s) | R |
| 18 | r06-09 | "sign." | 522.90 | 0.90 | Script asks for full silence (music silent) | R |
| 19 | r06-10 | "yes." | 526.27 | 0.50 | Let the thesis land before "Here's the twist" | R |
| 20 | r07-03 | "real." | 583.50 | 0.75 | "//" pause, now 0 s; energy minimum | R |
| 21 | r07-05 | "them?" | 595.32 | 0.55 | "//" pause before "no undo button" | R |
| 22 | r07-12 | "now…" | 646.82 | 0.55 | "//" pause, direct address | R |
| 23 | r07-12 → r07-13 | "model." | 649.16 | 0.50 | Reset before the callback | R |
| 24 | r07-13 | "safe." | 651.78 | 0.45 | Beat before the final line | R |
| 25 | r07-14 | "just…" | 653.34 | 0.70 | Final "//" pause before "open" (music silent) | R |

**Total added: 14.9 s.**

If all 12 re-records happen:
- The R rows drop: −10.2 s.
- The re-record slots lengthen: about +15.1 s.
- New total: about 19.8 s, under the 25 s cap.
- Cap each re-record slot at its target length (section 5).

**Optional tempo fix, only for lines that are NOT re-recorded:** `atempo=0.95` on the phrase only, with 20 ms crossfades, on:
- r07-03, 582.5–583.4
- r06-09, 521.5–522.7
- r06-10, 523.0–526.0
- r07-05, 595.5–596.6
- r07-13, 649.3–651.6

Do not go below 0.95.

## 4. Emphasis list (applied in Stage B)

Use at most 2 boosts per line, never on consecutive words, and never more than +2.5 dB.

**Always apply:**

| Line | Word | Time (s) | Gain |
|---|---|---|---|
| r01-06 | "heist" (now 3.3 st under the line median) | 23.48–23.80 | +2.0 dB |
| r02-07 | second "Nobody" (…told her) | 81.93–82.17 | +1.5 dB |
| r04-12 | "middle" | 268.99–269.29 | +1.5 dB |
| r04-16 | "billion" | 300.20–300.48 | +1.5 dB |
| r05-09 | "Different" (timestamp absorbs the silence before it) | 390.26–390.69 | +2.0 dB |
| r06-06 | "Indian" | 498.18–498.52 | +2.0 dB |
| r06-11 | "twist" (now sits low) | 526.88–527.12 | +2.0 dB |
| r06-14 | "pay" | 550.18–550.56 | +1.5 dB |

**Fallback, only if that line is NOT re-recorded:**

| Line | Word | Time (s) | Gain |
|---|---|---|---|
| r01-07 | "agree" | 30.50–30.80 | +1.5 dB |
| r03-04 | final "Impossible" | 112.26–112.84 | +2.0 dB |
| r04-17 | "legal" | 313.16–313.52 | +1.5 dB |
| r04-21 | "thousand" | 342.15–342.59 | +1.5 dB |
| r04-21 | "nothing" | 344.39–344.85 | +2.0 dB |
| r06-09 | "open" | 520.84–521.14 | +1.5 dB |
| r06-09 | "sign" | 522.42–522.70 | +2.0 dB |
| r06-10 | "yes" | 525.76–526.00 | +1.5 dB |
| r07-03 | "real" | 583.12–583.38 | +1.5 dB |
| r07-05 | "undo" | 595.96–596.20 | +2.0 dB |
| r07-12 | "public" | 644.68–645.00 | +1.5 dB |

**Line gain riding:**
- +1 dB on the chapter cards: r03-01, r04-01, r05-01, r06-01.
- −1.5 dB on r04-18 "I read that part twice", as a personal aside. No word boost on that line.
- −1 dB on attributions and asides: r05-06, r05-14, r06-08, r06-12.
- Leave the ending (r07-11 to r07-14) at 0 dB. It should be close and quiet, not louder.
- Do not boost "Nobody else", "For now", "hadn't" or the final "open". These must land low and soft.
- Re-verify timestamps on lines with interpolated word stamps (r01-07, r04-11 to r04-21, r05-09, r06-03, r06-07, r07-05, r07-14) against the waveform before cutting.

## 5. Re-record: 12 lines, ranked

**Marks:**
- **bold** = stress
- / = short pause
- // = full pause (count "one-thousand", breath held)
- ↗ / ↘ = pitch up / down at the end
- (cues) = how to say it

Record each entry 3 ways:
- A: as marked.
- B: 30% quieter and slower.
- C: bigger than feels comfortable.

Say each twice, with 2 s of silence between takes, and start with the previous line as a run-up.

1. **r07-11 → r07-14 · ending** (one continuous take; now 11.1 s, target about 13.6 s)
   > (stop, drop your volume) One last **thing**. ↘ //
   > (straight to the listener, intimate) This video is **public**. / The **words** you're hearing / **right now**… ↗ // could **already** be on their way / into the **next** model. ↘ //
   > (callback; slow, each phrase its own beat) **Nobody** broke a **window**. / **Nobody** cracked a **safe**. ↘ //
   > (quietest line of the film, lowest note) The door was **just**… // **open**. ↘

   This also fixes the possible "th-" false start at 643.67.

2. **r06-09 + r06-10 · the sign** (one take; now 5.7 s, target about 7.6 s)
   > (slow, picture the door) The door was **open**. ↘ // (quiet, almost a whisper) Nobody put up a **sign**. ↘ // (warmer, wry half-smile) On the internet, / **silence** / is starting to look a lot like **yes**. ↘

3. **r04-21 · Lapine got nothing** (now 8.3 s, target about 10.0 s; leave 1.5 s of silence after "nothing")
   > And **Lapine**? ↗ // No lawsuit / that I could find. / No **settlement**. ↘ // (matter-of-fact, a touch quicker) Authors and publishers got about **three thousand dollars** a book. / (slow, quiet, no drama) She got **nothing**. ↘

4. **r07-03 · the money** (now 3.8 s at 4.52 w/s, target about 4.7 s)
   > The money is **real**. ↘ // It's just not going to / **most** of the people / who **wrote** the posts. ↘

5. **r01-04 · first shock** (now 5.3 s, target about 6.4 s)
   > (slower, colder) **Medical** photos. / Taken by her **doctor**. / Meant for her medical **file**. ↘ // (quieter, lowest note of the line) **Nobody** else. ↘

   Treat the three phrases as a staircase, each one lower.

6. **r01-06 + r01-07 · the turn** (target about +1.2 s)
   > It sounds like a **heist**. ↗ / (lower, deliberate; this sets up the ending) But **nobody** broke a window. / **Nobody** cracked a safe. ↘
   > And when **courts** finally looked / at how **AI** gets **trained**… ↗ (hold the pitch up, suspended) // they **couldn't** agree. ↘

   Keep "AI" and "gets" clearly separate.

7. **r04-17 + r04-18 · the twist core** (now 6.1 s, target about 7.6 s)
   > (slower, lean in) Read that **again**. // According to **that** judge, / the **training** was **legal**. (mid-level, not down) // The **pirate** library / **wasn't**. ↘ (lowest note)
   > (quieter, half-smile, personal) I read that part **twice**. ↘

8. **r04-14 · the verdict** (now 3.5 s, target about 4.2 s; run-up r04-13 "…Fair use.")
   > Keeping a library of **pirated** books? ↗ (a real question, eyebrows up) // (flat, low, final) **Not** fair use. ↘

   "Not fair use" must sit clearly lower than the "Fair use." just before it.

9. **r03-04 · "Impossible"** (now 3.5 s, target about 4.4 s; run-up is the quote, read in a slightly different, paper voice)
   > (1 s of silence after the quote) **Impossible**. ↘ // (lighter, quicker, almost amused) Not **hard**. / Not **expensive**. / (slow, every syllable, lowest note) **Impossible**. ↘

10. **r07-04 + r07-05 · no undo button** (target about +1.0 s)
    > And **Lapine**? ↗ (say "la-PEEN" clearly) She wanted her photos taken **down**. / LAION's answer: / we only store **links**. / Ask the website that **hosts** them. ↘
    > And from a model / that has **already** learned from them? ↗ // (slow, gentle, final) There's **no** undo button. ↘

11. **r05-18 · first-person reveal** (target about +1.0 s; real surprise)
    > So I checked **mine**. / "Improve the model for everyone." // (genuine surprise) It was **on**. ↘ / (slower) I don't remember **ever** turning it on. ↘

12. **r01-01 · hook** (now 4.7 s, target about 5.4 s; the peak is currently on "September")
    > (lean in, quiet, like telling one friend) In September 2022, / an artist uploaded a photo / of her **own face** / to a **website**. ↘

**Bonus if time allows (about 3 min):** the chapter cards, 4 separate takes with 2 s of silence before each. r05-01 is now the flattest line in the film at 2.6 st.
> Chapter **one**. / The **Hunger**. ↘
> Chapter **two**. / The **Shadow** Library. ↘
> Chapter **three**. / **Your** Turn. ↘
> Chapter **four**. / The **Courtroom**. ↘

**Splicing:**
- Do not use splice.py's `atempo=max(1,src/slot)` squeeze. Lengthen the slot with the frame time-warp instead.
- Cut at detected silences, not at the line boundaries in timeline.json.
- Match the levels at the splice.
- Run the new takes through the new chain (section 2), never the old one.
- Check by ear the possible doubled "it… it's" at about 547.5 (r06-13). If it is real, cut it.

**Coaching card (about 70 min: warm-up 10, takes 35, picking takes 15, spare 10):**
1. **Match the old takes.** Same mic, room, distance and angle, and ideally the same time of day. Record 30 s of room tone first. After the first take, compare it against the old file on headphones.
2. **Warm up and get physical.** Do lip trills and 3 sirens, low to high to low. Stand. Point on stress words and move your hand down on the last word.
3. **One stress per phrase, placed late, on the new word.** For example "her own FACE", not "SEPTEMBER". This breaks the start-high-slide-down habit.
4. **Land every statement low.** The last word goes to your lowest comfortable note, a little quieter, without trailing off into breath. Yes/no questions go up at the end (eyebrows up).
5. **Brisk on facts, slow on reveals.** Aim for about 2.3–2.6 w/s on these lines, which is about 20% slower than now. Hold every // for a silent "one-thousand" with the breath held. A held pause carries tension; pasted silence does not.
6. **Talk to one person.** Tape a friend's photo by the mic. Give quotes a slightly different "reading from paper" voice. If a take sounds like a TV announcer, use the B version.

## 6. What NOT to do

- **No pitch-contour editing.** That rules out Praat PSOLA range expansion, Melodyne "range ×1.2", auto-tune, and pitch-shifting end words to fake falls. At 113 Hz, anything beyond about 1–2 st sounds phasey and synthetic. The sound engineer's "1.15× on single lines" idea is rejected; re-record those lines instead.
- **No formant shift and no global pitch shift** "to add depth".
- **No AI enhance, speech regeneration or voice cloning.** That includes Adobe Enhance-type tools. They flatten prosody and break the "his real voice" rule.
- **Tempo:** no change beyond 5% (atempo below 0.95), and no per-word stretching of vowels.
- **No more compression, dynaudnorm, single-pass loudnorm or upward expanders/transient shapers.** That is the opposite of what is needed; it causes pumping and breath swell.
- **Emphasis:** no boost over 3 dB, and none on consecutive words (it sounds like a fader ride). Boost after compression, never before.
- **Pause fill:** no digital-silence gaps. Always use room tone. Never cut through a breath.
- **Re-record fit:** never squeeze a slower re-record back into its old slot.
- **Loudness:** do not normalise the voice stem to −16 LUFS. Leave it at about −19 and set loudness on the final mix.

**Scratch files** (in /private/tmp/claude-501/voice-panel/; nothing in the project folder was modified):
- `breath.py`: the breath step
- `fc2.txt`: the chain used in section 2
- `v-final19.wav`: the measured render of that chain
- `evalc.py`: post-render checks
- `prosody.py`, `wp.py`: pitch, range and word-peak measures
- `ch_sil40.txt`: detected silences
- `emin.py`: energy-minimum finder
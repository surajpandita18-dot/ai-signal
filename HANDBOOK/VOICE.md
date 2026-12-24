# VOICE.md: the exact voice recipes Suraj liked

This file covers the two voices Suraj praised most, plus the r15 voice he said "bahut chal gayi":

| Voice | Used on | What Suraj said | Sample in refs/voice/ |
|---|---|---|---|
| **A. Dune "Explained" voice**: Kokoro `am_fenrir` at speed 1.02 with the r15 EQ | r29, r31, r43 (Dune), r36 Interstellar, r41 Tenet | He liked r29/r31 (22 Dec board). r33, which uses the same am_fenrir + EQ voice: he liked the voice and wants more stories "in the r33 voice (low, modulated)" (our notes of his board comments, not his exact words) | `voice_r29_dune_p1.mp3`, `voice_r31_dune_p2.mp3`, `voice_r43_dune_messiah.mp3` |
| **B. Painting voice ("Voice 3")**: original Chatterbox with a 10 s Kokoro `am_michael` reference, emotion set per line | r37 Ambassadors, r39 Ivan; **locked for every Painting Decoded episode on 22 Dec** | Picked blind on 19 Dec (Kokoro alone was "bht static"). r37: "loved it" | `voice_r37_painting_ambassadors.mp3`, `voice_r39_painting_ivan.mp3`, `voice_r39_painting_ivan_reveal.mp3` |
| **C. r15 money-ladder voice**: Kokoro `am_fenrir` at speed 1.2, tight gaps, same EQ | r15 "$10M gone → $5.4B" | 19 Dec: the reel "bahut chal gayi" and the voice was good too | `voice_r15_fenrir_1.2x.mp3` |

Every sample is the **voice stem only**: no music and no SFX. Each runs 0–26 s from the start of the reel, except where a row says otherwise. Each is exported as mono MP3 at 96 kbps.

Never use any of these:
- Suraj's own recordings
- `tools/voice-clone/refs/*.wav` (including the Kokoro reference clip)
- his voice-clone fingerprint (`speaker_avg.pt`, `target_embed.npy`)

None of them are in this handbook.

---

## 0. Rules that apply to every voice (from rules.json, LEARNINGS, QC-MISTAKES)

- **Disclosure** in every caption: `Voice: AI voice (open source).` (painting/explained) or `Voiceover: AI voice (Kokoro, open source)`. Never say "my own voice".
- **Pace**: reels 2.7–3.0 words/s (SM10). Painting reels run slower: r39 is about 2.2 w/s because of its long pauses. YouTube long-form: 140–160 wpm.
- **Pre-roll** before every line: at least 0.08 s of near-silence. Soft starts get 0.18 s: *then, and, the, in, it's, its, so, a, he'd, she'd, but* (rules.json). Without it, Kokoro and Chatterbox clip or swallow the first word, and whisper then hears it as a different word. QM35: r24 "So what did investors…" was heard as "But".
- **Air before a question**: 0.3 s.
- **Dead air**: no gap over 0.8 s unless it is planned. Tail after the last word: 1.2 s or less (FAIL at 1.5 s).
- **Loudness**: voice stem −16 LUFS. Master −14 LUFS, true peak ≤ −1.5 dBTP.
- **Whisper check**: run faster-whisper **large-v3** on the final mix. Every word must be heard as written. If a name is misheard, respell it in `say`/`tts`, re-voice that line only, and add the written name to `names_ok`.
- **Respelling** (`say` for Kokoro, `tts` for Chatterbox) only changes what is *spoken*. Captions always show `text`. Real examples:

| Written (`text`) | Spoken (`say`/`tts`) | Why |
|---|---|---|
| Atreides | Atray-dees | Kokoro mangles it |
| Chani | Chah-nee | |
| Irulan | Ear-oo-lan | |
| Tleilaxu | Tlay-lax-oo | |
| Alia | Ah-lee-ah | |
| Genghis Khan | Jen-giss Khan | |
| Paul won. | Paul one. | 24 Dec: Kokoro's "won" was heard as "Wendt" (p 0.55). Same sound, so the caption still says "won" |
| Repin | Ray-pin | |
| Feodor | Fyodor | |
| fake tsars | fake zars | 24 Dec: Chatterbox said "sars" |
| Holbein | Hole-bine | |
| Jean de Dinteville | Zhon duh Dant-veel | |
| 1598 / 1885 / 2018 | fifteen ninety-eight / Eighteen eighty-five. / Twenty eighteen. | Spell out years and numbers. A year that heads a sentence becomes its own sentence ("Nineteen thirteen. A man slashed it…") |
| $10 million / $5.4 billion | ten million dollars / five point four billion dollars | |
| AI Factory | A.I. Factory | Spell out acronyms: A.P.I., G.P.U. |

- **Phrases the TTS mishears**: "A bot that…" came out as "Abort…" in every engine, so write "A chatbot that…".
- **One-word lines** ("Above.") score badly in the speaker model. Write them as part of a longer line where you can.

---

## A. Dune "Explained" voice (Kokoro am_fenrir 1.02), as used in r29 / r31 / r43

### Settings: the exact `show.voice` block from r43 `shots.json` (r29 and r31 are the same except `start` 0.05)
```json
"voice": {"voice": "am_fenrir", "speed": 1.02, "start": 0.2, "hold": 0.6, "breath": [0, 0], "auto_speed": false,
          "max_pause": 0.3, "gaps": {"sentence": 0.32, "line": 0.4, "idea": 0.4},
          "af": "equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3"},
"line_gap": 0.42, "beat_gap": 0.6,
"beats": ["l05", "l17", "l23", "l25", "l30"],
"slow":  ["l05", "l14", "l20", "l25", "l30", "l32"],
"gap_after": {"l25": 1.2, "l29": 1.4, "l05": 0.7, "l21": 0.52}
```
- **Engine**: Kokoro-82M (Apache 2.0), `KPipeline(lang_code='a')`, voice `am_fenrir`. Every sentence is voiced on its own and then joined.
- **Speed 1.02** is the default. Lines listed in `slow` (twists, deaths, the verdict) use **0.96**. A first test at 1.12 came out at 4.2 w/s, which is too fast. The reference narrator runs at 2.77 w/s, and ours lands at about 2.9–3.0.
- **Gaps**:
  - sentence 0.32 s
  - line 0.42 s
  - 0.6 s after each line listed in `beats`. A beat is a line whose last words must land, such as "Sixty-one billion."
  - `gap_after` overrides single lines:
    - 1.2 s after "Chani dies … truly blind"
    - 1.4 s after "walks alone into the desert"
    - 0.7 s after the 61-billion line
- **EQ** (`af`): −2 dB at 250 Hz (less mud) and a +3 dB high shelf at 3.5 kHz (presence). r15 uses +3.5.
- **Why am_fenrir**: in the r29 voice read, the reference narrator was male and deep, with a wide 16–18 semitone range, calm and warm, and a slight pause before twists. Kokoro test results on the same two lines:

| Kokoro voice | Result |
|---|---|
| am_fenrir | 134 Hz, 16.9 st, 2.89 w/s: the closest |
| am_michael | 112 Hz, 17.0 st, 2.6 w/s |
| am_onyx | 9.6 st: flat |
| bm_george | 9.8 st: flat |

### How the lines are written (real r43 `lines.json`)
```json
{"id": "l01", "text": "The hero of Dune killed sixty-one billion people. And he saw it coming.", "gap": 0.42, "speed": 1.02}
{"id": "l05", "text": "Then Paul gives his own number. Sixty-one billion. Ninety planets sterilized.", "gap": 0.7, "speed": 0.96}
{"id": "l10", "text": "Princess Irulan. Paul married her for the throne, but he has never loved her. He loves Chani.",
 "say": "Princess Ear-oo-lan. Paul married her for the throne, but he has never loved her. He loves Chah-nee.", "names_ok": ["Irulan"]}
{"id": "l25", "text": "Chani dies. And in that moment, his visions go dark. For the first time, Paul is truly blind.", "gap": 1.2, "speed": 0.96}
{"id": "l32", "text": "Paul won. That's the tragedy. So be careful who you'd follow into the desert.", "say": "Paul one. That's the tragedy. ...", "speed": 0.96}
```
How Kokoro gets its expression without emotion controls:
1. **Short sentences make the pauses.** "Twins. A boy and a girl." and "Sixty-one billion. Ninety planets sterilized." Each full stop gets the 0.32 s sentence gap, so fragments make a deliberate, dramatic rhythm.
2. **Colons and commas give mid-line breaths.** "He tells his old friend Stilgar: Genghis Khan killed perhaps four million."
3. **The punchline goes last in the line**, followed by a longer gap (`beats`, `gap_after`).
4. **Twist lines are slowed to 0.96** (`slow`) so they feel heavier.
5. **The music drops under the payoff.** r43 cut the bed from 170.45 to 172.8 s under "Paul won. That's the tragedy." and brought it back on "So be careful". The silence does the emotional work.
6. **Questions as re-hooks**: "So why doesn't the most powerful man alive just stop it?" sits at about 32 s.

### Build steps (reelkit / explained-illustrated)
`templates/explained-illustrated/build.py <reel>` writes `lines.json` and the timeline. Then `reelkit build <reel> --draft`:
- **voice**: Kokoro, 2 lines at a time, cached per line
- **words**: Kokoro token timestamps snapped to the audio
- **vcheck**: whisper accuracy check
- **retime**: each line at −16 LUFS
- **mix**: bed at 19 dB under, duck 2 dB, master −14 LUFS, true peak ceiling −2 dBTP for this template

Only changed lines re-voice. `--force-voice` re-voices everything. `voice.log` prints the w/s of every line, e.g. `l05 am_fenrir 0.96 4.86s 2.76 w/s`. Lines over about 4.2 w/s are rushed; split or slow them.

### Without the Mac
```bash
pip install kokoro>=0.9 soundfile   # plus espeak-ng from the OS package manager
python - <<'EOF'
from kokoro import KPipeline; import soundfile as sf, numpy as np
p = KPipeline(lang_code='a')
lines = [("l01","The hero of Dune killed sixty-one billion people. And he saw it coming.",1.02,0.42)]
out=[]
for id_, text, speed, gap in lines:
    for _,_,audio in p(text, voice='am_fenrir', speed=speed):   # one chunk per sentence
        out += [audio, np.zeros(int(24000*0.32))]                 # 0.32 s sentence gap
    out.append(np.zeros(int(24000*(gap-0.32))))                    # line gap
sf.write('voice.wav', np.concatenate(out), 24000)
EOF
ffmpeg -i voice.wav -af "equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3,loudnorm=I=-16:TP=-3" voice_eq.wav
```
- Kokoro runs fine on CPU in Colab or a cloud box, at about 25–30 s per 165 s of audio.
- If no GPU or Python is available (claude.ai in a browser), write the `lines.json` and settings and leave the voicing to a machine that can run Kokoro. Do not swap in a cloud TTS without Suraj's OK. ElevenLabs Creator is planned for January 2027.

---

## B. Painting voice, "Voice 3" (Chatterbox + Kokoro reference + per-line emotion), as used in r37 / r39

### What it is
- **Engine**: original **Chatterbox** by Resemble AI (MIT licence), not Turbo, running locally on Apple GPU (MPS).
- **Reference (prompt) audio**: `tools/voice-clone/refs/kokoro_michael_ref.wav`, **10 s of Kokoro `am_michael`** reading neutral narration. It is not a real person. Chatterbox copies the voice identity from it and adds natural prosody: real pauses, breath and excitement.
- **`speaker_avg: false`**. The averaged-fingerprint option belongs to the old Suraj clone and must never be used here.
- **To rebuild the reference elsewhere**: generate about 10 s of continuous, calm Kokoro `am_michael` speech at speed ~0.95–1.0 (any neutral documentary sentences). Trim it to the speech and save it as 24 kHz mono WAV. That is the whole recipe; no recording of a person is needed.
- **Takes**: 2 by default, **3 on lines that matter** (hook, twist, reveal, ending). Temperature **0.8**.
- **Locked file**: `templates/painting-decode/VOICE-LOCKED-r37-episode.json`. On 22 Dec Suraj locked the r37 voice for every episode, so copy its `voice` block and the ex/cfg habits.

### `episode.json` voice block (r39)
```json
"voice": {"engine": "chatterbox", "voice": "am_michael", "line_gap": 0.42, "lead": 0.12, "tail": 0.9, "takes": 2}
```
- `line_gap` is the default gap after a line (0.42 s). Each line's `gap` overrides it.
- `lead` 0.12 s is the silence before the first word.
- `tail` is the end padding (0.8–0.9 s).
- `voice: am_michael` is the fallback: plain Kokoro am_michael ~0.9 if Chatterbox fails. Use speed 0.72–0.78 for suspense lines in that fallback.

### Per-line keys
| key | meaning | values Suraj liked |
|---|---|---|
| `text` | caption + voice text; ` \| ` splits it into caption chunks of 2–6 words | "He just struck his son. \| It will kill him. \| Look at his eyes." |
| `tts` | respelling for the voice only | "Ray-pin didn't paint the blow." |
| `ex` | Chatterbox **exaggeration** (emotion) | 0.45–0.5 tender · 0.55–0.65 neutral/storyteller · 0.7 hook/turn · 0.75–0.85 reveal |
| `cfg` | Chatterbox **cfg_weight** (lower = freer, more dramatic pacing) | 0.45–0.5 on tender lines · 0.4 neutral-dark · 0.33–0.38 on hooks/reveals. Default when missing: 0.35 if ex ≥ 0.7, else 0.42 |
| `gap` | silence after the line | 0.45–0.6 normal · 0.7–0.8 after a turn · **0.9–1.0 after a reveal** (lets it land; the music dips there too) |
| `takes` | how many generations to pick from | 3 on key lines |
| `dir` | **director's note**: emotion + which word to stress + where the beat goes. Chatterbox does not read it. It guides the writer and the picker, and it explains `ex`/`cfg` | "hook: hushed, grave, intimate; stress SON (by ~1.5 s), then KILL; quiet on EYES" |
| `names_ok` | written names whisper may hear as the respelling | ["Repin"] |
| `hide` / `hide_all` | no burned caption for that chunk / line (cover hook, spoken tease) | |

### Real r39 lines (the reel Suraj called the dark-suspense model)
```json
{"id":"l01","text":"He just struck his son. | It will kill him. | Look at his eyes.","ex":0.7,"cfg":0.38,"gap":0.45,"takes":3,
 "dir":"hook: hushed, grave, intimate; stress SON (by ~1.5 s), then KILL; quiet on EYES"}
{"id":"l07","text":"His lips are on his son's hair.","ex":0.45,"cfg":0.5,"gap":0.7,"dir":"tender, near whisper; stress LIPS"}
{"id":"l14","text":"His son stepped in to protect her. | And the Tsar swung.","ex":0.75,"cfg":0.35,"gap":1.0,"takes":3,
 "dir":"building, then quiet and hard on SWUNG; music drops out"}
{"id":"l15","text":"Within hours, she lost the baby.","ex":0.45,"cfg":0.5,"gap":0.6,"dir":"soft, sad; stress BABY"}
{"id":"l22","text":"A dynasty that had ruled Russia | for over seven hundred years | was over.","ex":0.8,"cfg":0.35,"gap":1.0,"takes":3,
 "dir":"the reveal: build through SEVEN HUNDRED, music out, 'was over' hushed"}
{"id":"l23","text":"What followed was fifteen years of famine, | fake tsars, | and invasion.","tts":"What followed was fifteen years of famine, | fake zars, | and invasion.","ex":0.65,"names_ok":["tsars"]}
{"id":"l28","text":"1913: a man slashed it | three times with a knife.","tts":"Nineteen thirteen. A man slashed it | three times with a knife.","ex":0.65}
{"id":"l32","text":"Maybe that's what Repin painted in those eyes. | Not rage. | The second you know | it can never be undone.",
 "tts":"Maybe that's what Ray-pin painted ...","ex":0.5,"cfg":0.45,"gap":1.0,"takes":3,"dir":"reflective, slowest line; beat after 'Not rage'; land UNDONE softly and stop"}
{"id":"l33","text":"Next time, another secret hiding in plain sight.","ex":0.5,"cfg":0.45,"hide_all":true,"dir":"calm, low tease after a beat; spoken follow driver"}
```
r37 hook, for contrast: `"You've seen this painting. | But you missed the skull."` with ex 0.7 and cfg 0.38. The reveal is `"It's a skull."` with ex 0.85 and cfg 0.33.

### Writing for this voice
1. **One detail per breath.** Lines run 2–11 words, and the ` | ` chunks double as captions (2–6 words each). The reference @bymuseum.gallery runs 1.8 w/s with median pauses of 0.66 s.
2. **Emotion arc by ex value**:
   - hook 0.7
   - storyteller 0.55–0.6
   - tender 0.45 (the lips, the baby, the son reaching)
   - re-hook question 0.7 ("So what could make a father do this?")
   - build 0.75 ("And the Tsar swung.")
   - reveal 0.8–0.85
   - reflective ending 0.5
   Never run the whole reel at one value.
3. **Use short fragments for weight**: "Those eyes. | Wide open." / "No anger." / "Not rage."
4. **Put the pause after the reveal, not before it**: `gap` 0.9–1.0, plus a `music.dips` entry that drops the bed by −32 dB over that window, plus a low boom 0.05 s before the key word ("swung", "over").
5. **Spoken follow driver at the end**: "Next time, another secret hiding in plain sight." No burned caption; the end card carries it.

### Pipeline (painting-decode)
```bash
python3 templates/painting-decode/pd_cbvoice.py reels/<r> job    # -> tools/voice-clone/jobs/<name>-cb.json (one item per line, its ex/cfg/takes)
cd tools/voice-clone && ./run_until_done.sh jobs/<name>-cb.json  # Chatterbox takes -> build/cb_takes (restarts after a macOS kill)
python3 templates/painting-decode/pd_cbvoice.py reels/<r> pick   # pick.py: best take per line -> build/cb_pick/<id>.wav
python3 templates/painting-decode/pd_cbvoice.py reels/<r> align  # whisper word times -> build/voice/manifest.json
python3 templates/painting-decode/build.py reels/<r> timing      # captions + timing.json (must be newer than the voice)
python3 templates/painting-decode/build.py reels/<r> mix         # bed, dips, sfx, master
```
- **Job JSON** (written by `pd_cbvoice.py job`):
  ```json
  {"engine":"cb","ref":"refs/kokoro_michael_ref.wav","speaker_avg":false,
   "params":{"exaggeration":0.6,"cfg_weight":0.42,"temperature":0.8},
   "items":[{"id":"l01","text":"...","takes":3,"params":{"exaggeration":0.7,"cfg_weight":0.38}}]}
  ```
  It is the same job format as `tools/voice-clone/script_job.py`.
- **Picking** (`voice-tools/pick.py` + `score.py`):
  - Whisper must hear at least 92% of the words.
  - Among those takes, pick the highest `sim + 0.006 × min(pitch range st, 12) − 0.5 × word error`.
  - A take with an extra stray word loses.
  - Lines where no take passed are flagged `NO TAKE PASSED WORD CHECK`; re-generate those with 4–6 takes.
  - Target pitch range is 11–13 semitones. Under 8 sounds robotic.
- **Deblip** (`voice-tools/deblip.py`): Chatterbox sometimes starts with a short burst (< 0.3 s) followed by a gap (≥ 0.25 s). Whisper hears it as "Wait," or "Why?". The script cuts the burst in place.
- **Align caveat**: faster-whisper expects 16 kHz arrays. Chatterbox outputs 24 kHz, so **resample first**. In r37 v2, every time came back ×1.5 and the shots and captions trailed the voice by up to 3.3 s. Also snap each word onset to where the voice energy really starts, because whisper starts words inside the preceding silence.
- **Timing guard**: mix and render refuse to run if `build/timing.json` is older than any voice file.
- **Pace check**: there is no atempo / pace.sh step. Suraj rejected 0.88× slow-downs on 2 Dec as "bht robotic, bht flat, bht slow".
- **Speed on the Mac**: about 8–40 s per take on MPS. `clone.py` now prepares the reference once per process, which cuts about 13% per take.

### Without the Mac
- Chatterbox is MIT-licensed and runs on any CUDA GPU (Colab T4 is fine): `pip install chatterbox-tts`, then
  ```python
  from chatterbox.tts import ChatterboxTTS
  m = ChatterboxTTS.from_pretrained(device="cuda")
  wav = m.generate(text, audio_prompt_path="kokoro_michael_ref.wav", exaggeration=0.7, cfg_weight=0.38, temperature=0.8)
  ```
  Make the reference first, with Kokoro am_michael as described above.
- On CPU it is unusable (about 11 min per line on the Mac).
- In claude.ai with no compute: write `episode.json` with text, tts, ex, cfg, gap, takes and dir for every line, so any GPU box can voice it unchanged.
- Fallback if no GPU: Kokoro am_michael at speed 0.9 (0.72–0.78 on suspense lines) with the same gaps. It is flatter. Tell Suraj it is the fallback.

---

## C. r15 voice (Kokoro am_fenrir 1.2, tight)
r15 `timeline.json`:
```json
"voice": {"voice": "am_fenrir", "start": 0.1, "hold": 0.8, "breath": [0, 0], "auto_speed": false, "max_pause": 0.28,
          "gaps": {"sentence": 0.22}, "af": "equalizer=f=250:t=q:w=1:g=-2,highshelf=f=3500:g=3.5"}
```
Every line has `"speed": 1.2, "gap": 0.0`. Emphasis lives in the caption markup only (`**$10 million**`, `*Twice.*`). The `say` field spells out money: "ten million dollars", "five point four billion dollars". The result is a fast founder micro-doc pace (75 s, a reveal every ≤5 s). Use this for money-ladder and founder reels, never for painting or Dune.

Sample `voice_r15_fenrir_1.2x.mp3` (0–24 s) covers lines p01–p07:
- "This AI startup burned ten million dollars on an idea that didn't work."
- "Sixteen months after launch, it was worth five point four billion dollars."
- "Its founder, Alex Mashrabov…"
- "…Twice."
- "…A.I. Factory…"
- "…head of generative AI."
- "But he saw something bigger coming…"

## What each sample contains
| file | reel | span | lines | settings |
|---|---|---|---|---|
| voice_r29_dune_p1.mp3 | r29 | 0–26 s | l01 "A noble family, a desert planet, and the trap waiting for them there." → l05 (Bene Gesserit) | am_fenrir 1.02, gaps 0.32/0.42, EQ +3 |
| voice_r31_dune_p2.mp3 | r31 | 0–26 s | l01 "Welcome back to the Dune universe. This is Part Two." → l05 (Water of Life) | same |
| voice_r43_dune_messiah.mp3 | r43 | 0–26 s | l01 "The hero of Dune killed sixty-one billion people…" → l04 (Genghis Khan / "Not very impressive.") | same, start 0.2 |
| voice_r37_painting_ambassadors.mp3 | r37 | 0–26 s | l01 "You've seen this painting. But you missed the skull." → l07 (dagger, "Twenty-nine.") | Chatterbox + Kokoro am_michael ref, ex 0.55–0.75 |
| voice_r39_painting_ivan.mp3 | r39 | 0–26 s | l01 "He just struck his son…" → l07 "His lips are on his son's hair." | ex 0.45–0.7, cfg 0.38–0.5 |
| voice_r39_painting_ivan_reveal.mp3 | r39 | 44.5–66.5 s | l14 "And the Tsar swung." → l15 "she lost the baby" → l16 "He was twenty-seven." → l17 → l18 "But that blow killed more than a son." | the reveal stretch: ex 0.75 → 0.45 → 0.75, 1.0 s gaps |
| voice_r15_fenrir_1.2x.mp3 | r15 | 0–24 s | p01–p07 | am_fenrir 1.2, sentence gap 0.22 |

## History, so nobody repeats it
- **1–2 Dec**: Suraj's own Chatterbox clone (ref03 + speaker_avg, ex 0.6, cfg 0.42).
  - "Episode 1 Deborah" voice: he liked it.
  - Voice B (0.7/0.38) with a 0.88× slow-down: "bht robotic, bht flat, bht slow".
  - Earlier: "awaaz bde flat hai koi modulation nahi".
- **10 Dec**: the reels "don't feel special, voice robotic".
- **14 Dec**: he said "meri voice zaroori nahi … AI slop nahi lagna chahiye, natural voice". Default became Kokoro am_michael at 1.2. Speed 0.95 was "slow, boring".
- **19 Dec**: Kokoro alone was "bht static", so Voice 3 (Chatterbox + Kokoro ref, per-line ex/cfg) became the narration default.
- **19–22 Dec**: am_fenrir + EQ won for r15, the Dune series and r33.
- **22 Dec**: the r37 voice was locked for Painting Decoded.
- **15 Dec, YT**: AI Hack reel: "bht English accent aaraha hai" (too American for that one). Keep accent choices deliberate.
- **Next**: ElevenLabs Creator (~$22/mo) planned for January 2027. Until then, use the open-source voices above.

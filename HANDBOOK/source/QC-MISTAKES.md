# QC-MISTAKES: the mistakes our QC keeps finding, and how to stop them before the first render

Built 20 Dec 2026 from every QC, review and fact-check report under `series/` (67 files from the `find` in the brief), plus `LEARNINGS.md`, `LESSONS.md` and `FAST-LANE.md`.
Builders: read this with FAST-LANE.md before the plan, and paste the template at the end into the reel's PREFLIGHT.md.

**How the counts work.** A reel counts once per mistake, however many rounds it took. Brackets say how many rounds it came back for. Carousel decks are counted separately ("+N decks"). Carousels are paused in our lane (LESSONS, 20 Dec), but their text and fact mistakes are the same ones reels make, so they are kept as evidence.

**Reel codes.**
- R1–R5: vox-v2 reels (R1 hallucination, R2 different answers, R3 experience machine, R4 spotlight, R5 guess who).
- NP01/NP03: Notebook Poems. AL01/AL02: AI Lists.
- SM01–SM09: SCREEN MINDS. SM02, SM07, SM08 and SM09 are carousels.
- CN02/CN03: cinematic (museum, Hokusai). TS01: Anandibai. MM06: Good Samaritan. YT01: YouTube Ep 01.
- r08–r23: ig-studio reels.

**Column "FL"** says whether FAST-LANE.md's preflight already covers the rule: **Yes**, **Part** (partly) or **No**.

---

## Top 10 that cause the most fix rounds

| # | ID | Mistake | Reels | Where it cost the most rounds |
|---|---|---|---|---|
| 1 | QM1 | Claim stronger than the source (absolutes, no "reported", opinion as fact) | 20 + 6 decks | Every FACTCHECK.md had at least one. It blocked r20 QC1, r21b QC1, QC2 and v6, and SM01 R1 |
| 2 | QM3 | Blank or half-empty frame, placeholder, "image didn't load" look | 12 | r19 (3 rounds), R2, R3 and R5 (7–12 blinks each), r23 v1 |
| 3 | QM4 | Text on top of text | 11 | r20 (3 rounds), r21b QC2 (2 blockers) and v7, CN02 v2 (P0), R5 v3 |
| 4 | QM2 | Text too small, or receipts and charts unreadable on a phone | 13 | r19 (chips, all 4 rounds), r20 (receipts, 3 rounds), R1–R5 (the 0.88 shrink) |
| 5 | QM6 | Holds too long, pace far below the reference | 9 | r19 (4 rounds), r20 (orb box, 3 rounds), r21b (4 rounds), r23 v1 |
| 6 | QM12 + QM13 | Safe zones: text above y 270, in the bottom 20%, or under the right rail | 14 | R1 (3 rounds for one label), R5 (2), r23 v1 (this is why FAST-LANE exists) |
| 7 | QM5 | Picture doesn't show what the voice says | 10 | r19 (4 rounds), r20 (2), CN03 (2) |
| 8 | QM7 + QM35 | Voice: names and words misheard, first word clipped | 12 | r21b v6 (4 lines re-voiced), SM04 (full rebuild chain), SM05 (2 rounds), r23 v1 |
| 9 | QM8 | Paraphrase inside quote marks, or a spliced receipt | 8 + 2 decks | Blocker in r20 QC2 and SM05 R1 |
| 10 | QM25 | Music bed at the wrong level | 5 | r19 (flagged in all 4 rounds, still open), r21b (2), CN02 (2), CN03 (2) |

Just outside the top 10:
- QM15: frame 0 is not the cover. It was r20's QC1 blocker.
- QM10: ghost crossfades. They come back as polish in almost every second round.

## Root causes behind several rows (fix once, prevent many)

1. **World shrink.** R1–R5 wrapped the scene in a 0.88 scale. A 28 px label rendered at 25 px (QM2), and a label at `top:300px` rose above y 270 once a camera push, a tilt or a 1.3× stamp overshoot was added (QM12). Measure **rendered** size and position, not CSS.
2. **reelkit trims voice edges to 30 ms** (README, voice step). Soft onsets ("Then", "A", "She", "Staff") then sound clipped (QM35). FAST-LANE asks for ≥80 ms of pre-roll; the tool default still has to change.
3. **reelkit's vcheck defaults to whisper `small`** (`py/reelkit.py:231`). r23's "~10 misheard lines" were false alarms from the small model, and small also misses real problems. Set `voice.whisper.check_model: "large-v3"` in timeline.json and re-calibrate `min_acc`.
4. **The music gate is a floor only.** reelkit lowers the bed when it is less than 18 dB under the voice, but nothing raises a bed that is 20–31 dB under. So inaudible beds pass the build (QM25).
5. **True-peak targets disagree.** video-scoring.md says ≤ −1.5 dBTP, reelkit's attention gate allows ≤ −1.0, and FAST-LANE gives none (QM34).
6. **A 1 fps contact sheet misses 0.3–0.5 s blinks** (QM3, QM10). The R2, R3 and R5 gaps were only found at 10 fps.
7. **Safe-zone standards differ by series.** Bottom limits were y 1250 (old reels), 1440 (cinematic) and 1536 (FAST-LANE). The house rule is now FAST-LANE #1 plus a top limit of y 270 plus LEARNINGS C5 (key text inside y 240–1680 and above ~1500).

---

## Check kit (exact commands used in the table)

Run them from the reel folder. Set `V=out/<name>.mp4`. Stems are `out/stem_voice.wav`, `out/stem_music.wav` and `out/stem_sfx.wav`.

**K1 · Spec, loudness and true peak**
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt:format=duration,size -of compact "$V"
ffmpeg -hide_banner -i "$V" -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary
# targets: 1080x1920 h264 yuv420p 30fps, ≤90 MB, I = -14 ±1 LUFS, true peak ≤ -1.5 dBTP
python3 -I ~/Projects/ai-signal/tools/reelkit/py/attention_check.py "$V"   # frame 0 lit, no black, no freeze
```

**K2 · Frame 0, cover hold, grid crop and thumbnail**
```bash
ffmpeg -v error -i "$V" -frames:v 1 qc_f0.jpg
ffmpeg -v error -ss 0.9 -i "$V" -frames:v 1 qc_f09.jpg                        # both must show the full cover
ffmpeg -v error -i qc_f0.jpg -vf "crop=1080:1440:0:240,scale=270:-2" qc_grid.jpg  # 3:4 profile-grid crop
ffmpeg -v error -i qc_f0.jpg -vf "scale=120:-2" qc_thumb.jpg                  # feed-thumbnail size
ffmpeg -hide_banner -t 1.5 -i "$V" -vf freezedetect=n=0.001:d=0.5 -map 0:v -f null - 2>&1 | grep freeze_   # want: nothing (cover drifts, not frozen)
```

**K3 · Contact sheet with safe-zone guides, plus 10 fps zone strips**
```bash
ffmpeg -v error -i "$V" -vf "fps=1,drawbox=x=0:y=270:w=iw:h=3:color=red:t=fill,drawbox=x=0:y=1536:w=iw:h=3:color=red:t=fill,drawbox=x=918:y=1100:w=3:h=820:color=red:t=fill,drawbox=x=60:y=0:w=2:h=ih:color=yellow:t=fill,drawbox=x=1020:y=0:w=2:h=ih:color=yellow:t=fill,scale=270:-2,tile=8x8" qc_sheet_%02d.jpg
ffmpeg -v error -i "$V" -vf "fps=10,crop=iw:300:0:0,scale=360:-2,tile=6x20" qc_top_%02d.jpg        # no glyph above y 270
ffmpeg -v error -i "$V" -vf "fps=10,crop=iw:384:0:1536,scale=360:-2,tile=6x20" qc_bottom_%02d.jpg  # nothing key below 1536
ffmpeg -v error -i "$V" -vf "fps=10,crop=162:820:918:1100,scale=81:-2,tile=20x3" qc_rail_%02d.jpg  # nothing key under the rail
```

**K4 · Blank-stage scan at 10 fps** (finds the 0.3–0.5 s empty frames a 1 s sheet misses)
```bash
ffmpeg -v error -i "$V" -vf "fps=10,crop=iw:1266:0:270,edgedetect=low=0.08:high=0.2,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=qc_edges.txt" -f null -
awk '/pts_time/{split($0,a,"pts_time:");t=a[2]} /YAVG=/{split($0,b,"=");if(b[2]<1.5)print "near-empty", t}' qc_edges.txt
# calibrate the 1.5 threshold once: r23 v1 (blank sheet at 23.9–26.0 s) must trip it, r23 v2 must not
```

**K5 · Cuts, long holds and freezes**
```bash
ffmpeg -v error -i "$V" -vf "select='gt(scene,0.25)',metadata=print:file=qc_cuts.txt" -f null -
grep -o 'pts_time:[0-9.]*' qc_cuts.txt | cut -d: -f2 | awk 'BEGIN{p=0} $1-p>2.5{printf "hold %.2f-%.2f (%.1fs)\n",p,$1,$1-p} {p=$1}'
grep -c pts_time qc_cuts.txt     # compare with the ref's cut count (r23 ref: 40)
ffmpeg -hide_banner -i "$V" -vf freezedetect=n=0.003:d=2 -map 0:v -f null - 2>&1 | grep -E "freeze_(start|duration)"
```

**K6 · Whisper large-v3 diff against the script** (run it on `$V` and on `out/stem_voice.wav`; a word that is clean on the stem but wrong in the mix is masked)
```bash
python3 - "$V" lines.json <<'EOF'
import sys, json, re, difflib
from faster_whisper import WhisperModel
v, lj = sys.argv[1], sys.argv[2]
L = json.load(open(lj)); L = L.get("lines", L)
said = " ".join(re.sub(r"[*\[\]]", "", re.sub(r"\[\[\w+\]\]", "", l.get("say") or l["text"])) for l in L)
m = WhisperModel("large-v3", compute_type="int8")
segs, _ = m.transcribe(v, language="en", word_timestamps=True, beam_size=5)   # no initial_prompt, ever
W = [w for s in segs for w in s.words]
for w in W:
    if w.probability < 0.6: print(f"LOW  {w.start:6.2f}s {w.word.strip()!r} p={w.probability:.2f}")
n = lambda s: re.sub(r"[^a-z0-9' ]", " ", s.lower()).split()
a, b = n(said), n(" ".join(w.word for w in W))
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op != "equal": print(f"{op:7s} script: {' '.join(a[i1:i2])!r:42} heard: {' '.join(b[j1:j2])!r}")
print(f"last word ends {W[-1].end:.2f}s")
EOF
```
Number-versus-digit diffs ("forty" / "40") are noise. Everything else is a fix.

**K7 · Hard-onset scan** (a clipped first word: digital silence straight into loud speech)
```bash
ffmpeg -hide_banner -i out/stem_voice.wav -af silencedetect=n=-60dB:d=0.15 -f null - 2>&1 | grep -o 'silence_end: [0-9.]*' | cut -d' ' -f2 | while read t; do
  r=$(ffmpeg -hide_banner -ss "$t" -t 0.04 -i out/stem_voice.wav -af volumedetect -f null - 2>&1 | grep -o 'mean_volume: [-0-9.inf]*' | cut -d' ' -f2)
  echo "$t $r"; done | awk '$2>-30{print "HARD ONSET", $1 "s (first 40 ms at", $2, "dB): add 60-80 ms pre-roll + 10 ms fade-in"}'
# calibrate: r23 v1 stem must flag ~23.97, 51.79 and 78.72 s
```

**K8 · Dead air and tail**
```bash
ffmpeg -hide_banner -i "$V" -af silencedetect=n=-45dB:d=0.4 -f null - 2>&1 | grep -E "silence_(start|end)"   # every hit must be a planned drop
ffmpeg -hide_banner -i "$V" -af silencedetect=n=-35dB:d=0.5 -f null - 2>&1 | grep -E "silence_(start|end)"
# tail: duration (K1) minus "last word ends" (K6) ≤ 1.2 s, with bed to the last frame
```

**K9 · Voice over bed, per caption cue** (target: bed 18–22 dB under the voice)
```bash
python3 - out/subtitles_en.srt <<'EOF'
import re, subprocess, sys
def mv(f, s, d):
    o = subprocess.run(["ffmpeg","-hide_banner","-ss",str(s),"-t",str(d),"-i",f,"-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.search(r"mean_volume: (\S+)", o).group(1))
ts = lambda h,m,s,ms: int(h)*3600+int(m)*60+int(s)+int(ms)/1000
for a, b in re.findall(r"(\d+:\d+:\d+,\d+) --> (\d+:\d+:\d+,\d+)", open(sys.argv[1]).read()):
    s, e = ts(*re.split("[:,]", a)), ts(*re.split("[:,]", b))
    d = mv("out/stem_voice.wav", s, e-s) - mv("out/stem_music.wav", s, e-s)
    print(f"{s:6.2f}-{e:6.2f} voice-bed {d:5.1f} dB", "LOW BED" if d > 22 else "MASKING" if d < 18 else "")
EOF
# planned music drops show as LOW BED (inf); ignore only those
```

**K10 · Brightness and white share**
```bash
ffmpeg -v error -i "$V" -vf "fps=2,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=qc_luma.txt" -f null -
grep -o 'YAVG=[0-9.]*' qc_luma.txt | cut -d= -f2 | awk '{s+=$1;n++; if($1<45)lo++; if($1>230)w++} END{printf "mean %.1f (want ≥55) | dark samples %d | white share %.0f%% (want ≤30%%)\n",s/n,lo,100*w/n}'
```

**K11 · Transition strips** (ghosts, double exposures, empty gaps at every cut)
```bash
for t in $(grep -o 'pts_time:[0-9.]*' qc_cuts.txt | cut -d: -f2); do
  s=$(awk -v t="$t" 'BEGIN{print (t>0.3?t-0.3:0)}')
  ffmpeg -v error -ss "$s" -t 0.6 -i "$V" -vf "fps=10,scale=270:-2,tile=6x1" -frames:v 1 "qc_cut_${t}.jpg"; done
```

**K12 · Text size in the source** (the result is CSS px; multiply by world scale and camera zoom)
```bash
~/Projects/ai-signal/tools/reelkit/reelkit check .        # box/overlap check, no pixels
grep -rnE "font-?[sS]ize['\"]?[:=] *['\"]?([0-9]|1[0-9]|2[0-7])(px)?\b" src gen.py timeline.json reel.html 2>/dev/null
# rendered floors: any text ≥28 px · chips/tags ≥40 px · captions ≥54 px · receipt highlight x-height ≥40 px
```

**K13 · Quotes, absolutes and dated words in the script and on screen**
```bash
grep -ohE '“[^”]{6,}”|\\"[^"\\]{6,}\\"' lines.json timeline.json | sort -u | while read -r q; do
  qq=$(printf %s "$q" | sed -E 's/^(“|\\")//; s/(”|\\")$//'); grep -qiF -- "$qq" FACTCHECK.md SOURCES.md 2>/dev/null || echo "NOT VERBATIM IN FACTCHECK: $q"; done
grep -niE "\b(every|everyone|all|always|never|nobody|no one|only|first|biggest|largest|ever|stopped|proved|caused|crashed)\b" lines.json   # each needs a FACTCHECK row or a hedge
grep -niE "\b(now|today|this (week|month|year)|last (month|year)|currently|just)\b" lines.json   # re-verify on post day
```

**K14 · Assets and caption hygiene**
```bash
grep -rhoE "(src|url|file)[\"']?[:=(] *[\"']?[^\"')]+\.(png|jpe?g|webp|mp4|mov|wav)" src gen.py timeline.json reel.html 2>/dev/null | sed -E "s/.*[\"'(: ]//" | sort -u | while read -r p; do [ -e "$p" ] || echo "MISSING $p"; done
grep -o '#[A-Za-z0-9_]\+' CAPTION.md | sort -u | wc -l      # ≤5
wc -m < CAPTION.md                                          # paste-able part ≤2,200
grep -ihE "CC BY" SOURCE*.tsv SOURCES.md assets/*.tsv 2>/dev/null   # every CC BY author must be named in CAPTION.md
```

**K15 · Repetition**
```bash
grep -oE '"(src|img|image|clip|file|media)": *"[^"]+"' timeline.json | cut -d'"' -f4 | sort | uniq -c | sort -rn | awk '$1>2'   # an asset used >2 times
```

---

## The master table, by area (IDs are in frequency order across all areas)

### Hook / cover
| ID | Mistake | Found (count · examples) | Prevention rule for the builder | Quick check | FL |
|---|---|---|---|---|---|
| QM15 | Frame 0 is not the finished cover: the cover lasts one frame, frame 0 has no text, or it shows a different picture. The cover frame is never named. | 7 · r20 (blocker: cover scene 0–0.01 s), R1, R4, R5 (small arrival card), SM05, CN02 (Pantheon, no title), r13 plan (cover hid the ref's hook collage). Cover never named: R2, R3, R4, R5 | Scene 0 is the finished cover: big text, amber keyword, built from the hook image. Hold it ≥0.9 s with the voice under it and a slow drift, then dissolve. Name the cover in CAPTION.md. | K2: qc_f0 and qc_f09 both show all the cover text. attention_check passes. | Yes (#9) |
| QM20 | The first 1–3 s are static or the shock lands late. A cold viewer can't tell what this is. | 6 · R1 (shock at 5.2 s), r20 (quote starts 3.7 s in, in small type), SM01 (nothing moves until 1.3 s), CN03 (static 0–5.6 s), SM04 (no "2018 Hindi thriller" until 28 s), SM03 (still hook frame) | Say the contradiction in ≤10 words by ~2 s (H6). Something moves from frame 0: a push to ≥1.2× by 2.6 s, or a draw-on. Add one tag that says what the subject is (film, company, year). | K2 freezedetect shows no freeze in 0–1.5 s. K6: the hook's key word ends ≤2.5 s. | No |
| QM17 | The hook or cover repeats itself, or gives away the payoff. Filler lines restate the hook. | 6 + 2 decks · r19 (cover says "It has happened before"; "THE 2030s" and "renaissance" repeat the cover), R4 (hook states the number revealed at 21 s), SM05 ("hidden" ×3), CN03 (t1 repeats h2), r21 (p11 repeated the hook), SM06 (Arup said twice), CN02 (r2 filler), r23 ("So" opens 5 lines). Decks: SM02 (₹1,000 cr twice), SM07 (kicker spoils s9) | The cover names the gap and never the answer. Each cover word appears once. No line restates the hook before the payoff. Vary line openers. | Read the cover alone: can you guess the answer? It must be no. `grep -oi "<hook noun>" lines.json \| wc -l` ≤2 before the payoff. | No |
| QM36 | Cover text loses contrast or size at grid or thumbnail size. | 4 · r21b v6 (red "$3B" on the red half), r19 (option B unreadable; gold italic on cloud), R1 v3 (pale WRONG stamp), CN02 (italic title over busy frames) | The number or stake is the biggest element: condensed black, or white on a dark backing. Amber only on dark. Key text inside y 240–1680 (C5). | K2: every word reads in qc_thumb (120 px) and qc_grid. | No |

### Story / script
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM19 | The answer comes early, then a recap or stats run with no new question for 12–25 s. | 6 · CN02 (18.9–38.4 s, no new question), CN03 (6–24 s résumé), R5 (30–45 s explanatory; payoff at 83%), r21b QC1 (5.6–24.4 s dated news recap), r21b v6 (Cognition aside parks the question), MM06 (15–50 s detour). LEARNINGS §7/§9: r15–r17 answer in the first 10 s, then list stats. | Write the question chain first (what the viewer asks at 3, 15 and 30 s). A re-hook before every 25 s. No stat run over 6 s without "but", "why" or "then". The answer goes in the last third. | Tag re-hook lines `"role":"rehook"` in lines.json. K6 word times: gaps between re-hooks ≤25 s. | Yes (#4) |
| QM31 | An ambiguous word or a jargon term has no picture, or an instruction is shown but not spoken. | 5 · R3 ("cards" heard as report cards), SM03 ("longer" read as the film's claim), TS01 ("called her aunt" heard as "phoned"), r21b ("goodwill", "exclusivity window"), SM05 (step 2 on screen 1.2 s, never spoken) | Any word a cold Indian viewer could misread gets its picture on screen while it is said, or a plainer word. Every step of a how-to is spoken. | Cold-read lines.json for double meanings. Grab the frame at each such word's K6 time (`ffmpeg -ss T -i "$V" -frames:v 1`). | No |
| QM38 | The reel is over its length cap. | 3 · AL02 (53.6 s vs 45 s cap), MM06 (~160 s vs 120–150 s), SM06 (52 s vs 47.5 s planned) | Lint the draft at the measured voice pace (2.8–3.2 w/s) before voicing. Cut words; never speed up takes. | `python3 ~/Projects/ai-signal/tools/story-lint.py …`, or word count ÷ 2.9 ≤ cap. K1 duration. | Part (75 s max) |
| QM43 | No verdict line and no loop at the end. | 2 + refs · r21b QC1 (no verdict; "My read" added later), r20 QC1 (loops to a plain orb, not the hook). LEARNINGS §7: the FOUNDED Higgsfield ref ends on one more stat. | The last line is a one-line verdict people can argue with (H3). Then cut to the cover so the reel loops. | The last line in lines.json has `"role":"verdict"`. Loop SSIM in report.json. | No |

### Facts
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM1 | A claim stronger than the source: an absolute, a press figure without "reported", opinion stated as fact, or an insinuation about a real person. | 20 + 6 decks. Every FACTCHECK.md had one. YT01 (10 corrections), r16 (invented insinuation), r15 (4 false, 6 reworded), r22 (8 overstated), r20 ("a language", "traced", fix not "partial"), r21b (3 missing hedges; "file first"; "big tech stopped buying": 3 rounds), r19 ("ten million" vs 12.6M), r23 ("every day"; the 9-hours stat cut), r14 (yogurt camera), r13 (6 fixes), r08, r11, r17, r18, MM06 ("same kind of mistake"), SM06 ("described a deepfake"), R5 ("full" scholarship), CN03 ("years of drawings"). Decks: SM07 ("flop"), mac-1, mac-2, batch3. | The fact-checker runs on the script **before voicing**, and the builder uses its safe wording word for word. Every absolute (every, never, first, only, biggest, stopped, caused) needs a source row or a hedge. Figures from unnamed sources say "reported" in the voice or on a chip. Opinion is labelled ("My read", "Critics call it"). | K13 absolutes grep: every hit has a FACTCHECK row or a hedge word. | Part (#10 covers numbers only) |
| QM8 | Words in quote marks that aren't verbatim. A spliced or edited receipt. | 8 + 2 decks · r20 (crop joined two sentences Anthropic never printed: blocker; voice paraphrase posed as a quote), SM05 (BMJ misquote: blocker), CN03 (Hokusai paraphrase in quotes), r22 ("Can't originate" in quotes), SM06 ("Pre-recorded" was reported speech), r21b v6 (dropped "as a company"), SM04 ("trust me." invented on a note), MM06 (critic's quote unverified). Decks: ai-bookshelf, overview-effect. | Quote marks go only on text copied character for character from the primary source. Mark cuts with […]. Never join two sentences in one crop. A paraphrase gets no quote marks and a "says". | K13 quote grep. Open each receipt crop beside its source page. | No |
| QM9 | An on-screen label, chip, image caption or pinned-comment claim isn't in FACTCHECK, or a credit or licence is missing. | 8 + decks · SM01 (the hook's premise was unsourced: blocker), SM05 (trope card, "hippocampus"), SM04 (working title in the caption), SM03 (5–8 sample size), r21b QC2 ("DEEPMIND → CONTEXTUAL AI" row), r20 ("EXAMPLE PROMPT" label), r19 (CC BY credit missing: blocker), R3 (lovers.jpg unsourced). Decks: numbers with no source chip (mac-1 ×4, SM07 cover, SM09 s10) | FACTCHECK covers voice, on-screen text, chips, labels, the caption and the pinned comment. Every asset gets a SOURCE.tsv row with its licence. CC BY authors are named in CAPTION.md. | `grep -oE '"text": *"[^"]+"' timeline.json` and tick each string against FACTCHECK. K14 CC BY grep. | Part (#10) |
| QM16 | A claim is out of date or mis-dated, or a chip names the wrong outlet or paper. | 6 + 4 decks · r13 ("$60B" out of date), r15 ("$1B revenue" was a run rate), r18 ("two million" models; now 3M+), r23 ("Now it's November"), r21b v6 (BLOOMBERG chip over a Computerworld page), TS01 ("(1884)" credit beside "sailed 1883"). Decks: SM07 ("biggest re-release" outdated), SM08 (Thomson 1976 vs 1985), SM02 (2025 link for a 2023 fact), SM09 ("Voyager 1" vs "a Voyager") | Re-check every dated number on post day. The chip names the page actually shown ("via Computerworld"). The year on a chip is the work that introduced the claim. "Now" lines carry the post date. | K13 dated-words grep, re-verified on post day. Compare each chip with its screenshot's URL. | No |
| QM44 | A "via" citation that nobody opened: a number is credited to outlet A "via" outlet B, but B's article doesn't contain it or gives a different number. | 1 · r24 (Muse "14 MILLION DOWNLOADS", chip "Business of Apps, via Fortune"; Fortune's text says 2.8M installs (Apptopia), Sensor Tower says 10.9M in 40 days and 43M by 14 Dec. The 14M in the press was Threads.) | Open the "via" article and paste the exact sentence with the number into SOURCES.md. No sentence, no number. For third-party app or market estimates, name the estimator and the window ("Sensor Tower est., first 40 days"). | For every chip with "via": `grep -n "via" SOURCES.md` → each row holds a verbatim sentence with the same number. | No |
| QM47 | An "as of" date that isn't a data date: the label says "AS OF 20 DEC" (post or render day, a Sunday) while the chip under it says "18 DEC CLOSE"; the cover drops the "~" the voice and chip keep ("2004" vs "~2004"). | 1 · r25 (cover + 2 counter cards: "AS OF 20 DEC 2026" over "S&P GLOBAL · 18 DEC CLOSE"; cover "CIA FUND, 2004" vs voice "around 2004") | The "as of" date is the date the source gives (the last close), never today. Copy hedges ("~", "about", "reported") from the voice to every card and the cover. | grep every "AS OF" and year on cover/cards against SOURCES.md date and the line's hedge | 8 |
| QM50 | The event gets credit for a status it didn't create. "The IPO **made** them billionaires", "the deal **turned** him into…", when the status existed before the event. | 1 · r26 (w1 "The IPO made seven co-founders paper billionaires": they had been paper billionaires since Mar 2025 (Bloomberg) and were at $15.5–16.6B each before the IPO (Forbes)) | For every "made / turned into / became" line, find the first date the status was true and write it into SOURCES.md. If it predates the event, say what the event changed ("put each at ~$20B", "doubled") instead. | `grep -niE "\b(made|turned|became|created)\b" lines.json`: each hit has a "first true on" date in SOURCES.md. | 8 |
| QM51 | An intraday extreme is voiced as if the price settled there. "Fell to $73.85" or "down a third", when $73.85 was the intraday low and the close was $82.79 (−26%, not −34%). The card's ring says "intraday", but the voice and the % card don't. | 1 · r26 (f1, f2, −34% card) | Price stories: closes by default. Any high or low that isn't a close is voiced "as low as" / "at its high", and every % card built on it says "AT THE LOW" / "INTRADAY". A "record" names which one it is: record close or record intraday high. | For each price in lines.json, mark close or intraday in SOURCES.md; every intraday one has "as low/high as" in the voice and on the card. | 8 |
| QM52 | A contrast verdict ("he warned X, then got Y") drops the person's own answer from the same source (a pledge, a disclosure, a rebuttal), and words like "irony" frame hypocrisy before the evidence. The facts are true, but the ending reads as a hit piece. | 1 · r26 (v1 "The warning and the windfall came from the same man" after t2 shows the 80% pledge from the same essay; t1 "Now the irony"; verdict over a laughing cut-out with a red glitch echo) | When the verdict contrasts a named person's words with their gain, the verdict line itself includes their stated answer if the source has one ("The warning and the pledge came from the same man. The windfall is the test."). Use neutral turn words ("the twist", not "the irony"). Give context on the norm (most giving pledges are non-binding). Run it with QM48 (no mocking face or FX under the verdict). | Read the verdict alone: does it leave out a fact from the same source that cuts the other way? If yes, fix it. Check the frame under the verdict for laughing faces or "villain" FX. | 8 |
| QM53 | Kokoro swallows short function words ("Its", "So", "and", "The") at the start of a line or inside a key line, even with good pre-roll. The word is ~40 ms long and sits under the music, so viewers and whisper lose it. | 3 reels in 1 day, 20 Dec · r24 q2 "So"→"But"; r25 p04 "Its CEO" (40 ms vowel, p 0.41); r26 verdict v1 ("and"→"in", both "The"s lost on the clean stem). Each one cost a re-voice and fix round. | Script rule: never open a line with Its/So/And/The/A/But. Open on a name or a stressed word ("Palantir's CEO", not "Its CEO"). Split key lines (hook, twist, verdict) into separate short takes with a 0.25 s pause. Duck the music 3 dB under any line that starts with a function word. | Run large-v3 on each line ALONE (a 2.5 s clip of the stem): every word p ≥ 0.6. preflight K6 on the full mix is not enough, because context hides the miss. | No |

### Voice
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM7 | A name or key word is misheard (pronunciation, or a swallowed consonant). | 8 · SM04 ("Sree. Ram Rahavan": a hyphen became a 320 ms pause), SM01 ("Jumkiga", "Reekins"), AL02 ("Wharton" heard as "water"), AL01 ("OTP" heard as "ODB"), r13 (Trae and Moxie need respelling), R3 ("Nozick beg"), SM03 ("awake" heard as "a week"), r21b v6 ("File first" heard as "Bow first") | Respell names in `say` only, with no hyphens inside a name ("Shreeram Raaghavan", "O.T.P.", "Open Evidence"). Listen to each name once before the batch. Accept a take only if large-v3, with no prompt, returns the name. | K6 on the stem and the mix: every proper noun appears; every p<0.6 word is fixed. Set `voice.whisper.check_model: "large-v3"`. | Part (#3) |
| QM21 | An off-voice take, or flat or rushed delivery. | 6 · R1 (l04 "Why?" at 202 Hz vs 120–135 Hz), SM05 (Clive line smeared on the emotional peak), r19 (p19 redo flag left open), r21b QC1 ("voice bad": 3.0 w/s, CTA at 5.0 w/s, no pause over 0.6 s in 75 s), r23 (no lift on the reveals), AL01/AL02 (retired voice B) | One voice preset per reel (r15 Kokoro am_fenrir 1.2×, or Chatterbox with a Kokoro reference from 19 Dec). Reveal lines get their own emotion and a pause. The CTA is no faster than the body. A human listens on a phone speaker before QC (earshot's listening extras were missing on 19 Dec). | K6 word times: flag any line over 3.4 w/s or 20% faster than the median. Per-line median F0 (librosa.pyin): flag >25% off the reel median. Resolve every report.json voice_check entry. | No |
| QM35 | The first word is clipped, or a line has no breath before it. | 4 reels, 9 lines · r23 ("Then" heard as "And" ×2, "A doctor" as "Doctor"; the stem went from −180 to −16 dB in 40 ms), r21b v6 ("Staff" heard as "DAF" right after "tech."; "A few"; "Then"), SM05 ("She" heard as "Ashi"), AL01 (deblip clipped "Hang up."). No air: r23 v2 ("deals" swallowed before the question card), R4 (0.46 s into the CTA) | ≥80 ms pre-roll and a 10 ms fade-in on every line (reelkit trims to 30 ms; raise it). ≥0.3 s before question cards and before a soft-onset word that follows a stop. | K7 hard-onset scan plus the K6 diff. | Yes (#3, #7) |
| QM45 | A fake pre-roll: lines.json `pre: 0.1` adds digital silence in front of a take that is already trimmed, so the first phoneme is still cut. PREFLIGHT reports "100 ms pre-roll" while the onset is still hard. | 1 reel, every line · r24 (K7 flags all 21 lines at −15 to −22 dB in the first 40 ms; q2 "So" lost its "S" and large-v3 heard "But" on the stem and the mix, p 0.98) | Pre-roll must be the take's own lead-in: generate each line with leading context or silence, and trim at ≥80 ms *before* the first energy above −50 dB, never at it. Then add a 10 ms fade-in. Padding with zeros doesn't count. Lines starting with S/F/Th/H need ≥150 ms. | K7 must report no HARD ONSET. For lines starting with a fricative, the >4 kHz band must rise before the <1 kHz band at the onset. | No |

### Captions and on-screen text
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM2 | Text is too small, or receipts and charts can't be read on a phone. | 13 + decks · R1 (26 px), R3 (23–27 px), R4 (25 px), R5 (19–26 px), NP01 (28 px tag), AL01 (22 px source tags), AL02 (<28 px receipts), SM01 (21 px ghost text, 24 px fractions), SM03 (dim 28 px labels), r19 (chips ~30 px, "Fig." labels, 60 px numerals: 4 rounds), r20 (receipts 6–7 pt, chart labels: 3 rounds), r21b QC1 (the 10-K as a 350 px thumbnail), CN02 (26.6 px source line). R1–R5 root cause: 28 px × 0.88 shrink. | Rendered size (CSS × scale × zoom): any text ≥28 px, chips and tags ≥40 px, captions ≥54 px. Crop receipts to the one highlighted line at full width (x-height ≥40 px). Hero numbers ≥180 px. | K12. Grab each receipt frame at 360 px wide (`ffmpeg -ss T -i "$V" -frames:v 1 -vf scale=360:-2 r.jpg`); the highlighted line must read. | No |
| QM4 | Text on top of text: a caption over a card, a label over a subtitle, a title on a box edge, a chip over a number. | 11 · r20 (titles on the box edge; captions on the orb, source chip and cards: 3 rounds), r21b (QC2 blockers: hair over "ZERO", chip over "SHARES"; v7 caption bleed), r23 (caption repeats the black card; "Advertisers." under its tape; caption over the source line), CN02 v2 (label over subtitle: P0), R5 (26% under a chip; captions over the chart), R4 (handle under the caption), SM04 (caption over a fading chip; headline doubled by the caption), SM05 (two lines crossfading in one spot), SM03 (L·R·L·R over the message), CN03 (label over the boats), R2 (text over a fading image) | One text layer per region at a time. Hide the caption when a card, tape or quote shows the same words. Keep ≥20 px between a caption and a source line. Fade outgoing text out fully before new text enters. | `reelkit check` (box overlaps), K3 sheet, K11 strips. | Part (#2 covers same-word captions only) |
| QM14 | Low-contrast text: thin or light text on a light or busy background, or dim karaoke words. | 7 · r19 (thin serif on light: ~40% of caption frames unreadable: blocker), r21b v6 (white glow on a white page), r23 v2 (thin white over a bright clinic), CN02 (amber on orange; grey labels in the gradient), CN03 (cream on cream; pale attribution), SM03 and SM05 (upcoming karaoke words at 35%) | Bold sans with a dark plate or hard shadow on any light or busy area. No dark ink on halftone. Upcoming karaoke words ≥50% opacity, or hidden. Amber only on dark. | K3 sheet at 270 px wide: every caption reads. Any caption over a YAVG>180 area (K10) gets a plate. | Yes (#8) |
| QM22 | Text is cut off at the frame edge. | 6 · r21b v7 (receipt strips "where o\|ur", "…the HSF"), r23 v2 ("Jul '25" clipped; FAST card cut), r20 (pill reads "HERE'"; paper cards cut), R5 ("UNFASHIONABLE" clipped; label off the edge), SM01 (label at x 17), AL01 (box wraps "Code / word") | Keep text ≥60 px from the left and right edges. Inset receipt strips 40 px and crop at word boundaries. nowrap numbers with their units. | K3 yellow guides at x 60 and x 1020. | No |
| QM32 | Captions don't match the voice take, or the script and docs are stale. | 5 · R3 (caption "Today, AI can…"; the take has no "Today"), CN02 (lines.json stale), r20 (voice paraphrases the on-screen quote), r19 (LEARNINGS-USED misquotes p20), SM03 (SCRIPT.md kept a dropped claim) | Build captions from the aligned words of the final take. After any re-voice, rebuild the captions and update lines.json and SCRIPT.md in the same step. | K6 against the SRT text: `sed -n '/-->/!p' out/subtitles_en.srt`. | Part (#3) |
| QM49 | Caption ink is chosen once per chunk, not per frame. A chunk that starts on a light card (dark ink) and runs on after a cut to a dark card keeps its dark ink, so only the coloured key words stay visible. | 1 · r26 (19.0–20.6 s: "it fell below its IPO price, / to $73.85." starts on the white Reuters receipt; on the dark $73.85 chart only red "below" and "$73.85." show) | Pick the caption ink per frame from the mean luma under the caption band (y 1340–1480), or split the chunk at every cut, or put a plate under every caption. Never let a chunk span a light→dark cut in dark ink. | 10 fps strip of the caption band across every cut where the luma flips (K10 jump >80): every word in the SRT chunk must be visible. | 8 |
| QM46 | The caption band runs through a tall prop. A phone, form or card that crosses y ≈1340–1480 puts the caption on its UI or ruled rows, where it reads as part of the prop (a form entry, a chat bubble, the text field). | 1 reel, 3 props · r24 (founder file 18.6–26 s: "Noah Shinn," on the "Co-wrote:" row; phone 28–33.6 s: "pays bills" over a chat bubble, captions in the "Text message" bar; diagram 49 s: "you buy." under the tape) | For every prop, check its bottom edge at peak zoom. If it passes y 1330, either hide the caption for that window (the prop's tapes usually carry the words) or move the prop up. A caption never sits on a prop's text without a dark plate. | K3 sheet: in any frame where a prop's bounding box contains y 1420, the caption is hidden or plated. | No |

### Safe zones
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM12 | Text above y 270, under IG's top bar. | 7 · R1 ("×1,000" tally after tilt and stamp overshoot: 3 rounds), R2 (4 labels at 216–241 px), R3 (3 labels at 246–252), R4 (237–266), R5 (labels to 224 px; "?" stamp to 197), NP03 (4 lines, the hook included, at 255–265), AL02 (top tab touches 270) | Key text tops at ≥300 px at rest, and ≥275 px at peak overshoot. Include world scale, camera push, rotation and stamp scale in the sum. | K3 top strips at 10 fps: no glyph above the red line in any frame. | No |
| QM13 | Text in the bottom 20% or under the right-hand button rail. | 7 · r23 (every caption at y 1580–1620; lower third to 0.85 W; "?" at 0.9 W), AL01 (end card to y 1265), R5 (108 px four-line captions to 1339), SM04 (chip to 1290; "A 440" under the rail), CN02 (subtitles to 1445), CN03 (tags at y 1560), r13 (burned-in super at 78%) | Caption baseline at y 1400–1440. Nothing key below 1536, or right of x 918 below y 1100. Lower thirds anchored left and ending by x 880. Caption chunks of at most 2 lines. | K3 bottom and rail strips at 10 fps. | Yes (#1) |
| QM33 | Content is packed into the top half, with a big empty band below it. | 5 · SM01 (y 1260–1920 flat navy), SM03 (lower 45% bare), SM05 (content only in y 300–1050), SM04 (empty bands of 400–500 px), r21b QC1 (y 1300–1920 bare paper; subject at 45% width vs the ref's 65–70%) | The hero object fills 65–80% of the width in y 250–1500. Ambient motion with no text, at ≤25% opacity, may fill y 1300–1700. | K3 sheet: the hero fills ≥60% of the width. K4 run on `crop=iw:600:0:900` flags empty middle bands. | No |

### Pacing and holds
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM3 | A blank or near-empty frame, a placeholder, or an "image didn't load" look. | 12 · R2 (6 blinks; 3 hero images missing), R3 (7 blinks of 0.3–0.5 s), R5 (12 blank-paper flashes), r23 (blank notebook 23.9–26 s; empty white card; corkboard), r20 (empty frame 22–24 and 44–47 s), r19 (number cards on blank paper; a 6.6 s "paper valley": 3 rounds), r21b (empty middle 21–23.5 s; faded cards left hanging; v7 empty pill), SM01 (empty hatched box; ghost "source" text), SM05 (one line and a "?"; blank CTA Polaroid), CN02 (empty frame), TS01 (empty paper 17.1–18 s), SM04 (lone seed) | The incoming scene starts ≥0.3 s before the outgoing one leaves. No card, frame or Polaroid is ever empty, unless glass, a sheen and a push make it deliberate. Every beat has a hero element. | K4 at 10 fps (a 1 s sheet misses these). K11 at every cut. | Part (#5) |
| QM6 | A hold runs too long, or the pace is far below the reference. | 9 · r19 (median 1.3 s vs the ref's 0.71; 3.6–4 s holds: 4 rounds), r20 (the same orb box in 55–65% of frames: 3 rounds), r21b (a 6 s dark card; 2.68 s and 2.33 s holds), r23 v1 (11–14 s runs with no hard cut; 23 cuts vs 40), R4 (shirt static 9.5–15 s; AI card 8 s), NP03 (7.5 s on one image), CN02 (5.4 s static), CN03 (static 0–5.6 s), r13 plan (line-level anchors only) | No shot or card holds over 2.5 s without a cut, punch-in or card swap. Something lands every ≤0.7 s (K1 rule). Cut count within 20% of the ref. Slow breaths only where the plan marks them. | K5 holds over 2.5 s, cut count, freezedetect. | Yes (#4) |
| QM10 | A ghost crossfade or double exposure. | 8 · NP03 (muddy dress over the bench: 2 rounds), R2 (text over a fading folio), R3 v3 ("feel." over the fading switch), R5 v3 (eye pops in over the chart), SM04 (fork drops through the counter; 3 messy transitions), SM05 R2 (two 0.2 s ghosts; stray stroke), CN02 (0.6 s semi-transparent label), r20 (title ghosts double) | Hard-cut on the beat, or dip through paper or black for 4 frames. Crossfades ≤0.15 s and never with text on both sides. Give transitions a cause (3–5 kinds per reel). | K11: no frame shows two text layers or two images at mid opacity. | No |

### Visuals and AI look
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM5 | The picture doesn't show what the voice says. | 10 · r19 (donkey-man on "forgotten"; rhino on "scale" and "heartfelt"; no people on "next generation": 4 rounds), r20 (readable text on "gibberish"; punchline quote never on screen), R3 (form says "Falling in love" while the voice says "Making a friend"), R5 (arrival card under "dry cleaner"), CN02 (Pantheon for "your lives"; Degas crop loses the painting; dates read as past lives), CN03 (stroke bolt hidden; ink blot reads as damage; no picture for "hiding"), TS01 (map shows Goa, not Kalyan), r21b (10-K without the $14.4B; clock on "exclusivity window"), SM05 (hippocampus reads as a snail), SM01 (empty magazine at the payoff) | In the shot list, map every stressed word to a picture that shows it literally. A proof shot must show the number. Check that each subject sits inside the visible 9:16 crop. | Grab the frame at each stressed word's K6 time and build a word-plus-frame sheet. A cold reader ticks every pair. | No |
| QM26 | The same image or template over and over. | 5 + 2 decks · r19 (School of Athens ×3, Bible page ×4), r20 (orb in a box in 55–65% of frames), r21b v6 (~50% white frames; 50 s of the same cream paper), CN02 (frame plus label template ×10), r13 plan (one stock clip looped 10×). Decks: ai-bookshelf, SM09 | An image appears at most twice (a reprise at the end is fine). One look covers ≤40% of runtime. White frames ≤30% of runtime and never back to back. A new prop or camera move every beat. | K15 usage count. K10 white share. | No |
| QM28 | A code imitation looks cheap: a filter, a flat vector, a PowerPoint-style beam, moiré. | 5 · r19 (halftone "woodcuts" read as photocopies; flat yellow frame), r13 (gradient beam, procedural torn paper, looped faces), r20 (flat HUD vs the ref's warm 3D props), SM04 (keyboard turns into a moiré barcode; dividers through the title), SM03 (thin low-contrast line art) | Real textures beat procedural ones: paper scans, CC0 torn edges, real photos and footage. Line art ≥5 px. No displacement filters on fine detail. Follow FAST-LANE's cinematic look. | K3 sheet at 360 px: anything that reads as a filter, a vector or a glitch gets swapped. | Part (cinematic-look section) |
| QM29 | The picture is too dark or muddy. | 5 · SM05 (mean luma 39/255 for 49 s), r19 (Sistine payoff underexposed: 2 rounds), TS01 (sea shot 60% black), CN02 (dark Degas), r21b v6 (vignette made white pages look grey and dirty) | Mean luma ≥55, and no section under 45 for more than 3 s. Vignette ≤0.15 on white pages. Grade the payoff image the brightest. | K10. | No |
| QM30 | Render bugs: missing assets, world edges on screen, scan borders, clipped SVG, a param name that's silently wrong. | 5 + 1 deck · R2 (`../../` paths dropped all 3 hero images and the textures), R4 (SVG clipped the thought bubbles), CN02 (wall ends on screen; scan border and red pin; 35 px black band on frame 0), SM01 (hatched placeholder in the reveal), r13 (r11 gen.py passes `amount` but the vignette reads `strength`, so it was silently off). Deck: SM09 (photo seams ×2) | The build fails on a missing asset. The camera never travels past the world or image edge. Pre-crop scan borders. Fix known template bugs before copying a gen.py. | K14 missing-asset loop. attention_check (black frames). K3 sheet for edges and borders. | Part (#5) |
| QM41 | Clips carry third-party burn-ins, or crops are soft upscales. | 2 · r21b (Windsurf clip's burned-in subtitle and lower third; an ad on the CNBC page), r13 (a 16:9 crop to 9:16 upscales 1.78–2× and reads as a repost) | Use clean segments only, and crop out ads and subtitles. Source at 1440p+ for any 9:16 crop of 16:9, then pre-crop and unsharp. | K3 sheet. ffprobe: source height ≥1440 for any cropped 16:9 clip. | No |
| QM48 | Our verdict or opinion laid over a real person talking, so a cold viewer reads it as their quote. | 1 · r25 (p21 "Your smartest first investor isn't a VC…" over Karp mid-speech, 65–68 s) | Verdict, "my read" and opinion lines go on a card, a neutral image or an object (seal, building), never on a named person's talking face; if the face must stay, tag it "MY READ". | Sheet frames under the verdict cue: a face with moving mouth = fail | 8 |

### Cards and charts
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM24 | A number on screen disagrees with the voice, lands late, or a header goes stale. | 5 · r23 v2 (header "+$11B ADDED" while the line climbs to $15B), r20 (58.8% lands after "almost 60%"; a late label), r21b QC1 (the payoff "0" arrives 2 s after "Zero"), R5 ("AGE 15" stamp on "counter"), TS01 ("1884" beside "sailed 1883") | Anchor every number cue to its spoken word (`wk(line, index)`). Update headers when the value changes. | For each number in lines.json: its K6 time vs its cue time in timeline.json, within ±0.2 s. | Yes (#6) |
| QM40 | A chart or diagram draws data that isn't real. | 2 + 3 decks · SM05 (cinema-order strip ends on B&W, contradicting "they meet at the end"), r23 (valuation chart skips the $6B round). Decks: SM08 (60 dots per camp vs the real 67/28/35; made-up bar slope), SM02 (lineage lines from the wrong dot), SM07 (bars show 200→100 vs "a third reshot") | Generate chart geometry from the FACTCHECK numbers; never hand-type heights. Tag schematic charts "illustration" or "sketch, not data". | Read the chart's data array beside FACTCHECK.md. Count the marks on one frame. | No |

### Sound and music
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM25 | The music bed is at the wrong level: inaudible, flat, or masking the voice. | 5 · r19 (20–25 dB under; the strings swell can't be heard: flagged in 4 rounds, still open), r21b (music −30 LUFS, 17 LU under, no ducking: 2 rounds), CN02 (31–33 dB under at the hook, then only 13 dB at 19–22 s), CN03 (voice only 10–13 dB over the bed on 6 lines; hook 23 dB under), AL02 (~14–16 LU). reelkit enforces only the ≥18 dB floor. | Bed 18–22 dB under the voice on every line. Compress the track's own dynamics before the gain stage. Write the planned swells and drops into the cue sheet with times. | K9 per-cue table: no MASKING, and no LOW BED outside planned drops. | No |
| QM27 | Unplanned dead air, digital silence, or a dead tail. | 5 · SM04 (0.77 s after "He co-wrote the film"), SM05 (1.3 s digital silence in the guess pause; 2.46 s silent end), SM01 (0.85 s after the reveal), TS01 (2.9 s near-silent end card), CN03 (4 s after the last line) | Room tone or bed under every pause, and ticks under guess pauses. End ≤1 s after the payoff word (D3), with bed to the last frame. | K8, plus the tail from K6. | No |
| QM37 | An SFX hit or riser masks a word, or fills a planned silence. | 3 · r21b (v6 whoosh masks "Big tech"; v7 BOOM masks "Report it first"; riser fills the "goodwill" silence), CN03 (hit and swell mask "He still wasn't satisfied"), SM05 (✓ stamp 4 dB under "didn't.") | Hits land 1 frame after the picture and after the word, ≥12 dB under the voice. No SFX in the 0.3 s before a key word. Risers start after a planned drop, not inside it. | K6 on the stem vs the mix: a word clean on the stem but wrong in the mix is masked. | Part (#3) |
| QM42 | Something happens on screen with no sound. | 2 · CN02 (lights go out, no click), CN03 (fire on screen, no crackle) | Every visible physical event in the shot list gets an SFX cue, rotating 2–3 takes. | Shot list vs SFX cue list. | Part ("SFX on the reveals") |

### Caption and CTA
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM11 | The on-screen CTA is late, small or unanswerable, or a dead hold follows it. | 8 · SM03 (only lucid dreamers can answer; counts to ten in 3.4 s), SM04 (comment box arrives 3 s late), SM05 (written CTA after the voice; blank Polaroid), SM01 (2.6 s static tail), TS01 (the Follow "press" fires before the button exists), CN03 (CTA fully visible for only 1.8 s), r19 (COMMENT bar small, sitting on the track lights), CN02 v1 (bare wordmark end card) | Anyone can answer the CTA question. It is on screen from its first spoken word and held ≥2.5 s. The reel ends ≤1 s after the last word, then loops. | CTA start in K6 vs its first frame in K3. Duration minus last word end ≤1.2 s. | No |
| QM18 | Post-caption hygiene: too many hashtags, a false disclosure, sources that spoil the answer, no keyword title, stale notes. | 6 + 2 decks · CN02 (6 hashtags), R5 (sources line gives away the Guess Who answer), SM05 (disclosure "BMJ title shown" was false), CN03 (first line lacks the keywords; 2 CTAs), R1 (no keyword title, cover or attribution), AL01/AL02 (no YouTube title). Decks: SM07, SM08 (stale version header and experiment note) | CAPTION.md: keyword first line, ≤5 hashtags, ≤2,200 characters. Every disclosure is true for this render (AI voice, AI art, filters, credits). Sources mustn't spoil the reveal. Only the paste-able part sits above a "Notes" line. | K14 hashtag and character counts. Check each disclosure line against what is actually on screen. | Part (#9, length only) |
| QM23 | Two CTAs, no reason to follow, or a "next" promise that isn't on the calendar. | 5 + ~10 decks · R4 (voice says "Follow", card says "Send this"), CN03 (send and comment), AL02 (question and send), AL01/AL02 (end cards promise lists that don't exist), R1 (no send CTA). Decks: mac-1, mac-2, batch3, SM09 (no Follow), SM07 (opaque series name). LESSONS: story reels get 0.8–1.3 follows per 1k views vs 9.3 on teach reels | One CTA per reel. Story reels carry a series tag plus "follow for part 2" or a named next post that is really scheduled. | `grep -ciE "follow\|send\|comment\|save" lines.json`: one primary. Check the next promise against the schedule. | No |

### Export, spec and posting
| ID | Mistake | Found | Prevention rule | Quick check | FL |
|---|---|---|---|---|---|
| QM34 | True peak above the rubric. Measured, never failed, because the targets disagree. | 5 · r20 (−1.1 dBTP), r23 (−1.2 / −1.3), r21b (−1.3 / −1.4), r19 (−1.4), CN02 v2 (−1.5) vs the rubric's ≤ −1.5 (video-scoring.md). reelkit's gate allows ≤ −1.0. | Set the limiter to −1.5 dBTP and keep integrated loudness at −14 LUFS. Every reel checked so far already passed resolution, size and LUFS, so keep FAST-LANE #9 for those. | K1. | Part (#9, LUFS only) |
| QM39 | Posting prep: a draft with no time set, or the same advice and CTA within 2 weeks. | 3 + decks · NP01 and NP03 (vidIQ drafts with no time), AL01 (same protocol and CTA as the Case File 01 carousel) | Check post_list and the schedule before slotting: 1 post a day at 12:30Z in our lane, plus the cloud lane. Leave 10–14 days between posts with the same advice or CTA. | Review post_list and the schedule. | No |

---

## Overlap with FAST-LANE.md's preflight

**Already covered (7):**

| ID | FAST-LANE check |
|---|---|
| QM6 holds | #4 |
| QM13 bottom/rail | #1 |
| QM14 contrast | #8 |
| QM15 frame 0 | #9 |
| QM19 re-hook | #4 |
| QM24 numbers match the voice | #6 |
| QM35 clipped onsets | #3, #7 |

**Partly covered (13).** What FAST-LANE is missing for each:

| ID | Missing |
|---|---|
| QM1 | Absolutes and opinion lines; #10 checks only that numbers are sourced. |
| QM3 | 10 fps scan; a 1 s sheet misses 0.3–0.5 s blinks and half-empty frames. |
| QM4 | Label-on-label, chip-on-number and title-on-edge collisions; #2 checks only same-word captions. |
| QM7 | Name respelling and a large-v3 check model in reelkit (it defaults to small). |
| QM9 | On-screen labels, image captions and licences. |
| QM18 | Hashtags, disclosure truth and spoilers. |
| QM28 | A reject-if-it-reads-as-a-filter check. |
| QM30 | Missing-asset and world-edge checks. |
| QM32 | Caption-vs-take diff and doc refresh. |
| QM34 | True peak. |
| QM37 | Stem-vs-mix whisper diff. |
| QM38 | Lint at measured pace. |
| QM42 | SFX on every visible event. |

**Not covered at all (23).** These are the checks FAST-LANE is missing:
- **Text and layout:** QM2 (text and receipt size), QM12 (top zone, y 270), QM22 (text cut at edges), QM33 (top-heavy layout), QM10 (ghost crossfades).
- **Facts:** QM8 (verbatim quotes, no spliced receipts), QM16 (stale or mis-sourced claims, re-check on post day), QM40 (charts drawn from real data).
- **Picture:** QM5 (picture matches word), QM26 (repetition and white share), QM29 (brightness), QM41 (burn-ins and upscales).
- **Hook and story:** QM17 (hook repeats or spoils), QM20 (motion and anchor in the first seconds), QM36 (cover at grid and thumbnail size), QM31 (ambiguous words), QM43 (verdict and loop).
- **Sound and voice:** QM25 (bed 18–22 dB on every line), QM27 (dead air and tail), QM21 (delivery and human listen).
- **CTA and posting:** QM11 (CTA timing and answerability), QM23 (one CTA and a real next promise), QM39 (posting prep).

---

## Paste into the bottom of PREFLIGHT.md

```
## QC-MISTAKES preflight (run on the 540p draft; re-run K1, K2, K6 and K9 on the final)
Reel: ______   Date: ______   Builder: ______
- [ ] pass [ ] fail · QM15 Frame 0 = finished cover; qc_f0 and qc_f09 show all the text (K2)
- [ ] pass [ ] fail · QM20 Something moves from frame 0; contradiction said by ~2.5 s; subject named (K2, K6)
- [ ] pass [ ] fail · QM17 Cover/hook state the gap, not the answer; no line repeats the hook before the payoff
- [ ] pass [ ] fail · QM36 Cover reads at 120 px and in the 3:4 grid crop (qc_thumb, qc_grid)
- [ ] pass [ ] fail · QM19 Re-hook ≤25 s apart, no stat run >6 s without "but/why/then", answer in the last third
- [ ] pass [ ] fail · QM31 Every double-meaning word or jargon term has its picture on screen while said
- [ ] pass [ ] fail · QM43 Last line is a verdict; cut to the cover for the loop
- [ ] pass [ ] fail · QM38 Duration within the cap at measured pace (K1)
- [ ] pass [ ] fail · QM1  Every absolute and press figure has a FACTCHECK row or hedge ("reported", "my read") (K13)
- [ ] pass [ ] fail · QM8  Every quote is verbatim in FACTCHECK; no spliced receipt; cuts marked […] (K13)
- [ ] pass [ ] fail · QM9  Every on-screen label, chip, image caption and pinned-comment line is in FACTCHECK; CC BY credits in CAPTION.md (K14)
- [ ] pass [ ] fail · QM16 Dated claims re-checked today; chips name the page shown (K13)
- [ ] pass [ ] fail · QM40 Chart geometry comes from FACTCHECK numbers, or is tagged "illustration"
- [ ] pass [ ] fail · QM24 Each on-screen number lands within ±0.2 s of its spoken word; headers update (K6)
- [ ] pass [ ] fail · QM7  Whisper large-v3, no prompt: every name heard, no word p<0.6 unexplained (K6)
- [ ] pass [ ] fail · QM35 No hard onset; ≥80 ms pre-roll; ≥0.3 s before question cards (K7)
- [ ] pass [ ] fail · QM21 No line >3.4 w/s or 20% off the median pace/pitch; a human listened on a phone speaker
- [ ] pass [ ] fail · QM32 Captions match the final take word for word; lines.json and SCRIPT.md updated (K6 vs SRT)
- [ ] pass [ ] fail · QM2  Rendered text ≥28 px, chips ≥40, captions ≥54; receipts readable at 360 px (K12)
- [ ] pass [ ] fail · QM4  No text over text; caption hidden where a card/tape says the same words (reelkit check, K3, K11)
- [ ] pass [ ] fail · QM14 No thin or light text on a light or busy background; karaoke words ≥50% (K3, K10)
- [ ] pass [ ] fail · QM22 No text within 60 px of the left/right edge or cut mid-word (K3)
- [ ] pass [ ] fail · QM12 No glyph above y 270 in any frame, at peak overshoot too (K3 top strips, 10 fps)
- [ ] pass [ ] fail · QM13 Caption baseline y 1400–1440; nothing key below 1536 or right of x 918 (K3 bottom and rail strips)
- [ ] pass [ ] fail · QM33 Hero fills ≥60% of the width in y 250–1500; no dead half-frame (K3)
- [ ] pass [ ] fail · QM3  No blank, empty or placeholder frame at 10 fps (K4, K11)
- [ ] pass [ ] fail · QM6  No hold >2.5 s; cut count within 20% of the ref (K5)
- [ ] pass [ ] fail · QM10 No ghost crossfade or double exposure at any cut (K11)
- [ ] pass [ ] fail · QM5  Word-plus-frame sheet: every stressed word shows its picture; proof shots show the number
- [ ] pass [ ] fail · QM26 No asset used >2 times; white frames ≤30% and never back to back (K15, K10)
- [ ] pass [ ] fail · QM28 Nothing reads as a filter, flat vector, moiré or glitch at 360 px (K3)
- [ ] pass [ ] fail · QM29 Mean luma ≥55; no section <45 for more than 3 s (K10)
- [ ] pass [ ] fail · QM30 No missing asset, world edge, scan border or black band (K14, attention_check)
- [ ] pass [ ] fail · QM41 No burned-in subtitles, ads or soft upscales in clips
- [ ] pass [ ] fail · QM25 Bed 18–22 dB under the voice on every cue, except planned drops (K9)
- [ ] pass [ ] fail · QM27 No unplanned silence ≥0.4 s at −45 dB; tail ≤1.2 s after the last word (K8)
- [ ] pass [ ] fail · QM37 No word clean on the stem but wrong in the mix; no SFX in the 0.3 s before a key word (K6 ×2)
- [ ] pass [ ] fail · QM42 Every visible physical event has an SFX cue
- [ ] pass [ ] fail · QM11 CTA answerable by anyone, on screen from its first word, held ≥2.5 s
- [ ] pass [ ] fail · QM23 Exactly one CTA; the "next"/follow promise is on the calendar
- [ ] pass [ ] fail · QM18 CAPTION.md: keyword first line, ≤5 hashtags, ≤2,200 chars, disclosures true, no spoiler (K14)
- [ ] pass [ ] fail · QM34 1080x1920, ≤90 MB, −14 ±1 LUFS, true peak ≤ −1.5 dBTP (K1)
- [ ] pass [ ] fail · QM39 post_list checked; ≤1 post/day in our lane; no same advice/CTA within 14 days
- [ ] pass [ ] fail · QM44 Every "via" chip has the verbatim sentence with that number in SOURCES.md
- [ ] pass [ ] fail · QM45 Pre-roll is the take's own audio, not zero padding; K7 shows no HARD ONSET
- [ ] pass [ ] fail · QM46 No caption inside a prop (phone, form, card) crossing y 1340–1480; hide it or plate it
- [ ] pass [ ] fail · QM47 Every "AS OF" date = the source's data date (last close), and the cover keeps the voice's hedges ("~", "about")
- [ ] pass [ ] fail · QM48 No verdict or opinion line over a real person's talking face
- [ ] pass [ ] fail · QM49 Caption ink follows the frame: no dark-ink words left on a dark card after a light→dark cut (10 fps caption strip)
- [ ] pass [ ] fail · QM50 Every "made / became / turned into" claim: the status was NOT already true before the event (first-true date in SOURCES)
- [ ] pass [ ] fail · QM51 Prices: closes by default; any intraday high/low is voiced "as low/high as" and tagged on every card built on it
- [ ] pass [ ] fail · QM52 A contrast verdict about a named person includes their own stated answer from the same source; neutral turn words; no mocking picture
```

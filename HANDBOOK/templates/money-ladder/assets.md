# money-ladder — assets per beat

r15 sources with URLs/timestamps: `reels/r15-ref-DgSLDcQO5Gj/assets/SOURCE.tsv` (16 footage, 33 stock, 16 photos, 2 cut-outs).

| beat | what to get | size / length | where r15 got it |
|---|---|---|---|
| `pic` founder | the founder on camera: podcasts, stage talks, interviews (MCU, gesturing) | 720p–1080p, 8 s each, 4–6 clips | YouTube podcasts (20VC, Silicon Valley Girl, Deconstructed VC, SaaStr), yt-dlp sections |
| `pic` credentials | event footage for each credential (contest floor, scoreboard, product in use) | 720p, 5–8 s | official event channels (ICPC World Finals), product demo videos |
| `pic` context | stock for places and moods (glitch screens, city, servers, office) | 720p, 6 s+ | Mixkit/Pexels via `tools/media_fetch.py` |
| `money` | ONE real US $100 bill photo (`money_photo`) | ≥ 1600 px | Wikimedia Commons / public-domain US currency images |
| `logo_card` | logos of acquirer/investors (PNG, transparent or white bg) | ≥ 600 px wide | press kits, Wikimedia Commons |
| `card` | nothing (typed white idea cards) | — | — |
| twist `pic` | a photo of the twist moment (official photo) | ≥ 1080 px tall | government / press photo |
| cover `split` | the same bill photo + founder cut-out (`assets/cut/<name>/inst1.png`) | cut-out ≥ 1000 px tall | `tools/cutout` on a clean founder frame |

Reject list: stand-in people, non-US banknotes under "$", AI-looking stock (Coverr AI). Keep the official footage in
this private folder only.

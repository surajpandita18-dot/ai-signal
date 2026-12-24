# fastvid: a long video in ~15 min, a Short in ~4 (Suraj, 15 Dec 2026)

Why: the Remotion/clone pipeline took 7 h per long video. Suraj: "15 min mein long video, shorts 4 min mein; meri voice zaroori nahi, jo achhi available hai usse banao; structure change karo".

## One command
```
~/Pojects/Thinksafari/tools/fastvid/fastvid <video-dir> [long|short|both]
```
(path: `~/Pojects/Thinksafari/tools/fastvid/fastvid`). Voice and visual fetch run in parallel, then ffmpeg renders.
Outputs in `<video-dir>/out/`: `long.mp4` (16:9) + `long.en.srt`, `short.mp4` (9:16, burned captions), sheets. `CREDITS.tsv` lists every picture/clip and licence (paste the CC BY / BY-SA credits into the description).

## The only file you write: `script.json`
```json
{ "title": "...", "voice": "am_michael", "speed": 1.08,
  "music": "<path to an Epidemic library mp3>",
  "short_title": "WHAT IF IT NEVER RAINED AGAIN?",
  "short": ["h1","h2","h3","y10","tw1"],          // beat ids that make the Short (hook -> twist), ~55 s
  "beats": [
    {"id": "h1", "say": "one or two sentences", "v": ["mixkit:rain", "commons:cracked soil", "nasa:earth from space"]},
    {"id": "d1", "chip": "DAY 1", "say": "...", "v": [...]}     // chip = timeline card (big for 1.7 s, then a corner tag)
  ] }
```
- `v` = picture queries, `provider:term` (providers below). Give 2–3 queries per beat; the builder changes picture every ~4 s and avoids repeats.
- Voice: Kokoro-82M `am_michael`, ~3 words/s (Suraj's 14 Dec voice rules). Label: "Voiceover: AI voice (Kokoro, open source)".

## Picture providers (all free for a monetised video, none needs an account or key)
| prefix | source | licence kept | notes (tested 15 Dec, 3 = PER_Q max) |
|---|---|---|---|
| `mixkit:` | Mixkit stock video | Mixkit free licence | 720p; term is a slug (`forest-fire`). fire 3, gold 3 |
| `nasa:` | NASA Image Library | PD | drought 3, gold 3 |
| `commons:` | Wikimedia Commons | PD / CC0 / CC BY / BY-SA (credited) | standard 1920/1280 px thumbs only. Today: 429 "robot policy" block → skipped, fallback used |
| `met:` | The Met Open Access | CC0 | v1.1 search. Greek vase 3, gold coin 3 |
| `cma:` | Cleveland Museum of Art | CC0 (`cc0=1`) | 3400 px prints. gold 3, Midas 3, ship storm 3 (`mf.cma_search` works too; 0 only when no CC0 match, e.g. "alchemy") |
| `rijks:` | Rijksmuseum (keyless Linked-Art API) | Public Domain / CC0 | 1920 px IIIF. windmill 3, gold 3, shipwreck 3 |
| `wellcome:` / `wel:` | Wellcome Collection | PDM / CC0 / CC BY only | medicine, science, history. cholera 3, anatomy liver 3, alchemy 3 |
| `ia:` | Internet Archive images | public-domain mark only | slow (50–100 s/query, IA's IIIF). gold rush 3, map of Egypt 3, drought 3 |
| `ov:` | Openverse | CC0 / PDM only | gold rush 3; often ~1024 px |
| `aic:` | Art Institute of Chicago | public-domain works (CC0) | IIIF serves 843 px max → soft at 1080p, last in the fallback chain. gold 3, Pandora 3, lighthouse 3 |
| `smk:` | SMK National Gallery of Denmark | public domain | search works, but its image server timed out all day 15 Dec → skipped automatically |

**Fallback**: an art/archive query (`commons met cma rijks smk wellcome ia ov aic`) that returns nothing is retried with the same term on the others in this order: commons → met → cma → rijks → smk → wellcome → ia → ov → aic. The index entry gets `"via": "cma (fallback for commons:...)"` so you can see it on the asset sheet. Turn off with `FASTVID_FALLBACK=0`.

**Polite client** (all requests go through `fetch.py:http()`): honest User-Agent `ThinkSafari-fastvid/1.0 (educational video tool; python-urllib)` (no names/emails, no browser impersonation — Mixkit works with it too), one request at a time per host with a small gap (Wikimedia 1 s; big-file CDNs mixkit/NASA/CMA allow 3–6 downloads), host-wide back-off on 429/503 (Retry-After honoured) and one retry on 403, JSON answers cached 3 days in `~/.cache/fastvid/http`. A host that refuses 5 times in a row, times out twice, or answers with a bot challenge is **skipped for the rest of the run** (printed as `! host: ... -> skipping`) and the fallback chain takes over. Pictures under 900 px wide are dropped (AIC: 800).

Not added:
- **Library of Congress** (`loc.gov/?fo=json`) and **AIC without its courtesy header**: Cloudflare bot challenge ("Just a moment…") → blocked; we don't get around blocks. (AIC works because its docs ask for an `AIC-User-Agent` header, which we send honestly.)
- **USFWS** digital library: Akamai "Access Denied". **NOAA Photo Library**, **NPS NPGallery**: no simple keyless JSON API (NPS API needs a key).

### Needs Suraj's OK to create an account (free API key) — not created
| source | why it would help |
|---|---|
| **Pexels** | 1080p/4K stock video + photos (Mixkit is 720p) |
| **Pixabay** | 1080p/4K stock video + photos |
| **Smithsonian Open Access** (api.data.gov key) | 4.5 M CC0 images; the shared DEMO_KEY is 30 req/h — too low |
| **Europeana** | 50 M+ European museum/archive items, filter by PD/CC0 |
| **Flickr** (Commons) | "no known copyright restrictions" archive photos |
| Wikimedia contact | Wikimedia's robot policy wants a contact URL/e-mail in the User-Agent. Set `FASTVID_UA_CONTACT=<url>` once Suraj picks one (e.g. the channel URL) — likely ends today's 429 block |

## Measured (w01 "What if it never rained again", 15 Dec)
| step | time |
|---|---|
| script (agent) | ~4 min |
| voice, 28 beats / 4.8 min audio | 59 s |
| fetch, 75 queries | 4 m 46 s on the first run (Wikimedia 429s + serial downloads) → fixed: parallel downloads, Wikimedia 2 threads, standard 1920 px thumbs |
| render long (70 shots) | 65 s |
| render Short | 12 s |
| **blank page → both videos** | **9 m 42 s** including 3 bug fixes |

## Speed audit (15 Dec evening, MacBook Air M3 16 GB)
Test bed: m02-pandora long (27 beats, 86 shots, 6 min 4 s; 49 stills, median 3000 px wide) and x01-gold (59 queries).
The Air throttles under sustained load, so every A/B was run back to back (old, new, new, old).

| step | before | after | what changed |
|---|---|---|---|
| render long, cool Mac | 82.5 s (434 s CPU) | **64.0 s (147 s CPU)** | stills: decode + scale once, then `loop` the frame (was `-loop 1`: re-decode + re-scale a 3000–4000 px JPEG every frame). One still shot 6.1 s → 0.6 s |
| render long, hot Mac | 283–285 s (≈890 s CPU) | **164–182 s (≈500 s CPU)** | same change; matters most when the Air is throttled |
| render output | — | **identical**: decoded frames of all 86 long + 38 Short shots match old renders (framemd5) | timestamps forced to exact 1/30 s so overlay timing is unchanged |
| render workers | 6 | 6 (default) | `FASTVID_JOBS=8` gave 164 s vs 182 s once; not worth the RAM on 16 GB |
| voice (Kokoro CPU, 4 threads) | 25–31 s per 165 s audio | unchanged | tested: MPS 60 s (2.4× slower), 8 threads 44 s, 2 workers × 2–4 threads 43–47 s wall = no gain. Voice stays CPU, 1 process, am_michael 1.08 |
| fetch x01-gold (mixkit+nasa), cold | 44 s (browser UA, unthrottled) | 64 s | polite per-host queue; NASA API 4 at a time; runs in parallel with voice (~60–80 s for 7 min) so it costs ~0 |
| fetch, art-heavy scripts | 120–995 s (m01/m02/w01 logs: Wikimedia 429 storms, Met 403s, retries) | 143 s for 69 mixed queries incl. 2 dead hosts, 0 empty beats | hosts that refuse are skipped after a few tries and the fallback chain fills the beat |

Expected end to end for a 6–8 min long + Short: voice ‖ fetch 1–2.5 min, render long 1–3 min, Short 0.3–1 min → **~3–7 min machine time** after the script is written.

## Known limits / next
- Mixkit is 720p (upscaled). Pexels/Pixabay (1080p/4K) need a free API key = an account; ask Suraj.
- Homebrew ffmpeg has no drawtext: text is drawn with Pillow PNGs and overlaid.
- Picture-to-line match is by query, not by meaning; glance at `out/long-sheet.jpg` (or `build.py <dir> assets`) before upload — fallback pictures especially.
- Long videos want 8–12 min: write ~1,500–2,000 words (≈ 9–11 min at 3 w/s).

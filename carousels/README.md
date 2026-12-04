# @thinksafari carousels
Standing rule (Suraj): every post gets its own design language that fits its topic. Never reuse one post's look for an unrelated topic. Series (e.g. Case File) keep a shared skeleton but change palette and props per episode.
Each folder: slides (PNG), optional cover MP4 / reel MP4, build script, NOTES.md (design language, fact gate, caption, first comment, music).
Tracker: the "Carousels" sheet in the carousel bank artifact.

Standing rule (Suraj, Dec 2026): use real photos wherever possible. They land better than drawings. Only use photos with a free licence (e.g. Wikimedia Commons CC BY / CC BY-SA / public domain) and credit each one on the slide. When no licensed photo exists, use a drawn illustration and label it as one. Keep experimenting with new design languages (the Erdős chalkboard is the benchmark).

Music: Suraj has an Epidemic Sound subscription. Epidemic tracks go into the Reel versions (baked into the MP4). For a photo-only carousel, Instagram music has to come from Instagram's in-app library. Column K of the bank holds the Epidemic search brief for each carousel.

Standing rule (Suraj, Dec 2026): every carousel ends with a closing slide: Save / Share / Follow @thinksafari plus one witty line that makes people smile (tied to the topic, never cringe, never begging). Keep improving on the last two designs (Erdős chalkboard, code-editor bookshelf).
Reference account Suraj likes: natan_mohart. Patterns that work there: dense one-slide infographics, report breakdowns (WEF) with real charts, free-resource lists with QR codes, and "mental model" slides (title · 2-line idea · illustration · Purpose · Question · Example).

Attention loop (Suraj, Dec 2026): before any carousel is shown to Suraj, run the `attention-agent` (carousels/agents/attention-agent.md; copy it into .claude/agents/ to use it as a subagent) on the rendered slides. It simulates three viewers and scores Stop / Swipe / Save / Share / Follow, a drop-off curve and a ship gate. Fix until it says SHIP. 48 hours after posting, compare its prediction with Instagram Insights and log the misses here, so the agent gets sharper.

Feedback loop (Suraj, Dec 2026): the attention loop runs on every carousel, always, before Suraj sees it and again before posting. Whatever Suraj catches that the loop missed goes into `carousels/FEEDBACK.md` as a check, before the next task. The attention-agent runs every check in that file.

Photo sources (Suraj, Dec 2026):
- Unsplash + Pexels for AI and tech stories
- Wikimedia Commons for history and people
- NASA Image Library for science and space
- Unsplash for psychology
- Openverse as a catch-all

Search for the actual person, event or object, never generic stock. Check every licence and credit it on the slide. General web images only when the licence allows reuse (CC, public domain, or a press kit that permits editorial use); otherwise use a labelled illustration. The cloud environment `thinksafari-carousels` allows these hosts.

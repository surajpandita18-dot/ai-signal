# Moving the automation to another Claude account (Suraj, 13 Dec 2026)

Everything the scheduled tasks need is in this repo. The only things that live outside it are the task settings themselves (prompt, schedule, connectors) and the cloud environment. This folder recreates both.

## The safe order (to avoid posting twice)
1. In the NEW account: do steps A–D below.
2. Tell the OLD account's session "pause all old tasks". Claude turns them off there. Turn them off before the first new run fires.
3. Watch the first run of each new task. Every task first checks vidIQ for an existing post in its slot and skips if one is there, but don't rely on that alone.

## A. Connect (new account, claude.ai → Settings → Connectors)
- **GitHub**: the same GitHub user (surajpandita18-dot). Install the Claude GitHub App on `surajpandita18-dot/ai-signal`.
- **vidIQ**: log in with the SAME vidIQ account. The Instagram account id `29363811309927443` belongs to that vidIQ account; with a different vidIQ login the id changes. If so, run `vidiq_social_account_list` and replace the id in every task prompt.
- **Figma**, **Canva**: illustrations for the story reels.
- **Metricool**: brand 8455003 (LinkedIn is connected; connect Instagram too for free reel analytics).
- **Google Drive**: LinkedIn PDFs and carousel folders.

## B. Cloud environment
Create one environment named `thinksafari-reels`, personal, for repo `surajpandita18-dot/ai-signal`.
- Network: Limited. Allow package managers: on. Allow MCP servers: on.
- Allowed hosts (paste the list):
```
www.instagram.com
instagram.com
scontent.cdninstagram.com
scontent-ord5-2.cdninstagram.com
scontent-iad3-1.cdninstagram.com
scontent-iad3-2.cdninstagram.com
scontent-iad6-1.cdninstagram.com
huggingface.co
cdn-lfs.huggingface.co
cdn-lfs.hf.co
cdn-lfs-us-1.hf.co
cas-bridge.xethub.hf.co
cas-server.xethub.hf.co
us.aws.cdn.hf.co
us.gcp.cdn.hf.co
mcp.vidiq.com
commons.wikimedia.org
upload.wikimedia.org
arxiv.org
mixkit.co
assets.mixkit.co
www.youtube.com
youtube.com
m.youtube.com
youtubei.googleapis.com
i.ytimg.com
media.canva.com
export-download.canva.com
api.openverse.org
live.staticflickr.com
www.figma.com
```
- No secrets and no environment variables are needed. Voice is local (Chatterbox), and fonts and SFX come from npm or GitHub.
- Easiest route: open a new Claude Code session in the new account on this repo and say "read ops/migrate/README.md and set up the environment and all scheduled tasks". Claude creates the environment and the tasks for you, and you approve each one.

## C. Scheduled tasks (one file each in `tasks/`)
| File | Task | Schedule (IST) | Connectors |
|---|---|---|---|
| 01 | AI story reel | 14:51 Mon–Sat (posts next day 13:00; Thu 21:00) | vidIQ, Figma, Canva |
| 02 | Life story reel | 14:43 every day except Wed (posts next day 21:00) | vidIQ, Figma, Canva |
| 03 | Weekly AI explainer | Tue 14:22 (posts Thu) | vidIQ |
| 04 | Weekly AI briefing | Sun 14:37 (posts Mon 09:00) | vidIQ |
| 05 | Reel director (taste + Monday council) | 18:37 daily | vidIQ, Metricool |
| 06 | LinkedIn post | 17:37 Sun–Thu (posts 11:00 next weekday) | Metricool, Google Drive |
| 07 | Last 7 days in AI carousel | Sat 00:07 (posts 08:00) | vidIQ, Google Drive |
| 08 | Last 7 days in AI Reel | Sat 19:13 | vidIQ |
| 09 | First numbers review (one time) | Mon 28 Dec 11:00 | vidIQ, Metricool |

Each file has the schedule line, the connectors and the exact prompt to paste. Use the `thinksafari-reels` environment for all of them, with push notifications on.

**Not moved:** "ASTER weekly repo update". It uses a separate private repo (ai-pm-hub) with confidential EY data. Move it only if you want it there too; its prompt is in the old account.

## D. Spend
- vidIQ credits: the reel tasks use only free vidIQ tools (upload, schedule, list). The director spends at most 10 credits on Mondays, and only when Metricool isn't connected. Credits reset monthly (the next reset is 26 Dec).
- Claude usage: the two daily story tasks are the heaviest (about 1 reel each per day). To save usage, pause task 02 (life) on some days or turn 01 into Mon/Wed/Fri only. The calendar adapts.

## Where the knowledge lives (nothing is in the old account)
- `reels/growth/taste.md`: the playbook every task follows.
- `reels/growth/retention.md`, `design-lessons.md`, `findings-*.md`, `experiments.md`, `log.md`, `insights/`
- `reels/story-reels/` (README, topics.md with the calendar) and `reels/drafts/` (approved scripts)
- `reels/weekly-explainer/`, `reels/weekly-briefing/`, `reels/director/`
- LinkedIn: branch `claude/magical-maxwell-e2w5ib`, folder `thinksafari/`
- Carousels: branch `claude/drive-carousel-cafe-format-lwk89i`, folder `content-studio/`

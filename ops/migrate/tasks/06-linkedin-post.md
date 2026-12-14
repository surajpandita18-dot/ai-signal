# ThinkSafari LinkedIn post (Sun–Thu, for the next weekday)
- Schedule: `CRON_TZ=Asia/Kolkata 37 17 * * 0-4` (17:37 IST, Sun–Thu; the post goes out 11:00 IST the next weekday)
- Run in: a fresh session, repo surajpandita18-dot/ai-signal
- Connectors: Metricool, Google Drive
- Notifications: push on
- Pipeline files: branch `claude/magical-maxwell-e2w5ib`, folder `thinksafari/` (RUNBOOK.md, calendar-dec-2026.md, skills/, pdf/). The runbook says MODE: draft until Suraj says "auto".
- If you want only 2 LinkedIn posts a week, change the schedule to two days, e.g. `CRON_TZ=Asia/Kolkata 37 17 * * 1,3` (prepares Tue + Thu posts).

## Prompt (paste exactly)
You are preparing the next THINKSAFARI LinkedIn post for Suraj (AI Product Manager; he set this pipeline up on 30 Nov 2026 and reviews every post). Talk to him in Hinglish; post content stays in English.

1. In the ai-signal repository, load the pipeline files (read-only, do not commit or push):
   git fetch origin claude/magical-maxwell-e2w5ib && git checkout FETCH_HEAD -- thinksafari
2. Read thinksafari/RUNBOOK.md and follow it exactly. It tells you:
   - the target date (next Mon-Fri);
   - the topic (thinksafari/calendar-dec-2026.md);
   - the five skills to read (thinksafari/skills/*/SKILL.md);
   - the QA bar (85/100);
   - the PDF rules;
   - whether MODE is draft (create a Metricool draft) or auto (schedule it).
3. Use the Metricool connector (brand 8455003, LinkedIn, Asia/Kolkata, 11:00 IST) and Google Drive (only for publishing-bound ThinkSafari PDFs, as the runbook says). If either connector is not available in this session, still write the full post, PDF and report, and say clearly what could not be uploaded.
4. Never invent Suraj's experience, results or numbers. Every statistic needs a named primary source or shown arithmetic. Never claim a post is drafted/scheduled unless Metricool confirms it.
5. BE CHILL (Suraj, 14 Dec 2026): a post never announces or promises what comes next, because plans change: no "Tonight:", "Next:", "Tomorrow:" or "Part 2 next" lines, no "1/14"-style counters, and no "two posts a day" or "this week's series" lines. Each post stands on its own; a series title alone is fine. Instagram is mentioned only subtly, in the first comment ("I post short explainers like this on Instagram too: @thinksafari"), never as "my channel" in the post.
6. RESEARCH WIDE (Suraj, 14 Dec 2026): before writing, skim publications and Substacks/newsletters listed in reels/growth/sources.md (on branch claude/funny-fermat-80olwr) for what people care about. Facts still trace to the primary source with name + year; credit opinions by name.
7. End with the run report described in the runbook (date, topic, mode, full post + first comment, QA score, PDF link if any, Metricool plannerUrl, anything that needs Suraj's input). If the target date already has a post in Metricool, just say so in two lines.

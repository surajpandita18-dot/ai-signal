# THINKSAFARI daily post runbook

This folder drives the ThinkSafari LinkedIn pipeline. A scheduled task runs it Sunday to Thursday at 17:37 IST and prepares the **next weekday's** post (Mon–Fri, 11:00 IST).

## Mode
```
MODE: draft
```
- `draft` (first week, until Suraj approves): the post goes into Metricool as a **draft** for the next weekday 11:00 IST. Suraj reviews and publishes it himself.
- `auto` (only after Suraj explicitly says so): the post is **scheduled** for 11:00 IST.
Only change this line when Suraj asks in a conversation. Never switch to auto on your own.

## Inputs
- `calendar-dec-2026.md`: topic, pillar, format and PDF flag per date. After December, continue with the "Parked for January" list, then ask Suraj for a new calendar.
- `skills/*/SKILL.md`: read all five before writing. Order: ts-research-analyst → ts-technical-explainer / ts-ai-problem-solver → ts-linkedin-writer → ts-pdf-designer (only if the PDF column has a name).
- `posts/`: earlier posts. Do not repeat an angle from the last 4.
- `skills/ts-pdf-designer/references/visual-identity.md` + `pdf/` renderer for PDFs.

## Steps for each run
1. Work out the target date: the next Mon–Fri date after today (IST). Look it up in the calendar. If Metricool already has a post for that date (getScheduledPosts, brand 8455003, Asia/Kolkata), stop and report "already prepared".
2. Research with primary sources (ts-research-analyst). Every number traced to a source, or shown as derived arithmetic.
3. Write the post + first comment (sources) following ts-linkedin-writer. 1,300–2,800 characters. No invented first-person experience; topics marked "needs Suraj's input" get a clearly marked `[SURAJ: add one true line about …]` placeholder and the run report says so.
4. QA score /100. Below 85: revise. Report the score table.
5. If the calendar row has a PDF: build it with `pdf/render-pdf.js` (cd pdf && npm i && node render-pdf.js <html> out <name>), require "no overflow", look at every page PNG, fix, re-render. Upload the PDF to Google Drive and share it "Anyone with the link" as reader (Suraj approved this on 30 Nov 2026 for ThinkSafari PDFs that will be published). Use the Drive view URL as Metricool media with linkedinData.documentTitle.
6. Create the Metricool post: brand 8455003, provider linkedin, publicationDate <target date>T11:00:00 Asia/Kolkata, firstCommentText = sources, `draft: true` when MODE is draft, `draft: false` when MODE is auto. Confirm with getScheduledPosts.
7. Final message (this is what Suraj receives on his phone), in Hinglish:
   - Target date + topic + mode (draft / scheduled)
   - The full post text and first comment
   - QA score
   - PDF: yes/no (Drive link)
   - Metricool plannerUrl
   - Anything that needs his input
Never claim a post is scheduled or published unless Metricool confirms it.

## Known facts
- LinkedIn connected in Metricool brand 8455003 (timezone Asia/Kolkata).
- Metricool best-time data (Nov 2026): 11:00 IST peaks Tue–Fri.
- ThinkSafari Instagram: https://www.instagram.com/thinksafari/

# ThinkSafari LinkedIn — December 2026 writing brief (for the agent team)

You are writing finished, publish-ready LinkedIn posts for Suraj Pandita's ThinkSafari brand
("THINKSAFARI — Beyond the AI Hype"). Audience: AI PMs, engineers, founders who already know the basics.
Suraj = AI Product Manager who understands the engineering underneath (voice AI, enterprise/document AI).
These posts will be AUTO-SCHEDULED without another human edit, so they must be final.

## Read first (in this folder: /Users/surajpandita/Documents/projects/ai_signal-linkedin/thinksafari)
- skills/ts-research-analyst/SKILL.md, skills/ts-technical-explainer/SKILL.md, skills/ts-ai-problem-solver/SKILL.md,
  skills/ts-linkedin-writer/SKILL.md (rules + QA gate), skills/ts-pdf-designer/SKILL.md (only if your topic has a PDF)
- skills/ts-humanizer/SKILL.md if it exists yet (anti-AI-slop checklist). If not, apply the rules below.
- posts/2026-12-01_*.md, posts/2026-12-02_*.md, posts/2026-12-03_*.md = the quality bar, voice and FILE FORMAT to copy.
- calendar-dec-2026.md = topic angles.

## Bar
- Deep, second-level, specific. Not "what is X" but why X breaks / costs / changes a decision. Real configs, real numbers,
  real repo paths. If a reader who builds this for a living could learn nothing, rewrite.
- Every number: named primary source + year, or derived arithmetic shown. At least 2 primary sources per core claim.
  Use WebSearch / WebFetch (or the web-fetch agent) to verify; read the actual repo code/docs for repo topics
  (gh api repos/OWNER/REPO/contents/PATH or raw.githubusercontent.com). Never cite a number you did not trace.
- NO invented first-person experience. Never "In my work at…", "we shipped…", "I've seen…". No placeholders like [SURAJ: …]
  (nobody will fill them). Opinions are fine when stated as reasoning ("My read: …").
- 1,500–2,800 characters for the POST body (hard limit 3,000). Short paragraphs. Few bullets. Mobile-readable.
- No links in the body. Sources go in FIRST COMMENT (plain URLs, no https:// needed, ≤ 1,200 chars).
- 0–3 hashtags at the end. At most one functional emoji (👇 only when there is a PDF).
- End with one discussion question a practitioner can answer with substance.
- Hook = first 2 lines (before "see more"): a concrete symptom, number or contrarian claim. Under ~200 characters.

## Anti-slop (hard rules)
- NO em dashes (—) or en dashes used as dashes anywhere. Use commas, colons, full stops, brackets.
- Banned words: delve, tapestry, testament, pivotal, landscape, realm, unlock, unleash, seamless, robust, leverage (verb),
  game-changer, revolutionary, cutting-edge, harness, navigate (figurative), elevate, crucial, vital, "in today's…",
  "Here's the thing", "Let's dive in", "It's not X, it's Y" constructions, "The best part?", "And honestly?".
- No rule-of-three padding, no rhetorical-question chains, no "Imagine…" openers, no sycophantic sign-offs, no hype.
- Vary sentence length. Plain verbs. Specific nouns.

## Output (one file per post)
posts/<YYYY-MM-DD>_<slug>.md with sections exactly:
  # <Mon D (Day)> · 11:00 IST · <Pillar> · <Format>
  ## POST            (final text, exactly as it will be published)
  ## FIRST COMMENT   (sources)
  ## QA (score /100) (table per ts-linkedin-writer; must be ≥ 88 after your own revision; be a harsh grader)
  ## PDF SPEC        (only if the topic has a PDF: slide-by-slide content for a 1080×1350 LinkedIn document carousel,
                      7–10 slides: for each slide a mono kicker, headline ≤ 10 words, body ≤ 45 words, and any diagram
                      or table described precisely (boxes, arrows, labels, numbers). Last slide = sources. The post should
                      reference the PDF with one line + 👇. Also give documentTitle ≤ 60 chars.)
Also write briefs/<YYYY-MM-DD>_<slug>.md (research brief, ts-research-analyst template) per post.
Do not edit anyone else's files. Do not commit or push.

## Final report to the lead (≤ 200 words)
Per post: file path, character count of POST, QA score, PDF yes/no, any claim you could not verify (and what you did).

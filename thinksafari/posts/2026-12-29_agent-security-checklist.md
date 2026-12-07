# Dec 29 (Tue) · 11:00 IST · AI in Production · Checklist + PDF

## POST

Three AI agents leaked private data in 2025, and nobody stole a password.

Each attacker wrote text the agent would later read.

A GitHub issue. Invariant Labs (May 2025) planted instructions in a public repo's issue. A user asked Claude Desktop, connected to GitHub's MCP server, to review open issues. The agent read the user's private repos and published their contents in a public pull request.

A support ticket. General Analysis (July 2025) hid instructions in a ticket. A developer's Cursor agent, using Supabase's service_role key (it bypasses row-level security), read the integration_tokens table and posted it into the ticket thread.

An email. EchoLeak (CVE-2025-32711, rated 9.3 by Microsoft): one crafted email made Microsoft 365 Copilot leak data through an auto-loaded image URL. No click. It got past Microsoft's own injection classifier.

Invariant said the GitHub server code had no bug. The flaw was the combination.

Simon Willison named that combination in 2025, the lethal trifecta: private data, untrusted content, and a way to send data out. An agent with all three in one session can be turned against its user.

Unlike an agent picking the wrong tool by mistake, this one picks exactly the tool the attacker wanted.

Why not filter? "The Attacker Moves Second" (Nasr et al., 2025) ran adaptive attacks against 12 published defences with above 90% success on most. Most had reported near-zero. As Willison notes, in web security 95% blocked is a failing grade.

The controls that hold up restrict what the agent can do:

1. Map the trifecta per session. Meta's "Agents Rule of Two" (Oct 2025): at most two of untrusted input, sensitive data, and outbound action. Need all three? A human approves.

2. Scope credentials to the task: read-only, one project, one repo. Supabase's MCP server now has read-only and single-project modes.

3. Close silent channels: no auto-loading images or links in model output. Put fetch tools behind an egress allow-list.

4. Confirm side effects with the real arguments shown: recipient, target repo, SQL. Invariant notes many users click "Always Allow", which removes the check.

5. Keep untrusted text away from the planner. In CaMeL (Google DeepMind, 2025), one model plans from the user's request alone, a second reads untrusted data with no tools, and every value carries its origin. Price: 77% of AgentDojo tasks solved with provable security vs 84% undefended.

6. Keep injection classifiers as alarms, never as the gate.

In OWASP's 2025 LLM Top 10, this is LLM01 (prompt injection) plus LLM06 (excessive agency).

The 9-slide checklist, with controls for each leg 👇

Which leg is hardest to remove in your product: the private data, the untrusted input, or the outbound channel?

#AISecurity #AIAgents #PromptInjection

## FIRST COMMENT

Sources:
• Willison, "The lethal trifecta for AI agents" (Jun 2025): simonwillison.net/2025/Jun/16/the-lethal-trifecta
• Invariant Labs, GitHub MCP exploit (May 2025): invariantlabs.ai/blog/mcp-github-vulnerability
• General Analysis, Supabase MCP (Jul 2025): generalanalysis.com/blog/supabase-mcp-blog
• EchoLeak, CVE-2025-32711 (Microsoft CVSS 9.3): nvd.nist.gov/vuln/detail/CVE-2025-32711 and Reddy & Gujral: arxiv.org/abs/2509.10540
• Nasr et al., "The Attacker Moves Second" (2025): arxiv.org/abs/2510.09023
• Meta, "Agents Rule of Two" (Oct 2025): ai.meta.com/blog/practical-ai-agent-security
• Debenedetti et al., CaMeL (2025): arxiv.org/abs/2503.18813
• OWASP Top 10 for LLM Applications 2025: genai.owasp.org/llm-top-10

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | All three incidents traced to the original disclosures; CVSS attributed to Microsoft (NVD's own score is 7.5); CaMeL numbers from the abstract |
| Depth of insight | 18/20 | Moves from incidents to the shared structure, shows why filters fail with evidence, and prices the strongest defence |
| Practical usefulness | 19/20 | Six controls a team can audit this week; PDF adds per-leg detail |
| Clarity | 13/15 | Three parallel incident paragraphs, then one model, then the list. Long |
| Research quality | 10/10 | Primary disclosures, CVE record, two peer-level papers, OWASP |
| Writing & presentation | 7/10 | Near upper length bound; list-heavy second half |
| **Total** | **91** | Passes (≥88) |

## PDF SPEC

documentTitle: Agent Security Checklist: 6 controls that hold up

Format: 1080×1350 LinkedIn document carousel, 9 slides, ThinkSafari identity (Paper #F5F2EA, Ink #17191C, Forest #243B35, Lime accent only on Forest/Ink). Kicker in JetBrains Mono, headline Space Grotesk, body Inter. Footer on every slide: "THINKSAFARI · Beyond the AI Hype" left, "n/9" right.

**Slide 1 · Cover (Forest background)**
- Kicker: `AI IN PRODUCTION · CHECKLIST · DEC 2026`
- Headline: Agent Security Checklist
- Body: Your agent will read text written by an attacker. Six controls that still work when it does, based on 2025's documented incidents and the research behind them.

**Slide 2 · The model**
- Kicker: `01 · THE LETHAL TRIFECTA`
- Headline: Three capabilities. Never all in one session.
- Body: Private data + untrusted content + a way to send data out. With all three, any text the agent reads can redirect it. (Willison, 2025)
- Diagram: three overlapping circles (Venn), Ink outlines on Paper. Left circle "Private data" (examples: inbox, private repos, DB). Right circle "Untrusted content" (issues, tickets, email, web). Bottom circle "Outbound channel" (PR, email send, image URL, HTTP fetch). Centre overlap filled Forest with Lime label "Exfiltration". Each pairwise overlap labelled in Grey: "risky, survivable".

**Slide 3 · Evidence**
- Kicker: `02 · 2025 INCIDENTS`
- Headline: Same shape, three products
- Body: No passwords stolen. Each attacker wrote text the agent later read.
- Table (3 rows × 4 columns, mono for dates): Incident · Untrusted input · Private data · Way out
  - GitHub MCP (Invariant Labs, May 2025) · issue on a public repo · user's private repos · PR on the public repo
  - Supabase MCP (General Analysis, Jul 2025) · support ticket · integration_tokens via service_role · reply in the ticket thread
  - EchoLeak, CVE-2025-32711 (Aim Security, Jun 2025) · one email · M365 Copilot context · auto-loaded image URL

**Slide 4 · Why filters lose**
- Kicker: `03 · DETECTION IS NOT A GATE`
- Headline: The attacker moves second
- Body: Adaptive attacks bypassed 12 published defences with above 90% success on most; most had reported near-zero (Nasr et al., 2025). EchoLeak got past Microsoft's injection classifier. In web security, 95% blocked is a failing grade.
- Visual: a single bar, 0 to 100%, marker at "reported: ~0%" (Grey) and marker at ">90% under adaptive attack" (Ink), labelled "attack success rate, most of 12 defences".

**Slide 5 · Controls 1 and 2**
- Kicker: `04 · REMOVE A LEG`
- Headline: Map the trifecta. Shrink the credentials.
- Body: (1) Per session, allow at most two of: untrusted input, sensitive data, outbound action. All three needs a human approval (Meta, Agents Rule of Two, 2025). (2) Task-scoped tokens: read-only, one project, one repo. Never a service-role key.
- Mini-table: Session type · A untrusted · B sensitive · C outbound · Allowed? Rows: "Summarise public issues" ✓ · no · no · yes; "Triage private repo" no · ✓ · ✓ · yes; "Review public issues with private-repo write" ✓ · ✓ · ✓ · human approval.

**Slide 6 · Control 3**
- Kicker: `05 · CLOSE SILENT CHANNELS`
- Headline: Data leaves through the boring paths
- Body: Do not auto-render images or links from model output. Route fetch tools through an egress allow-list. Strip or proxy URLs that carry query strings built by the model. Log every outbound request with the session ID.
- Diagram: left-to-right flow "Model output → Renderer → Network". Two Ink X markers (no red, per palette) on "markdown image" and "unlisted domain"; Forest tick on "allow-listed domain".

**Slide 7 · Control 4**
- Kicker: `06 · CONFIRMATION THAT WORKS`
- Headline: Show the arguments, not the tool name
- Body: Ask before side effects, and show the recipient, target repo or SQL in full. Tier by risk: reads auto, writes confirm, external sends always confirm. Blanket "Always Allow" removes the check (Invariant notes many users choose it).
- Table: Action tier · Example · Default: Read · list issues · auto; Internal write · create draft · confirm once per session; External send / cross-boundary write · email, public PR · confirm every time with arguments.

**Slide 8 · Control 5 and 6**
- Kicker: `07 · ARCHITECTURE`
- Headline: Keep untrusted text away from the planner
- Body: CaMeL: a privileged model plans from the user's request only; a quarantined model reads untrusted data with no tools; each value carries its origin and policy is checked at every tool call. 77% of AgentDojo tasks with provable security vs 84% undefended. Classifiers stay as alarms.
- Diagram: top-to-bottom. "User request" → "Privileged LLM (plans, no untrusted text)" → "Interpreter + policy check" → "Tools". Side box "Quarantined LLM (reads email/web/tickets, no tools)" feeding values into the interpreter with a tag label "origin: untrusted". Policy check box annotated "untrusted value → outbound tool? block or ask".

**Slide 9 · Sources**
- Kicker: `SOURCES`
- Headline: Read the originals
- Body (mono, small): Willison, The lethal trifecta (2025) · Invariant Labs, GitHub MCP (2025) · General Analysis, Supabase MCP (2025) · CVE-2025-32711; Reddy & Gujral, arXiv 2509.10540 · Nasr et al., arXiv 2510.09023 · Meta, Agents Rule of Two (2025) · Debenedetti et al., CaMeL, arXiv 2503.18813 · OWASP Top 10 for LLM Apps 2025 (LLM01, LLM06)

# AI agent security (least privilege, prompt injection, exfiltration): research brief (2026-12-01, for Dec 29 post + PDF)
Question: Which controls actually stop prompt-injection data theft from AI agents?
Second-level angle: Documented 2025 incidents share one structure (private data + untrusted content + outbound channel). Detection-based defences are bypassed by adaptive attackers, so durable controls remove a capability (credential scope, egress, session composition, planner isolation) and the strongest architecture has a measurable utility cost. Distinct from the Dec 18 post (agent picks the wrong tool by accident): here the agent is steered on purpose.

## Verified facts (fact · value · conditions · source)
- Lethal trifecta = "Access to your private data", "Exposure to untrusted content", "The ability to externally communicate"; guardrails claiming 95% are "very much a failing grade" in web security; MCP "encourages users to mix and match tools from different sources" · Simon Willison, 16 Jun 2025.
- GitHub MCP exploit: malicious issue in public repo; Claude 4 Opus in Claude Desktop with GitHub MCP server; agent pulled private repo data and wrote it to a PR on the public repo; Claude Desktop asks per tool call but many users choose "Always Allow"; "this is not a flaw in the GitHub MCP server code itself"; "a fundamental architectural issue" · Invariant Labs (Milanta, Beurer-Kellner), 26 May 2025.
- Supabase MCP: injected instructions in a support ticket; developer's Cursor assistant with Supabase MCP running as service_role (bypasses RLS) read integration_tokens and inserted results into the ticket thread; mitigations project_ref, read_only=true, features; prompt-injection filter "cannot grant or restrict database permissions" · General Analysis, Jul 2025 (page notes guidance re-reviewed Oct 2026; demo not rerun on current server). Supabase/HN dispute over disclosure process noted.
- EchoLeak: CVE-2025-32711, published 11 Jun 2025, "AI command injection in M365 Copilot allows an unauthorized attacker to disclose information over a network"; Microsoft CNA CVSS 3.1 = 9.3 (AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:L/A:N); NVD's own score 7.5 · NVD API. Reported by Aim Security (Aim Labs) Jan 2025, fixed server-side May 2025. Chain: bypassed Microsoft's XPIA classifier, reference-style markdown to dodge link redaction, auto-fetched images, Teams proxy allowed by CSP · Reddy & Gujral, arXiv 2509.10540 (Sep 2025).
- Adaptive attacks: bypassed 12 recent defences, attack success "above 90% for most"; most defences originally reported near-zero · Nasr, Carlini, et al., "The Attacker Moves Second", arXiv 2510.09023, Oct 2025.
- Agents Rule of Two: agents "must satisfy no more than two" of [A] process untrustworthy inputs, [B] access sensitive systems or private data, [C] change state or communicate externally; if all three are needed without a fresh session, supervision such as human-in-the-loop · Meta AI blog, 31 Oct 2025.
- CaMeL: extracts control and data flow from the trusted query so untrusted data cannot affect program flow; capabilities stop private data leaving via unauthorized flows; 77% of AgentDojo tasks "with provable security" vs 84% undefended · Debenedetti, Shumailov, et al., arXiv 2503.18813 (Mar 2025, v2 Jun 2025).
- Dual LLM pattern: privileged LLM (trusted input, tools) vs quarantined LLM (untrusted content, no tools), controller passes $VAR references; author calls it "pretty bad" UX and not 100% reliable; CaMeL highlights a flaw in it · Willison, 25 Apr 2023 (updated Apr 2025).
- Six design patterns: action-selector, plan-then-execute, LLM map-reduce, dual LLM, code-then-execute, context-minimization; "once an LLM agent has ingested untrusted input, it must be constrained so that it is impossible for that input to trigger any consequential actions" · Beurer-Kellner et al., arXiv 2506.08837, Jun 2025 (via Willison's summary).
- OWASP Top 10 for LLM Applications 2025: LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM07 System Prompt Leakage, LLM08 Vector and Embedding Weaknesses, LLM09 Misinformation, LLM10 Unbounded Consumption · genai.owasp.org/llm-top-10. OWASP also publishes a Top 10 for Agentic Applications 2026 (not used; date not confirmed).

## Derived numbers
- CaMeL utility cost: 84% − 77% = 7 percentage points on AgentDojo.

## How it actually works
Indirect prompt injection: the model cannot reliably distinguish instructions from data in its context, so text inside a fetched issue/ticket/email can redirect tool use. Exfiltration needs an outbound path (write to a public place, send, or a URL the client fetches automatically). Removing any one leg (data, untrusted input, outbound) in a session breaks the chain. CaMeL-style designs remove the planner's exposure to untrusted text and enforce data-flow policy at tool-call time.

## Competing approaches + when each wins
- Prompt-level instructions/classifiers: cheap, catch naive attacks, fail adaptive ones; use as telemetry.
- Credential scoping / read-only: cheap, always applicable; does not stop reads the role can do.
- Egress allow-lists / no auto-render: cheap for most products; breaks features that need open web fetch.
- Human confirmation: works when arguments are shown and fatigue is managed (risk tiers); fails under "Always Allow".
- Dual LLM / CaMeL: strongest guarantees; engineering cost and ~7-point utility loss on AgentDojo.

## Limitations / open disagreements
- Vendor-affiliated researchers (Invariant, General Analysis, Aim) sell security products.
- EchoLeak CVSS differs between Microsoft (9.3) and NVD (7.5); post attributes 9.3 to Microsoft.
- 2026 MCP CVEs exist (e.g. reported Git MCP server and Kong Konnect issues) but were found only via secondary sources; not used.

## What a reader can try or inspect
- List every agent session type and mark A/B/C (Rule of Two table).
- Grep the renderer for markdown image auto-loading.
- Audit which MCP servers run with admin/service credentials.

## Sources (primary first)
- simonwillison.net/2025/Jun/16/the-lethal-trifecta
- invariantlabs.ai/blog/mcp-github-vulnerability
- generalanalysis.com/blog/supabase-mcp-blog
- nvd.nist.gov/vuln/detail/CVE-2025-32711 ; arxiv.org/abs/2509.10540
- arxiv.org/abs/2510.09023
- ai.meta.com/blog/practical-ai-agent-security
- arxiv.org/abs/2503.18813 ; arxiv.org/abs/2506.08837 ; simonwillison.net/2023/Apr/25/dual-llm-pattern
- genai.owasp.org/llm-top-10

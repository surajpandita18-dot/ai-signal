# THINKSAFARI — December 2026 research backlog (v1, editor's cut)

## Editor's notes before the calendar
1. **Daily posting at an 85/100 bar is not sustainable for one person, and it will cost quality.** Recommendation: 5 posts/week (Mon-Fri, 11:00 IST), 2 PDFs/week. That is 22 posts in December, all at full depth, instead of 30 with some thin ones. Weekends: research for the next week.
2. **Your own list breaks your own rule** ("avoid similar posts consecutively", "no basic definitions"). Fixes made:
   - Day 1 *"What happens when you send a prompt to GPT"* is an introductory topic for this audience. **Merged with Day 2** into "Your LLM app takes 8 seconds. Where does the time go?" (prefill vs decode, TTFT/TPOT). That is the strong version of your own example.
   - Day 6 and Day 10 are both RAG debugging. **Merged** into one post + one PDF playbook. The free slot goes to Voice AI.
   - Day 8 and Day 18 are both "95% accuracy is still a failure". **Merged** (Dec 14). Free slot goes to Document Intelligence.
   - Day 13 (hallucination diagnosis) overlapped the RAG playbook. **Reframed** as "designing abstention: an AI that says 'I don't know'".
   - Days 2, 3 and 7 (inference, KV cache, vLLM) were three inference posts in one week. **Spread out** with other topics between them.
3. **Missing: your own edge.** You've worked on voice AI and enterprise/document AI, but there was nothing on either. Added: *Voice AI latency budget* (Dec 9) and *Why document extraction breaks on scanned tables* (Dec 15). These are the posts only you can write credibly. Bring one true observation from your work to each (I won't invent it).
4. **Positioning check:** @thinksafari on Instagram is currently "AI + life + curiosity". LinkedIn ThinkSafari is now "AI engineering for practitioners". That's fine (different platforms, different audiences), but keep the brand line consistent: *THINKSAFARI — Beyond the AI Hype.*

## Calendar (P = pillar · F = format · PDF = has a downloadable asset)

| Date | Day | Topic (second-level angle) | P | F | PDF |
|---|---|---|---|---|---|
| Dec 1 | Tue | **Your LLM app takes 8 seconds. Where does the time go?** Prefill vs decode, TTFT/TPOT, why bandwidth not FLOPs bounds generation | Under the Hood | Deep dive | – |
| Dec 2 | Wed | **Your RAG retrieves the right document and still answers wrong. Which stage broke?** Stage-by-stage diagnosis | AI in Production | Playbook | **RAG Debugging Playbook** |
| Dec 3 | Thu | **The 1 GB you didn't budget for: KV cache memory, worked out from a real config** | Under the Hood | Worked example | – |
| Dec 4 | Fri | Build vs buy: should you host your own LLM? Cost per successful task, not cost per token | AI PM | Decision framework | – |
| Dec 7 | Mon | Quantization: what INT4 actually costs you, and what to measure before shipping it | Under the Hood | Deep dive | – |
| Dec 8 | Tue | How to build an eval set for an enterprise LLM feature (golden set, LLM-as-judge, regression) | AI in Production | Step-by-step | **Eval Starter Kit** |
| Dec 9 | Wed | **Voice AI latency budget: why 800 ms feels broken** (ASR → LLM → TTS, streaming, turn-taking) | AI in Production | Engineering breakdown | – |
| Dec 10 | Thu | Inside vLLM: PagedAttention and continuous batching, and what they change for your infra bill | Research | Repo breakdown | – |
| Dec 11 | Fri | How to write acceptance criteria for an AI feature | AI PM | Template | – |
| Dec 14 | Mon | **95% accuracy, still a product failure** (field-level and severity-weighted metrics) | AI PM | Opinion + evidence | – |
| Dec 15 | Tue | **Why document extraction breaks on scanned tables** (OCR, layout, table structure, validation) | AI in Production | Engineering breakdown | **Doc Intelligence Field Guide** |
| Dec 16 | Wed | LLM observability: what to actually trace in production | AI in Production | Checklist | – |
| Dec 17 | Thu | MoE: why it's cheap per token but expensive to serve | Under the Hood | Deep dive | – |
| Dec 18 | Fri | Your agent keeps calling the wrong tool. Debugging tool schemas, routing and state | AI in Production | Playbook | – |
| Dec 21 | Mon | Designing abstention: an AI that says "I don't know" on purpose | AI PM | Framework | – |
| Dec 22 | Tue | Human-in-the-loop: confidence thresholds, risk-based review, override loops | AI PM | Framework | **HITL Design Checklist** |
| Dec 23 | Wed | Context engineering: why prompt engineering alone stops working | Bigger Picture | Essay | – |
| Dec 24 | Thu | Multi-agent systems: when adding agents makes it worse | Bigger Picture | Opinion + evidence | – |
| Dec 28 | Mon | MCP through a real architecture (clients, servers, tools, security) | Under the Hood | Architecture walkthrough | – |
| Dec 29 | Tue | AI agent security: least privilege, prompt injection, exfiltration | AI in Production | Checklist | **Agent Security Checklist** |
| Dec 30 | Wed | The POC-to-production checklist for enterprise AI | AI PM | Checklist | – |
| Dec 31 | Thu | What an AI PM should actually understand about engineering in 2027 | Bigger Picture | Capability framework | – |

Parked for January (good topics, no room): DSPy breakdown, open vs proprietary deployment framework, research-agent self-verification, AI incident playbook, model selection scorecard, metrics that matter, slow-app diagnosis.

Dec 25-26 skipped on purpose (holiday reach is low; quality over streak).

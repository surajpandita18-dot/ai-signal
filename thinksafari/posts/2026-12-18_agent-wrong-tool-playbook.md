# Dec 18 (Fri) · 11:00 IST · AI in Production · Playbook

## POST

On Anthropic's internal MCP evaluations, Opus 4 picked the right tool 49% of the time from a large tool library. Loading tools on demand raised it to 74%.

Same model. Different context.

When an agent calls the wrong tool, the first suspect should be what the model was shown. Here is the order I would debug it in.

1. Log the decision, not just the outcome. For each failure, record the tools offered, the tool chosen, the arguments, and the tool you expected. Count the pairs. If search_orders and get_order_status keep getting swapped, fix that pair first.

2. Fix names and descriptions. Anthropic reports wrong tool selection and incorrect parameters as the most common failures, especially with similar names like notification-send-user vs notification-send-channel. Say in each description when not to use the tool and which sibling to use instead. OpenAI's guide adds the "intern test": could a person use the tool correctly from its description alone?

3. Constrain parameters. Enums instead of free strings, strict schemas, no booleans that can contradict each other. Anthropic found that adding tool use examples raised accuracy from 72% to 90% on complex parameter handling (internal testing).

4. Cut the tool list. OpenAI suggests fewer than 20 tools at the start of a turn, and calls it a soft limit. In Anthropic's example, 58 tools from five MCP servers cost about 55K tokens before the user typed anything. RAG-MCP (Gan and Sun, 2025) retrieved only relevant tools per query and lifted selection accuracy from 13.6% to 43.1% in their setup. Route first, then expose a small set.

5. Make state explicit. Many "wrong tool" bugs are right tools at the wrong moment, like a refund before the order is found. Offer only the tools valid in the current state (OpenAI's allowed_tools does this per request) instead of hoping a prompt rule holds.

6. Turn errors into instructions. "Invalid input" teaches nothing. "order_id looks like ORD-12345; you passed an email. Call find_order_by_email first." fixes the next call. Anthropic's tool-writing guide recommends this over opaque codes.

7. Build a tool-choice eval. Each case: user input, current state, expected tool (or "no tool"), and the key arguments. Track selection accuracy, argument match, correct abstention, and calls per task. Keep a held-out set. Don't outsource this to public leaderboards: Epoch AI's Sept 2026 audit of BFCL found defects in 24 of 50 sampled items.

My read: a bigger model helps (Opus 4.5 scored 79.5% on the same eval), but tool search still lifted it to 88.1%. Fix the context whichever model you run.

When your agent picks the wrong tool, what fixed it most often: rewriting descriptions, cutting the tool list, or changing how state is passed?

#AIAgents #AIEngineering #LLMOps

## FIRST COMMENT

Sources:
• Anthropic, "Introducing advanced tool use" (Nov 2025): 49%→74% (Opus 4), 79.5%→88.1% (Opus 4.5), 58 tools ≈ 55K tokens, 72%→90% with tool use examples: anthropic.com/engineering/advanced-tool-use
• Anthropic, "Writing effective tools for agents" (Sep 2025): anthropic.com/engineering/writing-tools-for-agents
• OpenAI function calling guide (fewer than 20 functions, intern test, allowed tools): developers.openai.com/api/docs/guides/function-calling
• Gan & Sun, "RAG-MCP" (2025): arxiv.org/abs/2505.03275
• Paramanayakam et al., "Less is More", DATE 2025: arxiv.org/abs/2411.15399
• Epoch AI, BFCL benchmark review (Sep 2026): epoch.ai/benchmarks/berkeley-function-calling-leaderboard/review
• Patil et al., BFCL, ICML 2025: proceedings.mlr.press/v267/patil25a.html

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | All numbers traced; vendor figures labelled internal; RAG-MCP numbers scoped to "their setup" |
| Depth of insight | 18/20 | Confusion-pair diagnosis, state-gated tool lists and the leaderboard-reliability caveat go past the usual "write better descriptions" advice |
| Practical usefulness | 19/20 | Seven ordered steps, a concrete error-message rewrite, and an eval case schema |
| Clarity | 14/15 | Numbered steps, one idea each |
| Research quality | 9/10 | Two vendors' primary docs + two papers + independent audit; vendor evals not independently reproduced |
| Writing & presentation | 7/10 | Near the length ceiling; "the order I would debug it in" is opinion, not experience |
| **Total** | **90** | Passes (≥88) |

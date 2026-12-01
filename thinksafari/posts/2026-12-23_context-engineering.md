# Dec 23 (Wed) · 11:00 IST · Bigger Picture · Essay

## POST

Your agent was sharp at turn 5 and sloppy by turn 50.

Same model, same system prompt. What changed is everything else in the context window.

By turn 50, the system prompt is a few thousand tokens sitting next to tool definitions, retrieved documents, memory, old tool results and the agent's own notes. Prompt engineering tunes the first item. Context engineering decides what the rest should be at every step. Anthropic's 2025 definition is close to that: curating the smallest set of tokens the model needs right now.

Why bother? Because more tokens make models worse, long before the advertised limit.

NoLiMa (Modarressi et al., ICML 2025) tested 13 models that claim 128K+ context. At 32K tokens, 11 of them scored below half of their short-context baseline. GPT-4o fell from 99.3% to 69.7%.

Chroma's "Context Rot" report (2025) tested 18 models. In its LongMemEval experiment, every model tested answered better from a focused ~300-token prompt than from the full ~113K-token history that contained the same answer.

A bigger window raises the ceiling. Filling it is still a bad idea.

Production agents use four moves to keep the window small:

1. Retrieve on demand. Keep references (file paths, query IDs, URLs) and load content with a tool only when needed. Claude Code loads its CLAUDE.md up front and greps for everything else.

2. Compact. Summarise old history, keep decisions and open bugs, drop raw tool output. Anthropic reported that clearing stale tool results cut token use by 84% in a 100-turn web-search eval (their internal benchmark).

3. Write notes outside the window. Manus has its agent rewrite a todo.md file, so the current goal always sits at the end of the context.

4. Isolate with sub-agents. A sub-agent burns tens of thousands of tokens exploring and hands back a 1,000 to 2,000 token summary. The price: Anthropic's multi-agent research system used about 15× the tokens of a chat.

One constraint is easy to miss: caching. Manus reports a 100:1 input-to-output ratio, and on Claude Sonnet cached input costs $0.30 per million tokens against $3 uncached. Put a timestamp at the top of your system prompt and every call pays the 10× rate for the whole prefix.

My read: in an agent, the prompt is now the smallest design decision. The bigger ones are what gets loaded, when it leaves, and what survives a summary.

A check for this week: dump the full context of one long session at turns 1, 20 and 50, and label each block by source. Whatever grows fastest is where to start.

When your agent's context fills up, what do you drop first, and how did you confirm the drop didn't cost accuracy?

#AIAgents #ContextEngineering #LLM

## FIRST COMMENT

Sources:
• Anthropic, "Effective context engineering for AI agents" (Sep 2025): anthropic.com/engineering/effective-context-engineering-for-ai-agents
• Modarressi et al., "NoLiMa: Long-Context Evaluation Beyond Literal Matching", ICML 2025: arxiv.org/abs/2502.05167
• Hong, Troynikov, Huber, "Context Rot" (Chroma, Jul 2025): trychroma.com/research/context-rot
• Hsieh et al., "RULER" (NVIDIA, COLM 2024): only half of 17 models held up at 32K: arxiv.org/abs/2404.06654
• Anthropic, context editing + memory tool (Sep 2025), 84% token reduction on an internal 100-turn eval: claude.com/blog/context-management
• Anthropic, "How we built our multi-agent research system" (Jun 2025), ~15× chat tokens: anthropic.com/engineering/multi-agent-research-system
• Yichao Ji, "Context Engineering for AI Agents: Lessons from Building Manus" (Jul 2025): manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus
Derived: $3 ÷ $0.30 = 10× per uncached prefix token.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | Every number traced to the source line; vendor numbers labelled as internal evals. Cache point simplified (cache invalidation depends on exact prefix match, which is the claim made) |
| Depth of insight | 18/20 | Goes past "context matters" to degradation evidence, the four techniques with their costs, and the cache-cost interaction most explainers skip |
| Practical usefulness | 17/20 | Concrete audit for this week; techniques map to things a team can change. No code (essay format) |
| Clarity | 14/15 | One symptom, one definition, evidence, four moves, one constraint |
| Research quality | 9/10 | Two peer-reviewed benchmarks, one independent report, three vendor primary sources |
| Writing & presentation | 8/10 | Numbered list carries a lot; prose elsewhere. Within length |
| **Total** | **89** | Passes (≥88) |

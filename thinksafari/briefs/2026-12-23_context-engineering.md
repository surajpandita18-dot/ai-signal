# Context engineering: research brief (2026-12-01, for Dec 23 post)
Question: Why does prompt engineering alone stop working once an LLM feature becomes an agent?
Second-level angle: In a long-running agent the system prompt is a small, fixed slice of a window dominated by tool output, retrieval and history. Models degrade as that window fills, well before advertised limits, so the design problem becomes deciding what is in the window at each step, and every choice has a token, latency and cache-cost price.

## Verified facts (fact · value · conditions · source)
- Anthropic definition: context engineering = "curating and maintaining the optimal set of tokens (information) during LLM inference"; aims for the smallest set of high-signal tokens · Anthropic Applied AI, "Effective context engineering for AI agents", 29 Sep 2025.
- Same post: "context rot" = recall declines as the window fills; transformer attention creates n² pairwise relationships for n tokens ("attention budget") · same source.
- Same post: Claude Code loads CLAUDE.md up front, uses glob/grep for just-in-time retrieval; compaction keeps architectural decisions, unresolved bugs, implementation details and the five most recently accessed files; sub-agents use "tens of thousands of tokens or more" and return "often 1,000-2,000 tokens" · same source.
- NoLiMa: 13 LLMs claiming ≥128K context; at 32K, 11 fall below 50% of short-context baseline; GPT-4o 99.3% → 69.7% · Modarressi et al., arXiv 2502.05167, ICML 2025.
- RULER: 17 long-context models, 13 tasks; all claim ≥32K; "only half of them can maintain satisfactory performance at the length of 32K" · Hsieh et al. (NVIDIA), arXiv 2404.06654, COLM 2024.
- Context Rot: 18 LLMs (GPT-4.1, Claude 4, Gemini 2.5, Qwen3), not all in every experiment. LongMemEval: 306 prompts; full ≈113k tokens vs focused ≈300 tokens; all models scored higher on focused. Shuffled haystacks beat coherent ones across all 18 models · Hong, Troynikov, Huber, Chroma, 14 Jul 2025.
- Context editing alone: +29% on internal agentic-search eval; with memory tool +39%; context editing cut token consumption 84% in a 100-turn web-search eval · Anthropic/Claude blog "Managing context on the Claude Developer Platform", 29 Sep 2025 (vendor internal evals).
- Multi-agent research system: beat single-agent Opus 4 by 90.2% on internal research eval; agents ≈4× chat tokens, multi-agent ≈15×; token usage explains 80% of variance on BrowseComp · Anthropic, 13 Jun 2025.
- Manus: input:output ≈100:1; Claude Sonnet cached input $0.30/MTok vs $3/MTok uncached; KV-cache hit rate "the single most important metric for a production-stage AI agent"; masks tool logits instead of removing tools; todo.md recitation; keeps errors in context; ~50 tool calls per typical task · Yichao Ji, 18 Jul 2025.

## Derived numbers (formula → result)
- Cache price ratio: $3 ÷ $0.30 = 10× per uncached input token.

## How it actually works
An agent's window per step = system prompt + tool schemas + retrieved docs + memory + message history + tool results + scratchpad. History and tool results grow every turn. Attention over more tokens dilutes signal (context rot), and distractors near the answer raise hallucination (Chroma). Four counter-moves: just-in-time retrieval (references, load via tools), compaction (summarise, clear tool results), external notes (files re-read into context), sub-agents (fresh window, condensed return). Prompt caching rewards a stable prefix, so edits near the top of context cost the uncached rate for everything after.

## Competing approaches + when each wins
- Long-context stuffing: fine for single-shot tasks under ~8-16K where all content is relevant; degrades as length and distractors grow.
- Just-in-time retrieval: wins when the corpus is large and navigable (code, docs); slower, needs good tools.
- Compaction: wins for long sessions; risk of losing a detail that matters later (maximise recall first, then precision, per Anthropic).
- Sub-agents: win on breadth-first research; cost ~15× chat tokens and coordination complexity (cf. Dec 24 multi-agent post).

## Limitations / open disagreements
- Anthropic's 84% / 39% numbers are internal evals by the vendor selling the feature.
- NoLiMa/RULER measure retrieval-style tasks; agentic degradation is less benchmarked.
- Chroma found Claude models' gap on LongMemEval came mostly from abstentions, so "worse" partly means "more cautious".
- Newer models (2026) may have improved; the benchmark papers date from 2024-2025.

## What a reader can try or inspect
- Dump context at turns 1/20/50, label blocks by source, track which grows fastest.
- Check whether anything dynamic (timestamps, reordered tools) sits before the cache breakpoint.
- Track cache hit rate as a first-class metric.

## Sources (primary first)
- anthropic.com/engineering/effective-context-engineering-for-ai-agents
- arxiv.org/abs/2502.05167
- arxiv.org/abs/2404.06654
- trychroma.com/research/context-rot
- claude.com/blog/context-management
- anthropic.com/engineering/multi-agent-research-system
- manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus

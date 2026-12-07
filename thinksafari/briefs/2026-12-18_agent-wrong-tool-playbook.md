# Your agent keeps calling the wrong tool: research brief (2026-12-01)
Question: Why do agents pick the wrong tool, and what is the debugging order?
Second-level angle: Tool selection is mostly a context problem (overlapping names/descriptions, too many tools, state not reflected in the tool list, uninformative errors); measured gains from changing context rival model upgrades; public leaderboards are unreliable proxies, so build a tool-choice eval.

## Verified facts (fact · value · conditions · source)
- Tool Search Tool: Opus 4 49% → 74%, Opus 4.5 79.5% → 88.1% · Anthropic internal MCP evaluations with large tool libraries · Anthropic, "Introducing advanced tool use", 24 Nov 2025
- 58 tools from five MCP servers ≈ 55K tokens before the conversation starts; tool definitions seen at 134K tokens internally before optimisation · same
- Most common failures: wrong tool selection and incorrect parameters, esp. similar names (notification-send-user vs notification-send-channel) · same
- Tool use examples: 72% → 90% on complex parameter handling (internal testing) · same
- Writing tools: namespacing prefix vs suffix effects "vary by LLM"; actionable error messages instead of opaque codes; held-out test sets; track tool calls, tokens, tool errors · Anthropic, "Writing effective tools for agents", 11 Sep 2025
- OpenAI: clear names/descriptions; enums to prevent invalid states; combine functions always called in sequence; "intern test"; "Aim for fewer than 20 functions available at the start of a turn" ("soft suggestion"); strict mode recommended; tool_choice auto/required/forced/allowed tools · OpenAI function calling guide (current)
- RAG-MCP: tool selection accuracy 43.13% vs 13.62% baseline; prompt tokens cut by over 50% · Gan & Sun, arXiv 2505.03275 (May 2025)
- "Selectively reducing the number of tools available to LLMs significantly improves their function-calling performance"; execution time −70%, power −40% · Paramanayakam et al., DATE 2025 (arXiv 2411.15399)
- BFCL (Patil et al., ICML 2025) includes multiple-function and irrelevance (abstain) categories · proceedings.mlr.press/v267/patil25a
- Epoch AI review of BFCL (10 Sep 2026): rated "Flawed"; defects that could affect accuracy in 24 of 50 sampled items (48%) · epoch.ai review page

## Derived numbers
- Tool search gain on Opus 4: +25 points; Opus 4 → 4.5 baseline: +30.5 points; tool search on 4.5: +8.6 points.

## How it actually works
At each step the model chooses among tool definitions in context using names, descriptions and parameter schemas plus conversation state. Overlapping descriptions create confusable pairs; long tool lists consume context and dilute attention; tools invalid in the current state stay selectable unless removed; error strings are the model's only feedback for correcting a bad call.

## Competing approaches + when each wins
- Better descriptions/enums/examples: cheapest, fixes confusable pairs.
- Tool retrieval/routing (tool search, RAG-MCP, router → sub-agent): wins with large tool libraries (> ~20).
- State-gated tool lists (allowed_tools): wins for workflows with ordering constraints.
- Bigger model: helps (Opus 4.5 baseline 79.5%) but does not remove the context effect.
- Do-less option: deterministic code for steps that are always the same.

## Limitations / open disagreements
- Anthropic figures are internal evals, not independently reproduced; RAG-MCP numbers are on their benchmark setup.
- Fewer-than-20 is a soft vendor guideline, not a measured threshold.
- Kept security (least privilege, injection) out: covered by Dec 29 post. Kept generic context engineering out: Dec 23 post.

## What a reader can try or inspect
- Build a confusion matrix (expected vs chosen tool) from logs.
- Eval case schema: {input, state, expected_tool | "none", key_args}; metrics: selection accuracy, argument match, correct abstention, calls per task; held-out split.

## Sources (primary first)
- anthropic.com/engineering/advanced-tool-use · anthropic.com/engineering/writing-tools-for-agents · developers.openai.com/api/docs/guides/function-calling
- arxiv.org/abs/2505.03275 · arxiv.org/abs/2411.15399 · proceedings.mlr.press/v267/patil25a.html · epoch.ai/benchmarks/berkeley-function-calling-leaderboard/review

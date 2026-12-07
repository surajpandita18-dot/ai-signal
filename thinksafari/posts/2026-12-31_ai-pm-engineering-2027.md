# Dec 31 (Thu) · 11:00 IST · Bigger Picture · Capability framework

## POST

Every AI roadmap call sits on top of an engineering number.

Here are seven I'd want an AI PM to ask for in 2027, each with the decision it changes.

1. Latency has two phases.
Time to first token comes from reading the prompt. Time per token after that is bounded by memory bandwidth. Llama 3 8B on one H100 can't beat about 4.8 ms per token for a single user (16 GB of weights ÷ 3.35 TB/s).
Decision: cut answer length and stream before you shop for a smaller model.
Ask: "What are our p95 TTFT and time per token, measured separately?"

2. Cost per successful task.
Cost per attempt ÷ success rate. A $0.02 call that works 50% of the time costs $0.04 per success. A $0.03 call that works 90% of the time costs $0.033.
Decision: model choice and build vs buy. The cheap model can be the expensive one.
Ask: "What does one successful task cost, including retries and human review?"

3. Evals come before features.
A fixed golden set, with named slices for the failures that hurt most.
Decision: whether a model upgrade or prompt change ships.
Ask: "Which production failure did we add to the eval set most recently?"

4. Context is a budget.
NoLiMa (ICML 2025) tested 13 long-context models. At 32K tokens, 11 scored below half their short-context baseline. And every token of context also costs GPU memory, per user.
Decision: context limits, memory features, capacity plans.
Ask: "How does accuracy change between 8K and 64K tokens on our own tasks?"

5. Agents compound errors.
95% per step over 10 steps is 60% end to end (0.95^10). τ-bench (2024) added pass^k: does the agent succeed on every one of k repeats of the same task.
Decision: how many steps run unattended, and where a human checks.
Ask: "What's our pass rate when the same task runs 8 times?"

6. Security is a session design.
An agent that holds private data, reads untrusted content and can send data out can be steered into leaking it. Willison calls it the lethal trifecta; Meta's "Rule of Two" says allow at most two per session.
Decision: which integrations ship together.
Ask: "Does any single session combine all three?"

7. Feedback loops are a data pipeline.
Overrides, edits and "I don't know" answers are labelled data, but only if someone captures them.
Decision: what to log, and which review queue to staff.
Ask: "When a user corrects the AI, where does that correction end up?"

None of this needs you to write kernels. It needs one honest number from the team that builds the system, and the habit of asking before the roadmap is locked.

This list also maps this month's ThinkSafari series, from inference latency on Dec 1 to agent security on Dec 29.

Which engineering number would you add for 2027, and what product decision did it change for your team?

#AIProductManagement #AIEngineering #LLM

## FIRST COMMENT

Sources and the maths:
• Llama 3 8B config (BF16, ~8B params): huggingface.co/NousResearch/Meta-Llama-3-8B/blob/main/config.json
• H100 SXM, 3.35 TB/s: nvidia.com/en-us/data-center/h100
• Modarressi et al., "NoLiMa", ICML 2025: arxiv.org/abs/2502.05167
• Yao et al., "τ-bench" (2024), pass^k: arxiv.org/abs/2406.12045
• Willison, "The lethal trifecta" (2025): simonwillison.net/2025/Jun/16/the-lethal-trifecta
• Meta, "Agents Rule of Two" (2025): ai.meta.com/blog/practical-ai-agent-security
Derived: 16 GB ÷ 3.35 TB/s ≈ 4.8 ms/token (batch 1, theoretical floor). $0.02 ÷ 0.5 = $0.04; $0.03 ÷ 0.9 ≈ $0.033 (assumes retry until success, illustrative prices). 0.95^10 ≈ 0.599 (assumes independent steps).

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | Each number sourced or derived with assumptions stated in the comment; error-compounding assumes independent steps (labelled) |
| Depth of insight | 17/20 | Framework, not a deep dive by design; each item ties a mechanism to a decision and a question |
| Practical usefulness | 19/20 | Seven questions a PM can take into a meeting tomorrow |
| Clarity | 14/15 | Same four-part shape for every item |
| Research quality | 9/10 | Datasheet, config, two papers, two primary security sources |
| Writing & presentation | 7/10 | Repetitive structure is deliberate but list-heavy; near the length bound |
| **Total** | **89** | Passes (≥88) |

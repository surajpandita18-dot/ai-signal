# What an AI PM should understand about engineering in 2027: research brief (2026-12-01, for Dec 31 post)
Question: Which engineering concepts actually change AI product decisions, and what should a PM ask engineers about each?
Second-level angle: The useful skill is knowing which number sits under each roadmap decision (latency phases, cost per success, eval coverage, context degradation, agent reliability, session security, feedback capture) and asking for it before commitments are made. Doubles as the December series wrap-up but must stand alone.

## Verified facts (fact · value · conditions · source)
- Llama 3 8B: ~8B params, BF16 (2 bytes) → ~16 GB weights · config.json (NousResearch mirror of Meta-Llama-3-8B); same fact used in Dec 1 post.
- H100 SXM memory bandwidth 3.35 TB/s · NVIDIA datasheet.
- NoLiMa: 13 models claiming ≥128K; at 32K, 11 below 50% of short-context baseline · Modarressi et al., arXiv 2502.05167, ICML 2025.
- τ-bench: proposes pass^k to evaluate reliability over multiple trials (probability that all k trials of a task succeed); gpt-4o <50% task success, pass^8 <25% in retail (2024 numbers, not quoted in post as current) · Yao et al., arXiv 2406.12045, Jun 2024.
- Lethal trifecta (private data, untrusted content, external communication) · Willison, 16 Jun 2025.
- Agents Rule of Two: no more than two of [A] untrusted inputs, [B] sensitive data/systems, [C] state change/external communication per session · Meta AI, 31 Oct 2025.
- Per-token KV-cache growth (128 KB/token for Llama 3 8B) referenced qualitatively ("every token of context costs GPU memory, per user") · Dec 3 post, Llama 3 config.

## Derived numbers (formula → result)
- Decode floor: 16 GB ÷ 3.35 TB/s ≈ 4.8 ms/token (batch 1, 100% bandwidth, theoretical).
- Cost per success = cost per attempt ÷ success rate (assumes retry until success): $0.02 ÷ 0.5 = $0.04; $0.03 ÷ 0.9 ≈ $0.033. Prices illustrative, labelled as such in the comment.
- Error compounding: 0.95^10 ≈ 0.599 (assumes independent steps; real agent errors are correlated, so this is a rough guide).

## How it actually works (framework)
Seven items, each: mechanism → decision it changes → one question. 1 latency phases (TTFT vs TPOT); 2 cost per successful task; 3 evals as release gate; 4 context as budget (quality degradation + memory); 5 agent error compounding and pass^k; 6 security as session composition; 7 feedback capture as data pipeline.

## Competing approaches + when each wins
- Model-centric PM thinking (pick best benchmark model) vs system-centric (measure task success, latency phases, cost per success on own data). System-centric wins whenever tasks are domain-specific or multi-step.

## Limitations / open disagreements
- Framework is opinion ("seven I'd want"); stated as such.
- τ-bench numbers are from 2024 and are not cited as current performance; only the metric is used.
- Independence assumption in 0.95^10 is a simplification.

## What a reader can try or inspect
- Take the seven questions into the next roadmap review; note which ones nobody can answer.

## Sources (primary first)
- huggingface.co/NousResearch/Meta-Llama-3-8B/blob/main/config.json
- nvidia.com/en-us/data-center/h100
- arxiv.org/abs/2502.05167
- arxiv.org/abs/2406.12045
- simonwillison.net/2025/Jun/16/the-lethal-trifecta
- ai.meta.com/blog/practical-ai-agent-security

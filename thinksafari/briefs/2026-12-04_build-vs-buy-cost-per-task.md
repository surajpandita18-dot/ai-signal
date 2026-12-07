# Build vs buy: self-hosting an LLM · research brief (2026-12-01)

Question: Should a team host its own open model or pay an API?
Second-level angle: Token price is the wrong unit. The decision turns on GPU utilisation, the minimum failover footprint, and cost per successful task (failure handling dominates when success rates differ).

## Verified facts (fact · value · conditions · source)
- Llama 3.1 8B Instruct throughput · 9,392.43 output tok/s, TTFT 615 ms, ITL 10.04 ms · 1× H100 80GB, FP8, TP1, NIM 1.8.0, ISL 1000 / OSL 1000, concurrency 100 · NVIDIA NIM benchmarking docs (docs.nvidia.com/nim/benchmarking/llm/1.0.0/performance.html)
- Llama 3.1 70B Instruct throughput · 3,794.76 tok/s · 4× H100, FP8, TP4, NIM 1.3.0, 1000/1000, concurrency 100 · same page (used in brief only)
- Lambda on-demand · H100 SXM 1× $4.89/GPU-hr; 4× $4.69; 8× $4.59; B200 1× $7.99 · checked 1 Dec 2026 · lambda.com/pricing
- RunPod · H100 SXM Secure $4.39/hr, Community $2.69/hr · checked 1 Dec 2026 · runpod.io/pricing
- Together dedicated · HGX H100 $5.49/GPU-hr · together.ai/pricing
- OpenAI API (standard, per 1M) · gpt-5-nano $0.05 / $0.40; gpt-5-mini $0.25 / $2.00; batch 50% off · developers.openai.com/api/docs/pricing
- Anthropic API (per 1M) · Haiku 5.5 $0.10 / $0.50 (prompts ≤100K); Sonnet 5.5 $2 / $10; batch 50% off; inference_geo "us" 1.1× on 4.6+ models; Claude 4.7+ tokenizer ~30% more tokens for same text · platform.claude.com/docs/en/about-claude/pricing
- Google Gemini 2.5 Flash-Lite $0.10 / $0.40 · aistudio.google.com/docs/pricing (not used in post)
- Together serverless gpt-oss-120B $0.15 / $0.60 · together.ai/pricing (not used in post)

## Derived numbers (formula → result)
- 8B req/hr = 9,392 × 3,600 ÷ 1,000 → 33,813
- 8B $/req at 100% busy = 4.89 ÷ 33,813 → $0.000145 ($0.145 per 1K requests)
- API $/req (1K in, 1K out): nano 0.00005 + 0.0004 → $0.00045; Haiku 5.5 → $0.0006; Sonnet 5.5 → $0.012
- Break-even utilisation vs nano = 0.000145 ÷ 0.00045 → 32%; vs Haiku 5.5 → 24%
- Two GPUs 24/7 = 2 × 4.89 × 730 → $7,139/month; ÷ $0.00045 → 15.9M req/month → 6.0 req/s average (one GPU's benchmark capacity ≈ 9.4 req/s)
- At 50% utilisation, 8B $/req → $0.00029; Sonnet ÷ that → 41× ("40×" in hook)
- Cost per successful task = (c + (1 − s) × h) ÷ s. Illustrative s and h: 8B (0.00029 + 0.15 × 1) ÷ 0.85 → $0.177; Sonnet (0.012 + 0.03 × 1) ÷ 0.97 → $0.043; ratio ≈ 4×
- 70B on 4× H100 (brief only): 18.76 ÷ 13,661 req/hr → $0.00137/req; beats gpt-5-mini only above 61% utilisation, never beats Haiku 5.5 or nano on price

## How it actually works
Self-hosted cost is fixed per GPU-hour; cost per request is that rate divided by requests actually served. Throughput rises with concurrency (batching shares weight reads), so a GPU is cheap per token only when it is full. Real traffic is diurnal and spiky, and production needs redundancy, so average utilisation is well below benchmark concurrency. APIs charge per token with no idle cost. The fair comparison unit is cost per completed task, where failures carry retry and human-handling costs.

## Competing approaches + when each wins
- API: spiky or low volume, open-ended tasks, no infra team, need for frontier quality.
- Self-host: steady high volume; fine-tuned small model matching a big one on a narrow task; hard on-prem / air-gapped requirements.
- Middle options: provider dedicated endpoints, batch APIs (50% off), regional inference (1.1× at Anthropic; Bedrock/Vertex regional endpoints +10%).

## Limitations / open disagreements
- NIM numbers are vendor benchmarks on an older model (Llama 3.1 8B); vLLM or SGLang results on the same GPU will differ.
- Success rates and failure cost in the example are illustrative, not measured.
- Quality is not matched between an 8B and Sonnet 5.5; that is deliberate and handled by the success-rate term.
- Engineering/on-call cost not quantified (no reliable public source for a loaded salary figure).

## What a reader can try or inspect
- Pull your p50/p95 hourly request rate; compute average utilisation against your benchmarked capacity.
- Run the same 200-task eval on candidate models; record success rate and cost to handle a failure.
- Count tokens for your real prompts with each vendor's tokenizer before comparing per-token prices.

## Sources (primary first)
docs.nvidia.com/nim/benchmarking/llm/1.0.0/performance.html · lambda.com/pricing · runpod.io/pricing · developers.openai.com/api/docs/pricing · platform.claude.com/docs/en/about-claude/pricing · together.ai/pricing · aistudio.google.com/docs/pricing

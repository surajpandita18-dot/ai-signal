# Dec 4 (Fri) · 11:00 IST · AI PM · Decision framework

## POST

A self-hosted 8B model can cost 40× less per request than a frontier API.

It can still cost 4× more per finished task.

Here is the comparison worked through with today's prices.

Self-hosting. NVIDIA's published NIM benchmark puts Llama 3.1 8B (FP8) on one H100 at about 9,400 output tokens/s with 100 concurrent users, 1,000 tokens in and 1,000 out. Lambda rents an H100 SXM at $4.89 an hour on demand. That is ~33,800 requests an hour, or $0.00014 per request.

Buying. The same request costs $0.00045 on GPT-5 nano, $0.0006 on Claude Haiku 5.5 and $0.012 on Claude Sonnet 5.5 (list prices, 1 Dec 2026).

So self-hosting wins, but only while the GPU is busy.

Utilisation is the hidden variable. You pay for the GPU every hour, whether 100 users are on it or none. The $0.00014 assumes 100% busy, around the clock. At 32% average utilisation you are at GPT-5 nano's price.

Production also needs at least two GPUs for failover: $7,140 a month before anyone's salary. To beat nano on that setup you need ~16M requests a month, about 6 per second, sustained.

Then price what you actually sell: a completed task.

Cost per successful task = (cost per attempt + failure rate × cost of handling a failure) ÷ success rate.

Illustrative numbers, to swap for your own eval: the 8B runs at 50% utilisation and succeeds 85% of the time. A Sonnet-class API succeeds 97%. Each failure costs $1 of human review. The 8B lands at $0.18 per success, the API at $0.04. The failure term swamps the token term.

Self-hosting tends to win when:
→ Volume is steady and high, like overnight jobs that keep GPUs near full. (APIs discount batch work by 50% too, so redo the maths.)
→ A fine-tuned small model matches the big one on a narrow task. That closes the success gap, and the token saving becomes real.
→ Data cannot leave your network at all. If "residency" only means a region, check first: Anthropic sells US-only inference at 1.1× list price.

It tends to lose when traffic is spiky, the task is open-ended, or nobody owns upgrades, evals and on-call.

One more trap: per-token prices are not the same unit across vendors. Anthropic says its newer tokenizer produces about 30% more tokens for the same text. Compare cost per request on your own prompts.

What average GPU utilisation did your self-hosted model actually reach in production, and what ate the rest?

#LLM #AIProductManagement #AIInfrastructure

## FIRST COMMENT

Sources (prices checked 1 Dec 2026) and the maths:
• NVIDIA NIM LLM benchmarks, Llama 3.1 8B Instruct, 1× H100 80GB, FP8, NIM 1.8.0, 1000 in/1000 out, concurrency 100: 9,392 output tok/s, TTFT 615 ms: docs.nvidia.com/nim/benchmarking/llm/1.0.0/performance.html
• Lambda on-demand H100 SXM, 1× instance $4.89/GPU-hr: lambda.com/pricing (RunPod Secure Cloud: $4.39/hr, runpod.io/pricing)
• OpenAI API pricing (GPT-5 nano $0.05 in / $0.40 out per 1M; batch 50% off): developers.openai.com/api/docs/pricing
• Anthropic pricing (Haiku 5.5 $0.10/$0.50, Sonnet 5.5 $2/$10, US-only 1.1×, batch 50%, ~30% tokenizer note): platform.claude.com/docs/en/about-claude/pricing
Derived: 9,392 × 3,600 ÷ 1,000 = 33,813 req/hr; $4.89 ÷ 33,813 = $0.000145. Break-even vs nano: 0.000145 ÷ 0.00045 = 32%. Two GPUs: 2 × $4.89 × 730 h = $7,139/mo ÷ $0.00045 = 15.9M req. Per success: (0.00029 + 0.15 × $1) ÷ 0.85 = $0.18; (0.012 + 0.03 × $1) ÷ 0.97 = $0.043. Success rates are illustrative.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | Every price and throughput figure traced to a dated page; Llama 3.1 8B is an older model used because its published H100 throughput table is the cleanest; success rates labelled illustrative |
| Depth of insight | 18/20 | Moves the decision from token price to utilisation, failover footprint and failure cost; tokenizer and residency points are non-obvious |
| Practical usefulness | 18/20 | Reader gets a formula, a break-even utilisation and three win/lose conditions to apply to their own numbers |
| Clarity | 13/15 | One worked request shape (1K in / 1K out) carried through; number density is high for mobile |
| Research quality | 9/10 | Four primary pricing/benchmark sources, two GPU providers, all dated |
| Writing & presentation | 8/10 | ~2,550 characters; arrows used once as a list; no hype words |
| **Total** | **89** | Passes (≥88) |

Caveats noted: the 8B vs Sonnet comparison is deliberately apples-to-oranges on quality, which is the point of the success-rate term; NIM throughput is a vendor benchmark; other serving stacks on the same GPU may differ.

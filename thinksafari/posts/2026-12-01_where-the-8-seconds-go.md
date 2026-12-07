# Dec 1 (Tue) · 11:00 IST · Under the Hood · Deep dive

## POST

Your LLM app takes 8 seconds to answer.

The model isn't "thinking hard". For most of those seconds, the GPU is waiting on memory.

Every response has two phases, and they slow down for different reasons.

1. Prefill: the model reads your whole prompt at once, in parallel. This is compute-bound, and it decides your time to first token (TTFT).

2. Decode: the model writes the answer one token at a time. For every single token, the GPU has to read the model's weights out of memory again. This is memory-bound, and it decides your time per output token (TPOT).

A rough calculation shows why decode dominates.

Llama 3 8B in BF16 is about 16 GB of weights. An H100 SXM moves 3.35 TB/s of memory bandwidth.

16 GB ÷ 3.35 TB/s ≈ 4.8 ms per token, at best.

That's a ceiling of roughly 200 tokens per second for one user, before KV-cache reads and real-world inefficiency. A 500-token answer needs at least 2.4 seconds of decode, however much compute the GPU has.

So end-to-end latency ≈ TTFT + TPOT × number of output tokens.

What this means if you own the product:

→ Measure TTFT and TPOT separately. "8 seconds" is usually two different problems.

→ Slow first token? Look at prompt length (RAG stuffing 20 chunks), queueing, and whether you use prompt caching.

→ Fast first token but slow overall? Your answers are too long. Asking for half the output roughly halves decode time, and it's the cheapest optimisation you'll ever ship.

→ Only then reach for a smaller or quantized model (fewer bytes to read per token) or speculative decoding.

One trade-off to know: batching many users together raises total throughput, because they share the same weight reads. But it can make each individual user wait longer. Throughput and latency are different goals; pick which one your product needs.

When you last profiled an LLM feature, was the real problem the first token or the tokens per second? What fixed it?

#LLM #AIEngineering #AIProductManagement

## FIRST COMMENT

Sources and the maths:
• Llama 3 8B config (32 layers, 8 KV heads, BF16): huggingface.co/NousResearch/Meta-Llama-3-8B/blob/main/config.json
• H100 SXM: 80 GB HBM3, 3.35 TB/s (NVIDIA datasheet): nvidia.com/en-us/data-center/h100
• Databricks/MosaicML, "LLM Inference Performance Engineering: Best Practices" (2023): achieved memory bandwidth predicts token-generation speed better than peak compute. databricks.com/blog/llm-inference-performance-engineering-best-practices
Derived: ~8B params × 2 bytes ≈ 16 GB; 16 GB ÷ 3.35 TB/s ≈ 4.8 ms/token at batch 1 and 100% bandwidth (a theoretical floor).

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | Mechanism correct; latency formula simplified (×N vs ×(N−1)), floor labelled as theoretical |
| Depth of insight | 17/20 | Bandwidth-not-compute is the second-level insight; no MBU discussion (kept out for length) |
| Practical usefulness | 18/20 | Clear triage order a PM can run tomorrow |
| Clarity | 14/15 | Two-phase structure, one worked number |
| Research quality | 9/10 | Datasheet + config + practitioner source |
| Writing & presentation | 8/10 | Natural; arrows could be swapped for prose in a future variant |
| **Total** | **89** | Passes (≥85) |

Needs from Suraj (optional): one true line from your voice-AI work about where latency actually came from.

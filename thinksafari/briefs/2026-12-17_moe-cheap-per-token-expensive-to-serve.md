# MoE: cheap per token, expensive to serve · research brief (2026-12-01)

Question: Why does a mixture-of-experts model cost less compute per token but more to serve?
Second-level angle: Memory scales with total parameters; the bandwidth saving vanishes at small batches; each expert sees only a slice of the batch, so MoE needs huge batches and many GPUs, which brings all-to-all traffic and load imbalance.

## Verified facts (fact · value · conditions · source)
- Mixtral 8x7B config · hidden 4096, intermediate 14336, 32 layers, 8 local experts, 2 per token, 32 heads, 8 KV heads, vocab 32000, untied embeddings · huggingface.co/mistralai/Mixtral-8x7B-v0.1 config.json
- Mixtral paper · "47B parameters, but only uses 13B active"; "memory costs for serving Mixtral are proportional to its sparse parameter count, 47B"; "more suitable for batched workloads where one can reach a good degree of arithmetic intensity"; "EP introduces challenges in load balancing"; consecutive tokens often routed to the same experts, risking over-subscription under EP · Jiang et al. 2024, arXiv 2401.04088
- DeepSeek-V3 config · hidden 7168, moe_intermediate 2048, 256 routed + 1 shared expert, 8 per token, 61 layers, first_k_dense_replace 3, FP8 e4m3 block 128 weights · huggingface.co/deepseek-ai/DeepSeek-V3 config.json
- DeepSeek-V3 report · 671B total / 37B active; node-limited routing ≤4 nodes; cross-node EP compute:comm ≈ 1:1 (training); prefill unit 4 nodes / 32 GPUs, EP32, 32 redundant experts adjusted ~every 10 min; decode unit 40 nodes / 320 GPUs, EP320, one expert per GPU, 64 GPUs for redundant + shared experts; dispatch FP8, combine BF16; aux-loss-free bias balancing · arXiv 2412.19437 §3.4, §4.2
- SGLang/LMSYS (May 2025) · 96 H100 (12 nodes); 52.3K input / 22.3K output tok/s per node at 2K input; up to 5× vs vanilla TP; EPLB 1.49× prefill, 2.54× decode; imbalance worse as EP size grows; $0.20 / 1M output tokens self-run · lmsys.org/blog/2025-05-05-large-scale-ep
- H100 SXM · BF16 1,979 TFLOPS with sparsity (989 dense), 3.35 TB/s, 80 GB · NVIDIA datasheet

## Derived numbers (formula → result)
- Mixtral expert per layer: 3 × 4096 × 14336 → 176.2M; all experts: × 8 × 32 → 45.1B
- Attention per layer: 2 × 4096² + 2 × 4096 × 1024 → 41.9M; × 32 → 1.34B; embeddings 2 × 32000 × 4096 → 0.26B
- Total → 46.7B; active (2 experts) → 12.9B (matches paper's 47B / 13B)
- FLOPs/token ≈ 2 × active → 25.8 GFLOPs (vs 93.4 for dense 46.7B)
- BF16 memory → 93.4 GB (> 80 GB H100)
- P(expert idle for one token) = C(7,2)/C(8,2) = 21/28 = 0.75; experts touched with B tokens = 1 − 0.75^B → B=1 25%, B=4 68%, B=8 90%, B=16 99% (uniform independent routing; idealisation)
- DeepSeek-V3: P idle = 248/256 = 0.969; touched at B=32 → 64%, B=128 → 98%
- H100 ridge point: 989.5 ÷ 3.35 → ~295 FLOPs/byte; GEMM intensity in BF16 ≈ tokens per weight matrix → ~300 tokens per expert per step
- Tokens per step to fill experts: Mixtral 295 × 8/2 → ~1,180; DeepSeek-V3 295 × 256/8 → ~9,450 (rough roofline estimate)
- DeepSeek-V3 FP8 weights ≈ 671 GB > 8 × 80 GB = 640 GB
- All-to-all upper bound per token: 8 × 7168 × (1 B FP8 + 2 B BF16) → 172 KB per MoE layer; × 58 MoE layers → ~10 MB (no dedup of experts on the same GPU/node)

## How it actually works
Each MoE layer replaces one feed-forward block with E experts and a router that picks top-k per token. Only k experts compute for that token, so FLOPs scale with active params. All experts must be resident. In a batch, tokens scatter across experts; each expert's GEMM gets ~B × k / E tokens, so low per-expert arithmetic intensity keeps experts memory-bound until batches are very large. Expert parallelism places experts on different GPUs; tokens are dispatched (all-to-all) to their experts and results combined back each layer. The slowest (most loaded) GPU sets step time.

## Competing approaches + when each wins
- Dense model: low/medium traffic, small clusters, simpler ops.
- MoE with TP on one node: fits if total params fit; modest throughput.
- MoE with large EP + PD disaggregation: very high volume (API providers), needs fast interconnect and balancing (EPLB, redundant experts).

## Limitations / open disagreements
- Uniform-routing probability is an idealisation; Mixtral paper shows temporal locality, which makes imbalance worse but may reduce distinct experts touched in small batches.
- Roofline threshold ignores attention, activation bytes, kernel efficiency; label as rough.
- 10 MB/token is an upper bound; node-limited routing and per-GPU dedup reduce it.
- Mixtral paper notes faster inference at low batch and higher throughput at large batch vs dense of equal total params; "expensive" is about memory footprint, minimum cluster size and engineering, not per-token compute.

## What a reader can try or inspect
- Read config.json: total vs active (num_local_experts / n_routed_experts, num_experts_per_tok, moe_intermediate_size).
- Size memory by total params; size batch by 300 × experts ÷ active.
- Track per-expert token counts and per-GPU step time skew in serving metrics.

## Sources (primary first)
huggingface.co/mistralai/Mixtral-8x7B-v0.1 · arxiv.org/abs/2401.04088 · huggingface.co/deepseek-ai/DeepSeek-V3 · arxiv.org/abs/2412.19437 · lmsys.org/blog/2025-05-05-large-scale-ep · nvidia.com/en-us/data-center/h100

# Dec 17 (Thu) · 11:00 IST · Under the Hood · Deep dive

## POST

Mixtral 8x7B does the arithmetic of a 13B model and needs the memory of a 47B one.

At a batch of just 8 tokens, it also reads almost all of that 47B from memory on every step.

That is why mixture-of-experts (MoE) models are cheap per token and expensive to serve.

Start with the config file. Mixtral has 32 layers, and each layer has 8 expert feed-forward blocks. A router sends every token to 2 of them. Each expert is 3 × 4,096 × 14,336 ≈ 176M parameters per layer.

Add it up: ~46.7B parameters in total, ~12.9B used per token. Compute per token is roughly 2 × active parameters, so ~26 GFLOPs instead of ~93 for a dense 47B. That is the "cheap" part.

Now the serving bill.

1. Memory is sized by total parameters. Every expert must sit in GPU memory because any token might need it. In BF16 that is ~93 GB, more than one 80 GB H100 holds. The Mixtral paper says it directly: memory cost scales with the 47B.

2. Batching erases the bandwidth saving. With uniform routing, a token leaves a given expert idle with probability 21/28 = 0.75. Across 8 tokens: 1 − 0.75^8 ≈ 90% of experts are touched. Decode is bandwidth-bound, so at any real batch you read nearly all 93 GB per step. The FLOPs saving stays; the bandwidth saving goes.

3. Each expert sees only a slice of the batch. An expert gets about batch × 2/8 tokens. An H100 needs roughly 300 tokens per weight matrix before it stops waiting on memory (989 dense BF16 TFLOPS ÷ 3.35 TB/s ≈ 295). So Mixtral needs ~1,200 tokens per step to keep experts busy.

Scale that to DeepSeek-V3: 256 routed experts, 8 per token, 671B total, 37B active. Each expert sees batch ÷ 32, so ~9,500 tokens per step. The FP8 weights alone (~671 GB) exceed an 8×H100 node. DeepSeek's own decode setup uses 320 GPUs, one expert per GPU.

Spread experts across GPUs (expert parallelism) and two new costs appear.

All-to-all traffic: every token's 7,168-number hidden state goes to up to 8 experts and back, in each of 58 MoE layers. With FP8 dispatch and BF16 combine, that is up to ~10 MB per token. DeepSeek caps each token at 4 nodes and reports cross-node expert parallelism near a 1:1 compute-to-communication ratio in training.

Load imbalance: the busiest GPU sets the step time. The SGLang team reported 1.49× prefill and 2.54× decode speedups on 96 H100s just from rebalancing expert placement.

My read: MoE is a great deal for whoever can keep thousands of tokens in flight across many GPUs. At low traffic you still buy memory for every expert, and get dense-model throughput economics.

If you serve an MoE model, what limited you first: memory for all experts, the all-to-all, or one hot expert?

#LLM #MixtureOfExperts #AIInfrastructure

## FIRST COMMENT

Sources and the maths:
• Mixtral 8x7B config.json (32 layers, hidden 4096, FFN 14336, 8 experts, 2 per token): huggingface.co/mistralai/Mixtral-8x7B-v0.1/blob/main/config.json
• Jiang et al., "Mixtral of Experts" (2024), 47B total / 13B active, memory scales with sparse count: arxiv.org/abs/2401.04088
• DeepSeek-V3 config.json (256 routed + 1 shared, 8 per token, hidden 7168, 61 layers, first 3 dense): huggingface.co/deepseek-ai/DeepSeek-V3/blob/main/config.json
• DeepSeek-AI, DeepSeek-V3 Technical Report (2024), §3.4 deployment, 4-node routing cap, ~1:1 ratio: arxiv.org/abs/2412.19437
• LMSYS/SGLang, "Large-Scale Expert Parallelism on 96 H100 GPUs" (May 2025): lmsys.org/blog/2025-05-05-large-scale-ep
• H100 SXM: 1,979 BF16 TFLOPS with sparsity (989 dense), 3.35 TB/s: nvidia.com/en-us/data-center/h100
Derived: idle prob C(7,2)/C(8,2) = 0.75 (uniform routing, an idealisation); 295 × 8/2 ≈ 1,180; 295 × 256/8 ≈ 9,450; 8 × 7,168 × (1 + 2) B × 58 ≈ 10 MB (upper bound, no dedup).

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | Param counts derived from config and match the paper; roofline threshold is a rough estimate and labelled; routing probability assumes uniform independent routing (paper notes real routing has locality, which worsens imbalance) |
| Depth of insight | 19/20 | Separates FLOPs saving from bandwidth saving and shows when each disappears; tokens-per-expert arithmetic explains why MoE pushes toward huge EP deployments |
| Practical usefulness | 17/20 | Gives a sizing rule (tokens per step ≈ 300 × experts ÷ active) and three failure points to check; fewer direct actions than a playbook |
| Clarity | 13/15 | Three numbered reasons, one worked config; dense arithmetic |
| Research quality | 10/10 | Two configs, two primary papers, one practitioner deployment report, datasheet |
| Writing & presentation | 7/10 | ~2,850 characters; close to the limit |
| **Total** | **89** | Passes (≥88) |

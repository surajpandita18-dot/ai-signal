# Quantization: what INT4 actually costs · research brief (2026-12-01)

Question: What does INT4 quantization cost in quality, and what does it buy in memory and speed?
Second-level angle: Benchmark averages say 98-99% recovery; the damage concentrates in tails (long context, non-English, harder reasoning) that automatic metrics under-report. Format choice (W4A16 vs W8A8/FP8) also depends on serving load.

## Verified facts (fact · value · conditions · source)
- Automatic vs human gap · Japanese −1.7% automatic vs −16.0% human · Command R+ 103B, W4-g (group-wise GPTQ) vs FP16 · Marchisio et al., Findings of EMNLP 2024, arXiv 2407.03211 (Fig. 1, Tables 4 and 8)
- Non-Latin scripts hit hardest; math reasoning degrades fastest; calibration used 128 English samples for SmoothQuant and GPTQ · same paper
- 500K+ evaluations, Llama 3.1 8B/70B/405B · FP8 W8A8 "effectively lossless"; INT8 ~1-3% loss; W4A16 competitive with 8-bit · Kurtic et al., ACL 2025, arXiv 2411.02355
- Sync serving · W4A16 cost per query 2-3× lower, latency 1.5-2.5× better (8B, 70B); 5-7× at 405B · same
- Async throughput · 70B on 4×H100: FP8 1.77×, INT4 1.55×; 405B on 16×H100: FP8 3.04×, INT4 3.09× · same, Table 6
- Coding recovery 8-bit 99.9%, 4-bit 98.9%; RULER ≥98% recovery all formats (8B: 82.8 BF16 vs 81.1 INT4) · same
- GPTQ vs AWQ: AWQ ahead by 0.23/0.35 points academic; GPTQ ahead by 2.9/0.8 points real-world · same
- Long context >64K, 9.7K examples, 5 models · 8-bit avg −0.8%; AWQ-int4 −1.8%, GPTQ-int4 −2.7%, BNB-nf4 −6.9%; worst −59% Llama-3.1 70B NF4 on OneRuler; worse for non-English · Mekala et al., EMNLP 2025, arXiv 2505.20276
- Reasoning models · W8A8 and W4A16 lossless; lower bit-widths significant risk; task difficulty critical; no increase in output length · Liu et al., COLM 2025, arXiv 2504.04823
- GPTQ: 175B quantized in ~4 GPU-hours, 3-4 bit, 3.25× (A100) / 4.5× (A6000) speedup vs FP16 · Frantar et al., ICLR 2023
- AWQ: activation-aware scaling of salient (~1%) channels, no backprop; >3× over HF FP16 (TinyChat); MLSys 2024 best paper · Lin et al.
- H100 SXM: BF16 1,979 TFLOPS, FP8 3,958 TFLOPS (both with sparsity) · NVIDIA datasheet

## Derived numbers (formula → result)
- 70B weights: 70e9 × 2 B → 140 GB (BF16); × 1 B → 70 GB (FP8); × (4 + 16/128) bits ÷ 8 → 36.1 GB (INT4, group 128, FP16 scale)
- FP8 vs BF16 tensor throughput: 3,958 ÷ 1,979 → 2×

## How it actually works
W4A16 stores weights in 4 bits with per-group scales; kernels dequantize to 16-bit and multiply with 16-bit activations. Fewer bytes per weight cuts memory traffic, which dominates decode at low concurrency. At high batch the GEMMs become compute-bound, 4-bit weights give no extra FLOPs, and dequantization is overhead, so gains shrink. W8A8 quantizes activations too, so the multiply runs on 8-bit tensor cores (FP8 on Hopper/Blackwell) and gains persist at high batch. Activation outliers make INT8 activations harder than FP8 (FP8's exponent handles range). GPTQ minimizes layer output error with approximate second-order (Hessian) updates; AWQ scales salient channels chosen by activation magnitude. Both depend on a calibration sample.

## Competing approaches + when each wins
- FP8 W8A8: default on H100/H200/B200; near-lossless; best under continuous batching.
- W4A16 (GPTQ/AWQ): when memory forces it (fit on fewer GPUs) or latency-bound low-concurrency serving.
- INT8 W8A8: older GPUs without FP8; 1-3% loss.
- NF4 (bitsandbytes): convenient, but worst in long-context study.

## Limitations / open disagreements
- Kurtic RULER ≥98% vs Mekala up to −59%: different methods (GPTQ vs NF4), lengths (>64K) and multilingual tasks. Both consistent with "averages fine, tails not".
- Marchisio's 16% is one model/method/language; not universal.
- Speedups are hardware- and kernel-dependent; vLLM kernels change often.

## What a reader can try or inspect
- Run the same eval on BF16 and quantized checkpoints with fixed decoding; slice by input length, language, reasoning, code, JSON validity; report worst slice.
- Pairwise human/LLM-judge review on non-English samples.
- Benchmark at target concurrency with vLLM's benchmark scripts; compare W4A16 vs FP8.
- Check calibration data language/domain versus production traffic.

## Sources (primary first)
arxiv.org/abs/2407.03211 · arxiv.org/abs/2411.02355 · arxiv.org/abs/2505.20276 · arxiv.org/abs/2504.04823 · arxiv.org/abs/2210.17323 · arxiv.org/abs/2306.00978 · nvidia.com/en-us/data-center/h100

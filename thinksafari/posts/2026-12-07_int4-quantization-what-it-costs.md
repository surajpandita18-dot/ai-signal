# Dec 7 (Mon) · 11:00 IST · Under the Hood · Deep dive

## POST

A 103B model lost 1.7% on Japanese benchmarks after 4-bit quantization.

Human raters scored the same model 16% worse on Japanese prompts.

That gap (Marchisio et al., EMNLP Findings 2024, Cohere's Command R+ with 4-bit GPTQ) is the risk of shipping INT4 on a benchmark average.

First, what you are choosing between.

Weight-only (W4A16): weights stored in 4 bits, expanded back to 16-bit inside the matmul. GPTQ and AWQ are the usual recipes. Both fit the rounding on a small calibration set. GPTQ corrects each layer's error using second-order statistics; AWQ rescales the ~1% of weight channels that large activations depend on.

Weight + activation (W8A8): both sides in 8 bits, so the maths runs on 8-bit tensor cores. On an H100 that means FP8, with twice the tensor throughput of BF16 on the datasheet.

Which one pays depends on load. Decode is memory-bound at low concurrency, so 4-bit weights help most when few users share the GPU. With large batches you move toward compute-bound, and the dequantization work stops paying.

Kurtic et al. (ACL 2025, 500K+ evaluations of Llama 3.1 in vLLM) found exactly that:
→ W4A16 cut cost per query 2-3× for single-stream serving.
→ Under continuous batching, 70B on 4×H100: FP8 gave 1.77× throughput, INT4 1.55×.
→ FP8 was effectively lossless. INT4 kept ~99% on code and ≥98% on the RULER long-context suite.

Memory, derived: a 70B model is ~140 GB in BF16, ~70 GB in FP8, ~36 GB in INT4 with group-128 scales. INT4 is often what makes a model fit on one GPU. It does not shrink the KV cache.

Now the tails, where averages hide damage.

Long context: Mekala et al. (EMNLP 2025) tested inputs over 64K tokens. 8-bit lost 0.8% on average, AWQ-int4 1.8%, GPTQ-int4 2.7%, bitsandbytes NF4 6.9%. Worst case: Llama 3.1 70B with NF4 lost 59% on a multilingual needle-in-a-haystack test.

Non-English: worse in both papers. Marchisio et al. found non-Latin scripts hit hardest, and calibrated GPTQ on 128 English samples.

Reasoning: Liu et al. (COLM 2025) found W8A8 and W4A16 near-lossless on reasoning models, with lower bit-widths a real risk and task difficulty a key factor.

What to run before shipping INT4:
1. Your own eval, BF16 vs quantized, same decoding settings, split by slice: long inputs, each language, multi-step reasoning, code, JSON validity.
2. Read the worst slice, not the average.
3. For non-English output, add human or pairwise-judge review on a sample. Automatic metrics missed most of the loss above.
4. Benchmark speed at your real concurrency. W4A16 tends to win latency; FP8 tends to win throughput.

My default: FP8 where the hardware supports it, INT4 only when memory forces it, and then pay for the slice eval.

When you quantized a model, which slice broke first: long context, a specific language, or structured output?

#LLM #AIEngineering #AIInfrastructure

## FIRST COMMENT

Sources:
• Marchisio et al., "How Does Quantization Affect Multilingual LLMs?", Findings of EMNLP 2024 (103B W4-g: −1.7% Japanese automatic, −16.0% human; 128 English calibration samples): arxiv.org/abs/2407.03211
• Kurtic et al., "Give Me BF16 or Give Me Death? Accuracy-Performance Trade-Offs in LLM Quantization", ACL 2025: arxiv.org/abs/2411.02355
• Mekala et al., "Does quantization affect models' performance on long-context tasks?", EMNLP 2025: arxiv.org/abs/2505.20276
• Liu et al., "Quantization Hurts Reasoning?", COLM 2025: arxiv.org/abs/2504.04823
• Frantar et al., GPTQ, ICLR 2023: arxiv.org/abs/2210.17323
• Lin et al., AWQ, MLSys 2024: arxiv.org/abs/2306.00978
• H100 SXM: BF16 1,979 vs FP8 3,958 TFLOPS (both with sparsity): nvidia.com/en-us/data-center/h100
Derived: 70B × 2 B = 140 GB; × 1 B = 70 GB; × (4 + 16/128) bits ÷ 8 ≈ 36 GB.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Every figure traced to the paper's own table or abstract with model, method and condition; the 16% is tied to the exact model and method |
| Depth of insight | 18/20 | Explains why format choice depends on load, then shows benchmark averages vs tail failures with two papers that appear to disagree (RULER ≥98% vs OneRuler −59%) |
| Practical usefulness | 18/20 | Four-step pre-ship eval plus a default policy |
| Clarity | 13/15 | Mechanism before numbers; dense in the middle |
| Research quality | 10/10 | Six peer-reviewed papers plus datasheet |
| Writing & presentation | 7/10 | ~2,800 characters, at the top of the range |
| **Total** | **90** | Passes (≥88) |

Disagreement note: Kurtic et al. report ≥98% RULER recovery (GPTQ INT4); Mekala et al. report large drops mostly for NF4 and on >64K multilingual inputs. Both can be true; the post frames them as average vs tail.

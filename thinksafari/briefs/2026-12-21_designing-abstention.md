# Designing abstention: research brief (2026-12-01)
Question: How should an LLM feature decide, on purpose, when to say "I don't know"?
Second-level angle: Abstention is a model-side decision with a cost-derived threshold on a calibrated signal; benchmarks train models to guess, so products must design the opposite.

## Verified facts
- Optimal reject rule and error-reject trade-off · Chow, IEEE Trans. Inf. Theory 16(1):41-46, 1970 (optimal only with exact posteriors)
- Selective classification: 2% top-5 ImageNet error guaranteed w.p. 99.9% at almost 60% coverage · Geifman & El-Yaniv, NeurIPS 2017 (arXiv 1705.08500)
- Benchmarks reward guessing over abstaining; proposed instruction "Answer only if you are >t confident, since mistakes are penalized t/(1-t) points"; examples t=0.5 (1), 0.75 (2), 0.9 (9) · Kalai, Nachum, Vempala, Zhang, "Why Language Models Hallucinate", Sept 2025 (arXiv 2509.04664)
- Large models well calibrated on MC/TF in the right format; P(True) self-evaluation works and improves with multiple samples; P(IK) calibration struggles on new tasks · Kadavath et al. 2022 (arXiv 2207.05221)
- Semantic entropy: cluster sampled answers by meaning, entropy over meanings flags confabulations; several times the compute of one call · Farquhar, Kossen, Kuhn, Gal, Nature 630:625-630, 2024
- SelfCheckGPT: sampling consistency, black-box, zero-resource · Manakul, Liusie, Gales, EMNLP 2023

## Derived numbers
- Answer iff (1−p)·C_wrong < C_defer → p > 1 − C_defer/C_wrong; C_wrong=20, C_defer=2 → 0.90
- Equivalence to Kalai scoring: +1 correct, −t/(1−t) wrong, 0 abstain → answer iff p > t

## How it works
Pick signal (retrieval score, sample agreement / semantic entropy, verifier / P(True)) → calibrate on labelled set → plot risk-coverage curve → choose threshold from cost ratio or target selective risk → design abstain UX (reason, next step, log) → monitor coverage, selective risk, over-abstention; rebuild curve on model change or distribution shift.

## Competing approaches
- Verbalised confidence: cheap, poorly calibrated without calibration.
- Retrieval-score gating: cheap, RAG only, misses wrong-but-grounded answers.
- Sampling consistency: strong signal, k× cost, latency.
- Verifier model: flexible, adds a second model's failure modes.

## Limitations
- Chow's rule assumes accurate probabilities; Kadavath shows calibration degrades off-distribution.
- Geifman number is image classification, used to illustrate the trade-off shape, not LLM performance.
- Cost units in the example are illustrative.

## What a reader can try
Bin current confidence signal on your eval set, plot error vs coverage, read off the threshold for your cost ratio; measure over-abstention on a labelled sample.

## Sources
doi.org/10.1109/TIT.1970.1054406 · arxiv.org/abs/1705.08500 · arxiv.org/abs/2509.04664 · arxiv.org/abs/2207.05221 · doi.org/10.1038/s41586-024-07421-0 · arxiv.org/abs/2303.08896

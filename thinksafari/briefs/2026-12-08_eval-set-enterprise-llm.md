# Building an eval set for an enterprise LLM feature: research brief (2026-12-01)
Question: How should a team build an eval set that can gate releases of an enterprise LLM feature?
Second-level angle: Most eval sets are too small and too unrepresentative to detect the regressions they exist to catch; LLM judges carry measurable biases that must be calibrated out.

## Verified facts (fact · value · conditions · source)
- GPT-4 vs human agreement · 85% (S2, ties excluded), 66% (S1, with ties) · MT-Bench first turn, pairwise · Zheng et al. NeurIPS 2023, Table 5
- Human vs human agreement · 81% (S2), 63% (S1) · same · Zheng et al. 2023, Table 5
- Position consistency · GPT-4 65.0% (30.0% favour first), GPT-3.5 46.2% (50.0%), Claude-v1 23.8% (75.0%) · default prompt, answers swapped · Zheng et al. 2023, Table 2
- Verbosity "repetitive list" attack failure · GPT-4 8.7%, GPT-3.5 91.3%, Claude-v1 91.3% · 23 answers · Zheng et al. 2023, Table 3
- Self-preference · LLM evaluators score own outputs higher; self-recognition correlates linearly with self-preference after fine-tuning · Panickssery, Bowman, Feng 2024 (arXiv 2404.13076)
- Position bias manipulation · Vicuna-13B beat ChatGPT on 66/80 queries with ChatGPT as judge, by changing order · Wang et al. 2023 (arXiv 2305.17926) (background only)
- Criteria drift · "users need criteria to grade outputs, but grading outputs helps users define criteria" · Shankar et al. UIST 2024 (arXiv 2404.12272)
- Eval statistics · recommend CLT standard errors, clustered SEs, paired differences, power analysis; ~969 questions for δ=3 pts with ω²=1/9; clustered SEs up to 3.05× naive (DROP) · Miller 2024 (arXiv 2411.00640)
- Kappa bands · 0.61-0.80 "substantial" · Landis & Koch, Biometrics 33:159-174, 1977 (convention, no empirical basis; Altman 1991 alternative)

## Derived numbers
- Margin at p=0.85, n=200: 1.96 × √(0.1275/200) = ±4.95 pts; n=50: ±9.9; n=400: ±3.5; n=700: ±2.65; n=1000: ±2.2
- Unpaired n to detect 0.90 → 0.85 (α=0.05 two-sided, power 0.8): (1.96+0.84)² × (0.09+0.1275)/0.0025 ≈ 683
- Paired, score correlation 0.5: ω² = 0.2175 − 2·0.5·√(0.09·0.1275) = 0.1104 → n ≈ 347 (correlation 0.7 → ≈ 212)
- Kappa worked example (PDF): p_o 0.85, marginals 0.78/0.77 → p_e 0.651 → κ 0.57

## How it actually works
Sample real logs → stratify intent × risk, oversample rare high-cost cells → named edge-case slice → guideline + double-labelling + kappa → LLM judge calibrated vs humans (swap order, different family, report kappa) → size via power analysis on paired differences → CI gate with smoke set + full set + slice floors.

## Competing approaches + when each wins
- Synthetic test generation: fast cold start, but reflects the team's assumptions; use only to fill empty cells.
- Human-only grading: highest validity, slow; use for calibration set and high-risk slices.
- LLM judge: cheap at scale; only after measured agreement with humans.
- Pairwise vs single-answer grading: pairwise agreed slightly more with humans on MT-Bench S1 (66% vs 60%); single-answer scales to absolute floors.

## Limitations / open disagreements
- MT-Bench agreement numbers are for open-ended chat with expert annotators; enterprise tasks with domain rubrics may differ.
- Paired gain depends on score correlation between versions; 0.5 is an assumption.
- Kappa thresholds are conventions.

## What a reader can try
Compute the margin for your current set size; run your judge on both answer orders and measure consistency; double-label 50 items and compute kappa.

## Sources
arxiv.org/abs/2306.05685 · arxiv.org/abs/2404.13076 · arxiv.org/abs/2404.12272 · arxiv.org/abs/2411.00640 · arxiv.org/abs/2305.17926 · Landis & Koch 1977 · Cohen 1960, Educ. Psychol. Meas. 20:37-46

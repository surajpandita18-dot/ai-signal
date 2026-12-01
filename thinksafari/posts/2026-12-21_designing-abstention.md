# Dec 21 (Mon) · 11:00 IST · AI PM · Framework

## POST

The cheapest way to cut your LLM feature's error rate is to let it answer fewer questions.

The maths behind it is 56 years old, and it also tells you where to set the threshold.

Chow (IEEE, 1970) derived the optimal rule for when a classifier should reject instead of guess. Today it's called selective prediction: answer only when a confidence score clears a threshold.

Two numbers trade against each other:
Coverage, the share of questions the model answers.
Selective risk, the error rate on the ones it does answer.

The trade can be steep. Geifman and El-Yaniv (NeurIPS 2017) guaranteed 2% top-5 error on ImageNet, with 99.9% probability, while still answering almost 60% of images.

LLMs rarely abstain by default. Kalai et al. (OpenAI, 2025) argue that most benchmarks score "I don't know" as zero, the same as a wrong answer, so guessing always looks better. Your product doesn't have to grade that way.

Abstention comes down to three design choices.

The signal.
Retrieval evidence: if no passage clears your reranker cut-off, there's nothing to ground an answer in.
Agreement across samples: ask k times, group answers by meaning, abstain when they disagree. Semantic entropy (Farquhar et al., Nature 2024) and SelfCheckGPT (Manakul et al., EMNLP 2023) work this way, at k times the inference cost.
A verifier: a second pass that checks each claim against the sources, or scores the model's own answer. Kadavath et al. (2022) found large models fairly well calibrated at self-evaluation on familiar formats, and weaker on new tasks.
A confidence the model writes in words is not a probability. Calibrate any signal against labelled data.

The threshold.
Answer only when the expected cost of answering is below the cost of deferring:
(1 − p) × cost of a wrong answer < cost of a deferral
So answer when p > 1 − (deferral cost ÷ wrong-answer cost).
If a wrong refund-policy answer costs 20 units and a handoff to an agent costs 2, the bar is p > 0.90. Kalai et al. propose the same rule for benchmarks: answer only above t confidence, with wrong answers penalised t/(1−t).
Read the operating point off a risk-coverage curve built on your eval set, and rebuild the curve after every model change.

The exit.
An abstention shouldn't look like a crash. Say what is missing ("I couldn't find a notice period in the contracts you shared"), offer a next step (a person, a clarifying question, the closest source), and log it as a hard case for your eval set.

Track one number teams forget: over-abstention, the share of abstentions the model would have got right. A model that answers nothing has zero error and zero value.

Which signal do you trust most for deciding when your model should abstain, and how did you calibrate its threshold?

#AIProductManagement #LLMEvals #AIEngineering

## FIRST COMMENT

Sources and the maths:
• Chow, "On optimum recognition error and reject tradeoff", IEEE Trans. Inf. Theory 16(1), 1970: doi.org/10.1109/TIT.1970.1054406
• Geifman & El-Yaniv, "Selective Classification for Deep Neural Networks", NeurIPS 2017: arxiv.org/abs/1705.08500
• Kalai, Nachum, Vempala, Zhang, "Why Language Models Hallucinate", OpenAI 2025: arxiv.org/abs/2509.04664
• Farquhar et al., "Detecting hallucinations in LLMs using semantic entropy", Nature 2024: doi.org/10.1038/s41586-024-07421-0
• Manakul, Liusie, Gales, "SelfCheckGPT", EMNLP 2023: arxiv.org/abs/2303.08896
• Kadavath et al., "Language Models (Mostly) Know What They Know", 2022: arxiv.org/abs/2207.05221
Derived: answer iff (1 − p) × C_wrong < C_defer → p > 1 − C_defer / C_wrong = 1 − 2/20 = 0.90. Matches Kalai et al.'s scoring (correct +1, wrong −t/(1−t), abstain 0 → answer iff p > t). Cost units are illustrative.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Threshold derivation checked against Kalai et al.; calibration caveat stated; cost units labelled illustrative |
| Depth of insight | 19/20 | Connects 1970 reject-option theory, 2025 benchmark incentives and LLM-specific signals into one decision |
| Practical usefulness | 18/20 | Formula, three signal types, UX rule and an over-abstention metric |
| Clarity | 13/15 | Signal section is dense |
| Research quality | 10/10 | Six primary sources, peer-reviewed where available |
| Writing & presentation | 8/10 | Within length; three labelled sections |
| **Total** | **92** | Passes (≥88) |

# Karpathy "Deep Dive into LLMs like ChatGPT" in 9 slides

No transcript was reachable from the build box (YouTube and transcript sites blocked), so every lecture fact
was cross-checked across 2+ independent written summaries via web search. Only matching points went on slides.

Fact gate
- FineWeb ~44 TB, ~15 trillion tokens: multiple summaries + transcript excerpt (one outlier said 44GB; rejected).
- Vocabulary ~100,000 (GPT-4 ~100,277): secondary; slide says "about 100,000".
- GPT-2 (2019): ~1.5-1.6B params (Karpathy says both in the video), ~100B tokens, ~$40,000 then; Karpathy's llm.c rebuild ~$672 (several summaries).
- Base model = sophisticated autocomplete / internet document simulator: multiple.
- Assistant = "statistical simulation of a human labeler": multiple summaries.
- Hallucination: training examples lacked "I don't know"; fixes = train refusals + tools (search, code): multiple.
- Swiss cheese + 9.11 vs 9.9: summary + transcript excerpt.
- Textbook analogy (reading / worked examples / practice problems): summary wording; matches the lecture's framing as widely reported.
- DeepSeek-R1 "aha moment" ("wait", re-checking): DeepSeek-R1 paper, arXiv 2501.12948 (Jan 2025).
- Illustrations (token splits, base-model continuation) are labelled as illustrations on the slides.
- Scrubber chapters on slides are ours, not the video's official chapters.

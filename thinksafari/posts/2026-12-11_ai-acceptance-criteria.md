# Dec 11 (Fri) · 11:00 IST · AI PM · Template

## POST

"Given an uploaded invoice, when it is processed, then the total is extracted correctly."

That acceptance criterion passes in the demo and tells you nothing about production.

Given/When/Then (Dan North, 2006) describes one scenario with one expected outcome. It assumes the same input always gives the same output. An LLM feature is right on most inputs, wrong on some, and occasionally gives two answers to the same input. One passing scenario says nothing about the rate.

So acceptance for an AI feature is a claim about a distribution: a threshold, on a named eval set, with a margin.

Anthropic's eval guidance makes the same move. Its example replaces "the model should classify sentiments well" with an F1 of at least 0.85 on a held-out set of 10,000 posts, plus separate targets for toxicity, error severity and latency.

A filled template, for invoice field extraction in accounts payable:

EVAL SET
1,200 invoices sampled from three months of real inbound mail, frozen as v1. Slices: digital, scanned, non-English, multi-page, top-20 vendors, long tail.

QUALITY
Critical fields (total, invoice number, bank details) all correct on ≥ 97% of documents, using the lower bound of the 95% interval. Observing 98% on 1,200 gives a lower bound of 97.2%, so it passes.

SLICE FLOORS
No slice below 90% on critical fields. Model Cards (Mitchell et al., 2019) made the case for reporting results per condition, because averages hide broken groups.

SEVERITY
Sev 1, a wrong amount or bank detail auto-accepted: ≤ 1 in 1,000 documents.
Sev 2, wrong date or PO number: ≤ 2%.
Sev 3, address formatting: tracked, not gating.

ABSTENTION
Below the confidence threshold, return null plus a reason, never a guess. At most 12% of documents abstained.

BUDGETS
p95 latency ≤ 8 s per document. Cost ≤ $0.03 per document at forecast volume.

REGRESSION
Any model or prompt change re-runs the full set on a paired comparison. No criterion may fall by more than its detectable margin.

Now the trap in that template. Sev 1 ≤ 1 in 1,000 cannot be verified on 1,200 documents. With zero errors observed, the 95% upper bound is about 3/n (the "rule of three", Hanley & Lippman-Hand, JAMA 1983). Zero errors in 1,200 only proves ≤ 0.25%. You need about 3,000 clean documents, or a shadow run on live traffic.

Given/When/Then still earns its place, for the deterministic layer around the model. "Given line items plus tax don't equal the extracted total, when the invoice is processed, then it goes to review" is a perfect test. Scenarios for the guardrails, thresholds for the model.

Which acceptance threshold has been hardest to get your stakeholders to commit to, and what finally settled it?

#AIProductManagement #LLMEvals #DocumentAI

## FIRST COMMENT

Sources and the maths:
• Dan North, "Introducing BDD", Better Software, March 2006: dannorth.net/blog/introducing-bdd
• Anthropic, "Define your success criteria" (specific, measurable; multidimensional targets incl. latency and price): platform.claude.com/docs/en/test-and-evaluate/define-success
• Mitchell et al., "Model Cards for Model Reporting", FAT* 2019: arxiv.org/abs/1810.03993
• Hanley & Lippman-Hand, "If nothing goes wrong, is everything all right?", JAMA 1983;249(13):1743-1745 (rule of three)
• Miller, "Adding Error Bars to Evals", 2024 (paired comparisons): arxiv.org/abs/2411.00640
Derived: lower bound = 0.98 − 1.96 × √(0.98 × 0.02 / 1,200) = 97.2%. Zero errors in n: upper bound ≈ 3/n → 3/1,200 = 0.25%; 3/3,000 = 0.1%.
Thresholds in the template (97%, 90%, 12%, 8 s, $0.03) are illustrative targets, not benchmarks. Set yours from the cost of errors.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | CI lower bound and rule of three computed and checked; template targets labelled illustrative |
| Depth of insight | 18/20 | The template contains its own verification trap; keeps GWT for guardrails instead of discarding it |
| Practical usefulness | 19/20 | Copyable template with seven criterion types |
| Clarity | 14/15 | Labelled blocks scan well on mobile |
| Research quality | 8/10 | Five sources, two primary methods papers; vendor docs used for framing only |
| Writing & presentation | 8/10 | Template section is long but each block is short |
| **Total** | **91** | Passes (≥88) |

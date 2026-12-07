# Human-in-the-loop design: research brief (2026-12-01)
Question: How should a team design the human review layer behind an AI system?
Second-level angle: Review is an organisational system with capacity and its own error modes (automation bias); thresholds are staffing decisions; overrides are eval data. Distinct from abstention (model-side decision).

## Verified facts
- Automation bias meta-analysis (4 healthcare CDSS studies): RR of incorrect decision with wrong advice 1.26 (95% CI 1.11-1.44); negative consultations 6% (Friedman), 8% (Berner, 21/272), 7% of correct pre-use answers (Westbrook), 11% (McKibbon & Fridsma); 74 studies included of 13,821 screened · Goddard, Roudsari, Wyatt, JAMIA 19(1):121-127, 2012 (PMC3240751)
- Outside the AI frontier, consultants using GPT-4 were 19 percentage points less likely to produce correct solutions; 758 BCG consultants · Dell'Acqua et al., HBS WP 24-013 / SSRN 4573321, Sept 2023 (SSRN abstract says "19%"; paper and MIT Sloan say percentage points)
- Explanations increased acceptance of AI recommendation regardless of correctness; no complementary team performance · Bansal et al., CHI 2021 (arXiv 2006.14779)
- EU AI Act Art. 14(4)(b): overseers to remain aware of tendency of over-relying on output (automation bias); 14(4)(d): ability to disregard/override · artificialintelligenceact.eu/article/14
- Kappa · Cohen 1960; bands Landis & Koch 1977 (convention)

## Derived numbers
- Reviewers = volume × share × seconds ÷ 3600 ÷ focused hours: 20,000 × 15% × 90 s = 75 h → 12.5; 25% → 125 h → 20.8; 10% → 50 h → 8.3 (illustrative inputs)

## How it works
Route by risk (business) × confidence (model) into four paths; size queue from routed share; counter automation bias (seeded errors, source-first display, override-rate alarms, reason codes); feed overrides weekly into eval set as a slice; measure reviewers (double-review ~5%, kappa, catch rate, time per item).

## Competing approaches
- Confidence-only routing: simple, ignores stakes.
- Full review: max safety, cost scales linearly, invites rubber-stamping.
- Sampled audit only: cheap, fine for low-risk.

## Limitations
- Goddard evidence is clinical decision support; generalisation to document review is reasoning, not measured.
- "Show source before answer" is a design opinion (labelled "my read").
- Queue numbers ignore arrival variance; peak staffing note added.

## What a reader can try
Compute reviewer headcount at your current threshold and at ±10 points; seed 20 known-wrong items into this week's queue and measure the catch rate; pull override rate per reviewer.

## Sources
pmc.ncbi.nlm.nih.gov/articles/PMC3240751 · papers.ssrn.com/abstract=4573321 · arxiv.org/abs/2006.14779 · artificialintelligenceact.eu/article/14

# Acceptance criteria for AI features: research brief (2026-12-01)
Question: How do you write acceptance criteria for a feature whose output is probabilistic?
Second-level angle: Given/When/Then tests one example; AI acceptance must be a threshold on a distribution, and some thresholds cannot be verified at the eval-set size teams pick.

## Verified facts
- Given/When/Then origin · "Introducing BDD", Dan North, first in Better Software magazine March 2006 · dannorth.net/blog/introducing-bdd
- Success criteria should be specific, measurable, achievable, relevant; example: F1 ≥ 0.85 on held-out 10,000 Twitter posts; multidimensional (99.5% non-toxic, 90% of errors inconvenience not egregious, 95% of responses < 200 ms); latency and price listed as criteria · Anthropic docs "Define your success criteria" (platform.claude.com, accessed Dec 2026)
- Disaggregated evaluation across conditions/groups · Mitchell et al., Model Cards, FAT* 2019
- Rule of three: 0 events in n → 95% upper bound ≈ 3/n (n>30) · Hanley & Lippman-Hand, JAMA 1983;249(13):1743-5
- Paired comparison for model changes · Miller 2024 (arXiv 2411.00640)

## Derived numbers
- Lower 95% bound at 98% observed, n=1,200: 0.98 − 1.96·√(0.98·0.02/1200) = 0.9721
- Zero Sev-1 errors in 1,200 → upper bound 0.25%; need ≈ 3,000 clean docs to claim ≤ 0.1%

## How it works
Criteria = metric + threshold + named frozen eval set + margin rule (lower CI bound), per slice floors, severity tiers with separate ceilings, abstention behaviour and ceiling, latency/cost budgets, regression rule on paired comparison. Keep Given/When/Then for deterministic guardrails (e.g. arithmetic cross-check of totals).

## Competing approaches
- Example-based GWT tests: right for deterministic wrappers and smoke tests.
- Point-estimate thresholds: simple, but pass by luck on small sets; prefer lower CI bound.
- Shadow-mode production measurement: needed for rare severe errors.

## Limitations
- Template numbers (97%, 90%, 12%, 8 s, $0.03) are illustrative, not benchmarks.
- CI formula is the normal approximation; near 100% use Wilson/Clopper-Pearson.
- Anthropic docs are vendor guidance (used for framing, not as evidence of effect).

## What a reader can try
Rewrite one existing AI acceptance criterion as metric + set + threshold + margin; check whether your rarest severity ceiling is verifiable at your set size (3/n).

## Sources
dannorth.net/blog/introducing-bdd · platform.claude.com/docs/en/test-and-evaluate/define-success · arxiv.org/abs/1810.03993 · JAMA 1983 doi 10.1001/jama.1983.03330370053031 · arxiv.org/abs/2411.00640

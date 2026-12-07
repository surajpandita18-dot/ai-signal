# Dec 8 (Tue) · 11:00 IST · AI in Production · Step-by-step + PDF

## POST

Your eval set has 200 examples. The new prompt scores 5 points lower.

That drop might be noise. At 85% accuracy, a 200-example score carries a margin of about ±5 points.

Most enterprise eval sets fail before the first model call: the sample is wrong, the labels are vague, or the set is too small to see a regression. Here is a build order that holds up.

1. Sample real traffic.
Pull two or three weeks of production or pilot logs. Prompts the team writes by hand over-represent the cases the team already thought of.

2. Stratify by intent × risk.
Tag each example with what the user wanted and what a wrong answer would cost. Then oversample the rare, expensive cells (refund disputes, legal clauses, PII). A uniform sample of 500 might hold four of them.

3. Add edge cases on purpose.
Empty inputs, contradictory documents, out-of-scope asks, prompt injection. Keep them as a named slice so the average can't hide them.

4. Write labelling guidelines, then measure agreement.
Two people label the same 10-20% of examples. Compute Cohen's kappa (agreement corrected for chance). Below about 0.6, fix the guideline before blaming the labellers. Expect it to change after the first 50 labels: Shankar et al. (UIST 2024) call this criteria drift.

5. Calibrate the LLM judge against those humans.
Zheng et al. (NeurIPS 2023) found GPT-4 agreed with expert votes 85% of the time on MT-Bench pairs (ties excluded), versus 81% between humans. The same paper found GPT-4 kept its verdict only 65% of the time when the two answers swapped places. Judges also favour longer answers and their own outputs (Panickssery et al. 2024).
So: judge both orders and keep only consistent verdicts, use a different model family from the generator, and report judge-human kappa on 100+ items before trusting it.

6. Size the set from the drop you must detect.
Margin = 1.96 × √(p(1−p)/n). At p = 0.85 and n = 200, that's ±4.9 points.
To catch a 90% → 85% drop (95% confidence, 80% power), two independent runs need about 680 examples. Score both versions on the same examples and test per-example differences, as Miller (2024) recommends, and at a 0.5 score correlation it falls to about 350.

7. Gate releases in CI.
A 50-example smoke set on every prompt change. The full set before merge. Block when the paired drop exceeds your detectable margin, or any risk slice breaks its floor.

One limit: slice floors need slice samples. A 50-example slice has a ±10-point margin. It catches disasters, not drift.

The templates (sampling grid, labelling guideline, kappa worksheet, judge calibration protocol, CI gate config) are in the Eval Starter Kit 👇

How big is the eval set that actually blocks your releases, and how did you arrive at that number?

#LLMEvals #AIEngineering #AIProductManagement

## FIRST COMMENT

Sources and the maths:
• Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", NeurIPS 2023 (Table 2: GPT-4 position consistency 65.0%; Table 5: first-turn agreement 85% GPT-4 vs human, 81% human vs human, ties excluded): arxiv.org/abs/2306.05685
• Panickssery, Bowman, Feng, "LLM Evaluators Recognize and Favor Their Own Generations", 2024: arxiv.org/abs/2404.13076
• Shankar et al., "Who Validates the Validators?", UIST 2024: arxiv.org/abs/2404.12272
• Miller, "Adding Error Bars to Evals", 2024 (paired differences, power analysis): arxiv.org/abs/2411.00640
• Landis & Koch, Biometrics 33:159-174, 1977 (kappa bands; a convention, not a law)
Derived: 1.96 × √(0.85 × 0.15 / 200) = ±4.9 pts. Unpaired n = (1.96 + 0.84)² × (0.9×0.1 + 0.85×0.15) / 0.05² ≈ 683. Paired, score correlation 0.5: ω² = 0.2175 − 2 × 0.5 × √(0.09 × 0.1275) ≈ 0.110, n ≈ 347. 50-example slice: ±9.9 pts.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Every number traced to a table or derived; 0.6 kappa cut-off is a convention, flagged in sources |
| Depth of insight | 18/20 | Sample-size derivation and judge-bias mitigations go past "use a golden set" |
| Practical usefulness | 19/20 | Seven steps a team can run this sprint; PDF carries the templates |
| Clarity | 13/15 | Dense; seven steps is the upper end for mobile |
| Research quality | 9/10 | Four primary papers plus derivations |
| Writing & presentation | 8/10 | Within length; steps share one shape |
| **Total** | **91** | Passes (≥88) |

## PDF SPEC

documentTitle: THINKSAFARI Eval Starter Kit: golden set to CI gate (51 chars)
Format: 1080×1350 LinkedIn document carousel, 10 slides, ThinkSafari identity (Paper #F5F2EA, Ink #17191C, Forest #243B35, Lime accent only on Forest/Ink).

**Slide 1 · Cover**
Kicker (mono): THINKSAFARI · EVAL STARTER KIT
Headline: Build an eval set that can block a release
Body: Seven steps and six templates, from sampling real traffic to a CI gate. For teams shipping an LLM feature into an enterprise workflow.
Footer: Beyond the AI Hype · Dec 2026

**Slide 2 · The pipeline**
Kicker: 01 / THE BUILD ORDER
Headline: Seven steps, each one feeds the next
Body: Skip a step and the later ones inherit its error. Weak sampling makes a precise number about the wrong traffic.
Diagram: vertical flow, 7 boxes top to bottom joined by down arrows: [Sample real traffic] → [Stratify intent × risk] → [Add edge-case slice] → [Label + measure kappa] → [Calibrate LLM judge] → [Size from detectable drop] → [Gate in CI]. A dashed return arrow from [Gate in CI] back to [Sample real traffic] labelled "refresh quarterly + add production failures".

**Slide 3 · Sampling grid (template)**
Kicker: 02 / TEMPLATE · SAMPLING GRID
Headline: Stratify by intent and by cost of error
Body: Fill counts from logs, then set targets. Oversample high-risk cells so each can be measured on its own.
Table (mono numbers, hairline rules), columns: Intent | Low risk | Medium risk | High risk. Rows: "Lookup / FAQ" 120 | 40 | 20; "Policy question" 60 | 60 | 40; "Account action" 20 | 40 | 60; "Out of scope" 30 | 10 | 10. Last row "Total" 230 | 150 | 130 = 510. Caption: "Example targets, not a standard. High-risk cells get ≥ 40 so a slice floor can catch a collapse."

**Slide 4 · Edge-case slice (checklist)**
Kicker: 03 / TEMPLATE · EDGE CASES
Headline: Name the slices the average would hide
Body: Keep each as a tagged slice with its own score.
Checklist (8 boxes, two columns): Empty or near-empty input · Contradictory source documents · Question outside product scope · Prompt-injection attempt in user text · Very long input (top 5% length) · Non-primary language · Ambiguous request needing clarification · Answer requires refusing.

**Slide 5 · Labelling guideline (template)**
Kicker: 04 / TEMPLATE · LABEL GUIDE
Headline: One page per criterion, with examples
Body: Binary pass/fail per criterion is easier to agree on than a 1-10 score.
Template block (mono, on #ECE8DD): 
```
CRITERION: Grounded in provided documents
PASS if: every factual claim appears in context
FAIL if: any claim absent or contradicted
EDGE: partial quote with correct meaning = PASS
EXAMPLES: 2 pass, 2 fail, 1 edge (linked IDs)
VERSION: v3 (changed after first 50 labels)
```

**Slide 6 · Agreement worksheet**
Kicker: 05 / WORKSHEET · COHEN'S KAPPA
Headline: 85% agreement can still be weak
Body: Kappa corrects for agreement by chance. Fix the guideline below about 0.6.
Worked example as 2×2 table: rows Labeller A Pass/Fail, columns Labeller B Pass/Fail: Pass/Pass 70, Pass/Fail 8, Fail/Pass 7, Fail/Fail 15 (n = 100). Below: p_o = 0.85; p_e = 0.78×0.77 + 0.22×0.23 = 0.651; κ = (0.85 − 0.651) / (1 − 0.651) = 0.57. Lime highlight on "κ = 0.57: moderate (Landis & Koch 1977)".

**Slide 7 · LLM-judge calibration**
Kicker: 06 / PROTOCOL · LLM AS JUDGE
Headline: Measure the judge's biases before trusting it
Body: Same answers, swapped order. Consistency = same verdict both ways.
Table (Zheng et al. 2023, Table 2, default prompt), columns Judge | Consistent | Favours first: Claude-v1 23.8% | 75.0%; GPT-3.5 46.2% | 50.0%; GPT-4 65.0% | 30.0%.
Protocol strip below (4 numbered chips): 1 Judge both orders, keep consistent verdicts · 2 Judge from a different model family · 3 Score 100+ human-labelled items · 4 Report judge-human kappa next to human-human kappa.

**Slide 8 · How many examples**
Kicker: 07 / SIZING
Headline: Size the set from the drop you must catch
Body: Margin = 1.96 × √(p(1−p)/n). Detecting a 5-point drop needs ~680 examples unpaired, ~350 paired (correlation 0.5).
Table at p = 0.85, columns n | ±margin (pts): 50 | 9.9; 200 | 4.9; 400 | 3.5; 700 | 2.6; 1,000 | 2.2. Horizontal bar per row, bar length ∝ margin, the 200 row annotated "a 5-pt drop is inside the noise".

**Slide 9 · CI gate config (template)**
Kicker: 08 / TEMPLATE · CI GATE
Headline: Two sets, two triggers, explicit floors
Body: Fast smoke set on every change; full set before merge.
Code block (mono, valid YAML):
```yaml
eval_gate:
  smoke: {set: smoke_v3, n: 50, on: every_commit}
  full:  {set: golden_v3, n: 700, on: pre_merge}
  compare: paired_vs_production
  block_if:
    paired_drop_pts: 3.0
    slice_floor:
      high_risk: 0.90
      edge_cases: 0.80
    judge_human_kappa_below: 0.6
```
Caption: "Thresholds are examples; set them from your margin table."

**Slide 10 · Sources**
Kicker: SOURCES
Headline: Read the originals
Body list (mono, small): Zheng et al. 2023, NeurIPS, arxiv.org/abs/2306.05685 · Panickssery, Bowman, Feng 2024, arxiv.org/abs/2404.13076 · Shankar et al. 2024, UIST, arxiv.org/abs/2404.12272 · Miller 2024, arxiv.org/abs/2411.00640 · Landis & Koch 1977, Biometrics 33:159-174 · Cohen 1960, Educational and Psychological Measurement 20:37-46. Derived numbers: formulas shown on slides 6 and 8.
Footer: THINKSAFARI · Beyond the AI Hype

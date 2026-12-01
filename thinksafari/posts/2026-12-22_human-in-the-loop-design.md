# Dec 22 (Tue) · 11:00 IST · AI PM · Framework + PDF

## POST

A human reviewer behind your AI does not mean its errors get caught.

When decision support gave wrong advice, clinicians were 26% more likely to decide wrongly (Goddard et al., JAMIA 2012).

"Human in the loop" often sits in a spec as a control that switches on. In practice reviewers are a second system, with their own capacity and error rate. Five decisions shape it.

1. Route by risk × confidence.
Confidence comes from the model. Risk comes from the business: amount, customer tier, regulatory exposure.
Low risk, high confidence: automate, audit a 1-2% random sample.
Low risk, low confidence: automate, review asynchronously in batches.
High risk, high confidence: one-click human confirmation.
High risk, low confidence: full review by the most experienced queue.
A $40 invoice at 0.70 confidence and a $400,000 one at 0.95 should not take the same path.

2. Size the queue before you pick the threshold.
20,000 documents a day, 15% routed to review, 90 seconds each:
3,000 × 90 s = 75 reviewer-hours a day, about 13 people at 6 focused hours each.
Route 25% instead and it's 125 hours, about 21 people.
The confidence threshold is a staffing decision. Set it with the operations lead, and staff for peak days, not the average.

3. Design against automation bias.
Studies in Goddard's review saw a correct first answer switched to a wrong one after consulting the system in 6-11% of cases. Dell'Acqua et al. (2023, 758 BCG consultants) found people using GPT-4 on a task outside its capability were 19 percentage points less likely to get it right. Bansal et al. (CHI 2021) found AI explanations raised acceptance of the AI's recommendation whether it was right or wrong.
The EU AI Act (Article 14) now requires that people overseeing high-risk systems stay aware of this tendency.
Countermeasures: seed known-wrong items into the queue and track the catch rate. For high-risk items, show the source before the model's answer (my read: a first look anchors). And treat an override rate near zero as a warning sign, not a win.

4. Close the override loop.
Every override is a labelled example. Each week, move them into the eval set as their own slice, find the pattern, fix the prompt, retriever or threshold, and check that the slice's override rate falls.

5. Measure the reviewers.
Double-review about 5% of items and compute Cohen's kappa between reviewers. If reviewers agree with each other less often than the model agrees with either of them, fix the guideline before you blame the model.

The full HITL Design Checklist, with the routing matrix and queue worksheet, is in the PDF 👇

What override rate does your review queue run at today, and at what level would you start to suspect rubber-stamping?

#AIProductManagement #HumanInTheLoop #ResponsibleAI

## FIRST COMMENT

Sources and the maths:
• Goddard, Roudsari, Wyatt, "Automation bias: a systematic review", JAMIA 2012 (RR 1.26, 95% CI 1.11-1.44; negative consultations 6-11%): pmc.ncbi.nlm.nih.gov/articles/PMC3240751
• Dell'Acqua et al., Harvard Business School working paper 24-013 / SSRN 2023 (758 BCG consultants; −19 pp correctness outside the frontier): papers.ssrn.com/abstract=4573321
• Bansal et al., "Does the Whole Exceed its Parts?", CHI 2021: arxiv.org/abs/2006.14779
• EU AI Act, Article 14(4)(b), human oversight and automation bias: artificialintelligenceact.eu/article/14
• Cohen, "A coefficient of agreement for nominal scales", 1960
Derived: 20,000 × 0.15 = 3,000 items × 90 s = 75 h ÷ 6 h = 12.5 → 13 reviewers. At 25%: 5,000 × 90 s = 125 h ÷ 6 = 20.8 → 21. Volumes and handling time are illustrative.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Effect sizes quoted with conditions; Dell'Acqua units checked (percentage points) |
| Depth of insight | 18/20 | Treats review as a system with capacity and error; threshold reframed as staffing |
| Practical usefulness | 19/20 | Routing matrix, queue arithmetic, seeded-error audit, kappa check; PDF checklist |
| Clarity | 13/15 | Five sections is a lot for mobile; each opens with a one-line rule |
| Research quality | 9/10 | Meta-analysis, field experiment, CHI study, regulation |
| Writing & presentation | 8/10 | Within length; opinion labelled |
| **Total** | **91** | Passes (≥88) |

## PDF SPEC

documentTitle: THINKSAFARI HITL Design Checklist (33 chars)
Format: 1080×1350 LinkedIn document carousel, 8 slides, ThinkSafari identity (Paper #F5F2EA, Ink #17191C, Forest #243B35, Lime accent only on Forest/Ink).

**Slide 1 · Cover**
Kicker (mono): THINKSAFARI · HITL DESIGN CHECKLIST
Headline: Human review is a system. Design it.
Body: Routing, capacity, automation bias, override loops and reviewer agreement, as a checklist you can run before launch.
Footer: Beyond the AI Hype · Dec 2026

**Slide 2 · Route by risk × confidence**
Kicker: 01 / ROUTING MATRIX
Headline: Two axes decide the path
Body: Confidence comes from the model. Risk comes from the business: amount, customer tier, regulation.
Diagram: 2×2 grid. X-axis "Model confidence" (low → high), Y-axis "Business risk" (low ↑ high). Cells: bottom-right "Low risk · High conf → Automate, audit 1-2%"; bottom-left "Low risk · Low conf → Automate, async batch review"; top-right "High risk · High conf → One-click confirm"; top-left (Forest fill, Lime text) "High risk · Low conf → Full senior review".

**Slide 3 · Queue sizing worksheet**
Kicker: 02 / CAPACITY
Headline: Your threshold is a staffing decision
Body: Reviewers = volume × routed share × seconds per item ÷ 3,600 ÷ focused hours per person.
Table (mono, right-aligned), 20,000 items/day, 90 s each, 6 focused h/person; columns Routed share | Items | Hours/day | Reviewers: 10% | 2,000 | 50 | 8.3; 15% | 3,000 | 75 | 12.5; 25% | 5,000 | 125 | 20.8. Caption: "Staff for peak days. Illustrative volumes."

**Slide 4 · The evidence on automation bias**
Kicker: 03 / WHY REVIEWERS MISS ERRORS
Headline: People defer to confident machines
Body: Four findings to quote when someone says "a human checks it".
Four stat tiles (2×2): "1.26× risk of a wrong decision after wrong advice (Goddard 2012, meta-analysis)" · "6-11% negative consultations: a correct first answer changed to wrong (Goddard 2012)" · "−19 pp correct on a task outside GPT-4's frontier (Dell'Acqua 2023, n=758)" · "Explanations raised acceptance, right or wrong (Bansal, CHI 2021)".

**Slide 5 · Countermeasures checklist**
Kicker: 04 / DESIGN AGAINST BIAS
Headline: Make rubber-stamping visible
Body: The EU AI Act, Art. 14(4)(b), expects overseers to stay aware of automation bias.
Checklist (6 boxes): Seed 1-2% known-wrong items, track catch rate · Show source before model answer on high-risk items · Alert when a reviewer's override rate nears 0% · Cap session length on high-risk queues · Require a reason code on every override · Rotate reviewers across slices.

**Slide 6 · The override loop**
Kicker: 05 / FEEDBACK
Headline: Every override is a labelled example
Body: Close the loop weekly, or the same errors return.
Diagram: circular flow of 5 boxes with clockwise arrows: [Reviewer overrides + reason code] → [Weekly triage: cluster by reason] → [Add to eval set as new slice] → [Fix prompt / retriever / threshold] → [Re-run eval, ship] → back to first box. Centre label: "Metric: override rate per slice, week over week".

**Slide 7 · Measure the reviewers**
Kicker: 06 / REVIEWER QUALITY
Headline: Audit the auditors with four numbers
Body: If reviewers disagree with each other, the guideline is the bug.
Table, columns Metric | How | Warning sign: "Inter-reviewer kappa" | double-review ~5% | below ~0.6; "Seeded-error catch rate" | 1-2% planted items | below 90%; "Override rate per reviewer" | from logs | near 0% or 3× team median; "Seconds per item" | from logs | far below team median.

**Slide 8 · Sources**
Kicker: SOURCES
Headline: Read the originals
Body list (mono, small): Goddard, Roudsari, Wyatt 2012, JAMIA 19(1):121-127 · Dell'Acqua et al. 2023, SSRN 4573321 · Bansal et al. 2021, CHI, arxiv.org/abs/2006.14779 · EU AI Act Art. 14, artificialintelligenceact.eu/article/14 · Cohen 1960, Educ. Psychol. Meas. 20:37-46 · Landis & Koch 1977, Biometrics 33:159-174. Queue arithmetic: formula on slide 3. Thresholds on slides 5 and 7 are illustrative.
Footer: THINKSAFARI · Beyond the AI Hype

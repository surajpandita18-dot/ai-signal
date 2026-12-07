# Dec 14 (Mon) · 11:00 IST · AI PM · Opinion + evidence

## POST

The extraction model is 95% accurate. The finance team still opens every invoice.

Both are true. The 95% was measured per field. The work happens per document.

My read: aggregate accuracy is the most misleading number in enterprise AI reviews. The number is usually correct. It answers a question nobody running the process is asking.

Do the arithmetic. An invoice has 20 fields, and each one is extracted correctly 99% of the time.
Chance all 20 are right: 0.99^20 ≈ 82%.
At 95% per field: 0.95^20 ≈ 36%.

So "95% accurate" can mean roughly two in three invoices need a person to fix something. The AP clerk never experiences field accuracy. They experience documents that are done or not done.

A caveat that cuts the other way: field errors are not independent. They cluster on bad scans and odd layouts, so true document-level accuracy is often higher than the independent estimate. That is a reason to measure it directly, not to assume either number.

Three more ways the headline misleads.

Severity. A wrong postcode and a wrong payment amount each count as one error. They don't cost the same. Elkan (IJCAI 2001) set out the principle: choose the decision that minimises expected cost, which shifts once error costs are unequal.

Base rates. Say 2% of invoices are duplicates. A detector that never flags anything scores 98% accuracy and catches zero duplicates. Saito and Rehmsmeier (PLOS ONE 2015) showed that on imbalanced data, precision-recall gives a truer picture than ROC. Plain accuracy is worse than both.

Hidden slices. Oakden-Rayner et al. (2019) found medical imaging models with relative performance gaps above 20% on clinically important subsets the overall score concealed. The enterprise version: scanned pages, a new vendor, a second language.

What to put on the leadership slide instead:

1. Straight-through rate: share of documents finished with zero human touch.
2. Critical-error rate inside that share: wrong amounts or bank details nobody caught. This is the number that becomes money.
3. Human minutes per 100 documents, review of flagged ones included.
4. The same three for your worst slice.

These numbers pull against each other, and that is the point. Loosen the confidence threshold and straight-through rises, and so does critical error. Leadership can make that trade deliberately only if both are on the slide.

Keep accuracy on the engineering dashboard. Just don't let it be the number that decides a launch.

If you could swap one metric out of your AI feature's exec review, which would you drop and what would replace it?

#AIProductManagement #DocumentAI #LLMEvals

## FIRST COMMENT

Sources and the maths:
• Elkan, "The Foundations of Cost-Sensitive Learning", IJCAI 2001: ijcai.org/proceedings/2001/133
• Saito & Rehmsmeier, "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets", PLOS ONE 2015: doi.org/10.1371/journal.pone.0118432
• Oakden-Rayner, Dunnmon, Carneiro, Ré, "Hidden Stratification Causes Clinically Meaningful Failures in Machine Learning for Medical Imaging", ML4H 2019 / ACM CHIL 2020: arxiv.org/abs/1909.12475
Derived: 0.99^20 = 0.818; 0.95^20 = 0.358 (assumes independent field errors; correlated errors raise the real figure). Duplicate example: 2% base rate, "never flag" = 98% accuracy, 0% recall.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Arithmetic correct; independence assumption stated and its direction explained |
| Depth of insight | 18/20 | Moves from metric critique to a replacement slide with the trade-off visible |
| Practical usefulness | 18/20 | Four metrics a PM can put in the next review |
| Clarity | 14/15 | One worked number carries the argument |
| Research quality | 9/10 | Three peer-reviewed sources, one per sub-claim |
| Writing & presentation | 8/10 | Opinion clearly labelled; prose-led |
| **Total** | **91** | Passes (≥88) |

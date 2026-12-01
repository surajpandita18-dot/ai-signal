# 95% accuracy, still a product failure: research brief (2026-12-01)
Question: Why does a "95% accurate" AI feature still fail as a product?
Second-level angle: Aggregate accuracy measures the wrong unit (field vs document), ignores cost asymmetry and base rates, and hides slices; leadership needs straight-through rate with a critical-error ceiling.

## Verified facts
- Cost-sensitive decisions: optimal decision minimises expected cost; threshold depends on cost matrix · Elkan, IJCAI 2001, pp. 973-978
- PR plots more informative than ROC on imbalanced data · Saito & Rehmsmeier, PLOS ONE, 4 Mar 2015
- Hidden stratification: relative performance differences > 20% on clinically important subsets · Oakden-Rayner, Dunnmon, Carneiro, Ré, ML4H@NeurIPS 2019 (arXiv 1909.12475), full version ACM CHIL 2020

## Derived numbers
- 0.99^20 = 0.818; 0.95^20 = 0.358; 0.98^20 = 0.668; 0.995^20 = 0.905 (independence assumed)
- 2% duplicate base rate, constant "not duplicate" → 98% accuracy, 0% recall

## How it works
Users and ops experience document-level outcomes (touched / untouched). Field-level accuracy compounds multiplicatively under independence; correlated errors (bad scans) concentrate failures, so true doc-level accuracy is usually above the independent estimate. Severity and base rate change which errors matter.

## Competing metrics + when each wins
- Field-level accuracy/F1: engineering diagnosis.
- Document-level exact match on critical fields: product readiness.
- Straight-through rate + critical-error rate in auto-processed share + human minutes/100 docs: leadership/ROI; show worst slice too.
- PR/recall at fixed precision: rare-event detectors.

## Limitations
- "Straight-through processing" is an industry term, not from a cited paper; defined in-post.
- Independence estimate is a bound for illustration, not a prediction.

## What a reader can try
Compute doc-level exact match on critical fields from existing eval logs and compare with field accuracy; compute the never-flag baseline for any rare-event detector.

## Sources
ijcai.org/proceedings/2001/133 · doi.org/10.1371/journal.pone.0118432 · arxiv.org/abs/1909.12475

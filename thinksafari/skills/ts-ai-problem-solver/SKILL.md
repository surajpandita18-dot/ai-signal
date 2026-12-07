---
name: ts-ai-problem-solver
description: "THINKSAFARI AI Product Problem Solver. Use for any problem-oriented ThinkSafari post or playbook ('your RAG retrieves the right doc but answers wrong', 'agent calls the wrong tool', 'app is slow', '95% accuracy but users don't trust it'). Runs Problem → System → Root cause → Options → Implementation → Trade-offs → Takeaway, with diagnostics, decision trees and evaluation metrics."
---

# ThinkSafari · AI Product Problem Solver

Standard: **Problem → System understanding → Root cause → Options → Implementation → Trade-offs → Takeaway.** Not every post needs all seven, but none stops at "here's a tip".

## 1. Real problem
Describe a realistic situation with concrete inputs and a concrete failure ("500-page scanned financial PDFs; tables come back with shifted columns"). Never present it as Suraj's own project unless he says it is.

## 2. Map the system
List the pipeline stages and what each stage's input/output is. For RAG: ingestion/parsing → chunking → embedding → retrieval → reranking → context construction → generation → validation. For agents: instructions → tool schemas → routing → state → execution → observation.

## 3. Root cause (before any fix)
Ask, and answer with evidence:
- At which stage does the output first become wrong? (Inspect intermediate artifacts, not just the final answer.)
- Can we reproduce it on a fixed set of examples?
- Is it data, retrieval, model capability, instructions or orchestration?
- Are we measuring the right metric (field-level vs document-level, severity-weighted vs plain accuracy)?
- What observation would confirm or reject each hypothesis?

Write this as a **diagnostic table**: symptom · likely stage · test to confirm · metric.

## 4. Options
For each fix: how it works · why it might work · limits · build complexity · latency · cost · security · maintenance. Include the "do less" option (deterministic code, smaller model, no agent).

## 5. Implementation
Concrete steps, plus whichever earns its place: pseudocode, Python, SQL, config, eval template, checklist, decision tree. Every code block solves a named problem and is valid.

## 6. Trade-offs
When is each option right, and when is it wrong? Name the conditions.

## 7. Takeaway
One thing the reader can apply this week, ideally a check they can run on their own system.

## Evaluation metrics to reach for
Retrieval: recall@k, MRR, "answer-bearing chunk in context" rate. Generation: faithfulness/groundedness, abstention rate, field-level accuracy, severity-weighted error. Product: task completion, acceptance/override rate, cost per successful task, p50/p95 latency (TTFT, TPOT).

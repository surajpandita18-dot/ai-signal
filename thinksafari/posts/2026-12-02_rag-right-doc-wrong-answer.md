# Dec 2 (Wed) · 11:00 IST · AI in Production · Playbook + PDF

## POST

Your RAG system retrieved the right document. The answer is still wrong.

Don't touch the prompt yet.

"Retrieved the right document" hides four separate places where the answer can break. Each one has a different fix, and a different 5-minute test.

1. Right document, wrong chunk.
The chunker split the table away from its header, so the number arrived without the label that explains it.
Test: is the answer-bearing sentence literally present in what you sent to the model?

2. Right chunk, cut before the model saw it.
It was retrieved, then dropped by the reranker or the top-k cut-off.
Test: log the chunk list after retrieval, after reranking, and in the final prompt. Find where it disappears.

3. Right chunk, wrong position.
Liu et al. ("Lost in the Middle", TACL 2024) found models use information best when it sits at the start or end of a long context, and worst in the middle.
Test: move the key chunk to the top. If the answer fixes itself, the problem is context construction, not retrieval.

4. Right chunk, right position, model still contradicts it.
That's a faithfulness problem.
Test: split the answer into claims and check each against the context (the "faithfulness" idea from the Ragas paper, Es et al. 2023). Fix with "answer only from the context, quote it, or say you don't know".

One upstream fix worth knowing: chunks often lose their meaning on their own ("revenue grew 3%", but whose?). Anthropic's contextual retrieval adds a short document-level context to each chunk before indexing. On their benchmarks it cut failed top-20 retrievals by 49%, and by 67% with reranking. Your mileage will depend on your data.

The habit that makes all of this possible: log the context at every stage, not just the final answer. One failing question, four checkpoints, and you'll know which team should fix it.

I put the full diagnosis flow, with the tests and metrics for each stage, into a playbook 👇

Which stage has bitten you hardest in production: chunking, reranking cut-offs, context ordering, or the model ignoring what it was given?

#RAG #AIEngineering #LLMOps

## FIRST COMMENT

Sources:
• Liu et al., "Lost in the Middle: How Language Models Use Long Contexts", TACL 2024: aclanthology.org/2024.tacl-1.9
• Es et al., "Ragas: Automated Evaluation of Retrieval Augmented Generation", 2023: arxiv.org/abs/2309.15217
• Anthropic, "Introducing Contextual Retrieval" (2024): anthropic.com/news/contextual-retrieval. Note: the 49% / 67% figures are top-20 retrieval failure rates on Anthropic's evaluation datasets.

## ATTACHMENT
THINKSAFARI RAG Debugging Playbook (PDF, document post)

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Each stage and test correct; benchmark caveat stated |
| Depth of insight | 18/20 | Splits "retrieval worked" into 4 testable failure points |
| Practical usefulness | 19/20 | Every stage has a test someone can run today; PDF adds depth |
| Clarity | 14/15 | Numbered stages, same shape each time |
| Research quality | 9/10 | Three primary sources |
| Writing & presentation | 8/10 | ~2,090 characters, within limit |
| **Total** | **92** | Passes |

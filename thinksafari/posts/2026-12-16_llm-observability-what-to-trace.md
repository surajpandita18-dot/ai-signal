# Dec 16 (Wed) · 11:00 IST · AI in Production · Checklist

## POST

A user says the answer was wrong. Your trace shows one span: "chat gpt-4.1, 4.2 s".

That span can tell you it was slow. It cannot tell you why it was wrong.

News first. On 21 November, OpenTelemetry's GenAI semantic conventions moved to their own repository and shipped v0.1.0, still marked "Development", with breaking changes. The gen_ai.client.token.usage histogram is gone, replaced by separate input and output token metrics. If your dashboards query the old names, pin a version.

What to trace, one span per stage:

1. Retrieval. The query, top_k, and the IDs and scores of what came back (gen_ai.retrieval.documents). Log the index version too, or you cannot replay last week's answer.

2. Rerank. Which chunk IDs went in, which came out, and the cut-off. No convention exists for this yet; use your own namespace.

3. Prompt build. gen_ai.prompt.name and gen_ai.prompt.version, plus token counts per section: system, history, retrieved context. Silent prompt growth shows up here first.

4. Model call. Log both gen_ai.request.model and gen_ai.response.model: an alias you request can resolve to a dated snapshot. Then temperature, max tokens, reasoning level, input, output, cached and reasoning tokens, finish_reasons, and time to first chunk. A finish reason of "length" means the answer was cut off, and users report that as wrong.

5. Tool calls. One execute_tool span per call, with gen_ai.tool.name, the call ID, error.type, and arguments (opt-in, since they can hold user data).

6. Cost. Tokens × a versioned price table, computed at write time. Prices change; your history shouldn't.

7. Feedback and evals. The spec has a gen_ai.evaluation.result event, parented to the span it judges or linked by gen_ai.response.id. That link turns a thumbs-down into a replayable test case.

Two traps.

Sampling. Head sampling decides before anything interesting happens. Tail sampling in the Collector can keep every error, every slow trace and a baseline percentage. But it waits 30 seconds by default, and user feedback usually arrives later. So record feedback as its own event keyed by response ID, not as a reason to keep the trace.

Content and PII. The spec says instrumentations should not capture prompts and outputs by default. For production it recommends storing content externally and putting a reference on the span (gen_ai.input.messages_ref). Add the Collector's redaction processor as a second line: it drops any attribute not on your allow-list.

My read: the test of your tracing is simple. Pick one bad answer from last week. Can you rebuild the exact prompt, chunks and model settings that produced it?

Which attribute did you add only after an incident made you wish you had it?

#LLMOps #OpenTelemetry #AIEngineering

## FIRST COMMENT

Sources:
• OpenTelemetry GenAI semantic conventions (new repo, v0.1.0, Nov 2026; changelog lists the breaking renames): github.com/open-telemetry/semantic-conventions-genai
• Old location, now marked "Moved": github.com/open-telemetry/semantic-conventions/tree/main/docs/gen-ai
• Inference span attributes: github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md
• Retrieval span: …/docs/gen-ai/retrieval.md · Evaluation event: …/docs/gen-ai/gen-ai-events.md · Content capture guidance: …/docs/gen-ai/gen-ai-spans.md
• Collector tail sampling (decision_wait default 30s): github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/tailsamplingprocessor
• Collector redaction processor: github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/redactionprocessor

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Attribute names (incl. opt-in status of tool arguments), status, release date and defaults read from the spec repo and Collector READMEs on Dec 1 2026; "no rerank convention" checked against the operation list |
| Depth of insight | 18/20 | The tail-sampling vs late-feedback timing trap and request vs response model are second-level points most checklists miss |
| Practical usefulness | 19/20 | Seven spans with exact attribute names, plus a replay test anyone can run tomorrow |
| Clarity | 13/15 | Dense with identifiers; numbered list keeps it scannable |
| Research quality | 9/10 | Primary spec + Collector docs; a fast-moving spec, flagged as Development |
| Writing & presentation | 8/10 | Within length; identifiers in plain text (LinkedIn has no code formatting) |
| **Total** | **91** | Passes (≥88) |

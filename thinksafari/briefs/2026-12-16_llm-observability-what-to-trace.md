# LLM observability: what to trace: research brief (2026-12-01)
Question: What should a production LLM trace contain so a bad answer can be explained and replayed?
Second-level angle: One span per stage with versioned inputs; the OTel GenAI conventions just moved repos and broke names (pin a version); tail sampling's decision window is shorter than feedback latency; content capture should be external by reference.

## Verified facts (fact · value · conditions · source)
- GenAI semconv moved from open-telemetry/semantic-conventions (docs/gen-ai now "Moved") to open-telemetry/semantic-conventions-genai; first standalone release v0.1.0 published 2026-11-21; depends on semantic-conventions v1.45.0 · repo README + CHANGELOG + releases API
- Status: "Development" (docs/gen-ai/README.md) · same
- Breaking: gen_ai.client.token.usage + gen_ai.token.type replaced by gen_ai.client.inference.operation.input_tokens / output_tokens histograms; inference no longer on gen_ai.client.operation.duration (use gen_ai.client.inference.duration); time_to_first_chunk metrics renamed to gen_ai.client.inference.time_to_first_chunk / time_per_output_chunk; gen_ai.usage.cache_creation.input_tokens → cache_write · CHANGELOG v0.1.0
- Added: gen_ai.prompt.version (with gen_ai.prompt.name), gen_ai.request.reasoning.level, gen_ai.retrieval.top_k, *_ref attributes for externally stored content · CHANGELOG
- Inference span attributes include gen_ai.request.model, gen_ai.response.model, gen_ai.request.temperature, max_tokens, gen_ai.usage.input_tokens/output_tokens/cache_read/cache_write/reasoning.output_tokens, gen_ai.response.finish_reasons, gen_ai.response.time_to_first_chunk, gen_ai.conversation.id, gen_ai.prompt.name/version; span name "{gen_ai.operation.name} {gen_ai.request.model}" · docs/gen-ai/client-inference.md
- Retrieval span: operation "retrieval", gen_ai.retrieval.top_k (Recommended), gen_ai.retrieval.documents (Opt-In; id + score), gen_ai.retrieval.query.text (Opt-In) · docs/gen-ai/retrieval.md
- execute_tool span: gen_ai.tool.name (Required), gen_ai.tool.call.id (conditionally required), gen_ai.tool.call.arguments (Opt-In) · docs/gen-ai/execute-tool.md
- No rerank operation in gen_ai.operation.name well-known values (chat, embeddings, execute_tool, invoke_agent, retrieval, plan, memory ops, realtime_inference, etc.) · docs/gen-ai/gen-ai-spans.md
- gen_ai.evaluation.result event: SHOULD be parented to the evaluated span or set gen_ai.response.id; attributes gen_ai.evaluation.name, score.value, score.label, explanation · docs/gen-ai/gen-ai-events.md
- Content capture: instrumentations SHOULD NOT capture instructions/inputs/outputs by default; production pattern = store externally, record references · gen-ai-spans.md "content capture"
- Tail sampling processor: policies incl. status_code, latency, string_attribute, probabilistic; decision_wait default 30s; num_traces default 50000 · collector-contrib tailsamplingprocessor README
- Redaction processor: deletes attributes not on an allow-list and masks blocked values; traces beta · collector-contrib redactionprocessor README

## Derived numbers
- None.

## How it actually works
Root span per request → child spans per stage (retrieval, rerank, prompt build, inference, execute_tool). Each carries versioned identifiers (index version, prompt version, model snapshot, price table version) so a bad answer can be reconstructed. Evaluations and feedback attach as events linked by span or response ID. Sampling decides which full traces persist; content is stored outside telemetry by reference to keep PII out of the observability backend.

## Competing approaches + when each wins
- Vendor SDK tracing (LangSmith, Langfuse, Phoenix, etc.) vs raw OTel: vendor tools are faster to start; OTel keeps portability. Many vendors ingest OTel GenAI attributes.
- Head vs tail sampling: head is cheap; tail keeps errors/slow traces but needs Collector memory and a decision window.
- Content on spans (pre-prod) vs external refs (prod).

## Limitations / open disagreements
- Spec is Development and changed names in Nov 2026; vendor support for v0.1.0 names will lag.
- Rerank and cost have no conventions; custom namespaces required.
- Claim "feedback usually arrives later than 30 s" is reasoning (users rate after reading), not a measured statistic; phrased as "usually".

## What a reader can try or inspect
- Diff your attribute names against docs/gen-ai/client-inference.md at v0.1.0.
- Collector config: tail_sampling with status_code ERROR + latency threshold + probabilistic baseline; redaction allow-list.
- Replay test: pick one bad answer; rebuild prompt, chunk IDs, model snapshot and params from the trace.

## Sources (primary first)
- github.com/open-telemetry/semantic-conventions-genai (CHANGELOG.md; docs/gen-ai/client-inference.md, retrieval.md, execute-tool.md, gen-ai-events.md, gen-ai-spans.md)
- github.com/open-telemetry/semantic-conventions/tree/main/docs/gen-ai (moved notice)
- github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/tailsamplingprocessor · …/processor/redactionprocessor

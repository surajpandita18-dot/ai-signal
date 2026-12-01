# Dec 10 (Thu) · 11:00 IST · Research · Repo breakdown + PDF

## POST

vLLM's scheduler has no idea what "prefill" or "decode" is.

Each request is just two numbers: tokens computed so far, and tokens it needs. That one design choice explains most of what you pay for.

I read vllm-project/vllm on main (1 Dec 2026). Here is where the cost lives.

vllm/v1/core/sched/scheduler.py
Every step, Scheduler.schedule() hands out a token budget. A new request gets a chunk of its prompt; a running one gets its next token. A comment in the code says it outright: no "prefill phase", no "decoding phase". Chunked prefill, prefix caching and speculative decoding all fall out of that one loop. This is continuous batching: requests join and leave between steps instead of waiting for a whole batch to finish.

vllm/v1/core/kv_cache_manager.py and block_pool.py
allocate_slots() gives a request fixed-size KV blocks (PagedAttention). If none are free, the scheduler preempts the most recently admitted running request (under the default first-come policy), frees its blocks and resets its progress to zero. It is recomputed later, partly rescued if its blocks are still in the prefix cache.

vllm/v1/core/kv_cache_utils.py
Each full block is hashed together with the hash of the block before it, so a cached block is reused only if the entire prefix matches. Freed blocks go to an LRU queue and stay reusable until evicted.

The four flags that move your bill (defaults on main):
→ gpu_memory_utilization: unset now means 1.0 with the new extensible KV cache on CUDA/ROCm, 0.92 otherwise. Whatever is left after weights becomes KV blocks, and blocks cap concurrency.
→ max_num_seqs: 1024 for vllm serve on H100-class GPUs. Raise it and throughput climbs until blocks run out. Then you get preemptions and recompute.
→ max_num_batched_tokens: the per-step token budget, 8192 on H100 for the server. Bigger budgets clear long prompts faster (better time to first token), but each step gets longer, so streaming users see inter-token latency spikes.
→ enable_prefix_caching: on by default for supported models. A shared system prompt is computed once.

Also: block_size now defaults to 64 tokens. The paper used 16 and found larger blocks hurt on its short-sequence dataset, so test it if your requests are short.

What the paper (Kwon et al., SOSP 2023) measured beyond memory waste: 2-4× throughput over FasterTransformer and Orca at the same latency, and 2.2× more concurrent requests than the best Orca variant on OPT-13B. The cost: its attention kernel ran 20-26% slower than FasterTransformer's. Fitting more requests per step more than paid for it.

Three metrics to watch: vllm:kv_cache_usage_perc, vllm:num_preemptions, and prefix cache hits vs queries. Rising preemptions mean you are buying throughput with recompute.

I mapped the files, flags and trade-offs into an 8-slide carousel 👇

When you tuned vLLM, which flag moved your cost per token most, and what did it cost you in latency?

#vLLM #LLMInference #AIInfrastructure

## FIRST COMMENT

Sources (repo read at commit 9eb94ef, 1 Dec 2026):
• Scheduler: github.com/vllm-project/vllm/blob/main/vllm/v1/core/sched/scheduler.py
• KV cache manager, block pool, hashing: github.com/vllm-project/vllm/tree/main/vllm/v1/core
• Defaults: vllm/config/cache.py (block size 64, gpu_memory_utilization 1.0 extensible / 0.92), vllm/config/scheduler.py, vllm/engine/arg_utils.py get_batch_defaults (H100 serve: 8192 tokens, 1024 seqs)
• Metrics: vllm/v1/metrics/loggers.py
• Kwon et al., "Efficient Memory Management for LLM Serving with PagedAttention", SOSP 2023: arxiv.org/abs/2309.06180 (2-4× throughput §abstract; 2.2× concurrent requests vs Orca (Oracle) §6.2; 20-26% kernel overhead §7.1; block size §7.2)
• vLLM launch post (2023): vllm.ai/blog/2023-06-20-vllm
• Anyscale, "How continuous batching enables 23x throughput" (2023): anyscale.com/blog/continuous-batching-llm-inference

## ATTACHMENT
THINKSAFARI "vLLM, read from the source" (PDF, 8-slide document post)

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | File paths, method names, defaults and metric names read from main at a pinned commit; paper numbers tied to sections; defaults are hardware- and entrypoint-dependent and stated as such |
| Depth of insight | 19/20 | Connects the scheduler's phase-less design and preemption-by-recompute to concrete cost/latency levers; avoids the 20-38% figure used on Dec 3 |
| Practical usefulness | 18/20 | Four flags with direction of effect, three metrics to alert on |
| Clarity | 13/15 | File-by-file structure; flag section is dense |
| Research quality | 10/10 | Source code at pinned commit, peer-reviewed paper, two practitioner posts |
| Writing & presentation | 7/10 | ~2,850 characters, close to the limit |
| **Total** | **91** | Passes (≥88) |

## PDF SPEC

documentTitle: vLLM, read from the source (8 slides)

Format: 1080×1350 LinkedIn document carousel, ThinkSafari identity (paper #F5F2EA, ink #17191C, forest #243B35, lime accent only on forest/ink). Space Grotesk headlines, Inter body, JetBrains Mono for paths, flags and numbers. Footer on every slide except cover: "THINKSAFARI · vLLM main @ 9eb94ef · 1 Dec 2026" + slide number.

**Slide 1 · Cover**
- Kicker (mono): RESEARCH · REPO BREAKDOWN
- Headline: vLLM, read from the source
- Body: Where the scheduler, the KV block manager and four config flags live, and what each one does to throughput, latency and your GPU bill. Read on main, 1 Dec 2026.
- Visual: forest panel with a mono file tree fragment: vllm/v1/core/sched/scheduler.py, vllm/v1/core/kv_cache_manager.py, vllm/v1/core/block_pool.py (lime underline on "core").

**Slide 2 · The file map**
- Kicker: 01 · WHERE THINGS LIVE
- Headline: Five files decide who gets the GPU
- Body: The engine core calls the scheduler once per step. The scheduler asks the KV cache manager for blocks. The block pool owns every block and the prefix-cache lookup. Workers run the model.
- Diagram (left→right boxes, labelled arrows):
  [EngineCore · vllm/v1/engine/core.py] →"step()"→ [Scheduler · v1/core/sched/scheduler.py] →"allocate_slots()"→ [KVCacheManager · v1/core/kv_cache_manager.py] →"get / free blocks"→ [BlockPool · v1/core/block_pool.py] →"LRU queue + hash map"→ [kv_cache_utils.py · FreeKVCacheBlockQueue, hash_block_tokens]
  Second row: Scheduler →"SchedulerOutput (tokens per request)"→ [GPU worker · vllm/v1/worker/gpu_worker.py].

**Slide 3 · One loop, no phases**
- Kicker: 02 · CONTINUOUS BATCHING
- Headline: Every request just catches up
- Body: Each step has a token budget (max_num_batched_tokens). Running requests get their next token; new ones get a prompt chunk. Requests join and leave between steps. Prefill and decode share the same batch.
- Diagram: horizontal bar = "Step budget: 8,192 tokens". Segments: R1 decode 1 · R2 decode 1 · R3 decode 1 · … (thin slivers, label "~100 running requests × 1 token") · R4 prompt chunk 2,000 · R5 prompt chunk (rest of budget, ~6,000). Under it, mono caption: num_computed_tokens → num_tokens. Small quote box: There's no "decoding phase" nor "prefill phase" in the scheduler. (scheduler.py)

**Slide 4 · Blocks and preemption**
- Kicker: 03 · KV CACHE MANAGER
- Headline: Out of blocks? Someone starts over
- Body: allocate_slots() returns no blocks when the pool is empty. The scheduler then preempts the most recently admitted running request (FCFS), frees its blocks and sets its progress to zero. It is recomputed later.
- Diagram (top→bottom flowchart): [Request needs N new tokens] → [allocate_slots()] → diamond "free blocks?" → yes → [Schedule this step] ; no → [Preempt running[-1]] → [Free its blocks] → [num_computed_tokens = 0] → [Back to waiting queue] → loop arrow to "allocate_slots()". Side note: "Freed blocks keep their hash: recompute may hit the prefix cache."

**Slide 5 · Prefix caching**
- Kicker: 04 · BLOCK HASHING
- Headline: A block is reused only with its whole prefix
- Body: Each full block's hash includes the previous block's hash. Two requests sharing a system prompt share its blocks; they split at the first different block. Freed blocks wait in an LRU queue until evicted.
- Diagram: two rows of 64-token blocks. Row A: [B0 h0] [B1 h1] [B2 h2] [B3 h3a]. Row B: [B0 h0] [B1 h1] [B2 h2] [B3 h3b]. B0-B2 shaded forest with label "shared: system prompt, computed once". Formula strip (mono): h_i = hash(h_{i-1}, tokens_i). Footnote: default hash sha256; xxhash is faster but the docs warn about collision risk in multi-tenant use.

**Slide 6 · Four flags, four trade-offs**
- Kicker: 05 · CONFIG
- Headline: The flags that move your bill
- Table (mono, hairlines; columns: Flag · Default on main · Raise it → · Cost):
  - gpu_memory_utilization · unset → 1.0 (extensible KV cache) / 0.92 · more KV blocks, more concurrency · less headroom for other processes on the GPU
  - max_num_seqs · 1024 (vllm serve, H100-class) · more requests per step, higher throughput · preemptions once blocks run out; higher inter-token latency
  - max_num_batched_tokens · 8192 (vllm serve, H100) · long prompts finish faster, better TTFT · longer steps, ITL spikes for streaming users
  - enable_prefix_caching · on (supported models) · shared prefixes computed once · memory held by cached blocks (evicted LRU)
- Note line: block_size default is 64 tokens (paper: 16). Defaults differ on A100, smaller GPUs and offline LLM() use.

**Slide 7 · What the paper measured, what to watch**
- Kicker: 06 · EVIDENCE + METRICS
- Headline: Faster overall, slower per kernel
- Left column, numbers (Kwon et al., SOSP 2023): 2-4× throughput vs FasterTransformer and Orca at same latency · 2.2× more concurrent requests than Orca (Oracle), OPT-13B, ShareGPT · 20-26% slower attention kernel vs FasterTransformer · beam search memory saved by block sharing: 37.6-55.2% (Alpaca) · block size 16-128 best on ShareGPT; larger blocks hurt on short Alpaca sequences.
- Right column, "Alert on" (mono): vllm:kv_cache_usage_perc (near 1.0 = no headroom) · vllm:num_preemptions (rising = paying in recompute) · vllm:prefix_cache_hits ÷ vllm:prefix_cache_queries (low = prompts don't share prefixes).

**Slide 8 · Sources**
- Kicker: SOURCES
- Headline: Read it yourself
- Body (mono list): github.com/vllm-project/vllm @ 9eb94ef (1 Dec 2026): vllm/v1/core/sched/scheduler.py · vllm/v1/core/kv_cache_manager.py · vllm/v1/core/block_pool.py · vllm/v1/core/kv_cache_utils.py · vllm/config/cache.py · vllm/config/scheduler.py · vllm/engine/arg_utils.py · vllm/v1/metrics/loggers.py | Kwon et al., SOSP 2023, arxiv.org/abs/2309.06180 | vllm.ai/blog/2023-06-20-vllm | anyscale.com/blog/continuous-batching-llm-inference
- Footer: THINKSAFARI · Beyond the AI Hype

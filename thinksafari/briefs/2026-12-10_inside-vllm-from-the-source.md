# Inside vLLM: PagedAttention and continuous batching · research brief (2026-12-01)

Question: Where in vLLM's code do scheduling and KV memory decisions happen, and which flags change throughput, latency and cost?
Second-level angle: The V1 scheduler is phase-less (token budget per step), preemption means recompute, and four flags (plus block size) set how many sequences share a GPU. The Dec 3 post already used the 20-38% memory figure; this one uses other paper numbers.

## Verified facts (fact · value · conditions · source)
Repo: github.com/vllm-project/vllm, main at commit 9eb94ef3d87a33f7acc16c7de1d7b745d72d6d78 (2026-12-01T02:03Z), read via raw.githubusercontent.com and gh api.
- vllm/v1/core/sched/scheduler.py · class Scheduler, schedule(); comment NOTE(woosuk): "There's no 'decoding phase' nor 'prefill phase' in the scheduler"; each request has num_computed_tokens catching up to num_tokens_with_spec; covers chunked prefill, prefix caching, spec decode · token_budget = self.max_num_scheduled_tokens
- Preemption · when kv_cache_manager.allocate_slots() returns None: PRIORITY policy preempts max (priority, arrival_time); FCFS preempts self.running[-1]; _preempt_request() frees blocks, status PREEMPTED, num_computed_tokens = 0
- vllm/v1/core/kv_cache_manager.py · class KVCacheManager; allocate_slots(), get_computed_blocks(), free() frees blocks in reverse order so tail blocks evict first
- vllm/v1/core/block_pool.py · class BlockPool: free_block_queue in eviction order; cached_block_hash_to_block map for prefix caching; free_blocks() keeps hashed blocks as LRU-evictable
- vllm/v1/core/kv_cache_utils.py · FreeKVCacheBlockQueue (doubly linked list, LRU, ties: block with more hash tokens first); hash_block_tokens(hash_function, parent_block_hash, curr_block_token_ids, extra_keys)
- vllm/config/cache.py · DEFAULT_BLOCK_SIZE = 64; DEFAULT_GPU_MEMORY_UTILIZATION = 0.92; gpu_memory_utilization default None → 1.0 if enable_extensible_kv_cache (default on CUDA/ROCm) else 0.92; enable_prefix_caching field default True (engine resolves to model support); prefix_caching_hash_algo default "sha256" (xxhash warned for multi-tenant collision risk); kv_cache_memory_bytes overrides gpu_memory_utilization
- vllm/config/scheduler.py · class defaults max_num_batched_tokens 2048, max_num_seqs 128 ("mainly for convenience when testing"); enable_chunked_prefill True; policy "fcfs"; async_scheduling
- vllm/engine/arg_utils.py get_batch_defaults · ≥160 GiB (B200/B300): 16384 tokens, 1024 seqs; ≥70 GiB non-A100 (H100/H200): LLM class 16384 / OpenAI server 8192 tokens, 1024 seqs; else: 8192 / 2048 tokens, 256 seqs; comment: large max_num_batched_tokens reduces A100 throughput (PR #17885)
- vllm/v1/metrics/loggers.py · vllm:kv_cache_usage_perc, vllm:num_preemptions, vllm:prefix_cache_hits, vllm:prefix_cache_queries, vllm:time_to_first_token_seconds, vllm:inter_token_latency_seconds
- Other paths: vllm/v1/engine/core.py (EngineCore), vllm/v1/worker/gpu_worker.py, vllm/v1/worker/extensible_kv_cache.py
- Kwon et al., SOSP 2023 (arXiv 2309.06180): 2-4× throughput vs FasterTransformer and Orca at same latency (abstract); ShareGPT OPT: 1.7-2.7× vs Orca (Oracle), 2.7-8× vs Orca (Max), up to 22× vs FasterTransformer (§6.2); 2.2× more concurrent requests than Orca (Oracle), 4.3× vs Orca (Max), OPT-13B ShareGPT (§6.2); sharing saves 6.1-9.8% (parallel sampling) and 37.6-55.2% (beam search) on Alpaca, 16.2-30.5% / 44.3-66.3% on ShareGPT (§6.3); attention kernel 20-26% higher latency than FasterTransformer (§7.1); default block 16; 16-128 best on ShareGPT, larger blocks degrade on Alpaca (§7.2); recompute vs swap comparable at block 16-64, swap poor at small blocks (§7.3); OPT-13B KV ≈ 800 KB/token (§3)
- vLLM launch blog (2023): <4% memory waste; up to 24× vs HF, 3.5× vs TGI (LLaMA-7B A10G, LLaMA-13B A100-40GB, ShareGPT)
- Anyscale (Daniel et al., 2023): continuous batching up to 23× vs naive static batching (vLLM, OPT-13B, A100-40GB); 8× for continuous batching alone in TGI/Ray Serve

## Derived numbers
None beyond reading defaults; all figures quoted from code or paper.

## How it actually works
Each engine step, the scheduler spends a token budget first on running requests (one token each, or more with spec decode / remaining prompt chunks), then admits waiting requests, chunking long prompts to fit. For each, KVCacheManager.allocate_slots() tries to reserve blocks; prefix-cache hits come from hashed full blocks (hash chained to the parent). If allocation fails, the scheduler preempts and the victim restarts from zero tokens, though its freed blocks remain in the LRU cache and may hit on recompute. Iteration-level batching means requests enter and exit every step.

## Competing approaches + when each wins
- Larger max_num_batched_tokens: offline / long-prompt throughput; hurts ITL.
- Smaller budget / max_num_active_seqs: interactive streaming latency.
- Prefix caching: shared system prompts, multi-turn chat; little value for unique prompts.
- Swap vs recompute: V1 recomputes; KV offloading connectors exist for tiered caching.

## Limitations / open disagreements
- Defaults depend on hardware, entrypoint (LLM class vs server) and change across releases; pinned to commit.
- Paper results are on OPT/LLaMA-1 era models and 2023 baselines; modern stacks have closed some gaps.
- Block size default 64 vs paper's 16: kernels changed; paper's ablation may not transfer. Stated as "test it".

## What a reader can try or inspect
- Read scheduler.py schedule() from line ~735; kv_cache_manager.py allocate_slots(); block_pool.py free_blocks().
- Alert on vllm:num_preemptions and vllm:kv_cache_usage_perc; compute prefix hit rate from hits ÷ queries.
- Sweep max_num_batched_tokens (2048 / 8192 / 16384) and watch TTFT vs ITL p95.

## Sources (primary first)
github.com/vllm-project/vllm (commit 9eb94ef) · arxiv.org/abs/2309.06180 · vllm.ai/blog/2023-06-20-vllm · anyscale.com/blog/continuous-batching-llm-inference

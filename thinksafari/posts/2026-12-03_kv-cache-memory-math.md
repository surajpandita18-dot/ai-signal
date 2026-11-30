# Dec 3 (Thu) · 11:00 IST · Under the Hood · Worked example

## POST

Your 8B model fits on the GPU easily. Your 60th concurrent user doesn't.

The reason is a memory cost most product plans never budget for: the KV cache.

When a model generates text, every new token needs to "look back" at all the tokens before it. Recomputing that history every step would be wasteful, so the model stores two vectors (a key and a value) per token, per layer. That stored history is the KV cache. It grows with every token in the conversation.

You can work out its size from the model's config file:

KV cache per token = 2 (key + value) × layers × KV heads × head size × bytes per number

For Llama 3 8B: 2 × 32 × 8 × 128 × 2 bytes = 131,072 bytes.

That's 128 KB per token. An 8,192-token conversation needs about 1 GB, just for its cache.

Now put it on an 80 GB H100. The weights take about 16 GB. Even if all of the remaining space went to cache, you'd fit roughly 60 full-length 8K conversations at once. Real numbers are lower once activations and overhead are counted.

Two details make this interesting.

Llama 3 already uses grouped-query attention: 8 KV heads shared across 32 query heads. Without that, the cache would be 4× bigger.

And how you allocate this memory matters as much as how much you need. The vLLM paper (Kwon et al., SOSP 2023) found that earlier serving systems used only 20-38% of their reserved KV-cache memory for actual tokens, because they reserved space for the maximum length up front. PagedAttention allocates it in small blocks on demand, and delivered 2-4× higher throughput.

What a product owner should take from this:

→ Max context length is a capacity decision, not just a feature. Doubling it per user can halve how many users one GPU serves.

→ Long chats are expensive even when the replies are short.

→ Ask your infra team about prefix caching (one shared system prompt, cached once) and FP8 KV cache (half the bytes per token, with a quality check).

Do you set your max context length based on what the model supports, or what your GPUs can serve at peak traffic?

#LLM #AIInfrastructure #AIProductManagement

## FIRST COMMENT

Sources and the maths:
• Llama 3 8B config (num_hidden_layers 32, num_key_value_heads 8, num_attention_heads 32, hidden_size 4096 → head size 128, BF16): huggingface.co/NousResearch/Meta-Llama-3-8B/blob/main/config.json
• Kwon et al., "Efficient Memory Management for LLM Serving with PagedAttention", SOSP 2023: arxiv.org/abs/2309.06180 (20.4%-38.2% of KV-cache memory held actual token states in existing systems; 2-4× throughput)
• H100 SXM 80 GB: nvidia.com/en-us/data-center/h100
Derived: 131,072 B × 8,192 tokens = 1 GiB; (80 − 16) GB ÷ 1 GiB ≈ 60 (upper bound).

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 24/25 | Formula and config values verified; upper bound labelled |
| Depth of insight | 18/20 | Turns an abstract mechanism into a capacity-planning decision |
| Practical usefulness | 17/20 | Clear questions to take to infra; no code needed |
| Clarity | 14/15 | One formula, one worked example |
| Research quality | 9/10 | Config + paper + datasheet |
| Writing & presentation | 8/10 | Dense middle section; reads fine on mobile |
| **Total** | **90** | Passes |

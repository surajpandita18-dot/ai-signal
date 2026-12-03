# AI Words, Part 1 of 3 (@thinksafari)

Format: cubist "two views" glossary. Each term has a PLAIN view (everyone) and a NERD view (engineers).
Slide 1 also exists as a 7.5s motion cover: `aiwords-cover.mp4` (last frame = `aiwords-slide-1.png`).
Build: `python3 build.py && node render.cjs && node anim.cjs` + ffmpeg (see session).

## Fact gate
- "Artificial intelligence" coined in the 1955 Dartmouth proposal (McCarthy, Minsky, Rochester, Shannon); workshop 1956.
- Arthur Samuel, "Some Studies in Machine Learning Using the Game of Checkers", 1959 (popularised the term).
- GPT-3: 175 billion parameters (Brown et al., "Language Models are Few-Shot Learners", 2020).
- ~4 characters of English per token: OpenAI help article on tokens.
- Transformer: Vaswani et al. (Google), "Attention Is All You Need", 2017. First GPT paper: Radford et al., OpenAI, 2018.
- Illustrations (labelled): token splits, next-word probabilities, attention arcs, neural net weights.
- "strawberry" -> str|aw|berry is the commonly shown split; slide is labelled "real splits vary by model".

## Parts 2 and 3 (planned)
Part 2, why AI gets things wrong: hallucination, context window, temperature, fine-tuning, RLHF, embeddings, RAG, inference, multimodal, diffusion.
Part 3, the buzzwords: agent, AGI, open weights, GPU, benchmark, reasoning model, alignment, distillation, MCP, vibe coding.

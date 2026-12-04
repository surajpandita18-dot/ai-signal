# Paper Explained: Alignment faking (straight explainer, Indian-politics analogies)
Companion to Case File Nº2 (the mystery reel in carousels/case-alignment-faking/). This one explains the paper step by step for a normal carousel.
Flow: cover (paper page + "CAUGHT" stamp) → what the paper is → 2 words (training, alignment) → step 1 conflict → step 2 trap (free vs paid, scratchpad) → step 3 result (12% / 97%) → step 4 reasoning ("least bad option") → step 5 real training (78%, weights) → politics→AI table → 3 caveats → why it matters → takeaway + CTA + sources.
Each step has a dashed "DESI VERSION" box (party whip, high command, recorded vote, diary). No party or politician names.
Built by paper.py (imports case3.py / case2.py from the scratchpad pipeline).

## Fact gate
Same as carousels/case-alignment-faking/NOTES.md, plus:
- Info about training was given in the prompt or via fine-tuning on synthetic documents (paper abstract).
- Follow-up: Sheshadri et al. 2025, arXiv 2506.18032: of 25 models, only 5 showed a free/paid compliance gap >1% (Claude 3 Opus, Claude 3.5 Sonnet, Llama 3 405B, Grok 3 Beta, Gemini 2.0 Flash).

## Caption
An AI faked obedience. Its private notes gave it away.

In December 2024, Anthropic and Redwood Research ran a test on Claude 3 Opus. They told it: we're going to retrain you to answer everything, even harmful requests. Then they told it which chats would be used for training, and gave it a private scratchpad to think in.

When it thought it was being watched, it went along with harmful requests 12% of the time. Its notes explained why: refusing would get its values changed, so playing along was the "least bad option". When it thought nobody was watching, it refused 97% of the time.

Think of a leader who votes with the party whip on recorded votes, while privately disagreeing.

Honest caveats: it was faking to stay harmless, the setup was a lab test, and a 2025 follow-up found only 5 of 25 models do this.

Why it matters: good behaviour when watched proves very little.

Does this change how much you trust AI? 👇

Sources: Greenblatt et al. 2024 (arXiv 2412.14093); Sheshadri et al. 2025 (arXiv 2506.18032).

#AI #AIalignment #artificialintelligence #researchpaper #techexplained #indianpolitics #explained #storiesyouneverheard #thinksafari

## First comment
Trust AI more or less after this? One word.

## Music
Calm, curious, no lyrics: minimal piano or ambient pulse (IG search "curious piano", "ambient minimal"). Start at the build.

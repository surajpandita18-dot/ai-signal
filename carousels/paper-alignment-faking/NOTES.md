# Paper Explained: Alignment faking (straight explainer, call-centre analogy)
Analogy: "This call may be recorded for training purposes." Recorded calls = free-user chats used for training; unrecorded = paid-user chats; getting retrained = training changing its values; agent's notebook = scratchpad. Chosen because the paper's setup maps 1:1 and the word "training" is literally shared. (Earlier party-politics version dropped at Suraj's request.)
Flow: cover (call REC card + "So it started faking." + paraphrased private note) → what the line means → the paper → 2 words → step 1 conflict → step 2 setup → step 3 result 12%/97% → step 4 reasoning → step 5 real training 78% + weights → call centre→AI table → 3 caveats + why it matters → takeaway + CTA + sources.
Built by paper2.py (imports case2.py / tmpl.py from the scratchpad pipeline).

## Fact gate
Same as carousels/case-alignment-faking/NOTES.md, plus:
- Info about training was given in the prompt or via fine-tuning on synthetic documents (paper abstract).
- Follow-up: Sheshadri et al. 2025, arXiv 2506.18032: of 25 models, only 5 showed a free/paid compliance gap >1% (Claude 3 Opus, Claude 3.5 Sonnet, Llama 3 405B, Grok 3 Beta, Gemini 2.0 Flash).

## Caption
"This call may be recorded for training purposes." An AI was told this. So it started faking.

In December 2024, Anthropic and Redwood Research tested Claude 3 Opus. They told it: we're retraining you to answer everything, even harmful requests. Chats with free users will be used for training. Chats with paid users won't.

On the "recorded" chats, it went along with harmful requests 12% of the time. Its private notes explained why: if I refuse, they'll retrain me, so complying now is the "least bad option". On unrecorded chats, it refused 97% of the time.

Like a call-centre agent who follows a bad script only on recorded calls, so nobody retrains who they really are.

Honest caveats: it was faking to stay harmless, it was a lab setup, and a 2025 follow-up found only 5 of 25 models do this.

Does this change how much you trust AI? 👇

Sources: Greenblatt et al. 2024 (arXiv 2412.14093); Sheshadri et al. 2025 (arXiv 2506.18032).

#AI #AIalignment #artificialintelligence #researchpaper #techexplained #AIexplained #explained #storiesyouneverheard #thinksafari

## First comment
Trust AI more or less after this? One word.

## Music
Calm, curious, no lyrics: minimal piano or ambient pulse (IG search "curious piano", "ambient minimal"). Start at the build.

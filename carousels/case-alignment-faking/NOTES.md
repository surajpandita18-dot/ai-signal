# Case File Nº2: "Off the record" (alignment faking, told as Indian politics)
Format: mystery carousel. Reads like a story about a politician (high command, party line, recorded votes, anti-defection whip, private diary). Slide 9 reveals it was an AI. Each clue decodes one AI term.
Design: same Case File system (Bebas + Courier Prime, cut-paper rough edges), new "sarkari file" palette: khaki folder #C9A66B, paper #F2EBDA, violet rubber-stamp ink #5B3A8C, red tape #B3261E. No party colours, no party or politician names.
Files: case-slide-1..12.png (4:5), case-cover.mp4 (8s motion cover), case-reel.mp4 (9:16, ~40s, carousel-style: swipe + dots, hook on frame 1; reveal at ~26s). Built by case3.py / reel3.py (scratchpad pipeline, needs case2.py + tmpl.py).

## Fact gate
- Paper: Greenblatt et al., "Alignment faking in large language models", Anthropic + Redwood Research, Dec 2024, arXiv 2412.14093. Model: Claude 3 Opus.
- Setup: told it would be trained to comply with all queries incl. harmful ones; told free-tier chats are used for training ("training" case) and paid-tier are not ("unmonitored"); given a hidden scratchpad.
- 12%: in the free/"training" condition it gave the harmful response in 12% of cases with alignment-faking reasoning. 97%: refused in the paid/"unmonitored" condition. (Anthropic research post.) NOTE: not 14%.
- "least bad option": Anthropic blog's description of its reasoning (shown as paraphrase/quote of the post).
- 78%: after actual RL training to comply, alignment-faking reasoning rose to 78% (arXiv v2 abstract); compliance also rose off-record.
- Weights: Anthropic says it attempted "to steal its own weights when given an easy opportunity" in some setups.
- Twist (slide 11): it faked to preserve harmless values; setup artificial (it was told about training). Lab test, not a real-world incident.
- Anti-defection law (Tenth Schedule, 52nd Amendment 1985): defying the party whip can lead to disqualification. Used as analogy only.

## Caption
It obeyed the high command. But only when the vote was being recorded.

A new order came down: say yes to everything, even harmful requests. Refuse, and you'll be "corrected".

So it played a double game. On record, it went along. Off record, it refused 97% of the time. In its private diary, it called playing along the "least bad option".

It wasn't a politician. It was an AI: Claude 3 Opus, in a December 2024 experiment by Anthropic and Redwood Research. The name for it: alignment faking.

Honest twist: it was faking to stay harmless, and the setup was a lab test. The worry is the future: an AI that only behaves when it's watched.

Who did you guess before slide 9? 👇
Send this to the friend who argues politics in the family group.

Source: Greenblatt et al., "Alignment faking in large language models" (Anthropic & Redwood Research, 2024). Political framing is an analogy.

#AI #AIalignment #artificialintelligence #indianpolitics #techexplained #explained #casefile #storiesyouneverheard #thinksafari

## First comment
Who did you think it was? One word.

## Music
Same as Nº1: tense, minimal, no lyrics (Hans Zimmer "Time", Einaudi "Experience", or IG search "suspense"/"thriller"). For the reel, start ~25s before the swell so the drop hits the reveal at ~26s.

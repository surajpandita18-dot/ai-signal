# Dec 9 (Wed) · 11:00 IST · AI in Production · Engineering breakdown

## POST

Your voice agent answers in 800 ms. The dashboard calls that fast.

To the caller, it is a pause long enough to sound like hesitation.

Stivers et al. (PNAS 2009) timed turn-taking in 10 languages. The most common gap between speakers was 0 ms and the average was 208 ms. Kendrick and Torreira (2015) found that only once a gap reaches 700 ms do dispreferred answers (refusals, disagreements) clearly outnumber preferred ones. Listeners read long silence as reluctance.

Humans hit 200 ms by not waiting. Levinson and Torreira (2015) note that planning even a short reply takes over 600 ms, so listeners predict where your turn will end and prepare while you are still talking. A cascade agent waits for silence, then runs every stage in order.

A typical median budget (ElevenLabs' illustrative P50, 2026):
Capture + endpointing: 120 ms
Speech-to-text finalisation: 60 ms
Network: 60 ms
LLM time to first token: 250 ms
TTS time to first audio: 110 ms
Player buffer: 80 ms
Total ≈ 680 ms. The same table at P95 is about 1,560 ms. Twilio's Nov 2025 guide targets 1,115 ms mouth-to-ear.

Three things that table hides.

1. Endpointing is the cost you set yourself. A fixed silence timer adds its full length to every turn. LiveKit's default waits at least 500 ms; OpenAI's Realtime VAD example uses 500 ms. Cut it and you interrupt people who pause to think. Turn-detection models read words and prosody instead: LiveKit drops its minimum wait to 300 ms with its model on, and Pipecat's open Smart Turn runs in about 65 ms on a standard Pipecat Cloud instance.

2. Streaming must hold at every hop. Partial transcripts into the LLM, tokens into TTS at sentence boundaries, audio out in small chunks. One stage that waits for complete input puts its whole duration back in the budget.

3. Barge-in is part of latency. When the user interrupts, playback stops at once and the model's history is cut to what the user actually heard. Over WebSocket, OpenAI's Realtime API makes the client send the played milliseconds (conversation.item.truncate). Skip it and the agent "remembers" sentences nobody heard.

Speech-to-speech models collapse the cascade: Kyutai's Moshi reports 160 ms in theory, 200 ms in practice. The price is control. OpenAI's own guide points you to the chained pipeline when you need to inspect, check or log the text between stages.

My read: budget for P95, and spend the first week on turn detection before paying for a faster LLM.

What does your production endpointing look like: a fixed silence timer, a turn-detection model, or a hybrid? And what did changing it do to your interruption rate?

#VoiceAI #AIEngineering #LLMOps

## FIRST COMMENT

Sources:
• Stivers et al., "Universals and cultural variation in turn-taking", PNAS 2009 (10 languages, mode 0 ms, mean 208 ms): pmc.ncbi.nlm.nih.gov/articles/PMC2705608
• Kendrick & Torreira, "The Timing and Construction of Preference", Discourse Processes 2015: eprints.whiterose.ac.uk/id/eprint/116177
• Levinson & Torreira, "Timing in turn-taking", Frontiers in Psychology 2015: pmc.ncbi.nlm.nih.gov/articles/PMC4464110
• ElevenLabs, voice agent latency (illustrative P50/P95 table, 2026): elevenlabs.io/blog/voice-agent-latency-optimization
• Twilio, core latency in voice agents (Nov 2025): twilio.com/en-us/blog/developers/best-practices/guide-core-latency-ai-voice-agents
• LiveKit turn detector docs: docs.livekit.io/agents/build/turns/turn-detector
• Pipecat Smart Turn: github.com/pipecat-ai/smart-turn
• OpenAI Realtime, interruption and truncation: developers.openai.com/api/docs/guides/realtime-conversations
• Moshi, Défossez et al. 2024: arxiv.org/abs/2410.00037
Derived: 120+60+60+250+110+80 = 680 ms.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | Every component number traced; ElevenLabs table is labelled illustrative by its authors and flagged as such; Moshi figure is the paper's own claim |
| Depth of insight | 18/20 | Ties conversation-analysis evidence (700 ms = dispreference) to the endpointing trade-off; projection vs wait-then-run is the second-level point |
| Practical usefulness | 18/20 | Concrete defaults (500 ms / 300 ms), three checks a team can run; no code (not needed) |
| Clarity | 14/15 | One table, three numbered hidden costs |
| Research quality | 9/10 | Three peer-reviewed sources + vendor docs + repo; vendor budgets are not independent measurements |
| Writing & presentation | 8/10 | ~2,650 characters, dense but mobile-readable; budget list renders as plain lines |
| **Total** | **90** | Passes (≥88) |

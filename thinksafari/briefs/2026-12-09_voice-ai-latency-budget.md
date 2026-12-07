# Voice AI latency budget: research brief (2026-12-01)
Question: Why does a voice agent replying in ~800 ms feel slow, and where does the time go?
Second-level angle: Humans gap ~200 ms because they project turn ends; cascades wait for silence then run serially. Endpointing (a number you choose) is the biggest controllable line item, and silence past ~700 ms carries social meaning (dispreference).

## Verified facts (fact · value · conditions · source)
- Turn-transition offsets, 10 languages · overall mode 0 ms, cross-language mean +208 ms, median +100 ms; Japanese mean +7 ms, Danish +469 ms · question-answer sequences in video corpora · Stivers et al., PNAS 2009 (PMC2705608)
- All 10 languages show "general avoidance of overlapping talk and a minimization of silence" · same
- Dispreferred responses clearly outnumber preferred only at transitions ≥ 700 ms · 195 responding actions, telephone corpora · Kendrick & Torreira, Discourse Processes 52(4) 2015
- Gaps ~200 ms vs production latency > 600 ms ⇒ listeners must project turn end · Levinson & Torreira, Frontiers in Psychology 2015 (PMC4464110)
- Illustrative P50/P95 budget: capture+endpointing 120/280, STT finalisation 60/150, network 60/160, LLM TTFT 250/600, TTS TTFA 110/220, player buffer 80/150, total ~680/~1560 ms · authors call them "illustrative ranges, not guarantees" · ElevenLabs blog (Petra & Limebear, Jun 2026, updated Nov 2026)
- Endpointing "the largest controllable latency"; "700 ms of silence ... added 700 ms to every turn" · same
- Twilio targets (median, Nov 2025): mouth-to-ear 1,115 ms (upper 1,400), platform 885, STT 350 (500), LLM TTFT 375 (750), TTS TTFB 100 (250); fixed end-of-turn defaults "around 500ms" · Twilio blog, Bredeson, 17 Nov 2025
- LiveKit endpointing: default min_delay 0.5 s / max 3.0 s; with multimodal turn detector min 0.3 s / max 2.5 s · docs.livekit.io turn-detector page
- OpenAI Realtime server_vad example silence_duration_ms 500, prefix_padding_ms 300; semantic_vad with eagerness low/medium(auto)/high · developers.openai.com realtime-vad guide
- OpenAI Realtime interruption: on WebSocket the client stops playback and sends conversation.item.truncate with audio_end_ms (played duration); WebRTC/SIP server handles it · realtime-conversations guide
- Pipecat Smart Turn v3.x: native-audio turn model, 23 languages, ~65 ms inference on a standard Pipecat Cloud 1x instance; Pipecat VADParams default stop_secs 0.2 (vad_analyzer.py) · github.com/pipecat-ai/smart-turn, pipecat repo
- Moshi full-duplex speech model: 160 ms theoretical, 200 ms practical latency · Défossez et al., arXiv 2410.00037 (2024)
- OpenAI voice agents guide: chained pipeline for when you need to "inspect or transform intermediate text and replace each component independently" · developers.openai.com voice-agents guide

## Derived numbers
- 120 + 60 + 60 + 250 + 110 + 80 = 680 ms (P50 table sum)
- 800 ms ≈ 4× the 208 ms human mean gap

## How it actually works
Cascade: mic → VAD/endpointing decides turn is over → STT finalises transcript → LLM produces first token → TTS produces first audio → network/jitter buffer → speaker. Each stage blocks on the previous unless streamed. Endpointing is a wait you configure: fixed silence timers add their full length to every turn; semantic/prosodic turn models shorten the wait when the utterance sounds complete. Barge-in requires stopping playback and truncating the assistant turn to what was heard, or the context diverges from reality.

## Competing approaches + when each wins
- Cascade (STT→LLM→TTS): auditable text, swap components, policy checks; more latency and orchestration.
- Speech-to-speech (Realtime, Moshi): lowest latency, prosody preserved; less inspectable, harder to log/check text.
- Fixed VAD timer vs turn-detection model: timer is simple and predictable; model cuts wait but adds a model and can misfire.

## Limitations / open disagreements
- Vendor budgets differ (ElevenLabs ~680 ms P50 vs Twilio 1,115 ms target); they are guidance, not independent measurements.
- Kwindla Hultman Kramer's "800 ms median" target found only second-hand (MarkTechPost); not cited.
- Moshi figures are the authors' claim on their setup.
- Stivers data are question-answer pairs in face-to-face/video corpora; phone lines add codec/network delay humans also experience.

## What a reader can try or inspect
- pipecat src/pipecat/audio/vad/vad_analyzer.py (VAD_STOP_SECS = 0.2); LiveKit min_delay / max_delay; OpenAI turn_detection.silence_duration_ms.
- Log per-turn: endpoint delay, STT final, TTFT, TTFA, P95 not just P50; track interruption (false endpoint) rate.

## Sources (primary first)
- pmc.ncbi.nlm.nih.gov/articles/PMC2705608 · eprints.whiterose.ac.uk/id/eprint/116177 · pmc.ncbi.nlm.nih.gov/articles/PMC4464110 · arxiv.org/abs/2410.00037
- docs.livekit.io/agents/build/turns/turn-detector · github.com/pipecat-ai/smart-turn · developers.openai.com/api/docs/guides/realtime-vad · developers.openai.com/api/docs/guides/realtime-conversations · developers.openai.com/api/docs/guides/voice-agents
- elevenlabs.io/blog/voice-agent-latency-optimization · twilio.com/en-us/blog/developers/best-practices/guide-core-latency-ai-voice-agents

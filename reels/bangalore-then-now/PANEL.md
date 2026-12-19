# Bangalore then/now: simulated 100-viewer panel (v1 → v3)

Simulated viewers: Indian, 18–35, 45 living in Bangalore and 55 not. These are model estimates, not real data.

| Version | Still watching at 3 s | At 10 s | At 30 s | To the end | Rewatch | Main change |
|---|---|---|---|---|---|---|
| v1 | 55 | 38 | 23 | 13 | 3% | — |
| v2 | 62 | 44 | 25 | 16 | 4% | Cold open on the lake fire; physics engine (spring text, gravity years, whip-pan blur, handheld camera, light leaks) |
| v3 | 76 | 54 | 34 | 25 | 7% | Line 2 stays on the lake; Flipkart gap cut; then/now splits; fewer repeated aerials; "any city" call to action |

Final: the end card moved off the fire (it read as fear), and tags that repeated the caption were removed.

Measured on the final file (v3):
- Motion 5.4 (v1: 4.0)
- Near-still frames 10% (v1: 32%)
- Loudness -14.8 LUFS

Still open (each would need a re-voice):
- Merge the two Whitefield lines.
- Make the line after "1,000+ years old" keep the fire question open.

Build: cat head.html body.js fx2.js build3.js build4.js tail > stage.html

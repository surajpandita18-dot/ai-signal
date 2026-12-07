# Proposed checks (Suraj approves weekly; CAROUSEL-SYSTEM.md §12)

Agents add proposals here; FEEDBACK.md is not edited directly. Each deck may propose at most 3 checks, and each must be general (not about that one deck).
- Approved **mechanical** checks go into tools/lint.cjs.
- Approved **taste** checks go into FEEDBACK.md (≤25 checks).
- Approved **engine-specific** checks go into that engine's pack.

| Date | From deck | Proposed check | Mechanical? | Decision |
|---|---|---|---|---|
| 4 Dec 2026 | diffusion | A default value on a save slide says whose default it is, or gives the range across the main apps. | No (taste) | pending |
| 4 Dec 2026 | diffusion | When the cover narrows its subject, re-check the closer, CTA and caption to match. | No (taste) | pending |
| 4 Dec 2026 | diffusion | Fraction words ("half", "most") must hold in plain arithmetic against the cited number. | Partly (facts lint) | pending |
| 4 Dec 2026 | karpathy-deep-dive | A deck about a talk or video is checked against the full transcript and shows a timestamp on each slide. | Partly (facts lint) | pending |
| 4 Dec 2026 | karpathy-deep-dive | Dates on source lines come from the primary post, never a sibling post or the Commons upload date. | Partly (facts lint) | pending |
| 4 Dec 2026 | karpathy-deep-dive | Our own framing words are never put in the source's mouth; the payoff uses the source's own term. | No (taste) | pending |
| 4 Dec 2026 | case-deepfake-call | Cover total visible words ≤12 (headline plus subline). | Yes (lint) | pending |
| 4 Dec 2026 | case-deepfake-call | In a reveal deck, no slide before the twist states or hints the answer (labels and plurals included). | No (taste) | pending |
| 4 Dec 2026 | case-deepfake-call | Each on-slide source tag names an outlet whose text holds that exact claim, keeping its hedges ("police believe"). | Partly (facts lint) | pending |
| 4 Dec 2026 | karpathy-deep-dive | Timestamps come from the video's own transcript (fetchable with youtube-transcript-api), not a third-party summary. | Yes (script) | pending |
| 4 Dec 2026 | ai-erdos-proof | Use the critic's own word: never "fake/faked/fraud" unless a source says fabrication. | Partly (lint word list) | pending |
| 4 Dec 2026 | ai-erdos-proof | An illustration under a named person's heading shows their actual construction, or says it isn't theirs; check it against later slides. | No (taste) | pending |
| 4 Dec 2026 | ai-erdos-proof | Lint fails when the caption or first comment still holds an unresolved template token. | Yes (lint) | pending |
| 4 Dec 2026 | ai-class12-maths | Paper credits follow author order; a photo of one co-author says "Photo: X"; a kicker naming one co-author is unequal billing. | No (taste) | pending |
| 4 Dec 2026 | ai-class12-maths | NOTES may describe a fix but never declare a FEEDBACK check passed; only the reviewer marks it. | No (process) | pending |
| 4 Dec 2026 | ai-class12-maths | Real data that was resampled, averaged, converted or rounded says so on the slide, not only in NOTES. | No (taste) | pending |
| 4 Dec 2026 | ai-user-types | Evidence counts on cover/caption match the evidence type: a court order or news report is not a study. | No (taste) | pending |
| 4 Dec 2026 | ai-user-types | Lint "clear" also measures source/footer lines against the bar below them (≥16px). | Yes (lint) | pending |
| 4 Dec 2026 | ai-user-types | Before swapping a hero example, grep every other deck's NOTES/renders and update REGISTRY in the same step. | No (process) | pending |
| 4 Dec 2026 | ai-words-part3 | A dated benchmark used to rebut a hype line names model + year on the badge; never stands as today's state unless a newer sourced number is shown. | No (taste) | pending |
| 4 Dec 2026 | ai-words-part3 | Speech bubbles, sticky notes and handwritten notes added to art are message text: data-role="body", counted toward 30 words. | Yes (lint role rule) | pending |
| 4 Dec 2026 | ai-words-part3 | A source line sits inside the same card/block as the claim it sources. | Partly (lint) | pending |
| 4 Dec 2026 | ai-words | Numbers from two models side by side come from the same model, or the slide names the switch. | No (taste) | pending |
| 4 Dec 2026 | ai-words | A teaser/NEXT/cover citing one worked example keeps its scope ("this question"), never the whole category. | No (taste) | pending |
| 4 Dec 2026 | ai-words | Legal cases state the stage: "found/ruled/held" only for final findings; notice-stage remarks are "flagged"; conditional quotes keep the condition. | Partly (facts lint) | pending |
| 4 Dec 2026 | ai-youtube-degree | One time format per deck: anything ≥1 hour is h:mm:ss. | Yes (lint) | pending |
| 4 Dec 2026 | ai-youtube-degree | Stamp text sits ≥6px inside every ring (dashed included); zoom to check. | Partly (lint) | pending |
| 4 Dec 2026 | ai-youtube-degree | "You can / no X needed / free" lines keep the source's caveat given near that timestamp; a backlog item that waives a rule needs Suraj's ruling. | No (taste) | pending |
| 4 Dec 2026 | ai-youtube-degree | One time format per deck: anything ≥1 h is h:mm:ss. | Yes (lint) | pending |
| 4 Dec 2026 | ai-youtube-degree | Stamp lettering ≥6px inside every ring, dashed included (zoom). | Partly (lint) | pending |
| 4 Dec 2026 | ai-youtube-degree | "You can / no X needed / free" lines keep the source's nearby caveat; a backlog item waiving a rule needs Suraj's ruling. | No (taste) | pending |
| 4 Dec 2026 | orchestrator | Motif repeats across the calendar: three decks use a chai photo (class12 s7, youtube-degree s6, bingo s12). Registry should track motifs, not only files. | Partly (registry) | pending |

---
name: ts-pdf-designer
description: "THINKSAFARI Technical Document & PDF Designer. Use to produce ThinkSafari PDF knowledge assets: technical field guides, engineering playbooks, research breakdowns, checklists, architecture explainers, and LinkedIn document carousels. Editorial-meets-research-journal identity, real diagrams, readable tables and code, page-by-page render inspection. Builds on canvas-design (philosophy) and the HTML→PDF renderer in templates/."
---

# ThinkSafari · Technical Document & PDF Designer

A beautiful cover cannot compensate for a poorly structured document. Useful first, then beautiful.

## Identity (see `references/visual-identity.md`)
Premium technology editorial meets engineering research journal. Editorial · minimal · technical · research-driven.
- Paper `#F5F2EA` · Ink `#17191C` · Forest `#243B35` · Grey `#858780` · Hairline `#DAD6CB` · Lime `#C7E36B` (accent, used sparingly and only where it sits on Forest or Ink, never as text on paper).
- Headlines: Space Grotesk. Body: Inter. Labels, code, numbers-in-tables: JetBrains Mono. (`npm i @fontsource/space-grotesk @fontsource/inter @fontsource/jetbrains-mono`.)
- Flat colour. No gradients, no glow, no robot/brain illustrations, no stock AI art, no blue-purple anything.

## Formats
| Format | Pages | Use for |
|---|---|---|
| Technical field guide | 6-10 | A whole subsystem (inference, RAG) |
| Engineering playbook | 5-8 | Diagnose + fix a recurring failure |
| Research breakdown | 4-7 | One paper / repo, what to take from it |
| Practical checklist | 2-4 | Readiness / review gates |
| Architecture explainer | 3-6 | One system diagram explained |
| LinkedIn document carousel | 6-10 slides, 1080×1350 | Social version; follow carousel-studio slide rules |
Never pad. 2-3 substantial PDFs per week at most, only when the topic earns it.

## Page skeleton (adjust to topic)
Cover (title, subtitle, THINKSAFARI, date/edition) → The problem & why it matters → How the system works → System diagram → Implementation steps → Debugging / common mistakes → Trade-offs & decision framework → Takeaways, references, further reading.

## Craft rules
- A4 portrait (210×297mm) for documents; margins 18mm; 12-col grid; page numbers + running header on every page except the cover.
- Body 10-10.5pt Inter, line-height 1.5, measure ≤ 85 characters. H1 28-34pt Space Grotesk, H2 15-17pt.
- Diagrams are real: boxes = components, arrows = data flow with labels, consistent direction (left→right or top→bottom). Draw in inline SVG, not images.
- Tables: mono for numbers, right-aligned; hairline rules only; zebra none.
- Code: JetBrains Mono 8.5-9pt on `#ECE8DD`, ≤ 70 chars per line, must be valid.
- Every number cites a source in a numbered reference list; derived numbers show their formula.
- Mobile check: LinkedIn shows PDFs page-by-page on phones, so nothing below 9pt, and each page has one clear point.

## Render + QA (non-negotiable)
1. Render with `templates/render-pdf.js` (HTML → Playwright PDF). It also exports PNG previews and a contact sheet, and runs an overflow check.
2. Overflow check must print "no overflow".
3. Look at the contact sheet AND every page at full size: overlaps, clipping, orphans, crowded pages, wrong arrows, unreadable code, broken links, missing page numbers.
4. Fix and re-render. Only then deliver: the PDF + previews + source list.

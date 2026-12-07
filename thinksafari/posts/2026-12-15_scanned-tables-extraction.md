# Dec 15 (Tue) · 11:00 IST · AI in Production · Engineering breakdown + PDF

## POST

Rotate a table 90° and most table recognisers fall apart.

On OmniDocBench, six models scoring 72 to 84 on upright tables dropped to between 8 and 31 on rotated ones.

That result, from the benchmark's v1.0 table subset (TEDS, a tree-similarity score out of 100), is the clearest picture of why scanned tables break. "Extraction" is five stages, and each one fails differently.

1. OCR: pixels to characters. Tesseract's own docs say line segmentation degrades significantly on skewed pages and that it works best at 300 DPI or more. Deskew and check resolution before blaming the model.

2. Layout: where the table starts and ends. Page headers get swallowed into the first row, and a table that spans pages comes back as separate tables. Microsoft's Document Intelligence team published a heuristic to stitch them: same column count on consecutive pages, repeated header kept once.

3. Structure: rows, columns, spanning cells. In the same OmniDocBench subset, tables with merged cells scored roughly 5 to 20 points lower. Borderless tables add column drift, where a right-aligned number lands in its neighbour's column.

4. Field mapping: the grid is right, the meaning is wrong. "Total" gets mapped from the "Total excl. tax" column.

5. Validation: the only stage that knows the answer is wrong.

On models: the current OmniDocBench leaderboard (v1.6) has small specialised document VLMs (about 1B parameters) at 94 to 97 table TEDS. General frontier models trail them (Gemini 3 Pro 89, GPT-5.2 83), and classic pipeline tools score 66 to 82.

Two cautions before you pick one. The big training sets, PubTabNet (568k tables) and PubTables-1M (nearly 1M), come from born-digital scientific articles, not scanned bank statements. And a 95 TEDS score does not tell you whether the wrong cell was a footnote or the grand total.

My read: pipelines tend to fail loudly (an empty cell, a broken grid). VLMs can fail fluently, with a plausible number in a plausible cell. That makes validation non-negotiable:
→ Cross-foot: rows sum to row totals, columns to column totals, within rounding.
→ Reconcile: line items + tax = stated total; opening balance + transactions = closing balance, across page breaks.
→ Schema: types, dates, currency, required columns, row count continuity.
→ Measure accuracy on numeric cells per slice (rotated, merged, multi-page), not one blended score.

I mapped the five stages, their failure modes and the validation rules into a field guide 👇

On your scanned documents, which check catches the most errors: cross-footing, balance reconciliation, or schema rules?

#DocumentAI #AIEngineering #LLMOps

## FIRST COMMENT

Sources:
• OmniDocBench (Ouyang et al., CVPR 2025), repo + leaderboard v1.6 and v1.0 table-attribute results: github.com/opendatalab/OmniDocBench
• Zhong et al., PubTabNet + TEDS metric, ECCV 2020: arxiv.org/abs/1911.10683
• Smock et al., PubTables-1M, CVPR 2022: arxiv.org/abs/2110.00061
• Tesseract, Improving the quality of the output: tesseract-ocr.github.io/tessdoc/ImproveQuality.html
• Microsoft Tech Community, merging cross-page tables from the Layout model (2024): techcommunity.microsoft.com/blog/azure-ai-services-blog/a-heuristic-method-of-merging-cross-page-tables-based-on-document-intelligence-l/4118126
Note: rotated/merged-cell numbers are from OmniDocBench v1.0 (2024-era models); leaderboard numbers are v1.6 end-to-end table TEDS.

## QA (score /100)
| Axis | Score | Why |
|---|---|---|
| Technical accuracy | 23/25 | All numbers traced to OmniDocBench tables/abstracts; version split (v1.0 attributes vs v1.6 leaderboard) stated in post and comment |
| Depth of insight | 18/20 | Five-stage decomposition, distribution-shift caveat on training sets, TEDS blind spot, loud vs fluent failure |
| Practical usefulness | 18/20 | Four validation rules a team can implement this week; PDF adds per-stage tests |
| Clarity | 14/15 | Numbered stages, same shape each time |
| Research quality | 9/10 | Benchmark repo + two dataset papers + vendor engineering post + OCR docs |
| Writing & presentation | 8/10 | Close to the upper length; one functional emoji for the PDF |
| **Total** | **90** | Passes (≥88) |

## PDF SPEC

documentTitle: Doc Intelligence Field Guide: Why Scanned Tables Break (52 chars)

Format: LinkedIn document carousel, 1080×1350, ThinkSafari identity (Paper #F5F2EA, Ink #17191C, Forest #243B35, Lime #C7E36B only on Forest/Ink, Alert #B4462F for failure marks). Kicker = JetBrains Mono uppercase.

**Slide 1 · Cover (Forest background)**
Kicker: THINKSAFARI · DOC INTELLIGENCE FIELD GUIDE
Headline: Why document extraction breaks on scanned tables
Body: Five stages, the failures each one causes, and the checks that catch them before finance does.
Footer mono: DEC 2026 · BEYOND THE AI HYPE

**Slide 2 · The evidence**
Kicker: 01 · ROTATION
Headline: Rotate the table, lose most of the score
Body: OmniDocBench v1.0 table subset, TEDS (0-100). Same models, upright vs rotated 90°/270°.
Diagram: horizontal paired bar chart, 6 rows. Grey bar = upright, Alert bar = rotated. Values (upright / rotated): RapidTable 83.7 / 25.2 · GOT-OCR 76.3 / 8.5 · StructEqTable 76.2 / 30.5 · PaddleOCR 74.6 / 23.3 · InternVL2-8B 72.6 / 20.4 · Qwen2-VL-7B 72.1 / 20.0. Mono value labels at bar ends. Caption: "2024-era models. Source: OmniDocBench repo, component-level table eval."

**Slide 3 · The system**
Kicker: 02 · THE PIPELINE
Headline: Extraction is five stages, not one model
Body: Each stage takes the previous output on trust. Find the first stage where the output is wrong.
Diagram: left-to-right flow of 5 boxes (Ink stroke on Paper), arrows labelled with the artefact passed: [Scan image] → OCR → "characters + boxes" → Layout → "table region" → Structure → "grid of cells" → Field mapping → "typed fields" → Validation → [Accept / Review]. Validation box in Forest with Lime outline; Review branch arrow in Alert.

**Slide 4 · Stage 1-2**
Kicker: 03 · OCR + LAYOUT
Headline: Bad pixels and lost boundaries
Body: OCR: skew degrades line segmentation; aim for ≥300 DPI (Tesseract docs). Layout: page headers merge into row 1; cross-page tables return as separate tables. Test: overlay detected boxes on the page image for 20 failed docs.
Diagram: two small mock pages; page 1 table bottom, page 2 table top, dashed bracket joining them labelled "same column count + repeated header → stitch".

**Slide 5 · Stage 3**
Kicker: 04 · STRUCTURE
Headline: Merged cells and drifting columns
Body: Merged-cell tables scored 5-20 TEDS points lower across six models (OmniDocBench v1.0). Borderless tables let right-aligned numbers drift one column. Multi-row headers get flattened or dropped.
Diagram: 3×4 mini table with a 2-column merged header "FY2025"; a red (Alert) arrow showing value "1,240" shifted from column 3 into column 4.

**Slide 6 · Stage 4**
Kicker: 05 · FIELD MAPPING
Headline: Right grid, wrong meaning
Body: The structure is correct but "Total" is read from "Total excl. tax", or a sub-total row is read as a line item. Test: keep header text and cell coordinates with every extracted field so reviewers see where it came from.
Diagram: table header row "Item | Qty | Total excl. tax | Tax | Total" with an Alert arrow from "Total excl. tax" to a field chip "invoice_total" and a Forest arrow from "Total" to the same chip, marked correct.

**Slide 7 · Models**
Kicker: 06 · PIPELINE VS VLM
Headline: Small document VLMs now lead the benchmark
Body: OmniDocBench v1.6 table TEDS. Pipelines fail loudly; VLMs can fail fluently, with plausible numbers in plausible cells. Either way, validate.
Table (mono numbers, right-aligned, hairline rules): Model · Type · Table TEDS
Youtu-Parsing-Omni · omni-modal parser, 5B · 97.1
PaddleOCR-VL-1.6 · specialised VLM, 0.9B · 94.8
Gemini 3 Pro · general VLM · 89.2
GPT-5.2 · general VLM · 83.0
MinerU (pipeline) · pipeline tool · 81.9
Marker · pipeline tool · 65.8

**Slide 8 · Benchmarks vs your data**
Kicker: 07 · READ THE SCORE CAREFULLY
Headline: Your scans are not in the training set
Body: PubTabNet (568k tables) and PubTables-1M (~1M) come from born-digital scientific articles. TEDS is tree similarity: it weights a footnote cell like the grand total. Score your own documents, by slice.
Diagram: two columns. Left "Benchmark tables": clean, bordered, digital. Right "Production tables": skewed, stamped, multi-page, borderless. Hairline divider.

**Slide 9 · Validation (Forest background)**
Kicker: 08 · THE CHECKS
Headline: Four rules that catch what models miss
Body as numbered list: 1 Cross-foot rows and columns (± rounding). 2 Reconcile: items + tax = total; opening + transactions = closing, across pages. 3 Schema: types, dates, currency, required columns. 4 Track numeric-cell accuracy per slice: rotated, merged, multi-page. Failed check → human review with cell highlighted.

**Slide 10 · Sources**
Kicker: SOURCES
Headline: Read the tables yourself
Body (mono, small): OmniDocBench, Ouyang et al., CVPR 2025, github.com/opendatalab/OmniDocBench · PubTabNet + TEDS, Zhong et al., ECCV 2020, arxiv.org/abs/1911.10683 · PubTables-1M, Smock et al., CVPR 2022, arxiv.org/abs/2110.00061 · Tesseract ImproveQuality docs · Microsoft Tech Community, cross-page table merge heuristic (2024). THINKSAFARI · Beyond the AI Hype.

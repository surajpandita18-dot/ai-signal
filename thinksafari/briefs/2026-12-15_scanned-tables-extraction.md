# Why document extraction breaks on scanned tables: research brief (2026-12-01)
Question: Why do table extractions from scanned documents fail, and how do you catch it?
Second-level angle: "Extraction" is five stages (OCR, layout, structure, field mapping, validation) with distinct failure modes; benchmark scores hide rotation/merged-cell collapses and weight all cells equally; validation by arithmetic is the only stage that knows a value is wrong.

## Verified facts (fact · value · conditions · source)
- OmniDocBench: 1,651 pages (v1.6), 10 doc types; table attributes include with_span (merged cells), table_vertical (rotated 90/270), line type; page attribute fuzzy_scan · repo README · Ouyang et al., CVPR 2025 (accepted 2025-03-10 per README)
- Component-level table TEDS, OmniDocBench v1.0 table subset, rotated (+) vs not (−): PaddleOCR 23.3/74.6; RapidTable 25.2/83.7; StructEqTable 30.5/76.2; GOT-OCR 8.5/76.3; Qwen2-VL-7B 20.0/72.1; InternVL2-8B 20.4/72.6 · README table "Component-level Table Recognition evaluation on OmniDocBench(v1.0)"
- Same table, merged cell (+/−): PaddleOCR 70.6/75.2; RapidTable 77.1/85.4; StructEqTable 64.5/81; GOT-OCR 65.0/80.2; Qwen2-VL-7B 60.8/76.5; InternVL2-8B 58.7/78.4 · same
- End-to-end leaderboard v1.6 (Table TEDS / TEDS-S): Youtu-Parsing-Omni (5B) 97.13/98.55; TeleOCR (1.2B) 96.82; OXR-1.0 (1.3B) 96.61; Sangfor-OCR (1.2B) 95.65; PaddleOCR-VL-1.6 (0.9B) 94.76/97.10; Gemini 3 Pro 89.15/92.96; GPT-5.2 82.95/87.93; MinerU-Pipeline 81.88/88.68; Marker 65.77/73.24 · README v1.6 table
- PubTabNet: 568k table images with HTML, from PubMed Central OA; introduces TEDS which "more appropriately captures multi-hop cell misalignment and OCR errors" · Zhong et al., arXiv 1911.10683 (ECCV 2020)
- PubTables-1M: "nearly one million tables from scientific articles"; canonicalization fixes "oversegmentation" ground-truth inconsistency · Smock et al., arXiv 2110.00061 (CVPR 2022)
- Tesseract: "line segmentation reduces significantly if a page is too skewed"; "works best on images which have a DPI of at least 300 dpi"; known problems with tables without layout analysis · tessdoc ImproveQuality
- Azure Document Intelligence Layout "extracts tables within each page"; merge heuristic: identical column count on consecutive pages (vertical split); right-edge/left-edge + same row count (horizontal split); repeated header kept once · Microsoft Tech Community, Lu Zhang, Apr 2024

## Derived numbers
- Merged-cell drop: 4.6, 8.3, 16.5, 15.2, 15.7, 19.7 TEDS points ⇒ "roughly 5 to 20"
- Rotated: 8.5-30.5 vs upright 72.1-83.7
- GPT-5.2 TEDS-S − TEDS = 87.93 − 82.95 ≈ 5 points lost to cell content when structure matches

## How it actually works
OCR turns pixels into characters + boxes; layout detects table regions and boundaries; table structure recognition infers the row/column grid including spans; field mapping assigns semantic fields (e.g., invoice_total) to cells; validation checks arithmetic and schema. Errors propagate: a skewed scan breaks lines, which breaks columns, which maps the wrong value into a correct-looking field. VLM parsers collapse stages into one model, gaining accuracy on benchmarks but producing fluent outputs whose errors are not visible as broken structure.

## Competing approaches + when each wins
- Pipeline (OCR + layout + TSR, e.g., MinerU pipeline, Marker, PaddleOCR): debuggable per stage, failures visible; lower table TEDS on current leaderboard.
- Specialised small document VLMs (~1B): top table TEDS (94-97) on OmniDocBench v1.6; cheap to self-host; less transparent.
- General frontier VLMs: convenient, trail specialised parsers on table TEDS (83-89).
- In all cases: arithmetic validation + human review for failed checks.

## Limitations / open disagreements
- Rotation/merged-cell numbers come from v1.0 with 2024-era models; newer models likely handle rotation better (not measured in the README for v1.6).
- TEDS is structure+content tree similarity; not severity-weighted.
- Microsoft Q&A answers conflict on whether the prebuilt Layout model merges cross-page tables; the engineering blog says per-page. Post says "a table that spans pages comes back as separate tables" generically, citing the blog's heuristic.
- "Pipelines fail loudly, VLMs fail fluently" is interpretation, labelled "My read".
- Avoided field- vs document-level metric arithmetic (covered by Dec 14 post).

## What a reader can try or inspect
- OmniDocBench filter by attribute (README "filter" config) on your model; tools/generate_result_tables.ipynb.
- Implement cross-foot, reconciliation, schema and row-continuity checks; measure numeric-cell accuracy per slice.

## Sources (primary first)
- github.com/opendatalab/OmniDocBench (arxiv.org/abs/2412.07626) · arxiv.org/abs/1911.10683 · arxiv.org/abs/2110.00061
- tesseract-ocr.github.io/tessdoc/ImproveQuality.html · techcommunity.microsoft.com/blog/azure-ai-services-blog/a-heuristic-method-of-merging-cross-page-tables-based-on-document-intelligence-l/4118126

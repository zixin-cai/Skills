---
name: textbook-extraction
description: Recover and verify passages, equations, figures and exercises against original PDF pages in textbooks, lecture notes, slide handouts and long papers. Use for scrambled columns, mixed scans, mismatched page numbers or derivations spanning pages. Use the general PDF skill for routine reading, creation and forms.
---

# Extract and verify textbook material

Identify whether the user means a printed page, handout sheet, slide or physical PDF page. Match the edition on the cover, contents and visible numbering at the target. For one problem, include the prompt and referenced conditions, figures and tables. For a chapter or book, first test difficult pages such as a derivation across a page break or two columns with screenshots. Then cover the requested chapters.

## Select and render pages

Run the [extractor](scripts/extract_pdf.py) from the skill root with Python 3.13 and PyMuPDF. OCR uses macOS Vision. Review messages and Markdown headings are in English. Preserve the original language of quoted text. Use the requested language for the final response. Replace the input and output placeholders with absolute project paths. Each output directory must be new with an existing parent.

```bash
python3.13 -B scripts/extract_pdf.py INPUT.pdf --out NEW_DIR --pages 1-3,5
python3.13 -B scripts/extract_pdf.py INPUT.pdf --out NEW_COMPARE_DIR --pages 5 --ocr
```

- `--pages` selects one-based physical pages, sorted and deduplicated. Omit it to render the entire file. Search `document.md` and use `index.json` to find each page and the render at `image`. Check edition and page selection before reusing results.
- Image or vector pages without native text trigger OCR automatically. For garbled glyphs, selectable headers alone or missed text in diagrams, run the comparison command on affected pages. **Native lines take precedence in Markdown even with `--ocr`.** Read `ocr_comparison` in the index when a native layer exists. Scan-only OCR goes in `lines`.
- Check exit status, the exact set of pages, renders and `review` flags. Exit 2 means some OCR attempts returned no text. Inspect retained images and transcribe legible parts. If an engine is missing, use an available PDF renderer to inspect target pages. Mark unresolved gaps by page.

## Verify and deliver

- For columns, multiple slides per sheet, mixed scans or precise citations, follow [page mapping and proofreading](references/page-proof.md).
- For equations, figures, tables and solutions, check conditions, symbols and numbering using [worked examples](references/structures.md). Automated detections are provisional.
- Follow the requested format. Separate quotations from interpretation, give reproducible locations for key findings and report missing pages or uncertain readings that affect them. For full transcriptions distinguish pages extracted from pages actually proofread.

See [method sources and adaptations](references/sources.md) and MIT notices for [brainqub3](THIRD_PARTY_LICENSES/brainqub3--read-pdfs.txt) and [docling-project](THIRD_PARTY_LICENSES/docling-project--docling.txt).

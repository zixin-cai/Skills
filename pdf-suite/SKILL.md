---
name: pdf-suite
description: Inspect a PDF for missing text, recover scanned pages, fill and verify AcroForm fields, extract page content, or check the visible layout of a converted or edited PDF. Use when page appearance and stored content both matter.
---

# Inspect and verify a PDF

Keep the original intact. Choose a new output location and a separate working directory for renders. Check available local tools first. Treat active content, attachments and form actions as untrusted. Respect document permissions and avoid uploading private pages.

## Decide what can be recovered

With Poppler installed, inspect the document and render a representative page. The examples use an existing empty directory named `review`.

```sh
pdfinfo "input.pdf"
pdftoppm -f 2 -l 2 -r 140 -png "input.pdf" "review/sample"
pdftotext -f 2 -l 2 -layout "input.pdf" -
```

Choose an actual page within the reported range. Viewer page 2 may carry a different printed number. Compare the extracted text with the visible page, including reading order, minus signs, ligatures and units. A page with only a searchable footer can still contain an image-only body.

- **Scans.** Classify pages individually. If a local OCR tool and appropriate language data are available, process affected pages on a copy. Check orientation and compare names, digits and column order against the images. Label uncertain words. Without OCR, report what could be visually inspected and which pages lack searchable text.
- **Tables.** Reconstruct cells from alignment and header spans. Compare row counts and recalculate at least one subtotal. A visible total of 1,230 beside extracted entries of 400 and 83 warrants checking whether the second entry lost a trailing zero.
- **Images.** Extract original image objects for source pixels. Render the page for the appearance of overlays, vector labels, clipping masks and transparency. Confirm the requested deliverable before choosing.

## Fill a form without losing its appearance

Use a local form editor or a PDF library with support for the actual field type. Inspect the form tree, qualified names, page widgets, required flags, export values and read-only fields. Stop on unsupported XFA forms, ambiguous choices or signature restrictions. Never apply a signature as an ordinary text value.

1. Map supplied values to field names. Repeated widgets may share a single parent value. Check whether independent answers are possible.
2. Inspect each button widget’s normal appearance states under `/AP /N`. A visible checkbox labeled “Yes” may export `/Accepted`. Select the actual state. If two radio choices share the same export state and cannot be distinguished, report the ambiguity.
3. Save a new copy and reopen it. Compare the logical value `/V` with each widget’s appearance state `/AS`. In an ordinary radio group, the selected widget should display the chosen state and the others should display `/Off`. For text, confirm the stored string and visible glyphs. A viewer-dependent `/NeedAppearances` flag cannot guarantee portable rendering.
4. Render with annotations visible and check every changed widget for clipping, alignment and missing characters. Keep the editable copy. Flatten only when requested and verify the flattened file independently.

## Check every delivered page

For new output, use the source application's PDF export or an available local print engine. Check paper size, margins, fonts and page breaks before export. After conversion, edits or page reordering, render the final file into a fresh directory.

```sh
pdftoppm -r 100 -png "result.pdf" "review/final"
```

Match the rendered count and page sequence to the expected document. Review thumbnails together, then inspect dense tables, forms, unexpected blanks and changed regions at reading size. Confirm bookmarks and links still reach the intended pages. If a renderer omits forms, verify in a form-aware viewer. Report any pages or widgets that remain unverified.

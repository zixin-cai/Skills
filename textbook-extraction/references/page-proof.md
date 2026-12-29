# Map and proofread original pages

## Match page numbers

In `index.json`, `page_count` counts the whole PDF. Use `pages[].page` for physical page numbers. Array positions can mislead when selections skip pages. Keep the mapping beside the excerpt and show enough for the reader to retrace it.

| Evidence | How to use it |
|---|---|
| PDF viewer `label` | Labels may be missing, repeated or different from print. Read printed numbers from the render. |
| Roman front matter, restarted numbering, inserts or bound volumes | Check offsets against visible numbers at both ends of each section. Re-anchor after jumps. Where numbering is absent, cite physical page, heading and region. |
| Two-page scans or multiple slides per sheet | Divide at the gutter or slide borders. Record each region and number. Infer order from numbering, arrows and content. Keep figures spanning a spread together. |
| Progressive reveals with the same number | Compare new lines, disappearing annotations and changing arrows. Preserve physical sequence and merge repeated backgrounds only after confirmation. Distinguish handwritten revisions from the original slide. |

For example, handout sheet 6 has four slides. PDF page 8 ends with slide 23 at bottom right. Page 9 repeats it at top left with a new boundary condition. Cite “Lecture 4, slide 23, PDF p. 8 lower right to p. 9 upper left” and attribute the condition to the second step. For unnumbered slides give region and title without inferring a number.

## Restore reading order

1. Divide the render into sections using spanning headings, full-width figures and rules. Identify columns within each section by gutters and line starts. Horizontal Chinese usually runs down the left column first. Check bilingual rows, independent side-by-side examples and vertical writing separately.
2. Compare `lines` boxes with the image. Read both sides of every transition and check unmatched brackets, proof steps, exercise numbers and continuation markers. Above a spanning figure, finish both columns if the upper left continues at upper right. If the sentence resumes below the figure on the left, follow that continuation instead.
3. Reconnect footnotes with their markers and marginal notes with their targets. Record chapter, edition and numbers before excluding recurring headers or footers. Check column starts, page ends and next-page openings for omissions, duplicates, broken words and minus signs mistaken for hyphens.

## Align by region

`size_pt` gives displayed width and height. Keep original `bbox` values in points from the top left, ordered `[left, top, right, bottom]`. For the paired render multiply x by pixel width divided by point width and y by pixel height divided by point height. Round left and top down, right and bottom up. No additional rotation is needed. At 600 × 720 pt and 1500 × 1800 px, `[40, 60, 160, 84]` maps to `[100, 150, 400, 210]` px. Keep separate boxes across columns or pages to exclude intervening material. For another engine, check origin, cropping and rotation against a visible heading.

Match native and OCR lines by overlap within a page and column, allowing one-to-many matches. Ignore whitespace only to locate shared fragments. Recheck original digits, decimals, negations, scripts and units. Keep duplicates once. When only a page number is selectable, retain it and supplement body text from OCR verified against the image. Label the supplement. Resolve disagreements using the enlarged render. If unclear, give alternatives and the conclusions affected. Both layers may miss diagram text.

Trace the answer back to the page to catch miscitations. Then compare the page with the excerpt to catch missing assumptions, exceptions, legends and continuations. If a spot check reveals a recurring error, extend the review to related pages with the same layout.

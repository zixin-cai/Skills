# Print layouts for features, magazines and reports

Use for independently laid-out books, portrait PDFs or paired print and screen editions. Retain the assigned dimensions and output conventions for existing templates, landscape reports and profile features. Check the origin, rights, captions and factual context of documentary material.

## Prototype the hardest page

Use a real long headline, the longest caption, densest paragraph and one critical piece of evidence. Choose by the reader's task. View thumbnails with adjacent pages, then read a full paragraph at actual size. A cover alone cannot test body copy.

| Reader task | Trial layout | When to switch |
|---|---|---|
| Family reading memoirs and studying faces | Gentle single-column album. Song-style Chinese body type and short Heiti captions. Retain paper and photo colors. Leave quiet text space beside a close-up. | For multiple identities, use numbered groups with matching captions so names never depend on guessed positions. |
| Following a field narrative | Lead with photography. Establish the setting on the left, then a full-width lead and two columns on the right. Transition to close details of hands or objects on later pages. | For strict sequences, space photos evenly and number in reading order. Without reliable photos, use original subheads to pace the article. |
| Comparing differences and checking definitions | White ground, left-aligned sans serif, stable numerical columns. State a supported difference in the title. Span columns with a graphic and explanation below. Fill key marks, outline or neutralize others, and label directly. | Use a table for exact lookup, mixed units or tiny differences. Avoid exaggerating small effects with emphasis. |
| Performing or checking a procedure | Blueprint manual. Use one blue for sequence numbers, figure IDs and steps, monospace Latin IDs and dark body type. Confine dot grids to chapter bands. | For forms, try pale headers, clear checkboxes and writing space. Check completion states in grayscale. |

## Calculate measure from paper size

Start with this adaptation of Yujee's portrait A4 layout. Mirror facing pages with inside margins at the spine. Follow the printer's binding and trim specifications.

- Trim 210 × 297 mm. Margins in mm are 24 top, 28 bottom, 22 inside and 18 outside. Text area is 170 × 245 mm. Keep folios in the lower outside corners.
- Use six tracks with five 5 mm gutters. Each track measures `(170 − 5 × 5) ÷ 6 ≈ 24.17 mm`. The upstream estimate of 27.5 mm conflicts with the available width. Distribute rounding proportionally. Three tracks span 82.5 mm and four about 111.67 mm. Align image edges to these boundaries.
- Try 44 pt titles, 16 pt body and 11 pt captions for albums. Try 12–13 pt body for dense features. Estimate full-width Chinese characters per line with `column width in mm × 72 ÷ 25.4 ÷ point size`. Check the actual font because punctuation compression, tracking and Latin text affect fit.
- At 16 pt, 82.5 mm holds about 14 full-width characters and wraps frequently. Four tracks hold about 20 with two left for notes. Full width holds about 30. At 12 pt, two columns hold about 19 each, useful for analysis. Three equal columns of about 53.33 mm suit short items. Try a 4 mm module for image and text alignment, testing leading separately. For instance, 16 pt × 1.6 is about 9 mm and need not snap to 4 mm.

## Two local reflow examples

**Profile.** A wide shot and two details sharing the top equally above three oral-history paragraphs obscure the focal point. Give the left page to the establishing shot with faces clear of the spine. Open the right page with the first testimony. Where the narrative mentions the object, pair the details across three tracks each. Match crop scale for comparisons. Keep original captions, credits and dates beside photos. Cover the right page and check that the subject remains identifiable.

**Review report.** Four colored number blocks for equivalent regional metrics force readers to hunt for units. Use horizontal bars on a common baseline, left-aligned regions and values at bar ends. Try gaps of 60%–80% of bar height. Put unit and period by the title and sample limitations and source directly below. Verify sort order, zero and labels against source values. Use one color when the source singles out no region.

## Verify each medium

- **Print and fixed PDF.** Build spreads as adjacent single pages. Reserve footer space and move graphics, captions and essential qualifications together. Scan thumbnails for unintended repetition and blank final pages. At actual size check each page for stranded headings, crops and fallback fonts. Verify bleed, trim and binding separately against printer specifications even when images reach the edge. Appearance alone cannot establish press readiness for browser exports.
- **Mobile.** For responsive HTML, return side notes to their paragraphs in source order. Remove fixed page heights and repeating headers, collapse columns and match photo numbers to descriptions. Check captions with each image in isolation. For PDF-only delivery, check single-page viewing for dependence on facing pages. Avoid promising automatic reflow for fixed layouts.

## Sources and adaptation

- [Yujee Magazine · yvaineyu9](https://github.com/yvaineyu9/yujee-magazine/tree/9ea36d6d12c845bee1ab2aa38417676cfc10a15a/plugins/yujee-magazine/skills/yujee-magazine) (MIT). Adapted album type scales, grids, photo groups and spreads from PRINT_SCALE, STYLE_PRESETS and layout-archetypes. Recalculated widths, Chinese character counts and leading locally.
- [PDF Design Skills · Janus Tiu](https://github.com/janus-tiu/pdf-design-skills/tree/831fd1818fdae0c3c6e88e38d0ba63fc92e4c545) (MIT). Used SKILL guidance on bar labels and Blueprint and Soft structures and form cues.
- [Frontend Textbooks · Tareq Ismail](https://github.com/onepixelaway/frontend-textbooks/tree/a9ee4488657a52c438dfca36b2bcd05084761cd6) (MIT). Adapted column choices, shared print and screen sources and mobile checks from SKILL and layout-and-html. Excluded the Letter paper format.

See [yvaineyu9 · MIT](../THIRD_PARTY_LICENSES/yvaineyu9--yujee-magazine.txt), [janus-tiu · MIT](../THIRD_PARTY_LICENSES/janus-tiu--pdf-design-skills.txt), [onepixelaway · MIT](../THIRD_PARTY_LICENSES/onepixelaway--frontend-textbooks.txt).

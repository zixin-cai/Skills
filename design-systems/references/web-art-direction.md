# Web art direction and responsive composition

Start with the hardest screen. If direction is uncertain, try the same real materials twice. Change what dominates, what stays adjacent and what readers can do next. If both look identical at quarter size, revisit sequence, content width and framing before type or color. Preserve existing components, navigation, brand and state meanings.

## Three uses for one print

Open the [offline Sunset Route sample](../assets/web-art-direction.html). Compare the top links and expand the framing notes. It uses fictional material and native HTML and CSS. Reconsider the subject, device, title length, image ratio and input habits before reusing any size, column or breakpoint. The palette, fonts and selectors are specific to this example.

| Goal | Desktop decision | Narrow decision |
|---|---|---|
| Exhibition `.show` | Split copy and image 4∶7. Reserve vermilion for the artwork. Stack the title in two groups at roughly half the sun's diameter per line. Lead into the printing method. | Rejoin the title where it fits. Place the full print after title, intro and link. Move the link below the art if it requires visual context. |
| Studio notes `.notes` | Serif body at 1.125rem and 1.9 line height, up to 32em (about 32 full-width characters). Split text and figure 2∶1. The caption points back to the pale gold underprint. | Place image and explanation after the relevant paragraph, here at the end of three paragraphs. For stepwise tutorials put each figure before the step using it. |
| Compare editions `.editions` | Reduce the print to roughly 15% for identification. Align dimensions, prices and stock in columns. Right-align amounts and state availability in words. | Keep four columns, shorten headers, put units above and disclose framing sizes on demand. For wider comparisons allow local table scrolling with visible cues and row and column labels. |

Try equal widths for notes and art at 736px. The print becomes clearer but text breaks frequently. Preserve reading width here. For checking print registration, use a large image above details and criteria.

## Choose structure by task

| Situation | First impression and next step | Resolve conflicts |
|---|---|---|
| Brand or launch | Align title and swatches to a fabric seam. Move from garment to stitching to answer durability concerns. | For visitors arriving with booking dates, show dates and availability immediately. Shorten scenery on mobile and retain pricing conditions. |
| Portfolio | Lead with a representative work and vary distance or scale next. For hiring by skill, index projects by name, role and year with contribution, process and credits inside. | For one work show full view, detail and application. Move hover-only facts into mobile captions and preserve position on return. |
| Articles, tutorials and docs | Express character through masthead, chapter openings, margins and captions. Use paragraphs for narrative and contents, descriptive headings and reusable examples for lookup. | Try 60–75 characters per line in English and measure Chinese separately. Expand wide tables or code independently. Keep location visible with collapsed mobile navigation. |
| Editors and tools | Lay out the frequent loop. Maximize canvas, keep selection by parameters and match preview dimensions. Stabilize object lists and clarify scope on switch. | Keep object, result and undo visible. Move infrequent settings into reversible subviews. Try vertical splits if panels hide the preview on every adjustment. |
| Transactions and monitoring | Group options, fees, final amount and confirmation target. Group anomalies, time, trend and scope filters. Align comparable records and reserve cards for independent evidence. | Preserve columns for cross-row pricing. Use summary and detail for individual checks. After refresh verify filter scope, totals, timestamps and stale data indicators. |

## Carry composition into states

- **Cropping.** Mark essentials such as hands, tool contact and force direction in widest and narrowest containers. Try `object-fit: cover` with subject positioning. Use alternate framing or the full image if either fails. Protect embedded text, art edges and legends. Check every title overlay against local brightness and move to a solid area if needed.
- **Breakpoints.** Test the longest title, mixed Chinese and English and largest amount with unit. Adjust widths and gaps before type size. Try 0.5em after headings and 1.5em before. The sample splits at 46em based on art and text needs. Measure component width with variable sidebars. Preserve natural wrapping under fallback fonts and zoom.
- **States.** Mark selection in the row and repeat “Original · 48 × 30 cm · ¥460” at confirmation. Keep columns stable during stock checks and state progress. If sold out, keep the selection and reason visible until the reader changes it. Offer clear filters for no matches and retry for failure. Never turn an unknown price into zero. Show focus and persistent selection together.
- **Motion.** An exhibition can reveal ink layers while the reading page shows the finished print. Keep tool feedback local. Try instant updates or about 120ms color shifts for frequent changes. Verify final choice after reversal or interruption. With reduced motion show results and status text immediately.

Resize continuously through the real entry, checking both sides of breakpoints. Complete the same action by keyboard and touch and inspect focus, scroll and selection after dismissing overlays. Simulation cannot establish real device gestures. Separate verified issues from proposed fixes and costs.

## Adaptation credits

- [Leonxlnx · Taste Skill 2.6](https://github.com/Leonxlnx/taste-skill/blob/033b4aa63209158a6a8dd90c8a20bc2e782efbca/skills/taste-skill/SKILL.md), MIT, Copyright (c) 2026 Leonxlnx. Adapted portfolio distance, action and evidence proximity and thumbnail and actual-size checks from Direction, Build and Finish. Excludes upstream hooks, generation tools and fixed section counts.
- [Paul Bakaus · Impeccable](https://github.com/pbakaus/impeccable/tree/6e7765487e0753ba4ac7fd9cd8af6b6086e7d78a/plugin/skills/impeccable/reference), Apache-2.0, Copyright 2025 Paul Bakaus. Adapted page roles from mode-persuade, mode-read and mode-operate and content breakpoints, input checks and motion choices from adapt and animate. Print, editions, parameters and offline implementation are local.

See [Leonxlnx · MIT](../THIRD_PARTY_LICENSES/Leonxlnx--taste-skill.txt), [pbakaus · NOTICE](../THIRD_PARTY_LICENSES/impeccable-NOTICE.txt) and [pbakaus · Apache-2.0](../THIRD_PARTY_LICENSES/pbakaus--impeccable.txt).

---
name: design-review
description: Critique an existing design, choose between versions with matching content, or verify a visual fix. Use for interfaces, posters, images, documents, PDFs, slide decks, video and charts. Route new work and design system extraction to the relevant creation skill.
---

# Design review

Lead with whether the work meets its goal in use. Identify what to preserve and the most consequential change. Separate requirements and medium constraints from taste. A difference from a reference needs no correction on its own. If a layout feels generic, point to a detail that impairs reading or action.

For review only, leave sources and annotations untouched. When authorized to refine the work, use its production tools and repeat the review under the same conditions. Never inject third-party scripts or send material to external review services.

## Choose the review

- **Diagnose one version.** Derive an observable expectation from the brief, brand or reference. Use the [medium-specific checks](references/inspection.md) to find supporting evidence and a potential counterexample. Consult [visual critique](../design-systems/references/visual-critique.md) for composition, typography, color and tone.
- **Compare versions.** Read each independently, then side by side. Hold copy, data, dimensions and state constant. Identify evidence that could change the recommendation. If content differs, flag the confound and compare only equivalent parts. See the [worked example and decision record](references/decision.md).
- **Verify a revision.** Repeat the failing action on the final version and check a neighboring case for regressions. Distinguish resolved, outstanding and unverified issues. Keep the full acceptance checks for each output format.

Limit screenshot findings to the visible state. With source or extracted text alone, try an authorized preview or render first. If unavailable, report only structural risks. Claims about user behavior, conversion, accessibility compliance and print quality require direct evidence.

## Follow the evidence

For brands ask [what customers can see about the offer](../design-systems/references/brand-evidence.md). In a tool, mentally hide a seemingly redundant count and change filters to check [what it counts](../design-systems/references/product-choice.md). Reverse or cancel motion midway to check [continuity](../design-systems/references/motion-craft.md).

## Inspect static HTML

For a self-contained UTF-8 sample, run the [local inspector](scripts/inspect_layout.py) from this skill directory with existing Playwright and Chromium. Choose a new output directory in the workspace and widths for the target devices.

```bash
python3.13 -B scripts/inspect_layout.py sample.html --out review-01 --widths 360 768 1280
```

Inspect each screenshot, then use coordinates, selectors and contrast estimates in `report.json` to locate possible defects. The inspector renders offline at a viewport height of 900 CSS pixels, blocks page scripts and external resources, and captures up to the first 12,000 CSS pixels. Solid-color contrast is approximate and clipping may be intentional. Recheck blanks, missing resources and dynamic states in the actual preview. Exit code zero means inspection completed.

See [sources and adaptations](references/inspection.md#sources-and-adaptations) and the [Apache-2.0 license and attribution](THIRD_PARTY_LICENSES/julianoczkowski--designer-skills.txt).

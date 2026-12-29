# Maintain a useful DESIGN.md

After extracting the design rules, test whether someone can apply a commonly misused component to a second page from documentation alone. Add the missing conditions if the sample still requires guesswork. Use existing terms and update relevant entries in place.

When reusable guidance is requested, follow project naming or create a root `DESIGN.md`. Record verified decisions, pages and audiences, variable sources, states, exceptions, reflow conditions and reproduction steps. Flag gaps for verification. Keep documentation local to the project without connecting external tools.

## Isolate the cause

Compare two uses. Hold theme, content, viewport and state fixed and change only the container. Then fix the container and change one state. Trace local call sites to variants, theme variables and winning declarations. Keep conflicting evidence together with units and scope.

| Evidence about a library Favorite button | Conclusion |
|---|---|
| About 80 image pixels in a list at unknown scale | Estimate image occupancy only. CSS width remains unknown. |
| Compact variant uses `--control-sm`, resolving to 40px in the default theme | Verify which variant the list and detail call sites request. |
| At equal viewport width the list toolbar control is 40 CSS px and the detail text button grows with copy | Both perform the same action. Restrict fixed width to the verified icon variant. |
| Only a wide list and narrow detail screenshot exist | Both page and width changed. Record both observations and leave the breakpoint unknown. |

## Write rules that transfer

If the toolbar chooses compact, document “Toolbars use the icon variant sized by `--control-sm`. Detail actions keep text and size to content.” A universal 40px rule could clip long labels. Keep icon art, colors and copy project-specific.

A filled icon in a labeled favorite sample establishes a visual relationship. Verify persistence in data logic and keyboard focus in implementation separately. If unspecified, propose an outer focus ring with persistent fill after blur. Move focus in and out on a saved item. If fill disappears, check whether focus and selection share a style switch.

## Keep a counterexample

Link component definitions and exception pages. Reference source-owned tokens by name and keep measurements in versioned observations. After changes retest compact toolbars and long detail labels. Investigate local overrides if only one changes. Expand shared rules only with evidence and update page notes that relied on disproved assumptions.

Adapted local mappings between themes, component usage and visual roles from Google Labs [extract-design-md (Apache-2.0)](https://github.com/google-labs-code/stitch-skills/blob/5f0a59a4b58fd4e1eac60b95447bfb8005412902/plugins/stitch-design/skills/extract-design-md/SKILL.md). Controlled comparisons, the Favorite example and revision process are local.

See [Google Stitch Skills · Apache-2.0](../THIRD_PARTY_LICENSES/google-labs-code--stitch-skills.txt).

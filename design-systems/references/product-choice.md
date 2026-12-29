# Test the most confusable character first

Choose type and color for the viewing distance, device and frequency of decisions. Keep existing branding, controls and color meanings. Compare alternatives where a decision is at stake.

| Logistics task | Immediate question | Design choice |
|---|---|---|
| Occasional tracking | Will it arrive today and where? | Use readable body type for time and pickup point. If the suffix usually suffices, de-emphasize the full number but keep it visible on demand and copyable. Add a distinguishing field for duplicate suffixes. |
| Repeated sorting | Which bay takes this parcel? | Put the bay code in a stable location with the same grouping, leading zeros and orientation as physical signs. If only the last digit differs, shrink the brand area to fit the entire code. |
| Phone support | Which group did the caller read and which digit differs? | Group the full number as spoken, copy its raw value and keep site or date to disambiguate repeats. The bay code can become an ordinary field. |

## Run a sequence of checks

Mix anonymized samples such as `B0-018`, `BO-018` and `B0-01B`. If O is excluded, use actual confusable characters. Match physical labels to the screen and read them back. Compare the current face with monospace for codes only at equal size and width. Check errors, omissions and clipping before counting glances and timing. One demo can reveal problems but cannot prove efficiency.

- Try tabular figures for shifting digits. They equalize digit widths but may leave 0 and O ambiguous. If the new face clips the last digit, clear space or try a narrower face with distinct glyphs. Disconnect the font source on the actual terminal and check baselines, punctuation, Chinese station names and final digits.
- Hide color and distinguish status from bay by text. If orange already identifies a zone, reserve it for the zone and its number and render “In transit” neutrally. On `#EA580C`, white gives about 3.56∶1 and black 5.90∶1. White needs a darker background for a 4.5∶1 body text target. Remeasure with overlays or theme changes.
- Try removing duplicate counts. “18 in batch” and “18 total” may collapse. Keep “3 in this bay, 18 total” because the scopes differ. Verify a second bay to catch accidentally equal counts.

## Adaptation credits

- [UI/UX Pro Max products 49 and 102](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/src/ui-ux-pro-max/data/products.csv), [color 49](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/src/ui-ux-pro-max/data/colors.csv) and [typography 42](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/6232af2d96dd32274d7fbbac67c3ae3f3fffc71d/src/ui-ux-pro-max/data/typography.csv), MIT, Copyright (c) 2024 Next Level Builder. Adapted the logistics and inventory distinction, contrast pairs and separate data and label faces.
- [No Slop UI](https://github.com/LeoStehlik/no-slop-ui/blob/50a6a729f009597b3d1b992af475c455bec777ba/SKILL.md), MIT, Copyright (c) 2026 Leo Stehlik. Adapted count removal and context retesting. The three perspectives, reading test and calculations are local.

See [UI/UX Pro Max · MIT](../THIRD_PARTY_LICENSES/nextlevelbuilder--ui-ux-pro-max-skill.txt) and [No Slop UI · MIT](../THIRD_PARTY_LICENSES/LeoStehlik--no-slop-ui.txt).

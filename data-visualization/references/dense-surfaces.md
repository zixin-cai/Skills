# Design comparisons for tables and dashboards

Identify two values readers will repeatedly compare. Put them in the same row or column with matching units, precision and alignment. Respect existing templates, financial conventions and metric definitions. For visual edits, preserve source order, fields and formulas. Sort or collapse in the display layer.

## Decide what belongs together

- **Find exceptions.** Combine repeated current, prior and change values in one table. Keep status next to the difference. Sort by defined severity with stable identifiers breaking ties. Preserve document IDs and search for lookup tasks, chronology for time series and account hierarchy for financial statements.
- **Read trends.** Use one main chart with shared dates and comparison period. List drivers in a short adjacent table. Highlight a number separately if it can trigger action or control the chart independently. Selecting another metric should update selection state, title, units and comparison line together.
- **Reconcile totals.** Align detail and subtotal columns, separate groups with space and give subtotals a fine top rule. Use subtle banding where readers need help tracking long rows. Label filtered and overall totals explicitly. Keep fixed summaries out of detail sorting. Recompute ratios from the defined numerator and denominator. Leave them unaggregated if weights are missing.

## Example · monthly store report

Use this fictional example to check column order, signs and states. To identify worsening refund rates, compare percentages for two complete months under one definition, side by side across stores.

**Refund rate** equals monthly refunded orders divided by monthly orders. Compare May and April 2026 in descending order of percentage-point change, with incomparable rows last.

| Store | May | April | May minus April (percentage points) | Status |
|:---|---:|---:|---:|:---|
| East | 2.4% | 2.0% | +0.4 | Worse |
| West | 0.0% | 0.0% | 0.0 | Unchanged |
| South | 1.2% | 1.5% | −0.3 | Improved |
| North | Unreported | 1.8% | Incomparable | Awaiting report |

- East rose 20% relatively and 0.4 percentage points absolutely. West had orders but no refunds in both months. Its change is zero percentage points and its relative growth is undefined because the baseline is zero. With zero orders, mark the month's rate inapplicable. Never render absent reports, zero denominators or failed requests as zero.
- If May ends at the 12th in the data, compare matching partial periods by agreement or label both windows and withhold judgments. Include counts for small bases. Pair color with “Improved” or “Worse”. Show direction alone for neutral metrics.
- Align headers with their columns. Left-align text and IDs with leading zeros, right-align numbers. Use consistent currency, scale and decimals per column, such as “Net revenue (CNY 10,000s)”. Group mixed currencies or add a currency field. Sort and compare raw values. If both rates display as 2.0% despite a change, add one decimal across the column if source precision permits, or label the difference as below display precision.

## Excel display and printing

- With headers in row 1 and stores in column A, freeze panes at B2. Use one unmerged header row. Test total ranges and row labels before and after filtering. Expose missing reasons in a status column while preserving missingness in calculations.
- B2 and C2 hold numeric 0.024 and 0.020 formatted as `0.0%`. For a confirmed valid pair, use `=(B2-C2)*100` in D2 with `+0.0;-0.0;0.0` and a percentage-point header. Route unreported rows through the status branch. Avoid masking errors with `IFERROR(...,0)`.
- For financial amounts with parenthesized negatives and a dash for zero, try `#,##0.0_);(#,##0.0);"-"_);@`. The positive suffix `_)` reserves closing-parenthesis width for alignment. Explain the dash in a note. Under the actual locale, check 1,234.5, (123.4), zero, blanks and the longest amount. Confirm values remain numeric.
- Frozen panes help on screen only. Set the print area, repeating title rows and necessary left ID columns separately. Start at one page wide with automatic height. If type gets too small, paginate by column group while retaining row labels, units and comparison pairs. Preview page two and the last page for detached subtotals or clipped parentheses and headers.

## Responsive web tables

Use a native `table` with topic and period in `caption`. Give column and row headers `th scope="col"` and `th scope="row"`. Put keyboard-operable sort buttons in headers and update the active header's `aria-sort` to `descending` or `ascending`. Sort raw numbers with separate missing handling. The CSS assumes a `.region` wrapper and `.num` on numeric cells and headers.

```css
.region { overflow-x: auto; }
.region .num {
  text-align: right;
  font-variant-numeric: tabular-nums lining-nums;
  white-space: nowrap;
}
@media print {
  .region { overflow: visible; }
  .region thead { display: table-header-group; }
  .region tr { break-inside: avoid; }
}
```

- On narrow screens move dates and refresh notes above the table. Keep store, current value and change in view. Status can sit below the store name. For prior values in details, provide a named keyboard toggle. If simultaneous comparison matters, keep both columns and confine horizontal scrolling to a labeled region with visible focus. Check that a sticky first column leaves numbers visible and the font supports tabular digits.
- While filters refresh, keep old figures labeled with their original filters and show “Updating”. On failure show the last successful time and scope. Ignore stale responses. Distinguish “No matching rows” from “Data source pending”.
- For print, expand essential details, remove sticky positioning and show filters and cutoff time. For virtualized tables, print the complete filtered result. Check row count, rightmost column and repeating headers. Split wide column groups as needed. Test keyboard sorting, narrow-screen zoom and monochrome preview. Readers should still identify the size of East's deterioration and why North is incomparable.

## Sources

- SkillMedev/document-studio (MIT) supplies comparison order, alignment, precision, totals and worksheet navigation through [Data Table Design](https://github.com/SkillMedev/document-studio/blob/3bad79a5947e9fbf5e507acde6c704fe84344348/skills/data-table-design/SKILL.md#step-2-set-alignment) and [Spreadsheet Model Builder](https://github.com/SkillMedev/document-studio/blob/3bad79a5947e9fbf5e507acde6c704fe84344348/skills/spreadsheet-model-builder/SKILL.md#step-6-format-for-navigation).
- The [Components](https://github.com/abdiraimov-otabek/dashboard-design-skill/blob/16253ae8fdb9a04c397baa3f58afc1de90b82d06/skills/dashboard-design/references/components.md#comparison-table) guide from abdiraimov-otabek/dashboard-design-skill (MIT) covers comparison tables, direction, incomplete periods and refresh states.
- The store example, print checks and implementation snippets are local additions. See [Excel custom number formats](https://support.microsoft.com/en-us/excel/review-guidelines-for-customizing-a-number-format), [W3C two-way headers](https://www.w3.org/WAI/tutorials/tables/two-headers/) and [W3C sortable tables](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/).

[SkillMedev · MIT](../THIRD_PARTY_LICENSES/SkillMedev--document-studio.txt) · [abdiraimov-otabek · MIT](../THIRD_PARTY_LICENSES/abdiraimov-otabek--dashboard-design-skill.txt)

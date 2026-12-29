# Research panels and decision charts

Use this guide to select or review a visual once the data and analysis are settled. Identify the pair to compare, the baseline and the most likely misreading. Preserve denominators, estimators, intervals and exclusion rules. Return missing inference to the analysis workflow. Check whether the selected renderer supports the design.

## Three questions for the same data

In this hypothetical concurrent randomized trial each person counts once. Seven-day completion is 120/1,000 (12%) for the old version and 150/1,000 (15%) for the new. The analysis reports new minus old as +3 percentage points with a 95% confidence interval of 0 to +6 percentage points, rounded to integers. The team agreed in advance to roll out only if the lower bound exceeds +2 percentage points.

| Question | Encoding and labels | Potential misreading |
|---|---|---|
| How many completed in each group? | Use two rows of dots on a shared axis, with count, denominator and rate at each row end. Start bar lengths at zero if using bars. | “Up 25%” alone hides baseline levels. A 25% relative increase and a 3 percentage point absolute difference answer different questions. |
| How large and precise is the effect? | Panel A shows the rates. B shows a point and horizontal interval for the difference. Label zero “No difference” and the x-axis “New − old (percentage points)”. | Overlap of the two groups' error bars cannot replace the interval for the difference. Avoid inferring significance from rounded values. |
| Can we roll out now? | Lead with the difference and interval alone, a labeled dashed line at +2 and the rollout criterion alongside. Try “Completion rose 3 percentage points, but the lower bound falls short of rollout”. Give both group sizes below. | The point estimate clears the threshold while the interval includes smaller values. Check the prespecified rule against unrounded results. Distinguish the decision threshold from statistical zero. |

With only aggregate rates, use the first design and omit unavailable counts. Individual distributions require individual records and target lines require defined targets. For observational data, describe differences or concurrent changes without claiming an intervention effect.

## Arrange panels

1. **Order by evidence.** Show baseline or raw distribution, main effect and any necessary subgroup or robustness checks. Give the effect a wider column if it drives the question. Merge redundant panels. Align panel letters outside the same corner of each plot and match text, caption and reading order.
2. **Enable comparisons along a row.** Match category order, ranges, units and color mappings for like panels. Align plot edges. Give different quantities such as percentages and percentage points separately labeled axes. Retain the overview and label the range of any zoom. Check normalization before sharing heatmap scales. Row standardization supports relative comparisons within each row only.
3. **Make the caption self-contained.** Define points, lines and bands. Specify whether sample size counts people, samples or repeated measurements, and whether errors show standard deviation, standard error or an interval at a stated level. Connect only matching subjects and note attrition and exclusions. For small samples show observations, jittered only along the categorical axis. Preserve original micrographs, use calibrated scale bars and disclose cropping, splicing and global adjustments.

## Show the decision criteria

- Keep conclusion, comparable baseline and decisive limits in view. Align time windows, currencies and populations for actuals versus budget. Date partial months explicitly. Label decision-changing gaps before peaks.
- Use sorted dots or bars for ranks, connected dots for paired periods and actual time intervals for processes. Break lines and date changes in definitions. Dash forecasts and label their start. Event markers establish timing alone.
- To compare total volume and conversion, stack charts on a shared time axis. Avoid tuning dual scales to force agreement. Show subgroup sizes and check whether mix changes drive the overall trend.
- Leave gaps for missing values and explain them. Keep real zeros and distinguish below-detection values with a symbol. Disclose off-plot extremes, nonpositive values on log scales, smoothing windows and filters. Encode bubble magnitude by area. Prefer position on a common axis for precision.

## Color, typography and delivery

| Situation | Starting point | Check on the render |
|---|---|---|
| Highlight one series on white | Try blue `#0067A5` solid lines and circles for emphasis, gray `#586574` dashes and squares for baseline and `#202833` text. Label series directly. | The colors may converge in grayscale. At final size, hide the legend and trace each line to its name in grayscale. Test color vision differences and background contrast. |
| Continuous values or deviations | Use monotonic lightness for magnitude. For deviations darken two hues away from a labeled zero, target or other reference. Hatch missing cells if useful. | Equal values should share colors across panels. Distinguish missing from out-of-range values. Avoid gradients that imply rank for unordered categories. |
| Dense labels | Put units in axis titles or headers, such as “Duration (ms)”. Match column precision to analysis and distinguish percentages, percentage points and magnitude. Thin minor ticks before shrinking type. | Check Chinese glyphs, minus signs, Greek letters, superscripts and subscripts in the final font. Keep legends off the data and endpoint labels in bounds. On the web, provide a text summary and accessible table. Make essentials readable without hover. |

**For submissions, consult the target journal's official guidance.** Match journal, article type, figure type and submission stage. Verify column width, maximum height, panel letters, font family and size, stroke weight, file format, font embedding, color mode, transparency, file size and image-processing disclosures. Photos, line art and mixed figures may require different resolutions. Record URL and access date and flag provisional specifications.

Minimum raster width in pixels is final width in mm ÷ 25.4 × required pixels per inch, rounded up. At 85 mm and 300 ppi this is at least 1,004 pixels. DPI metadata changes and interpolation cannot recover detail. For vectors, check the effective resolution of embedded rasters at final layout size.

Reopen the deliverable at actual column or screen width. Check title, caption, values, extrema, axis direction, labels, line styles and cropping. Retain input version, field mappings, transformations and export parameters for traceability.

## Sources

- [K-Dense Inc. · Scientific Visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-visualization/SKILL.md) (MIT) informs data integrity, intervals, redundant encoding and publication checks.
- [Seth Hobson · Data Storytelling](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/plugins/business-analytics/skills/data-storytelling/SKILL.md) and [examples](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/plugins/business-analytics/skills/data-storytelling/references/details.md) (MIT) inform baseline comparisons, annotations and decision order.

The examples, thresholds, colors and layout suggestions are local adaptations. No upstream scripts or dependencies were imported.

[K-Dense-AI · MIT](../THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) · [wshobson · MIT](../THIRD_PARTY_LICENSES/wshobson--agents.txt)

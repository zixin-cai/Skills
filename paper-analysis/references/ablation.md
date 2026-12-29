# How averaging can reverse an ablation result

In this fictional example, Table 2 reports mean absolute error (MAE) of test displacement, weighting samples equally and rounding to one decimal place in millimeters. The full model scores 10.0 mm and removing the correction gives 15.0 mm. Compare values at that precision. Define gain as error without correction minus full-model error, so positive values favor the correction.

Both outputs contain exactly the four test IDs below, once each, after inverse standardization. Residuals are predictions minus observations in centimeters.

| Sample | Group | Full model | Without correction |
|---|---|---:|---:|
| 01 | A | −4 | 0 |
| 02 | B | 0 | 2 |
| 03 | B | 0 | −2 |
| 04 | B | 0 | 2 |

Take absolute values and convert centimeters to millimeters. The sums are 40 and 60 mm. Dividing by 4 gives 10 and 15 mm, a gain of 5 mm. Both differences from Table 2 are 0.0 mm at the displayed precision.

If another summary reports 20 and 10 mm, check grouping. The two means are 40 and 0 mm in group A and 0 and 20 mm in group B. Equal group weights give (40 + 0)/2 = 20 mm and (0 + 20)/2 = 10 mm, reversing the gain to −10 mm. Weighting by sample counts of 1/4 and 3/4 restores the original result.

Confirm that the other summary actually used equal group weights before attributing the discrepancy to weighting. If the paper leaves weights unspecified, retain both results and report the dependence of the direction on weighting. This verifies only the calculation from residuals to table. Training and stability across samples remain unverified.

## Other comparison criteria

- When absolute tolerance a and relative tolerance r are specified for combined use, test `|recalculated − reference| ≤ a + r × |reference|`. The units of a match the metric and r is dimensionless. At zero reference only the absolute term applies. Omit relative error there. Respect the precision of rounded references.
- A rise from 80% to 82% is 2 percentage points or 2.5% relative. Rounded endpoints cannot establish the exact unrounded gain.
- For an ablation across matched seeds, calculate gains within pairs before summarizing. Report the valid pair count, missing sides and coverage of the complete-pair analysis. Overlapping error bars alone cannot establish equivalence.

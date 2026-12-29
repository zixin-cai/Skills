# Error bars with a shared zero

Define what the instrument readings will estimate. A single deflection, the difference between two deflections and the mean across positions have different uncertainties even when calculated from one table. Keep raw readings, units, reference IDs and acquisition order. Identify readings that share a zero and any resets of the displacement gauge or reading microscope.

## List the sources of uncertainty

Record each independent source on its own row with estimate, units, evidence, standard uncertainty and affected readings. Correct known biases before evaluating uncertainty in those corrections. Type A and Type B describe evaluation methods. Assess independence separately.

| Evidence | Standard uncertainty | Conditions |
|---|---|---|
| n repeats in one state, sample standard deviation s | s/√n for the mean | Independent observations under stable conditions. Use s for the spread of a single reading. |
| Calibration certificate with expanded uncertainty U and coverage factor k | U/k | Verify range, units and certificate conditions |
| Rounding to nearest step d | d/√12 | Uniform rounding error within ±d/2. Avoid double counting if repeatability already captures it. |

Write the output as a function of inputs. For independent sources multiply each standard uncertainty by its sensitivity coefficient (the partial derivative of the output), then take the square root of the sum of squares. Alternatively, propagate correlated inputs directly with `u²(y) ≈ JΣJᵀ`, where J is the row of partial derivatives and Σ the input covariance matrix. Use one accounting method. For strong nonlinearity or near-zero first derivatives, examine higher-order effects. If simulating the joint distribution, draw each shared quantity once per trial.

## Worked example with beam deflection

Assume a reference mean b = 10.000 mm and loaded means x₁ = 10.800 mm and x₂ = 11.200 mm. Each group has four independent repeats. Sample standard deviations are 0.060, 0.040 and 0.040 mm respectively. With repeatability alone and no drift, the three means have standard uncertainties of 0.030, 0.020 and 0.020 mm.

Let δᵢ = xᵢ − b. Both deflections subtract the same b, giving covariance +0.030² = 0.0009 mm².

| Quantity | Estimate / mm | Standard uncertainty / mm |
|---|---:|---:|
| Individual δ₁ and δ₂ | 0.800 and 1.200 | √(0.020² + 0.030²) ≈ 0.036 |
| Increment δ₂ − δ₁ | 0.400 | √(2 × 0.020²) ≈ 0.028 |
| Mean (δ₁ + δ₂)/2 | 1.000 | √(0.020²/2 + 0.030²) ≈ 0.033 |

**Check the original expression.** The increment equals x₂ − x₁, so the zero cancels. Treating the error bars as independent would incorrectly give 0.051 mm. In the mean the coefficient of b remains −1 regardless of how many positions are averaged. If the gauge was reset between loads, write b₁ and b₂ and reassess correlation. A shared scale factor can survive differencing.

## Caption and reporting

> Points show deflection relative to a common zero. Bars indicate ±1 combined standard uncertainty. Each load and the reference were measured four times. The deflection increment was (0.400 ± 0.028) mm, with standard uncertainty after ±.

Report the difference and its uncertainty directly. Avoid using error-bar overlap to infer significance. Keep extra digits through intermediate calculations. Usually round uncertainty to one or two significant figures and align the estimate’s final decimal place. For expanded uncertainty give k, its rationale and any justified coverage probability. A small sample alone cannot justify labeling k = 2 as 95% coverage.

## Sources

Adapted from K-Dense’s [uncertainty-and-units](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/uncertainty-and-units/SKILL.md) and [GUM methodology](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/uncertainty-and-units/references/gum-methodology.md) under MIT. This guide keeps the conversions, correlation checks and reporting rules and adds the beam example and caption. See [NIST TN 1297 Appendix A](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty) for propagation and [JCGM 100:2008 §§5.2 and 7.2.6](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf) for correlated inputs and rounding.

See [K-Dense-AI · MIT](../THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) for attribution and license terms.

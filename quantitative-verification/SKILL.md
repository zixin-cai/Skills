---
name: quantitative-verification
description: Audit a derivation, reconcile inconsistent numbers, check units and orders of magnitude, or test whether measurement uncertainty or numerical convergence changes a conclusion. Use for worked solutions, lab reports and model checks. Leave routine conversions, plotting and statistical fitting in their original workflows.
---

# Quantitative verification

Identify the decision the result supports. Fix the quantity, comparison direction, denominator, units, location and time. State which discrepancy would change the conclusion and choose the most discriminating check.

- **Where did the derivation change?** [Trace equivalent steps and branches](references/derivation-audit.md). Mark domains, signs, units, directions and necessary, sufficient or approximate steps. Try inputs that make a canceled factor zero. Settle lost branches using the original equation or boundary conditions.
- **Why do two numbers disagree?** Apply both definitions to the same small dataset. Align denominators, group weights and units one at a time. See [two averages of the same errors](../paper-analysis/references/ablation.md). For actual paper reproduction use `$paper-analysis` to retain table locations, evidence scope and itemized differences.
- **Can measurements distinguish alternatives?** Separate common references from independent variation using [measurement uncertainty](../data-analysis-and-experiments/references/measurement-uncertainty.md). Identify what cancels in differences and what survives averaging. For new devices or future periods, [check validation splits](../data-analysis-and-experiments/references/validation-design.md).
- **Is numerical stability sufficient?** Use [numerical checks](references/numerical-checks.md) and the [heat balance counterexample](references/heat-balance.md) to separate rounding, discretization, solver and model errors. Distinguish actual runs and settings from hand-derived expectations.

Report the earliest divergence, reproducible evidence and impact on the conclusion. Explain why a surviving conclusion holds. Leave source drafts and data unchanged for verification-only requests.

---
name: data-analysis-and-experiments
description: "Plan and audit experiments or model evaluation. Detect leakage, handle clustered observations, compare treatments and propagate uncertainty from shared measurements."
---

# Data Analysis and Experiments

Use this Skill when the task is to inspect, test, model, or decide from prepared tabular data. Establish the observation unit, grouping or pairing, time scope, and decision target before selecting a method.

## Routes

| Task | Reference | Entry |
|---|---|---|
| Generalization to a new device, group or time window | [Splits, leakage and nested validation](references/validation-design.md) | Compare group membership and feature availability before fitting. |
| Shared calibration errors, uncertainty and error bars | [Shared reference uncertainty](references/measurement-uncertainty.md) | Propagate shared terms before rounding. |

For mathematical derivations or numerical refinement checks, use `$quantitative-verification`. For reproducing an exact paper result, use `$paper-analysis`.

## Execution
- Preserve input files. Write reports to explicit new paths and state whether sampling or the full data was analyzed.
- Report effect sizes, intervals or uncertainty, sample limits, and decision impact. Do not reduce the result to a p value, score, or ranking.
- Interpret correlations, regressions, anomaly labels and scores in context. Verify causes and proposed fixes before drawing causal conclusions or changing data.
- For A/B tests, analyze the complete planned window. Do not stop early because an interim result is significant.
- For business, investment or accounting decisions, compute or validate statistics only when delegated. Return results to the domain owner who defines hypotheses and metrics, interprets unit economics and makes the decision.
- For product and marketing experiments, own statistical design, analysis, uncertainty, and statistical interpretation. `$webapp-engineering` and `$software-quality` own assignment, telemetry, rollout, and guardrail implementation.

Use `$data-visualization` for chart rendering and `$sqlite-analysis` for read-only SQLite exploration and SQL review.

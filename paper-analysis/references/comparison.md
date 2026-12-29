# Resolve apparent disagreement between papers

1. Express both claims in the same direction. Specify target, baseline, metric, time and estimand. Check whether definitions can be converted without loss. A relative change without a baseline cannot establish an absolute difference.
2. Check overlap using registrations, dataset versions, sites, years, sample sizes and author statements. Group a preprint and its final publication as one work. Count papers, independent samples and independent replications separately.
3. Check for different questions, measurements, sampling variation and design bias. Compare effects and intervals. Separate significance tests or interval overlap cannot settle whether effects differ. Verify estimands and dependence before a direct test.
4. If conflict remains, apply the same criteria for directness, bias, precision and applicability. Explain which study better answers the question and why. If undecidable, identify the most informative additional observation. State condition-specific findings separately and avoid voting by paper count.

## Fictional example

Does a new method reduce average task time? Assume independent random samples from the same task distribution on identical hardware. Both reports subtract new time from old time, so positive differences indicate savings.

| Simulated source | Direct result | Check |
|---|---|---|
| A, Figure 2b and caption | 4 seconds saved, standard error 1 second | Bars show one standard error. A normal approximation gives a 95% interval of about 2.04 to 5.96 seconds |
| B, Table 1 and Supplementary Table S2 | 3 seconds saved, standard error 2 seconds | The supplement confirms task-level analysis. The same approximation gives a 95% interval of about −0.92 to 6.92 seconds |

A is statistically significant and B’s interval includes zero. Both point estimates favor time savings. The estimates differ by 4 − 3 = 1 second. Under independence the standard error of the difference is √(1² + 2²) ≈ 2.24 seconds. The approximate 95% interval is 1 ± 1.96 × √5, or −3.38 to 5.38 seconds. These data establish neither a difference between studies nor equivalence.

If the supplement shows shared tasks, withdraw the independence calculation. Obtain paired differences or covariance, otherwise describe the results separately. If B measured the 95th percentile of time, report tail performance separately and drop the direct mean comparison.

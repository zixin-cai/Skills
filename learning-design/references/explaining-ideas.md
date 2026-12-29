# Explaining technical ideas to unfamiliar audiences

Use for popular science, technical explanations, textbooks and lecture notes. Probe for a misconception before offering a hint. Test again on a fresh case.

## Locate the likely wrong inference

Write a one-sentence prediction with its conditions. Then write a plausible version missing one condition. Find the smallest case in which their predictions diverge. That case tells you which part of the explanation must stay. Keep quantities and comparison baselines consistent across versions. Deliver only the version the audience needs.

An analogy should support a prediction. Map objects, actions and outcomes, then identify an extra assumption readers might import from the familiar setting. Show one instance where it fails and immediately explain the difference in the original quantities. If the analogy merely renames things, start with the concrete situation.

## Does averaging four watches halve the error?

Test the claim “Averaging four readings halves the error” in this hypothetical example. Distinguish the spread of repeated measurements from distance to the true value.

**For a general audience**, imagine four darts landing on either side of a bullseye. Average their horizontal positions and the misses to the left and right can partly cancel. But if everyone aims at the same mark to the right of the bullseye, the average lands too far right too. Four watches set by the same clock running 3 seconds fast behave similarly. Their individual fluctuations can partly cancel. The shared 3-second bias remains.

**For an undergraduate class**, suppose each watch also has independent, zero-mean random error with a standard deviation of 4 seconds. Each term in the average has weight ¼, so its standard deviation becomes 1 second. With independence, variances add. The average has standard deviation √(4 × 1²) = 2 seconds. To measure distance from the truth, include squared bias in the root mean squared error. One watch gives √(3² + 4²) = 5 seconds. The average gives √(3² + 2²) ≈ 3.61 seconds. Only the standard deviation of the random component halves.

**For peers**, let the reading error be \(b+\varepsilon_i\), with fixed bias \(b=3\) seconds, zero-mean random terms of equal variance \(\sigma^2=16\) seconds² and common pairwise correlation \(\rho\). The mean squared error of the four-watch average is \(b^2+\sigma^2(1+3\rho)/4\). Pairwise zero correlation suffices for the previous example. If four displays copy a single reading, \(\rho=1\) and the root mean squared error stays at 5 seconds.

**Check the analogy during revision.** Four separately thrown darts illustrate shared bias but can suggest four independent observations. Copied readings correspond to four photographs of one landing point. The dependence among random terms changes while the bias stays fixed. Even without the darts, readers should be able to infer what shrinks from how the watches were set and where the readings came from.

## Method credit

Adapted from [DreambigOu/ELI5 on audience and explanation levels](https://github.com/DreambigOu/ELI5/blob/a766623b062331fdde53467001379b4ddf3acc2f/skills/eli5/SKILL.md) (MIT). This adaptation selects depth by what readers need to explain, recompute or audit. It drops age assumptions and simplifications that distort the claim. The contrasting predictions, dart analogy and numerical example are local additions.

See [DreambigOu · MIT](../THIRD_PARTY_LICENSES/DreambigOu--ELI5.txt) for attribution and license.

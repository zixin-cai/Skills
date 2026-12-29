# Work backward from results to a research question

Use when an introduction says only “few studies exist” or an abstract lists activities without clarifying the contribution. Check the original comparison and closest papers first. For language edits, list changes to the argument separately for the author. See [voice and evidence strength](scholarly-voice.md) for sentence-level checks.

## Find the unsupported inference

For each close study record the passage, conditions, comparison and judgment the evidence permits. Add the present paper to the same table. Make the reviewer’s case that existing work already answers the question. In particular, could a reader derive this conclusion from disaggregated appendix data?

- If so, say what recalculation, independent replication or a test under new conditions adds. Withdraw novelty claims based on terminology alone.
- Otherwise identify the missing information and which decision it could change. Align metrics, weights and controls before calling two findings contradictory.
- Empty cells suggest where to look. When literature cannot be verified, state the question directly. A failed search cannot support a priority claim even with “to our knowledge.”

## Three bilingual passages from one result

This literature scenario and its numbers are fictional. Never use them as research evidence. Assume a prior paper reported only mean absolute errors averaged equally across two cases. The current paper recalculates from original predictions using the same definition, weighting sample points equally within each case.

| Mean absolute error (K) | Steady state | Transient | Equal case weights |
|---|---:|---:|---:|
| Model A | 1 | 5 | 3 |
| Model B | 3 | 2 | 2.5 |

**Introduction.** Begin with the established finding and show where applying it to a different setting becomes difficult. Cite the verified prior work in a real manuscript.

> 两个算例等权时，模型 B 的平均绝对误差较小。仅凭这两个模型的总分，无法判断稳态算例占更大权重时应选哪一个模型。我们用原始预测重新计算各算例的误差，考察模型排序是否随权重改变。
>
> Model B had the lower mean absolute error when the two cases carried equal weight. The published averages alone do not tell us which model to choose if the steady-state case matters more. We used the original predictions to compute errors for each case and examined how the ranking changed with the weights.

**Abstract.** Give the threshold that changes the decision. The added insight should remain clear after removing claims like “首次全面揭示权重的重要性” (the first comprehensive demonstration of the importance of weights).

> 我们对一个稳态算例和一个瞬态算例的预测误差重新加权。两个算例等权时，模型 B 的加权平均绝对误差较低（B 为 2.5 K，A 为 3 K）。稳态算例的权重超过 60% 时，模型 A 的误差更低。
>
> We reweighted prediction errors for one steady-state case and one transient case. With equal weights, model B had a lower mean absolute error than model A (2.5 vs. 3 K). Model A had the lower weighted error when the steady-state case accounted for more than 60% of the total weight.

**Discussion.** Explain the reversal and identify what would justify applying the threshold elsewhere.

> 稳态算例中，A 的误差比 B 小 2 K，瞬态算例中却大 3 K。这两个差值决定了排序反转的位置。要为另一组算例选择模型，还需要知道各算例的误差差值和实际采用的权重。
>
> Model A reduced the error by 2 K relative to B in the steady-state case but incurred an extra 3 K in the transient case. These two differences determine where the ranking reverses. Choosing a model for another set of cases would require the error differences and weights for those cases.

**Check before delivery.** With steady-state weight w and transient weight 1 − w, the weighted error for A minus B is (3 − 5w) K. At 50%, 60% and 100%, respectively, B wins, the models tie and A wins. Replacing “超过” (more than) with “至少” (at least) changes the result. Equal-weight totals alone cannot establish a reversal. Label a post hoc threshold exploratory and avoid presenting it as prespecified.

## Source and adaptations

[Li Shixiong · Academic Paper Strategist, steps 2.2–2.3](https://github.com/lishix520/academic-paper-skills/blob/c325557646e9418939ccc7b99171b149ad6314f1/strategist/SKILL.md#step-22-research-gap-identification-ai-analysis) (MIT). Recast the gap matrix and nearest-study comparison as a test of whether earlier evidence implies the current conclusion. The verification method, worked example and bilingual passages are original.

License and attribution · [lishix520 · MIT](../THIRD_PARTY_LICENSES/lishix520--academic-paper-skills.txt)

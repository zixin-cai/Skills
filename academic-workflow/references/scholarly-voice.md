# One study in the results, discussion and abstract

Use these bilingual examples to revise, shorten, translate or review Chinese and English empirical papers. Follow the manuscript language unless another is requested. Keep substantive suggestions separate during language edits. See [scientific English](english-scholar-edit.md) for sentence-level decisions.

## Trace a conclusion back to the evidence

Start with the sentence readers are most likely to cite. Find the supporting results or table and the comparison defined in the methods. Check groups, sample, time, metric, units, direction and uncertainty. If denominators differ across text and table, check exclusions and missingness. Flag unresolved conflicts without choosing a number.

Distinguish observations, estimates, explanations and conjectures. Report observed differences directly. Mechanisms require separate evidence. Label post hoc subgroup differences exploratory. Cut generalities and repeated evaluations first. Keep negative results, contrary evidence and limitations that affect interpretation.

## Three ways to present the same evidence

In this fictional exercise, two retrieval methods share a single test set of 1,000 Chinese queries. Top-1 hit rate is the prespecified primary metric. Table 2 reports 820/1,000 for A and 800/1,000 for B. A minus B is 2.0 percentage points, with a 95% confidence interval of −0.5 to 4.5 percentage points.

**Results.** Report the comparison readers can check in the table. Even in a combined results and discussion section, mark where interpretation starts.

> A 和 B 的首位命中率分别为 82.0% 和 80.0%，相差 2.0 个百分点（A 减 B，95% 置信区间为 −0.5 至 4.5 个百分点，表 2）。
>
> The top-1 hit rate was 82.0% for A and 80.0% for B. The difference was 2.0 percentage points (A minus B, 95% CI −0.5 to 4.5 percentage points, Table 2).

**Discussion.** Explain how far the comparison answers the question. Connect each limitation to the inference it affects. Discuss causes only with supporting evidence.

> A 的点估计较高，但区间也包含 A 略低于 B 的情形。仅凭这一组中文查询，尚无法判断两种方法在其他语言中的相对表现。
>
> The point estimate favored A, although the interval also allows for a small advantage for B. How the two methods compare in other languages remains unknown.

**Abstract.** Condense the final manuscript. Open with the question or comparison and retain the main finding and its limits. This excerpt covers the comparison and conclusion. Follow venue requirements for the full abstract.

> 我们在同一组 1,000 条中文查询上比较了 A 和 B。A 的首位命中率比 B 高 2.0 个百分点（95% 置信区间为 −0.5 至 4.5 个百分点），差异方向仍不确定。
>
> We compared A and B on the same 1,000 Chinese queries. The estimated difference in top-1 hit rate was 2.0 percentage points in favor of A (95% CI −0.5 to 4.5 percentage points). The direction of the difference remains uncertain.

## Editing examples

| Original | Revision and reasoning |
|---|---|
| 随着检索技术的不断发展，提升检索效果具有重要意义。 | If the question remains clear without this opener, begin with the first abstract sentence above. Preserve any specific background evidence and its citation. |
| 本文对两种方法在首位命中率方面的表现进行了对比分析。 | “我们比较了两种方法的首位命中率。” Keep “本文” if that is the author’s usual voice. Put the action in the verb and retain the metric. |
| We conducted an evaluation of A and B on the same set of queries. This revealed a difference in performance. | “We evaluated A and B on the same queries. On these queries, the top-1 hit rate was 82.0% for A and 80.0% for B.” Carry familiar information forward and end with new data. Insert numbers only if verified and within scope. |
| A 显著提升了 2%，证明该方法普遍有效。 | **Ask the author.** The sentence confuses percentage points and relative change and overstates significance and generalizability. Suggest the results sentence above and the discussion caveat. Leave the claim intact during proofreading pending the author’s decision. |
| The two methods were equivalent. | **Ask the author.** An interval containing zero cannot by itself establish equivalence. Check for prespecified equivalence margins and the corresponding analysis. If unavailable, suggest reporting the difference and interval. |

Read the title and abstract alone for unintended implications about causation, populations or mechanisms. Compare every qualifier such as “可能” (may), “仅限” (limited to) and “在……条件下” (under … conditions) against the original to catch widened claims.

## Sources and adaptations

- [K-Dense · scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/tree/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-writing) (MIT). Section roles, evidence checks and uncertainty language draw on SKILL.md, references/imrad_structure.md and references/writing_principles.md.
- [Orchestra Research · ml-paper-writing](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/773a52944ba4747a18bd4ae9ade53fff041adcbc/20-ml-paper-writing/ml-paper-writing) (MIT). Adapted the abstract, reader expectation and precision guidance from SKILL.md and references/writing-guide.md. The bilingual examples and figures are original exercises. Never cite them as research evidence.

Licenses and attribution · [K-Dense-AI · MIT](../THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) and [Orchestra-Research · MIT](../THIRD_PARTY_LICENSES/Orchestra-Research--AI-Research-SKILLs.txt).

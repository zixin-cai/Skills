# Does the revised passage support the same conclusion?

Use this for high-risk passages in an edit or translation. Borrow only the relevant features of private samples, such as directness. Leave greetings, promises and relationships in their original setting. “我再想想” may suit a friend. An anonymous review needs to say which evidence still leaves which explanation open.

## Remove boilerplate and inspect the evidence

Consider this fictional draft.

> It is worth noting that the results of our study clearly demonstrate the effectiveness of the new approach. In the 12 runs for which paired observations were available, the median error decreased from 5.1 to 4.8 mm. No measurements were made at high loads [7].

If [7] only defines high loads in another study, question its placement. In a language edit, keep it and flag the issue. If the author confirms [7] documents these measurements, try the following.

> Of the runs, 12 had paired observations. In those runs, the median error fell from 5.1 to 4.8 mm. The measurements did not cover high loads [7].

“Clearly demonstrate” adds no evidence. Keep the pairing criterion visible so 12 runs cannot be mistaken for the entire experiment. A shorter version could read “Across 12 paired runs, the median error fell from 5.1 to 4.8 mm.” Keep the high-load limitation and citation adjacent. Without the distribution, a difference in medians cannot show that every run improved by 0.3 mm.

中文口头汇报可说“能前后对上的有 12 次。误差中位数从 5.1 毫米降到 4.8 毫米。高负荷下怎么样，我们还没测。”论文结果段可写“在 12 次具备配对观测的试验中，误差中位数由 5.1 mm 降至 4.8 mm。此次测量未覆盖高负荷工况 [7]。”谁测的、谁公布的需要从原稿核实，转述他人工作时不用“我们”。

## Compare substantial revisions

From the skill directory, run the [local comparison script](../scripts/check_revision.py) on two UTF-8 plain text, Markdown or TeX drafts. It reads the files and writes to standard output. Short messages need no files.

```bash
python3 -B scripts/check_revision.py original.md revision.md --term '对照组' --term 'RMSE'
```

- Align paragraphs using version IDs, figures, citations and equations. Inspect flagged numbers, units, mathematical symbols, citation keys and negations in context. Changes in wording, order and formatting can be justified. Add `--json` for structured output.
- Exit code 0 means no tracked literal change, 1 means candidate differences and 2 indicates input or usage errors. Compare long texts chapter by chapter to avoid changes cancelling out. Output can contain excerpts. Keep it within the authorized scope.
- After removing “仅” or “可能” or turning association into causation, test implication in both directions. Swapped A/B labels with unchanged number order can escape detection. Manually check translated units, conversions, formula equivalence, nested LaTeX, footnote and citation attribution, and numbers in figures. See [claim checking](claim-check.md) for evidentiary support.

## Sources

[Codex Academic Humanizer](https://github.com/henmuc/codex-academic-humanizer/blob/496d5d897d920d1c8f0d382e31406eeff0f29e45/SKILL.md) informed safeguards for terminology, data, citations, qualifications and paragraph roles. [Context-Aware Humanizer](https://github.com/quqxui/context-aware-humanizer/blob/1d2fcb4693297f9d2687cdd21a46d900adfc4162/SKILL.md) informed attention to reader relationships and occasion. The two-way test, paired example and read-only script are local additions. No personal profiles are created automatically.

Licences and attribution · [henmuc · MIT](../THIRD_PARTY_LICENSES/henmuc--codex-academic-humanizer.txt) / [quqxui · MIT](../THIRD_PARTY_LICENSES/quqxui--context-aware-humanizer.txt)

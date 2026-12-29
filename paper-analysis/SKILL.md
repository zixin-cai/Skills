---
name: paper-analysis
description: Explain or critique a specific paper, trace a claim to its figures and methods, recalculate a metric, diagnose a reproduction mismatch, or reconcile conflicting results from named studies. Use research-synthesis for a body of evidence and academic-workflow for a formal referee report.
---

# Read a paper against its evidence

Start with the reader’s question. For a single figure, trace only the context needed to interpret it. When teaching someone to read papers, demonstrate where to look, why, and how each observation changes the judgment.

## Choose the task

- **Recalculate or reproduce a result.** Start with [reproduction and discrepancies](references/reproduction.md). Distinguish reading a plot, recalculating a metric and rerunning an experiment. Use the [result record](assets/result-record.md) and [ablation example](references/ablation.md) as needed.
- **Compare specific results.** Use [the disagreement example](references/comparison.md) to align the questions, estimates and assumptions.
- **Explain or appraise a claim.** Follow the steps below, selecting [checks by study type](references/evidence.md) for the relevant evidence.

## Trace the claim

1. **Establish access.** Check the title, version and corrections. Record which text, captions, appendices, supplements and registered plans you could inspect. With only an abstract, explain the reported findings and reserve judgments requiring the full text. Keep private manuscripts and identifying details within the authorized environment.
2. **State a testable question.** Read the end of the introduction and the abstract for the problem, prior baseline and claimed contribution. Specify population or object, comparator, metric, time or parameter range. Distinguish descriptive, predictive, causal, mechanistic and conditional claims. Attribute priority claims to the authors unless independently checked.
3. **Explain why the method could answer it.** Trace inputs or samples through grouping, measurement, transformations, derivation or fitting to the output. Identify which explanations each choice excludes and what assumptions remain. Assess each kind of evidence separately.
4. **Read the result independently.** Locate the precise panel, table cell, equation or passage before comparing it with the abstract and discussion. Inspect the original figure and caption for scales, units, denominators, independent sample counts, error bars, baselines and normalization. Label reported values, graphical estimates and recalculations separately. Show inputs and formulas. Disclose when only a caption or prose was accessible.
5. **Follow references to supplements.** Check exclusions, alternatives, negative results and sensitivity analyses. Match samples, models and time windows across tables. For conflicting numbers, cite both locations and definitions, retaining any unresolved discrepancy. Distinguish unavailable material, information absent from the parts read and procedures explicitly omitted.
6. **Qualify the conclusion.** Give the strongest support, most important alternative explanation and evidence that would distinguish them. Explain each concern’s effect on magnitude, direction, credibility or applicability, including unknown directions. Assess reporting completeness, bias in individual results and certainty across studies separately. Avoid aggregate paper scores.

## Answer the reader

Lead with the answer. Separate the authors’ claim, direct evidence, your assessment and open questions. Cite sections, figures, tables or equations for each key judgment. Distinguish printed and PDF page numbers where necessary. Identify conclusions that can be quoted directly and those requiring qualifications. Attribute earlier findings to their original studies. Use the [reading note](assets/reading-note.md) for reusable notes and plain language for short answers.

Use `$textbook-extraction` to recover original page positions for scans, interleaved columns or displaced captions. Use `$literature-search` for additional papers, dataset versions, corrections or retractions and `$quantitative-verification` for derivations and precision checks. Route thematic synthesis, cohort deduplication and gap assessment to `$research-synthesis`. Route manuscript drafting, editing and formal peer review to `$academic-workflow`.

See [method sources and adaptations](references/source.md).

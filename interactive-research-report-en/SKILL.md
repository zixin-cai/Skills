---
name: interactive-research-report-en
description: Turn an existing evidence set into an English interactive research report with traceable claims, accessible comparisons, source details and a readable static fallback.
---

# Interactive research reports

Identify the main reader question and the decision the evidence can support. Inventory the supplied sources, dates, populations, definitions and limitations. Give each finding a stable source reference. Distinguish observed results from scenarios. Mark gaps instead of supplying new facts.

## Design the reading path

1. Write a first screen that answers the question, names the scope and gives the most important caveat. The main finding must remain understandable without interaction.
2. Choose a control only when it changes a meaningful comparison. Use a filter for subgroups, a switch for alternative denominators and expandable notes for methods. For a single fixed result, use a labeled static exhibit.
3. Show the active selection, sample size, unit and time range next to the result. Update the headline, chart, table and source note together. Provide a reset action. Keep scales consistent across comparable views or announce a scale change.
4. Use labeled controls reachable by keyboard, visible focus and text equivalents for color. Make source notes available without hover. Provide a table or short narrative for print and for readers who cannot use the interaction.
5. When delivering HTML, prefer a self-contained page with native controls. Treat source text as plain text. Exclude confidential rows from the distributed file, including hidden data. Filtering the display does not protect embedded records.

## Worked denominator check

Fictional study log S1 records 18 completions among 20 participants in group A and 12 among 30 in group B. The groups are disjoint. The question is what fraction of participants completed the study.

| Selection | Completed | Participants | Rate |
|---|---:|---:|---:|
| All | 30 | 50 | 60% |
| A | 18 | 20 | 90% |
| B | 12 | 30 | 40% |

Start at 60%. Selecting A shows 90% and the denominator 20. Reset restores 30 of 50. Averaging the two percentages gives 65%, which weights groups equally and answers a different question. The observed gap alone cannot establish causation.

## Check the delivered view

Verify every selection against the underlying counts. For zero eligible records, clear the previous result and display “No eligible records.” Test keyboard order, narrow screens, reset, source links and print output. State which checks were actually performed.

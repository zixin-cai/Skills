# Sequence evidence for a talk, a reading copy or a lesson

Use this guide to reorder slides, narrate a chart or adapt a handout. Identify who advances the pages. Treat a projected PDF as a talk and a privately read PPTX as a reading copy. Produce only the requested version. For a faithful page-by-page export, preserve pages and numbering and flag dependencies on animation or speech separately.

## Test neighboring slides

Read just the body-slide headlines in order, then hide them and read the figures. The two readings should agree.

- **Section labels alone.** Replace “Pilot → Analysis → Next steps” with a question the audience cares about, an answer visible in the chart and any condition still needed for judgment. Let a class predict before revealing the answer. Give a reviewer the answer first.
- **Claims beyond the evidence.** Locate support for every comparison, causal claim and scope qualifier. Two medians support “Median checkout time for one book fell 40% after the pilot.” They cannot show that a kiosk made every reader 40% faster. Put limits beside the number.
- **Lost orientation.** Keep axes, units, color meanings and object order stable. Add one layer to a shared base. Start a new page and name the change for different experiments, denominators or steps that need review. Mark the area on an overview before zooming in, then retain a locator and label the new scale.
- **Repetitive pages.** Repeat placement to support prediction and verification. Merge values that readers can compare side by side. For discussion, reduce the full chart to a compact, labeled observation and give the question room. If time shrinks, combine intermediate reveals while retaining the full comparison and its limitations.

## Library checkout pilot

Continue the [fictional layout exercise](presentation-art-direction.md#one-fact-in-three-reading-orders). Median checkout time for one book was 90 seconds before the pilot and 54 after, with 100 observations per period. There are no paired individual records or control group data. These page counts apply only to this example.

### Live talk in three slides

| Slide and headline | What the audience sees | Speaker cue |
|---|---|---|
| 1. How much did checkout time change for one book? | Label the chart “Median checkout time for one book (seconds).” Show a horizontal bar for 90 seconds before the pilot. Mark the second position “Make a prediction” so an empty slot cannot look like zero. | “Start at zero on the left. A shorter bar means less time. Where do you think the second bar will stop?” Pause. |
| 2. Median checkout time fell by 36 seconds | Keep the first bar and origin. Add the 54-second bar below. Label both ends and mark the 36-second gap. Below, show “100 observations per period, no individual matching.” | “Look at the right ends. The difference is 36 seconds. What share of the original 90 seconds is that?” Point to the upper bar before revealing 40%. |
| 3. The median fell 40%. Did everyone get faster? | Keep the order in a summary of medians, 90 seconds before and 54 after. Show 36 ÷ 90 = 40% beside it. Below, conclude that individual changes require matched records. | “The two sets of 100 may include different people. Even with matched records, we would need to examine other changes during the period before explaining the cause.” |

For a board that needs results only, start with slide 2 and move the calculation and caveat from slide 3 beside the chart. Skip the axis walkthrough for experienced readers.

### One-page PDF for independent review

Use the complete chart from slide 2 without the prediction. Title it “Median checkout time for one book fell from 90 to 54 seconds.” Combine narration and calculation in a caption.

> We observed 100 checkouts in each period. The medians differ by 36 seconds, down 40% from the original baseline [(90 − 54) ÷ 90]. The records cannot show whether everyone got faster or whether the kiosk caused the change.

Label the chart “Fictional teaching data.” In a real project provide the source and observation period. Preserve any counterexample that disappeared before the final animation frame as a small comparison or a separate page. After export, hide notes and verify that the isolated page conveys denominator, scope and limitations.

### Classroom handout with answers on the back

On the front use a neutral heading such as “Checkout times in two periods.” Keep the two bars, units, sample sizes and fictional-data label. Remove the difference and answers. Leave one line for arithmetic and two for explanation. Both questions should use the chart without turning the page.

1. Relative to the earlier period, calculate the reduction in seconds and percent. Circle the denominator.
2. Rewrite “Everyone was 40% faster” as a supported finding. What records are missing?

Keep the same numbering on the back. For question 1 show 90 − 54 = 36 seconds and 36 ÷ 90 = 40%. A result of 66.7% uses 54 as denominator and answers how much higher the earlier median was relative to the later one. For question 2 use the PDF conclusion and identify the missing paired records. For single-sided printing move answers to the designated solution area. Check [print layout](../../editorial-design/references/print-art-direction.md) for writing space, grayscale readability and pagination. Check headings, headers and captions for accidental hints.

## Adaptations and credits

- [mpuig/agent-slides · slides-critique](https://github.com/mpuig/agent-slides/blob/820782a5fb8cb8f251d7c0750e4299c321cd068c/skills/slides-critique/SKILL.md#step-2-evaluate-against-criteria) (MIT) informed headline checks, narrative transitions and comparisons of neighboring compositions.
- [K-Dense · scientific-slides](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-slides/SKILL.md) and [progressive disclosure](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-slides/references/data_visualization_slides.md#progressive-disclosure-techniques) (MIT) informed layered reveals, overview-to-detail transitions and page breaks. The three arrangements, speaker cues and error diagnosis are local examples. No upstream executor or online generation workflow is included.

See [K-Dense-AI · MIT](../THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) and [mpuig · MIT](../THIRD_PARTY_LICENSES/mpuig--agent-slides.txt) for licensing and attribution.

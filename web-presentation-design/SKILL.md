---
name: web-presentation-design
description: Create browser-based slide decks and HTML presentations with an audience-focused narrative, accessible navigation, responsive layouts, and reliable print output.
---

# Web presentation design

Identify the audience, the decision they face, the speaking time, and how they will open the deck. A projected talk needs legible claims at a distance. A deck shared for independent reading needs context and definitions that survive without a speaker.

## Plan the sequence

Write the takeaway of each slide as a sentence. Read the sentences in order. If a conclusion depends on a missing comparison, add that comparison before polishing the layout. Give each slide a visual job, such as locating a change, comparing choices, or demonstrating a sequence.

Choose a consistent canvas for projection and a reading order for narrow windows. Use a small set of recurring layouts. Reserve prominent motion for a change the audience needs to follow. Show the final state immediately when reduced motion is requested.

## Worked example — choosing a pickup window

A fictional library is testing evening collection. The audience must decide whether to extend a trial. Use three slides and keep the limitation visible on the decision slide.

| Slide headline | Visual evidence | Presenter cue |
| --- | --- | --- |
| Evening pickup accounted for 30 of 120 collections | A single horizontal bar split into 90 daytime and 30 evening collections with direct labels | Explain that these are completed collections in the trial week |
| Total collections rose by 12 | Two bars from a common zero baseline, 108 before and 120 during the trial | Daytime collections fell by 18 while 30 occurred in the evening |
| Run a second trial before changing permanent hours | Two comparable weeks on a calendar and a short list of measures | Track collections, staffing hours, and unclaimed holds under comparable conditions |

The evening share is 25%. Total volume grew by about 11.1% relative to the previous week. Neither number establishes how many additional visits the new hours caused. Keep the denominators in the labels and mark the data as illustrative in the deck.

## Build the browser experience

- Give each slide a stable fragment identifier and a descriptive heading. Use one navigation function to update the displayed slide, progress text, controls, and address. Validate unknown fragments and handle browser history without creating loops.
- Provide labeled previous and next buttons. Respect the first and last slide boundaries. Ignore slide shortcuts while focus is in an editable field or when a control already owns the keystroke. Keep native scrolling available for content taller than the viewport.
- In single-slide mode, remove inactive controls from keyboard navigation and the accessibility tree. Preserve focus on persistent controls where possible. If focus would disappear with an outgoing slide, move it to an appropriate visible target.
- Keep the complete sequence readable when enhancement scripts fail. Use a separate print layout that exposes all slides in order, removes controls, and avoids clipping. Check any hidden states or animation styles that might also affect printing.
- Give charts a text summary and direct labels. Use relative asset paths for a portable package and include only authorized materials. Keep confidential presenter notes out of shared HTML, including comments and hidden elements.

## Rehearse delivery

Open the actual deliverable at the first slide and at a middle fragment. Reload, navigate backward and forward, and try an invalid fragment. Check a short viewport, a phone in portrait orientation, and enlarged text. Look for captions covered by controls and charts whose tick labels disappear.

Preview the printed pages when printing is part of delivery. Verify that each required slide appears once, in order, including the last slide. For offline delivery, check the package without network access and inspect fonts, media, and charts for missing dependencies. Report untested modes separately.

# Trace the drawing back to its evidence

## Choose a view

| Reader's question | Draw and verify | Risks to scientific meaning |
|---|---|---|
| How does the apparatus measure the signal? | Use a plan or section showing the detector surface and key ports. Draw the measurement path before the control lines. Trace each line from origin through the quantity transmitted to destination. | Keep component order even if lines cross. Bridge or break crossings that exist only in projection and explain true junctions in the legend. |
| What mechanism explains the observation? | Keep the interface, normal or axes. Mark where quantities act. Fix the viewpoint and reference position across states. | Distinguish trajectories from force vectors. Long arrows may imply larger values. Supply a scale only when length encodes magnitude. |
| How does the method produce the result? | Label edges with what moves and nodes with operations. Align parallel branches by stage and mark the merge step. | Joining independent replicates can imply pooled samples. If only estimates are compared, carry each branch to its own estimate before joining them for comparison. |
| What should readers remember from a graphical abstract? | Identify the comparison, conditions and strength of evidence in the conclusion. Lead with the difference and show the setup in a smaller inset. | For signals measured at just two angles, show those two conditions. A continuous trend or confirmed mechanism would require additional evidence. |

For complex diagrams, link disputed elements to sources in working notes. For example, “Panel B, probe to recorder. Methods §2, paragraph 3 gives output voltage only. Sampling rate unknown.” Preserve source units and leave unknown values unset. Label predictions and observations where they appear. If dashes mark construction lines, choose a different convention for conjecture.

Calculate scale bars from the calibration and resizing of the same image. Recalculate for each inset. At 2 µm/pixel, a 100 µm bar spans 50 original pixels after cropping without resampling. Enlarging the inset uniformly by two gives a 100-pixel bar still labeled 100 µm. Without calibration, avoid estimating dimensions from a schematic.

## Edit and verify

The [plane mirror](../assets/reflection.svg) shows exact angles with arbitrary segment lengths in an ideal model. It uses no experimental readings. Copy it into the project and edit by group. Keep space between rays and normal, moving secondary notes to the caption.

**Sample caption** — Light strikes a plane mirror at O. Both incidence and reflection angles measure 60° from the normal at O. Solid arrows show propagation and the dashed line marks the normal. Segment lengths are schematic.

| Group | Basis | Check on the render |
|---|---|---|
| `mirror`, `normal`, `incidence-point` | The chosen frame puts the mirror horizontal and the normal perpendicular to it. | The mirror's upper edge at y = 298 meets the normal at x = 420 at the center of O. |
| `incident`, `reflected` | The law of reflection fixes the directions given light from the upper left. | One arrow points toward O and the other away. Both rays stay above the mirror. Horizontal components have the same sign and vertical components opposite signs. |
| `angles`, `legend` | Incidence is set to 60°. The model predicts reflection in degrees. | From O to either far endpoint, absolute offsets are about 311.769 horizontally and 180 vertically. The angle from the normal is arctan(311.769 / 180) ≈ 60°. A reading of 30° suggests an arc measured from the mirror. |

**Change incidence to 30°.** SVG y increases downward. Keep O and the vertical offset of 180. Set the horizontal offset to 180 tan(30°) ≈ 103.923. Move the endpoints to (316.077, 118) and (523.923, 118). Center the arrowheads on their segments and rotate by 60° and −60° respectively. Run the radius-94 arcs from (373, 216.594) through (420, 204) to (467, 216.594) and adjust both sectors. Reposition ray and angle labels, using external leaders when space is tight. Update the SVG title, desc and caption. If only the labels change, the geometry check still yields 60° and the drawing needs correction.

## Publication checks

- At final column width, hide the title and trace the paths. Check arrow tips, point labels and arc endpoints. If objects blend in grayscale, add direct labels or line styles before adjusting color.
- Scale uniformly to preserve angles. At 90 mm wide, the example's 23-unit legend type measures about 23 × 90 / 840 × 72 / 25.4 ≈ 7 pt. If larger type is required, adjust spacing or move repeated legend information to the caption.
- In the embedded manuscript, check panel letters, references, captions, symbols, superscripts and subscripts. Inspect Chinese glyphs, degree signs and dashes after raster or document export. If only the standalone figure was available, say so.

## Sources

K-Dense's [schematics checklist](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-schematics/SKILL.md#quick-reference-checklist) and [drawing practices](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/scientific-schematics/references/best_practices.md) are [MIT licensed](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e4e38c16181e688f379e7fbe287a9fae882b447d/LICENSE.md). This local vector review adapts element tracing, arrow disambiguation, grayscale and column-width checks. It uses no generation, scoring or external submission service.

For optics see [OpenStax Physics §16.1 Reflection](https://openstax.org/books/physics/pages/16-1-reflection). The drawing, coordinates, angle conversion and scale-bar example are original.

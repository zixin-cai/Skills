# Swipeable mobile cards

For an article split into individually savable images, design the interior card most likely to be captured on its own before setting the cover. For a simple slicing request, preserve the original content and order and check seams.

## Make each card work alone and in sequence

- **Repeat one anchor.** For a story, borrow Editorial's paper ground, large serif headline and thin rules to align new discoveries. For reasoning, borrow Minimal Swiss's centerline and single accent. Keep the changing object in one place and color meanings stable. Hide alignment grids that resemble axes.
- **Plan the seams.** Lay out a panorama at one scale and cut at multiples of one card width. Textures and paths may cross. Keep terms with definitions, arrows with destinations and numbers with units. If the viewer inserts gaps, repeat station names or numbers at both ends of a broken path. When a judgment requires seeing both ends together, fit the entire comparison on one card.
- **Test an isolated middle card.** Replace “That saves two” with “Rearranging 12 square tiles into 3 × 4 saves two units of perimeter compared with 2 × 6.” Include conditions and sources with the relevant caption. Use a short series name and page number to help readers find the set. Renumber after final ordering. Each card should make sense without its number.

## Design for the visible area

Both source templates use a 1080 × 1350 px canvas, 96 px body padding and a footer just 56 px from the bottom. A centered square preview removes 135 px above and below and may lose the footer. Use actual crops and controls for delivery.

1. Mark the listing crop, opened viewport and interface overlays on the master. If 1080 px displays at 360 px and a right-side overlay takes 48 display pixels, allow 144 source pixels on the right at the affected heights only. Keep the cover's key words and identifying features visible in both views. Lay out body copy for the opened view.
2. At 180 px wide, a 132 px cover title scales to about 22 px and 40 px body text to about 6.7 px. Hide the body. If the question disappears, remove the lead-in, move the key noun into the title and enlarge the object. Even at 360 px, the body is only about 13.3 px. Check Chinese strokes, digits and superscripts.
3. If space runs short, trim swipe prompts, recurring section names and restatements of labels. Move explanations beside the relevant details and preserve baselines, exceptions and sources. If readers still need to pinch to zoom, move a new concept to the next card and retain conditions essential to the current one.

## Exercise — Which rectangle needs the least edging for 12 tiles?

Use 12 unit squares, filled rectangles only and count rotations once. Draw equal light gray tiles with thin dark seams and a heavy blue perimeter marked at unit intervals. Align the changing rectangles at their lower left corners so readers can see which edge shortens when swiping.

| Card | Ready-to-use heading | Image decisions |
|---|---|---|
| 1 | Which rectangle needs the least edging for 12 square tiles? | Show 2 × 6 and 3 × 4 outlines with “Tile side = 1”. Keep question and outlines in the square preview. |
| 2 | Twelve tiles in a 2 × 6 rectangle have a perimeter of 16 | Retain “Tile side = 1”. Label both long sides 6 and both short sides 2. Place “Count the outside only” against the thick line. |
| 3 | Twelve tiles in a 3 × 4 rectangle have a perimeter of 14 | Label sides 3 and 4. Add “2 less than the 2 × 6 perimeter of 16” and keep the unit note. |
| 4 | For 12 square tiles, 3 × 4 gives the shortest rectangular perimeter | Show 1 × 12, 2 × 6 and 3 × 4 in three rows ending in 26, 16 and 14. Add “Tile side = 1. Count rotations once.” If needed, shrink all rows together and keep numbers large. |

If the 12-tile width on card 4 makes cards 2 and 3 too small, use a shared larger scale on those two cards and mark the scale change on the overview. Shuffle and read each card alone, then swipe quickly in order. Check for ambiguous screenshots and unexplained jumps in object position.

## Sources and adaptations

Tibor's [Social Carousel](https://github.com/tibcz/social-carousel/blob/3a100ad0a7bea797b32986154d11d910308117c7/SKILL.md) (MIT) informed thumbnail tests, content splitting and page-order checks. [Editorial](https://github.com/tibcz/social-carousel/blob/3a100ad0a7bea797b32986154d11d910308117c7/templates/editorial.html) and [Minimal Swiss](https://github.com/tibcz/social-carousel/blob/3a100ad0a7bea797b32986154d11d910308117c7/templates/minimal-swiss.html) supplied the original dimensions, type sizes and margins. Crop calculations, seams, screenshot tests and the geometry exercise are local adaptations. No web pages, font requests or publishing workflow were imported.

See [tibcz · MIT](../THIRD_PARTY_LICENSES/tibcz--social-carousel.txt).

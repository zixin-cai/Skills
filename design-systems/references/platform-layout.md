# Adapt columns and density

Identify the two facts people must compare as windows, split views and input methods change. Measure with existing components, fonts and the longest real fields. The example and measurements below are local. Use platform guidance only for the relevant system.

## Example · Review a bookstore refund

Open the [bookstore desk](../assets/adaptive-review.html), select “Damaged”, type a note and narrow the window. Check order ID, draft and caret. Switch requests and return to detect misplaced drafts. This fictional demo stores drafts in page memory. Outer margins reduce the usable content width.

Keep requested and paid amounts with currency and order ID at the top even on narrow screens. Reviewers use the queue continuously and filters mainly between batches, so collapse filters first. Remeasure if agents filter by customer throughout the task.

After navigation and margins, suppose filters need 200 CSS px, the queue needs 300 for name, amount and status, and details need 500 for comparison and editing. These widths include padding. Add 16 between columns. Remeasure after language or text size changes.

| Available content width | Behavior |
|---|---|
| ≥ 1032 CSS px | Show all three. Selecting a row updates only details. |
| 816 to < 1032 CSS px | Show queue and details. Put an expandable filter and active count above the queue. |
| < 816 CSS px | Switch between queue and details. Stay in details while editing. On return restore filters, row focus and scroll. Stack labeled amounts if needed. |

**Check input independently.** Wide touchscreens can keep three columns. Separate generous row targets from inline menus and check for overlap. Support keyboard navigation into details and back even at narrow widths. Keep focus out of hidden panes and menus visible without hover. With a soft keyboard, scroll the editor and submission action into view.

**Group by spacing.** Try 8 CSS px between label and amount and 24 between amounts and notes. Adjust within and between groups if a label seems attached to the previous amount. Fix mistaps through boundaries and gaps before enlarging glyphs. Cross both thresholds with an unsent draft and zoom in. Verify the same order, draft and focus.

## Platform guidance

- Apple HIG [layout](https://developer.apple.com/design/human-interface-guidelines/layout) uses safe areas, windows and horizontal and vertical size classes. The iOS and iPadOS [accessibility table](https://developer.apple.com/design/human-interface-guidelines/accessibility) distinguishes default 44×44 pt from minimum 28×28 pt. Avoid defaulting to the minimum for dense lists. Distinguish control and visible icon size.
- Google Material 3 on Android supports parallel or alternating [list and detail](https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail). [Window classes](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) use app widths of 600, 840, 1200 and 1600 dp as thresholds. Reconsider two panes at medium width below 480 dp height. Measure web content separately.
- Microsoft Fluent 2 [layout](https://fluent2.microsoft.design/layout) uses a base step of 4 with 2, 6 and 10 for adjustments such as icon whitespace. Measure boxes then check optical alignment. Use px on web, pt on iOS and dp on Android.
- IBM Carbon [spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview) sets `$spacing-03` to 0.5rem and `$spacing-06` to 1.5rem. With a 16px root, try these within and between groups.
- Atlassian [spacing](https://atlassian.design/foundations/spacing/) uses `space.100` for 8px and `space.300` for three times that. Map to Carbon by purpose and computed value.
- Ant Design's [grid](https://ant.design/components/grid/) has 24 units. Overflowing columns wrap whole by default. Even a total of 24 can fail. At 816 wide, an 8/16 split gives the queue 272 before gutters, below 300. Change the ratio or layout.

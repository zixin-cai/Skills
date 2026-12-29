# Save a course and return to the same place

Use this fictional Drawing Basics example for web feedback, interruptible transitions and mixed input. Check cancellation, target-value writes, result queries and shared state before using undo, grouping or retries.

## Limit movement to what changes

Save three courses while scanning titles. Compress the bookmark on press, restore it on release and fill it when saved. Keep focus ring, button bounds and next row still. On first confirmed save, if needed, show “Saved to Favorites” with a link. Later rely on the bookmark. On return restore filters, sort, expansions and the course in view.

| Action | Starting duration | Interruption |
|---|---|---|
| Press bookmark | 100–150 ms locally | Restore on release or cancel. Keep persistence independent of animation completion. |
| Open folders | 150–300 ms near the trigger | Reverse from the current position without queuing. |
| Open Favorites | 300–500 ms via the same course cover | Match only when present on both sides. On return, missing art or load failure show available content immediately. |

Adjust Impeccable's ranges to distance, frequency and components. Reserve the optional 500–800 ms focal entrance for a genuine first-use introduction. Avoid staggering every card or delaying clicks. With reduced motion, switch shapes and panels instantly and preserve orientation through consistent names, positions and clear page titles.

## Honor the latest choice

Assume a reversible, queryable per-course boolean setter. Share state across list and details. Track **confirmed value, current intent and in-flight value** separately. Show intent immediately with a nearby sync indicator.

| Initially unsaved | Display and request | On response |
|---|---|---|
| First press | Fill, show “Saving”, send true | Clear pending on confirmation. Only now offer first-use help. |
| Second before response | Empty immediately, set intent false, serialize writes | On success update confirmed only and send false. Avoid flashing filled or announcing success. |
| Third during same wait | Intent true again with one write in flight | On success confirmed equals intent. Skip redundant write. |
| Remove accidentally after confirmation | Reuse button to save again or briefly keep “Removed · Undo” in place in Favorites | Undo targets that course and explicitly restores true. Later actions supersede stale undo. |

**Explicit rejection.** End this wait. Clear redundant messages if confirmed matches latest intent. If the failed intent still applies, restore confirmed state and show “Could not save Drawing Basics” nearby with retry or sign-in as appropriate. For failed removal say “Could not remove. Still in Favorites” only when certain.

**Timeout or disconnect.** Show “Save status unconfirmed”, retain intent and reconcile according to server consistency guarantees. A single stale read cannot prove failure while a write may still land. Repeating a toggle-only call can reverse success. Keep uncertainty visible without a reliable check.

## Bookmark markup and styling

Place the native button beside the course link. Script updates `aria-pressed` and nearby text per the model above. Keep a stable name identifying the course. Use the existing `role="status"` node for relevant waits and failures without moving focus or announcing every frame. Provide separate focusable retry and undo buttons.

```html
<button type="button" class="save-course" aria-pressed="false"
        aria-label="Save Drawing Basics">
  <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
    <path d="M4 2H16V18L10 14L4 18Z" stroke="currentColor" stroke-width="1.5"/>
  </svg>
  Save
</button>
<span role="status"></span>
```

```css
.save-course {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: .375rem;
  min-inline-size: 44px;
  min-block-size: 44px;
}
.save-course svg { fill: none; }
.save-course[aria-pressed="true"] svg { fill: currentColor; }
.save-course:focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }

@media (prefers-reduced-motion: no-preference) {
  .save-course svg { transition: transform 120ms ease-out; }
  .save-course:active svg { transform: scale(.9); }
}
```

Avoid `.save-course:hover { transform: translateY(-4px) }`. Moving the target can repeatedly toggle hover near its bottom edge. On hover-capable devices change only the inner graphic. Test focus contrast and clipping. Reserve message space so a long wait message cannot displace the second click.

## Test continuity

- **Keyboard and dialogs.** Keep focus on direct save. Give a folder modal a visible title and accessible name. Focus the current option or heading for long instructions. Make the background inert, cycle Tab and Shift+Tab inside, support Escape and a visible close button and return to the trigger. If the focused row disappears, move to the equivalent next control, previous for the last row or a focusable empty-state heading. Respect focus already moved elsewhere.
- **Touch and hybrid input.** Keep modal sheet and dialog exits and focus consistent. Check close and selection under soft keyboards, landscape, zoom and fixed bars. Offer tap access to swipe actions. Verify vertical scrolling from the bookmark without saving, horizontal swipe completion and cancellation without submission. Avoid writes on pointer down and duplicate touch and click handling.
- **Repeat operations.** Simulate slow double and triple presses, failed undo and navigation away and back. Compare button, details, Favorites and final confirmed value each time. Check press, interruption and settled state with normal and reduced motion. Screenshots verify positions only. Report device, screen reader and smoothness coverage separately.

## Standards and credits

WCAG 2.2 AA [Target Size 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) generally calls for 24 × 24 CSS pixels with exceptions including spacing and inline content. Here 44px is a touch choice. [Focus Not Obscured 2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) prevents author content from entirely hiding a focused component. Aim for full visibility. [Status Messages 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) requires relevant messages to be identifiable to assistive technology without focus changes. [Animation from Interactions 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) is AAA and requires disabling such motion unless essential to functionality or information. See WAI-ARIA APG [buttons](https://www.w3.org/WAI/ARIA/apg/patterns/button/) and [modal dialogs](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).

Adapted pbakaus/impeccable (Apache-2.0) [animate](https://github.com/pbakaus/impeccable/blob/6e7765487e0753ba4ac7fd9cd8af6b6086e7d78a/plugin/skills/impeccable/reference/animate.md) for timing, stable targets and reduced motion, [adapt](https://github.com/pbakaus/impeccable/blob/6e7765487e0753ba4ac7fd9cd8af6b6086e7d78a/plugin/skills/impeccable/reference/adapt.md) for input and scroll tests and [delight](https://github.com/pbakaus/impeccable/blob/6e7765487e0753ba4ac7fd9cd8af6b6086e7d78a/plugin/skills/impeccable/reference/delight.md) for first and repeated use. Course state, async handling and code are local.

See [pbakaus · NOTICE](../THIRD_PARTY_LICENSES/impeccable-NOTICE.txt) and [pbakaus · Apache-2.0](../THIRD_PARTY_LICENSES/pbakaus--impeccable.txt).

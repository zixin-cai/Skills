# Three ways to move through a gallery

Follow what the reader tracks. Stable rows and columns suffice for matching catalog dates and IDs. In restoration comparisons keep a crack fixed while moving the divider. Use scroll-driven camera movement when the number of doorways between exhibits matters.

## Identify the moving element

Let people drag a bottom sheet down by its handle. When switching Description and Restoration notes, move only the underline. Scope shared indicators to their own display cases. Connect plan and detail images by exhibit ID so sorting cannot change the pairing.

If a panel briefly doubles in height, freeze the overlap frame. Remove outgoing text from flow and interaction and size to incoming content. During outer scaling measure unscaled inner layout height to avoid feeding temporary dimensions back into layout. Before the first measurement allow natural flow.

## Choose a release policy

**Comparison divider.** Stop at the crack under the pointer. On a 320px track, moving from 80 to 112 moves the divider 32px. Offer original, split and restored presets plus keyboard fine tuning. For three fixed stops snap to the nearest without inertia.

**Detail sheet.** Allow a short downward flick to dismiss. Track directly without easing and set scrim opacity by actual progress. Use distance on slow release and recent direction and speed on flicks. A decisive upward flick after dragging past halfway should reopen. Discard old velocity after a pause. Return to the last stable stop on system cancellation.

Grab the sheet mid-close. At 90px from open, dragging up 20 should leave 70. A jump suggests starting from the destination. A later unexpected close suggests a stale completion callback.

## Cross the doorway in both directions

Use the actual last frame as the next first frame. Scroll slowly back and forth. Check doorframe and tile intersections, then the speed at which both sides expand. A sudden pullback or pause can feel like hitting a wall even with perfect alignment. Fix camera direction and scroll distance per segment before blending.

If a narrow crop loses signs or reduced motion makes travel unsuitable, show labeled stills with links to neighboring rooms and remove empty scroll distance. Keep direct divider positioning and settle sheets immediately on release.

## Adaptation credits

- Jakub Krehel (MIT), [layout transitions](https://github.com/jakubkrehel/skills/blob/0c1a63218beb7600046ab5e8b5bd6b6518468a36/skills/better-motion/layout-animation.md) and [position snapping](https://github.com/jakubkrehel/skills/blob/0c1a63218beb7600046ab5e8b5bd6b6518468a36/skills/better-motion/drag.md) for pairing, measurement and settling.
- Emil Kowalski (MIT), [gestures](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/gestures/SKILL.md) for tracking, release and interruption.
- cyw (MIT), [Scroll World](https://github.com/oso95/scroll-world/blob/71cc36d3bb150248ae36a2c552f9cbf88802a79c/skills/scroll-world/SKILL.md) for camera continuity and still alternatives. The gallery, calculations and troubleshooting are local.

See [Jakub's Skills · MIT](../THIRD_PARTY_LICENSES/jakubkrehel--skills.txt), [Emil Skills · MIT](../THIRD_PARTY_LICENSES/emilkowalski--skills.txt) and [Scroll World · MIT](../THIRD_PARTY_LICENSES/oso95--scroll-world.txt).

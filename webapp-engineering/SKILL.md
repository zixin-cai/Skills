---
name: webapp-engineering
description: Build or repair browser applications, forms, dashboards, and interactive pages across rendering, client state, data contracts, accessibility, and responsive behavior.
---

# Web application engineering

Start with the user's most important action. Trace it from the visible control through state changes, requests, persistence, and the next rendered view. For an existing application, follow the actual route, components, styling conventions, and test setup. Preserve unrelated edits.

## Define the interaction

1. Describe what the user can see and do before, during, and after the action. Include slow responses, empty results, rejected input, expired sessions, and retries where applicable.
2. Assign each value one owner. Place shareable navigation state in the URL when appropriate, keep unfinished edits distinct from saved records, and derive totals from the underlying records.
3. Inspect actual request and response shapes. Agree on identifier types, missing fields, dates, units, and the meaning of a successful response. Keep private values out of URLs, logs, and browser bundles.
4. Build a complete path through the interface first. Use native controls with visible labels, logical focus order, and meaningful feedback. Preserve the user's input after recoverable errors.
5. Adapt layout to available space and content. Test a long translated label, a long unbroken identifier, and large text. Keep essential actions reachable when the software keyboard opens.

## Worked example — filtering a service queue

A queue supports search, status, and pagination. A dispatcher types a query and immediately changes the status. The earlier response arrives last. The page must display the latest selection, including its count and pagination controls.

- Treat the submitted query, status, and page as a single request description. A change to either filter resets the page to one. Cancel any pending search timer when applying a status change that includes the current text.
- Give each load a new sequence number. Apply rows, counts, errors, and loading completion only if the number is still current. Cancel obsolete requests when possible. A sequence number also distinguishes two visits to the same filter after an intervening change.
- On browser navigation, restore all three controls from the URL together. Avoid writing a new history entry while restoring a previous one.
- If the current request fails, show a retry for the current selection. If earlier rows remain on screen, label their scope and prevent bulk actions on stale selections.
- Announce the result count politely after the current response settles. Keep focus in the filter the dispatcher is using.

### Verification cases

| Action | Observable result |
| --- | --- |
| Delay request A, complete B, then fail A | B remains visible without an obsolete error |
| Complete A while B is still pending | B retains its loading indication |
| Change status on page four | The first request for the new status asks for page one |
| Return to an earlier filter with Back | Controls, rows, count, and URL agree |
| Receive zero matches, then a connection error on retry | Empty and unavailable states remain distinguishable |
| Operate at narrow width using only the keyboard | Every filter and action has a visible focus indicator and remains reachable |

## Deliver and verify

For a write operation, check what happens if the server commits and the response is lost. Use confirmed server behavior to reconcile the outcome before retrying a potentially duplicate action. A disabled button alone cannot guarantee exactly one write.

Use focused checks against the actual entry point or an isolated fixture within the permitted test scope. Inspect rendered output and persisted state separately. State which data was simulated, which scenarios ran, and which checks remain unverified.

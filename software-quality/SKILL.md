---
name: software-quality
description: Reproduce a reported defect, plan focused regression coverage, or evaluate a performance or release claim using traces, logs and observable behavior. Use when the main result is verification or a QA decision.
---

# Verify software behavior

Translate the claim into a user action, an expected result and an observation that would contradict it. Record the version, environment, data shape and source of the expectation. Mark assumptions separately. Keep a trace or screenshot tied to its exact state and redact sensitive values.

## Select the smallest useful check

1. Trace the real entry point through input, state changes, response and visible result. Identify the earliest boundary where expected and observed behavior differ.
2. Define a baseline and a candidate with the same starting state. Change one relevant variable at a time. Prefer supplied recordings or deterministic synthetic cases. Use an isolated, authorized test environment for any replay. Avoid sending messages, making purchases or changing shared data.
3. Choose a neighboring case that could regress under the proposed fix. Include an empty result, a boundary value, a reversal or a failure when it changes the decision.
4. Compare visible outcomes as well as intermediary responses. For intermittent faults record event order and the number of attempts. Label an unreproduced symptom as such.

For latency claims, compare the same operation, workload, cache condition and timing boundaries. Separate client rendering from service time. Report sample counts and spread. Avoid interpreting a single fast run as a trend.

## Worked case — an older search replaces a newer one

A fictional search page promises to show results for the current query. A supplied event trace contains the following sequence.

| Time | Observation |
|---|---|
| 0 ms | Request A starts for “map” |
| 40 ms | Request B starts for “maple” |
| 110 ms | B succeeds and the page shows “maple” results |
| 240 ms | A succeeds and the list switches back to “map” while the input still says “maple” |

Both responses match their requests. The first proven divergence occurs when the page accepts A after B. The trace supports a stale display diagnosis. It does not identify the exact code responsible.

Use a controlled fixture that releases B first, then A, without relying on sleep intervals. After each completion check the input, result identities, count and loading indicator. Repeat with A first, with B returning zero rows and with a cleared input before either completion. A correction must keep the latest empty result empty and must not revive results after clearing.

## Return a decision

Report the failing sequence, evidence, expected and actual behavior, candidate outcome and remaining exposure. Distinguish passed, failed, blocked and unrun checks. If only a trace was reviewed, deliver the reproduction plan and diagnosis without claiming a verified fix.

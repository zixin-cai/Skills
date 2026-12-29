# Which relationship should the diagram show?

Start with the judgment the reader must make. Identify one fact that would reverse the answer. Remove it as a test. If the diagram still appears equally valid, check whether the layout hides that distinction.

## Can a refund retry pay twice?

Suppose attempt A1 for refund R7 definitively failed. An operator retried, creating A2, which succeeded. Both attempts belong to R7. A provider may also be silent temporarily, in which case the result needs verification. Choose a view for the reader's specific question.

| Reader's question | What to draw | Limits of this view |
|---|---|---|
| Why are there two payment records? | Connect parent R7 to A1 and A2 with edges labeled “contains”. Put outcomes beside the IDs. A two-row table suffices for a simple lookup. | Ownership establishes neither order nor two credits. |
| How did failure turn into success? | Track one ID. A1 ends in confirmed failure. A2 starts separately. For R7, draw “awaiting result” → “retry allowed” on confirmed A1 failure, then return to “awaiting result” on starting A2. | The R7 loop does not imply A1 was rewritten. |
| After the console times out, who is waiting for whom? | Give the console, refund service and provider separate lifelines. Mark the local timeout at the console. Show the service querying the provider about A1 and show only recorded responses. | A console timeout cannot establish a provider rejection. |

## Compare easily confused paths

Suppose a retry requires a confirmed failure and a sufficient refundable balance. Align both cases under the same checks and highlight the first divergence.

| Previous attempt | Result known? | Confirmed failure? | Sufficient balance? | System action |
|---|---|---|---|---|
| A1 failure receipt | **Yes** | Yes | Yes | Start A2 |
| A1 timed out without a receipt | **No** | Skipped | Skipped | Query A1 |

“No” in the last two check columns would imply those checks ran. Label exemptions “waived by rule” and missing log evidence “unknown”. A blank conflates cases with different consequences.

This diagram answers “When is a second attempt allowed?” To determine whether two refunds actually posted, reconcile the provider's credit entries and amounts against R7.

## Sources and adaptations

Adapted aligned comparisons and first divergence from [Diagram Design's semantic patterns](https://github.com/cathrynlavery/diagram-design/blob/987b52658a9dd4f1677a9fdd44c26c41d259bda4/skills/diagram-design/references/semantic-patterns.md) and the distinction between resuming an ID and creating an attempt from [Archify's lifecycle guidance](https://github.com/tt-a1i/archify/blob/877e195f61f44bb814edae533819acb0fe8ef92e/archify/references/authoring-contract.md#lifecycle). The decision method, refund scenario and comparison table were written locally in Chinese and translated here. No upstream styling or runtime was imported.

See [Diagram Design · MIT](../THIRD_PARTY_LICENSES/cathrynlavery--diagram-design.txt), [Archify · Apache-2.0](../THIRD_PARTY_LICENSES/tt-a1i--archify.txt), [Archify · legacy MIT](../THIRD_PARTY_LICENSES/tt-a1i--archify-LICENSE-MIT.txt) and [Archify · NOTICE](../THIRD_PARTY_LICENSES/tt-a1i--archify-NOTICE.txt).

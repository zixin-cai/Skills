---
name: stock-data-suite
description: Clean and reconcile approved market data, validate OHLCV bars, align trading calendars, calculate returns and rolling indicators, or diagnose discrepancies between price series.
---

# Market data preparation

Use supplied files or sources approved for this task. Confirm actual access before promising a refresh. With no usable source, report the missing inputs and provide a field specification. Never invent quotes, imply live connectivity or initiate trades.

## Establish the series

1. Identify the instrument, venue, currency, trading timezone, interval and session boundaries. Record source, retrieval time if known, adjustment method and last complete observation.
2. Keep raw records unchanged. Normalize timestamps with explicit offsets and sort by instrument and time. Collapse exact duplicates only with a count. Isolate conflicting duplicates for review.
3. Verify high is at least both open and close, low is at most both, and volume is nonnegative. Distinguish zero volume from missing volume. Check gaps against the applicable calendar and flag partial bars.
4. Compare sources using the same session, currency and corporate-action basis. Keep raw prices for historical quoted levels. Use split-adjusted prices for split-neutral price returns. Claim total returns only when distributions and reinvestment are covered.
5. Use completed observations for rolling statistics. State the window, required valid count and missing-data rule. Do not silently fill a missing trading session or calculate a return from a zero denominator.

## Worked split check

Fictional daily closes in dollars for three consecutive sessions. A two-for-one split takes effect before the second session. There are no dividends.

| Session | Raw close | Close on post-split basis |
|---|---:|---:|
| A | 100 | 50 |
| B | 51 | 51 |
| C | 54 | 54 |

The raw A-to-B change is −49%. On a consistent share basis the return is 51 / 50 − 1 = 2%. The three-session simple moving average at C is (50 + 51 + 54) / 3 = 51.6667. The cumulative return is 54 / 50 − 1 = 8%. If B were missing, suppress the three-session average and label the A-to-C return as a multi-session change.

## Return the evidence

Provide the cleaned table, field definitions, adjustment assumptions and exception counts. Reconcile input rows to retained, duplicate and quarantined rows. Hand-check a window boundary and a corporate-action date. Keep indicator results descriptive and separate from investment advice.

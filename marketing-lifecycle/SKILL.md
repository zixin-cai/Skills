---
name: marketing-lifecycle
description: Design or audit onboarding, activation, retention, renewal, reactivation and win-back journeys. Use for event-triggered email, in-app or messaging sequences, audience rules, suppression logic and lifecycle measurement.
---

# Lifecycle journeys

Start with the behavior a person needs help completing. Produce a journey specification and usable copy that a reviewer can test against event histories. Keep the entire exercise offline.

## Define who can enter

Choose the unit of delivery and the unit of success. A workspace can activate once while several members receive messages. Identify the recipient whose role permits the action. Separate account-level outcomes from person-level eligibility and permissions.

Define the entry event, relevant timestamp, qualifying properties, lookback window and exit event. Identify the authoritative source for each. Treat missing, late or contradictory events as unknown until the proposed rules can resolve them. If instrumentation is missing, describe the minimum required event and a safe fallback.

| Journey | Example trigger | Useful intervention | Exit |
|---|---|---|---|
| Onboarding | New account with incomplete setup | Remove one setup obstacle | Setup completed |
| Activation | Setup finished without a first useful result | Help create that result | First success |
| Retention | A normal repeat-use interval passes | Restore a relevant routine | Meaningful return |
| Renewal | Decision window opens | Explain usage, choices and timing to the right role | Decision recorded |
| Win-back | Former customer becomes eligible again | Address a known reason for leaving | Return, decline or expiry |

Use the product’s natural cadence to set delays. An annual reporting tool and a daily inbox need different inactivity definitions.

## Specify the journey as decisions

For every touch, provide the entry condition, wait, fresh eligibility check, channel, message purpose, destination, success event, exit and next branch. Include a terminal state for people who never act.

1. Apply channel permission, opt-out, delivery failure and account restrictions before considering promotional copy. Keep required service notices separate. Do not infer permission from product usage.
2. Recheck goal completion and role eligibility immediately before each proposed contact. Define what happens if completion and the scheduled touch share a timestamp. Prefer suppressing a redundant message.
3. Resolve overlapping journeys by urgency and user benefit. Respect shared frequency limits, local quiet hours and the approved timezone fallback. When a touch is deferred, check whether it will still be useful.
4. Define deduplication by recipient, journey version, qualifying episode and step. Specify re-entry and cooldown. Replayed events must not restart completed episodes.
5. Give each touch one job. Draft subject and preview where relevant, body, action label and destination. Provide safe copy for missing personalization. Avoid exposing sensitive activity in notifications or subject lines.

## Evaluate the effect

Choose a success window from eligibility, so recipients and a comparison group share the same clock. Where feasible, assign holdouts at the unit that can influence other participants, such as a whole workspace. Count unique eligible units in each arm, including assigned recipients who never opened a message. Report goal completion, absolute percentage-point difference, sample sizes and uncertainty. Use opens and clicks as diagnostic signals. Track opt-outs, complaints, support load and failed deliveries separately.

## Worked example

A fictional shared notebook counts a workspace as activated when two different members edit the same notebook. The first editor is the owner. At 24 hours, if no second editor exists, check whether an invitation is pending.

| State at review | Proposed action |
|---|---|
| No invitation and eligible owner | Show an in-app invitation tip |
| Invitation pending | Offer a link to review access without prompting another invitation |
| Second editor recorded, owner changed or data stale | Suppress the tip and resolve the current state |

For the first branch, use “Working together on this notebook? Invite a teammate to add their first note.” The action is **Invite a teammate** and opens sharing settings. Show at most once for this episode. End after seven days or immediately on activation.

If 48 of 200 assigned workspaces activate by day seven versus 40 of 200 holdouts, the observed rates are 24% and 20%. The difference is **4 percentage points**. This small comparison alone does not establish a reliable improvement.

## Review before handoff

Trace one normal journey, an instant success, a late success event, a duplicate event, an opt-out during a delay, a role change, a conflicting journey and a never-active recipient. For each, state which touch would appear, why and when the journey ends. Verify destination access and fallback copy. Return drafts and decision rules only. Never send, schedule, enroll recipients or change customer records.

---
name: product-and-process-docs
description: Draft or revise product requirements, decision records, operating procedures, and handoff guides when a team needs to agree on behavior or perform repeatable work.
---

# Product and process documents

Start with the decision or action the reader owns. Choose the smallest document that will let them finish it.

| Reader's question | Deliverable | Evidence of completion |
| --- | --- | --- |
| What should we build? | Requirements with scope, user outcomes, rules, and acceptance cases | Two implementers predict the same result for a boundary case |
| Why did we choose this? | Decision record with date, alternatives, tradeoffs, and review trigger | A future reviewer can tell which constraint would change the choice |
| How do I do this safely? | Procedure with prerequisites, actions, observations, and recovery | A new operator can finish or stop at a defined checkpoint |
| Who takes over? | Handoff with current state, evidence, open risks, and next owner | The recipient can locate the last confirmed action and avoid repeating it |

## Establish the facts

1. Identify the audience, triggering event, starting state, intended outcome, and limits of authority. Use the terms readers see in the product.
2. Separate observed behavior, approved changes, proposals, and open decisions. Where sources disagree, record the conflicting rule and its effect on the reader. Keep unresolved policy out of executable instructions.
3. Trace one real case from input to durable result. Identify where the owner changes, an external side effect occurs, or an interruption could leave the outcome uncertain.
4. Give each consequential rule a test. Include units, time zone, inclusive or exclusive boundaries, and the behavior of missing values wherever these affect the result.

## Worked example — reserving workshop seats

A proposed rule gives a participant ten minutes to confirm a seat. The server records the hold time in UTC. Confirmation succeeds only while the server time is earlier than the expiry instant. A confirmed reservation remains confirmed on a repeated request with the same reservation ID.

| Starting state | Event | Expected result |
| --- | --- | --- |
| Last seat held at 09:00:00 | Confirmation commits at 09:09:59 | One reservation, zero remaining seats |
| Last seat held at 09:00:00 | First confirmation arrives at 09:10:00 | Hold expires, no confirmation, seat available for reassignment |
| Confirmation committed, response lost | Same participant retries after expiry with the same ID | Original receipt, no second allocation |
| One available seat | Two people request a hold simultaneously | Exactly one hold succeeds, the other person sees that the session is full |

Translate the third case into an operator procedure. Look up the reservation ID in the authoritative register. If confirmed, return the recorded receipt through the approved channel. If the register is unavailable, pause allocation and hand the ID and last verified timestamp to the duty coordinator. Resume only after the register can establish the outcome.

## Review before delivery

- Walk the normal and interrupted paths with the information available to each role. Remove any step that assumes access the role lacks.
- Check that each action has an observable result and that each irreversible action has a prior authorization checkpoint. Describe compensation only where it is actually supported.
- For revisions, compare the old and new rules case by case. Keep valid exceptions, ordering, and escalation routes. Flag behavior changes for the decision owner.
- Put the document's status, audience, and first useful action at the top. Retain supporting evidence near the affected rule. Omit empty sections and invented sign-offs.

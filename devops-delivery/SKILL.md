---
name: devops-delivery
description: Prepare a deployment plan, assess rollout readiness, or diagnose a release from build, infrastructure and runtime evidence. Use for artifact promotion, migration ordering, rollback and service health decisions.
---

# Plan and assess a release

Identify the intended environment, current revision, proposed artifact, rollout window and responsible operator. Confirm which evidence belongs to which environment. Treat the plan as a review document. Do not trigger a pipeline, change infrastructure, rotate secrets or touch production as part of this review.

## Trace the release

- **Artifact.** Follow the source revision to a recorded build and immutable artifact identifier. Check that the exact candidate passed the relevant checks. Flag any rebuild between verification and promotion.
- **Runtime.** Compare configuration names, references to managed secrets, service identities, network dependencies, resource limits and startup checks. Keep secret values out of the report.
- **Compatibility.** List readers and writers that may coexist, including workers, scheduled tasks and consumers of old events. Assess what older code will see after a new write.
- **Recovery.** Identify the previous artifact, retained data, point of no safe return and evidence for restoration. Separate reverting application code from reversing data changes.

For a stalled release, locate the last confirmed step in the existing records. Distinguish build failure, artifact retrieval, process startup, readiness checks and real request failures. Record uncertainty before proposing another attempt.

## Worked case — mixed versions during a column rename

A fictional service stores a shipping region in `region`. The new version reads only `region_code`. A migration adds the new column and backfills 20,000 rows. An old worker writes 12 more rows during rollout. All 12 have a missing new value. The candidate's health endpoint still returns success.

Hold the cutover. A successful backfill at one instant leaves a window for incompatible writes. Propose a staged release for operator review.

1. Keep the existing field authoritative while mixed versions run. Introduce compatible readers and writers that maintain both representations.
2. Inventory and retire old writers before reconciling records again. Compare missing values and disagreements by record key, including updates to previously populated rows.
3. Switch reads only after the agreed consistency checks pass. Observe actual shipping lookups and worker failures by revision alongside health checks.
4. Retain the old field through the recovery window. Assess removal separately after confirming no old readers remain.

Returning to old code is safe only while the old representation remains current and compatible. If new writes already lack it, require a reviewed reconciliation plan before recommending rollback.

## Hand off the decision

Give a readiness verdict, specific blocker, evidence, next owner and recheck condition. For each rollout stage state what to observe, the agreed stop threshold, observation period and recovery option. If thresholds or restoration evidence are absent, say which decision remains open.

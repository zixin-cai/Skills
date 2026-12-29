---
name: security-compliance-suite
description: Review a proposed control, trace sensitive data through a service, or assess whether supplied evidence supports an access, retention or audit requirement. Use for defensive reviews and evidence gaps.
---

# Review a control against evidence

Start with the specific claim a reviewer needs to make. Identify the system, environment, population, period and exact requirement supplied by the requester. Separate internal targets from obligations in an adopted standard. If the applicable edition or clause is unknown, assess the technical behavior and leave formal compliance open.

## Choose the review

- **Data flow.** Trace collection, routing, storage, export, replication, logging and disposal. At each boundary record the data category, actor, allowed purpose, enforcement point and evidence of actual behavior. Include caches and derived copies if the requirement covers them.
- **Access.** Compare who should have access with effective grants. Account for nested groups, service roles, exceptions and expiry. Use approved, redacted records. Never collect credentials or exercise live privileges to see what they allow.
- **Operating evidence.** Match documented intent to configuration and a dated sample of outcomes. Check whether the sample covers the whole population, a subset or just successful events. A policy document can explain intent. It cannot establish consistent operation by itself.

Use minimal evidence references such as a report ID and section. Remove account identifiers and payloads from notes. Keep incomplete evidence distinct from an observed failure.

## Worked case — a daily offboarding control

A fictional policy requires disabling all interactive access within 24 hours of departure. A supplied export covers 40 departures. The identity provider shows 40 timely suspensions. The application roster lists three people with separate local access. Two local accounts were disabled within 24 hours. The third has no recorded disable time.

Join the records using the supplied pseudonymous person keys. Do not add the three local accounts to the denominator. There are 37 people covered by identity-provider suspension alone and two with both routes verified. Report 39 of 40 verified, one unresolved. Missing evidence alone cannot establish that the account stayed active.

If a dated application record later shows suspension at hour 28, classify one observed breach of the internal time limit by four hours. Check time zones and the policy's start event before making that change. The result covers the stated cohort only.

## Deliver the review

For each finding give the requirement, evidence reference, observed behavior, affected scope, consequence and confidence. Name the smallest proposed correction and how to verify it with fresh evidence. In the example, request a dated local-account report for the unresolved route. Keep remediation separate from review and leave formal certification to the accountable reviewer.

---
name: codebase-engineering
description: Trace a behavior through an unfamiliar repository, scope a cross-module change, or plan a refactor and compatibility migration. Use when callers, stored data or public interfaces determine the implementation.
---

# Trace and design a code change

Start with one observable behavior. State what must change and which existing callers, data and outputs must continue to work. For a question about current behavior, stop after explaining the evidence. For an implementation request, derive a bounded change and verification plan from that evidence.

## Build a path through the repository

1. Locate the real entry point from project documentation, routing, command registration or a known test. Check the version and configuration that select the active implementation.
2. Follow one representative input through parsing, validation, domain rules, storage, serialization and presentation. Record where each value first changes meaning and which layer owns it.
3. Trace backwards from the observed result. If the two paths disagree, check adapters, feature flags, background work and cached copies before changing shared code.
4. Find all consumers of the affected contract. Include positional calls, indirect registration, fixtures, persisted formats and generated clients. Locate the source of generated files. Avoid editing generated output as an isolated fix.
5. Compare a working sibling path with the failing case. Prefer the smallest change at the layer that owns the rule. Identify the evidence that would justify a wider migration.

For a refactor, capture the existing observable behavior first. Keep changes to behavior distinct from moving code. For a contract migration, specify the supported old and new forms, transition order, removal condition and recovery path.

## Worked case — zero becomes the default

A fictional reporting tool accepts a row limit. The documented contract assigns 50 when omitted, allows zero for a count-only response and rejects negative values. The command parser and API both preserve zero. The shared request mapper selects a default whenever the limit is falsy. A trace shows the storage query receiving 50 for a count-only request.

The first divergence is in the mapper. Propose testing for an absent field explicitly. Keep the input validation and documented handling of null separate. Before implementing, inspect scheduled exports that share the mapper and check whether their saved settings ever use zero as a legacy sentinel.

| Input | Expected observation |
|---|---|
| Omitted | Both entry points request the default of 50 |
| Zero | Total count remains available and no detail rows appear |
| One | At most one detail row appears |
| Negative | Validation fails before the storage call |
| Explicit null | Follow the documented contract or flag the gap |

If a legacy export intentionally stores zero to mean unlimited, isolate that interpretation in its versioned reader. Verify old records and newly saved settings independently. Reinterpreting every stored zero would change unrelated behavior.

## Deliver the engineering decision

Give the entry point, relevant symbols, evidence for the first divergence, affected consumers, proposed change and tests. Separate confirmed behavior from hypotheses and planned checks from executed results. For migrations include the last backward-compatible state and the evidence needed to retire it.

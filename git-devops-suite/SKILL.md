---
name: git-devops-suite
description: Explain a Git working tree, compare branches, investigate an unexpected pull request diff or plan safe integration. Use for repository history and staging decisions. Route runtime rollout questions to release planning.
---

# Understand a Git change before integration

Identify the repository root, intended base, proposed head and question. Distinguish three comparisons. The working tree differs from the index, the index differs from the current commit, and the current commit may differ from another branch. Keep unrelated local work visible throughout the analysis.

## Inspect without changing history

If a trusted local Git checkout is available, use these read-only summaries from its root. Otherwise work from supplied summaries and record their capture time. Review filenames locally and redact sensitive paths before sharing results.

```sh
git --no-optional-locks status --short --branch
git diff --no-ext-diff --no-textconv --stat
git diff --cached --no-ext-diff --no-textconv --stat
```

In ordinary short status records the first column describes the index and the second the working tree. A file marked `MM` has both staged and unstaged changes. `??` indicates an untracked path and does not appear in the two diff summaries. Check unmerged paths separately. A detached head or absent upstream changes what can be inferred about integration.

For a comparison against an existing local branch named `main`, first verify that it is the intended base. Substitute an actual known ref when appropriate.

```sh
git merge-base --all main HEAD
git rev-list --left-right --count main...HEAD
git diff --no-ext-diff --no-textconv --stat main...HEAD
git diff --no-ext-diff --no-textconv --stat main HEAD
```

If there is no common base or more than one, stop before interpreting the three-dot diff as a unique contribution. Local refs can be stale. These commands cannot establish the current state of a remote pull request.

## Worked case — a deletion appears only in the endpoint comparison

Two commits landed on `main` after the fork, including a new guide. Three commits on the topic branch updated a parser and tests. The count command returns `2 3`. The three-dot diff shows the parser and tests. The endpoint diff also marks the guide as deleted.

Check the guide's existence in the common base and each tip using the supplied tree listings. If present only on `main`, the endpoint comparison describes different snapshots. The guide is absent from the common base and topic tip. A file could have appeared and disappeared between those snapshots. Inspect intervening commits if its history matters. Use the common-base diff to describe the topic contribution and flag the newer base for integration review. The comparison alone cannot predict a clean merge.

## Report the state

Name the refs and observed revisions, local edits, divergence, relevant files and any missing remote evidence. Recommend a next check appropriate to the team's merge policy. Preserve the checkout and index. Leave fetching, staging, resolving conflicts, rewriting commits and publishing for a separately authorized operation.

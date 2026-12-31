---
name: git-branch-and-pr-safeguards
description: "Use when preparing or reviewing local Git feature branch, PR handoff, change scope, protected branch merge readiness or release branch safeguards; not automatic merging/pushing."
---

# Git Branch And Pr Safeguards

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Identify approved repository, base/protected branch, feature scope and repository conventions. Inspect status, tracking refs and local/remote differences with authorized read-only tools.
2. Start from intended base and unique review branch; preserve unrelated user edits. Ensure commits contain only scoped changes and no secrets/generated data accidentally tracked.
3. Inspect complete diff versus base, changed dependencies/config and test evidence. Draft concise PR summary, risk, rollback and linked requirements without inventing issue numbers.
4. Verify branch policy, approvals, required checks and exact head; consider stale/rebased review and unresolved comments. Protected branches are not writable by convenience.
5. Prepare merge plan only; actual remote push, PR creation/merge or branch protection change requires appropriate authorization. Avoid force push or deletion of shared refs.
6. After authorized action if applicable, verify server-side result and exact merged commit, update local status safely; otherwise deliver candidate details as prepared not published.

## Responsibilities
- Junior: inspect scope and diff.
- Mid: prepare branch/PR evidence and tests.
- Senior: identify hidden security/release impact and stale base.
- Lead: approve merge policy and release decisions.
- Reviewer: independently validate exact head, required checks and no out-of-scope files.

## Standards and limits
Git branch docs https://git-scm.com/docs/git-branch ; GitHub protected branches https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic work branch fixes one bug, required checks exact-head green but approval missing. Prepare PR draft and hold merge; do not count local commit as public PR.

## Failure cases
Direct push to main, force update shared branch, approve own untested change, rely on checks from prior head.

## Review and completion gate
Base/head and scoped diff, check/approval matrix, PR/merge readiness evidence, explicit remote action status.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

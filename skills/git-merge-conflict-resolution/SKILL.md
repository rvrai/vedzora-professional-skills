---
name: git-merge-conflict-resolution
description: "Use when resolving Git merge or rebase conflicts safely on an approved local task branch without discarding user changes or blindly selecting one side."
---

# Git Merge Conflict Resolution

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Inspect status, current operation, branch, base and target commits, dirty files and owner policy. Do not begin destructive reconciliation or rebase shared branch without authorization.
2. Understand conflict using merge base and both sides; inspect changed intent, tests and ownership. Distinguish textual conflict from semantic integration issue.
3. Resolve each file to preserve combined intended behavior and required constraints; avoid blanket ours/theirs selection. For generated/lock files use project-approved deterministic regeneration from chosen source changes.
4. Stage only resolved files, check unresolved paths and conflict markers, review diff against both parents. Stop and ask decision owner only for genuine incompatible intent.
5. Run scoped tests/build and relevant integration/negative checks; if abort needed verify actual operation and preserve unrelated local edits. Never force-push or rewrite shared history unapproved.
6. Record resolution rationale, exact refs, test evidence and pending integration decision; original user work remains untouched.

## Responsibilities
- Junior: inspect conflict and compare versions.
- Mid: implement minimal semantic resolution.
- Senior: evaluate hidden semantic conflicts and lock/schema effects.
- Lead: decide conflicting product intent and merge authority.
- Reviewer: inspect both sides, merged diff and regression output.

## Standards and limits
Git official merge https://git-scm.com/docs/git-merge ; status https://git-scm.com/docs/git-status ; rebase https://git-scm.com/docs/git-rebase (operations differ).
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic branches both change pricing function: one adds validation, other changes approved arithmetic. Correct merge retains both, tests invalid and accepted input, no conflict markers.

## Failure cases
Select theirs everywhere losing authorization fix; stage unrelated files; trigger rebase on shared branch; clean working tree used as proof of correctness.

## Review and completion gate
Exact local operation/ref, semantic resolution rationale, no unresolved conflicts, both-behavior regression evidence and no unauthorized push.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

---
name: git-worktree-isolation
description: "Use when creating isolated local work areas for parallel Git tasks without disturbing a user's current checkout or shared branches."
---

# Git Worktree Isolation

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Inspect git status, current branch, remotes and `git worktree list --porcelain`; identify user changes and correct base commit. Never reset/clean unknown work.
2. Confirm task branch name and whether local worktree is permitted. Choose unique directory within authorized workspace and verify no collisions or existing worktree ownership.
3. Create a new local worktree from exact base using documented `git worktree add -b <new-branch> <approved-path> <base>` only after checking branch/path uniqueness; avoid shared branch checkouts.
4. Run scoped changes/tests inside new worktree; track dependency setup and local environment differences. Do not overwrite user edits or push without authorization.
5. Before handoff, inspect local diff/test results and record branch/base/head. For teardown, remove only task's clean verified worktree; preserve changes if not clean and do not force remove.
6. Confirm original checkout status and worktree list; document any remaining branch/worktree and ownership.

## Responsibilities
- Junior: inspect status and isolate path.
- Mid: manage worktree lifecycle and tests.
- Senior: handle shared refs/submodules and conflict risks.
- Lead: decide branch ownership and permitted operations.
- Reviewer: independently check unchanged original status and worktree diff.

## Standards and limits
Git official worktree https://git-scm.com/docs/git-worktree ; status https://git-scm.com/docs/git-status. Verify installed Git version and repository policy.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Disposable synthetic local repository has main checkout plus unique review worktree branched from known commit. Change only review file and show original clean status unchanged.

## Failure cases
Run reset --hard on user's checkout; reuse existing path/branch; force remove dirty worktree; claim isolation while editing shared branch.

## Review and completion gate
Original status and base, unique worktree path/ref, scoped diff/test evidence and safe cleanup or explicit retained work.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

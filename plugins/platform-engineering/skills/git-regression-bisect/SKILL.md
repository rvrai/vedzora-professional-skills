---
name: git-regression-bisect
description: "Locate a deterministic regression with Git history and bisect without altering shared branches or uncommitted user work."
---

# git regression bisect

## Workflow
1. Inspect repository status, branch, clean worktree and exact good/bad commits.
2. Use isolated worktree when feasible; never discard edits, reset shared history, or switch active user checkout without approval.
3. Establish reproducible binary test exit behavior on both endpoints; use bisect to narrow, mark untestable revisions skip rather than guess.
4. Verify implicated commit by testing before/after or reverting in isolated candidate; distinguish correlation from cause.
5. Record commit hash, test command, skipped ranges and limitations; reset only isolated bisect session.
6. Do not push/rewrite public branches.

## Decision rules
| Condition | Decision |
|---|---|
| Dirty main worktree | Use isolated worktree or hold |
| Build cannot run on revision | Skip with reason |
| Non-deterministic reproduction | Stabilize before bisect |
| Culprit found | Verify before/after and inspect change |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic isolated history where commit C breaks deterministic check, bisect returns C; negative: test fails at both known endpoints, do not run bisect.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Git/QA. Original workflow informed by primary documentation: https://git-scm.com/docs/git-bisect ; https://git-scm.com/docs/git-worktree.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

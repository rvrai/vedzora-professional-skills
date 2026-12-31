---
name: git-safe-revert
description: "Undo a committed change using Git revert and verification, without rewriting shared history or hiding unrelated changes."
---

# git safe revert

## Workflow
1. Inspect commit and branch protection, callers and subsequent dependent commits.
2. Distinguish revert (new inverse commit), reset (moves ref), restore (working tree) and cherry-pick; choose appropriate safe operation.
3. Prefer candidate revert in isolated branch/worktree, particularly for shared history.
4. For merge revert, explicitly identify mainline parent and long-term merge consequences; no guessing.
5. Review diff and conflict resolution, run tests and verify unrelated changes preserved.
6. Obtain approval for actual push, merge or deployment; document exact inverse commit and limitations.

## Decision rules
| Condition | Decision |
|---|---|
| Shared committed change | Revert rather than reset |
| Uncommitted edits | Preserve user work |
| Merge commit | Verify mainline choice |
| Dependent later changes | Plan coordinated revert |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic revert one feature preserves later docs edit; negative: reset --hard deletes unrelated user edits or force pushes shared branch.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Git/QA. Original workflow informed by primary documentation: https://git-scm.com/docs/git-revert.html ; https://git-scm.com/docs/git-reset.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

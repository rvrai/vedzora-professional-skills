---
name: ci-workflow-verification
description: "Author or audit GitHub Actions CI workflows for reproducible build/test gates and least-privilege execution; not release readiness claims."
---

# ci workflow verification

## Workflow
1. Inspect repo's existing workflow, triggers, default branch and versioned build commands.
2. Separate pull-request verification from deploy jobs, especially untrusted forks; avoid secrets in untrusted execution contexts.
3. Set least privilege permissions, job dependencies, failure behavior and cache keys tied to lockfiles/runtime.
4. Ensure tests actually execute and artifacts attached under clear conditions; do not make required failures continue-on-error.
5. Verify exact workflow changes and syntax locally where feasible; CI execution may cost resources and needs authorization when applicable.
6. Report observed run IDs, skipped jobs, and not-run separately.
7. Pin dependencies/actions to approved versions and verify source.

## Decision rules
| Condition | Decision |
|---|---|
| Untrusted PR | No privileged secrets or mutations |
| Test failure | Fail required gate |
| Cache mismatch | Use lock/runtime keyed cache |
| Deployment | Separate environment protection/approval |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic PR workflow runs build/test, deploy disabled; negative: pull_request_target runs untrusted checkout with write token.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: DevOps. Original workflow informed by primary documentation: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax ; https://docs.github.com/en/actions/reference/workflows-and-actions/contexts.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

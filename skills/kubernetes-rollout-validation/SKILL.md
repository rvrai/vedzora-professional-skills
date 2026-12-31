---
name: kubernetes-rollout-validation
description: "Assess and rehearse Kubernetes Deployment rollouts, readiness/liveness and rollback in an authorized cluster; not broad cloud architecture."
---

# kubernetes rollout validation

## Workflow
1. Identify context/namespace, exact image digest, deployment spec and Kubernetes version.
2. Read current observed state before proposing mutation.
3. Distinguish readiness (traffic eligibility), liveness (restart), startup probe and resource limits; avoid probe settings that create restart loops.
4. Plan rollout with capacity, maxUnavailable/maxSurge and compatible application/data changes; verify generation/available replicas, pod events, health and service behavior.
5. Run only authorized dry-run or staging checks, never kubectl apply/rollback production without explicit permission.
6. Record context, manifest, observed state, errors and rollback limits.

## Decision rules
| Condition | Decision |
|---|---|
| Wrong context | Stop |
| Readiness failure | Do not send traffic |
| Startup slow | Tune startup probe based on evidence |
| Incompatible schema | Hold rollback assumption |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic rollout 2 desired replicas, one candidate unready, traffic remains only to healthy pods; negative: declare success solely from Kubernetes object accepted.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: DevOps. Original workflow informed by primary documentation: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ ; https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

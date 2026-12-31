---
name: incident-triage-and-recovery
description: "Triage a service incident, preserve evidence, coordinate safe mitigations and document recovery; not speculative root-cause diagnosis or automatic production changes."
---

# incident triage and recovery

## Workflow
1. Establish observed symptoms, scope, severity, timeline, owner and recent changes; use actual service checks and telemetry, avoid assumptions from one metric.
2. Separate facts from hypotheses, prioritize user impact and reversible mitigations.
3. Preserve relevant logs and timestamps without sensitive payloads; define communication channel/owner, escalation and approvals.
4. Test hypotheses against evidence and control cases; change one material factor at a time where feasible.
5. Require explicit authority for prod changes; verify sustained recovery across key paths and monitoring window.
6. Record residual issues, root cause confidence and follow-up actions; avoid blame.

## Decision rules
| Condition | Decision |
|---|---|
| Critical impact | Escalate owner promptly |
| Hypothesis weak | Gather discriminating evidence |
| Mitigation reversibility unknown | Hold consequential action |
| Health recovered | Verify key customer paths before closure |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic elevated 5xx after release; staged rollback authorized, health and key synthetic endpoints recover. Negative: declare incident solved only because dashboard green while order endpoint fails.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: DevOps. Original workflow informed by primary documentation: https://sre.google/workbook/incident-response/.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

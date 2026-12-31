---
name: technical-documentation
description: "Write or audit a developer procedure, API guide, runbook or handover using verified versions and reproducible examples."
---

# technical documentation

## Outcome
Deliver documentation aligned to actual interface, audience, assumptions and observed verification.

## Workflow
1. Define audience, required role, version/environment and intended outcome.
2. Read authoritative interface/config and existing docs, then separate conceptual explanation, procedure and reference.
3. Include prerequisites, least-privilege access, input/output examples and expected result.
4. Use safe placeholders, synthetic records and dry-run where sensible.
5. Note error cases, rollback and limits when operation changes state.
6. Verify commands in isolated authorized environment or mark untested; never run destructive commands simply to document them.
7. Keep instructions concise and versioned; link source and timestamp.

## Decision rules
| Condition | Decision |
|---|---|
| Unknown version | Identify or mark conditional |
| Secrets needed | Use placeholders, no actual secrets |
| Mutation | Prerequisite approval/rollback |
| Command not run | Clearly label untested |

## Role guidance
Junior: document exact inputs and outputs. Mid: execute safe sample. Senior: check permissions, edge cases and rollback. Lead: assign maintainer. Independent reviewer: reproduce from clean state.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: document local order API GET with mock tenant; show 200 and 403, no tokens or production writes.
- Negative fixture: Reject a runbook with copied credentials or unsupported 'tested' claim.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
Google Developer Documentation Style Guide, Procedures (living guidance): https://developers.google.com/style/procedures

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

---
name: record-retention-and-deletion-verification
description: "Use when implementing or auditing structured record retention, deletion, archive, legal-hold handling and downstream propagation; not object-storage lifecycle or legal determination."
---

# Record Retention And Deletion Verification

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Inventory record categories, authoritative stores, derived/search indexes, caches, backups and approved retention policy owner. Confirm legal/regulatory constraints with authorized qualified review; do not invent retention periods.
2. Define retention trigger/timezone, eligible state, exceptions/holds, dependent relations and required audit proof. Distinguish hard delete, soft delete, anonymization and restricted archival; deletion does not automatically erase backups.
3. Design bounded candidate selection and review report before mutation; ensure tenant/role and hold guard, exclude records under preservation requirements. Plan downstream cache/index removal and backup lifecycle limitations.
4. Validate only local synthetic fixtures: expired/active record, legal hold, unknown timestamp, tenant mismatch and partial downstream failure. Test idempotence and count reconciliation; real deletion requires explicit approval and recovery discussion.
5. Verify no accidental related-data loss, correct audit summary with no sensitive payload, and documented recovery/backup residual state. Avoid irreversible operations without policy authority.
6. Deliver policy-to-record map, preflight candidate count, denial cases/actual tests and outstanding legal/owner decision.

## Responsibilities
- Junior: map record categories and fixture boundaries.
- Mid: implement selection/dry-run checks and downstream consistency.
- Senior: analyze holds, backups and irreversible risks.
- Lead: own approved policy and deletion authorization.
- Reviewer: independently verify excluded/eligible selection and no unintended mutation.

## Standards and limits
NIST Privacy Framework https://www.nist.gov/privacy-framework (risk-based guidance); applicable official jurisdiction/organization retention rules must be verified by policy owner; NIST SP 800-88 Rev.2 https://csrc.nist.gov/pubs/sp/800/88/r2/final applies media sanitization, not automatic logical record deletion.
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Fictional support records older than policy cutoff selected unless legal hold or unknown date; synthetic dry-run returns only intended IDs, held records excluded and actual deletion not performed.

## Failure cases
Delete by broad age filter across tenants; assume soft-delete removes backups; invent seven-year policy without authority; log full personal records.

### Reference scope clarification
NIST SP 800-88 Rev. 2 addresses media sanitization, not database logical deletion proof or mandatory record-retention periods. Route physical storage/version lifecycle to object-retention-and-lifecycle; use qualified record-policy authority.

## Review and completion gate
Approved retention/hold matrix, synthetic candidate and denied evidence, downstream/backup plan, explicit irreversible-action approval status.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

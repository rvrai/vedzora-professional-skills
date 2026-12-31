---
name: audit-event-integrity
description: "Use when implementing or auditing administrator action logs, security events, audit trails, correlation, tamper resistance or retention controls."
---

# Audit Event Integrity

## Purpose and inputs
Logs must support accountable reconstruction without becoming a sensitive data leak. Technical logging is not by itself legal compliance.

## Execution
1. Define material actions and policy: privileged mutation, permission change, sign-in/security event and workflow override where applicable. Identify audit owner and authorized viewers.
2. Record trustworthy actor, affected scope/object, event, outcome, server UTC timestamp, correlation, and approved reason/old-new summary. Do not store passwords, raw tokens or unnecessary sensitive payloads.
3. Ensure action and audit durability are consistent with risk; use transactional audit or durable outbox when required, document failure behavior, retries and duplication semantics.
4. Separate event writing/access privileges, restrict edits/deletion, protect transport/storage and monitor gaps. Use append-only or tamper-evident approaches when justified and actually verified; no claim of immutable logs based solely on naming.
5. Test permitted admin changes, denied attempt, actor mismatch, failed write/retry, timestamp consistency, redaction, and normal role unable to alter logs. Reconcile business and audit records.
6. Define retention/access review and safe export. Report integrity limits and any policy/owner decision needed.

## Responsibilities
- Junior: map material events and redaction checks.
- Mid: implement event schema, transaction or durable delivery.
- Senior: assess integrity, timestamps, failure and reconciliation.
- Lead: own retention, access and incident review obligations.
- Reviewer: independently compare action with actual events and permission denial.

## Standards and limits
OWASP Logging Cheat Sheet https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html; ASVS 5.0.0 https://asvs.owasp.org/downloads/; NIST SP 800-92 https://csrc.nist.gov/pubs/sp/800/92/final historical log management guidance; verify organizational policy and applicable privacy obligations separately.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
Synthetic manager changes approval status with reason; persisted event contains verified actor, old/new status and correlation, but no credentials. A denied role mutation yields a security event according to policy and no business change.

## Failure cases
Logging only UI action omits direct API changes; raw bearer token in log; mutable audit row editable by normal administrator; logging failure silently drops required privileged record.

## Review and completion gate
Event matrix, redaction and access rules, stored correlated action/event evidence, failed action and retry checks, documented retention/access owner and integrity limitations.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).

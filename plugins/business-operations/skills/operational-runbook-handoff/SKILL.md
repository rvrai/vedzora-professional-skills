---
name: operational-runbook-handoff
description: "Use when developing a repeatable operational procedure, service ownership handoff, routine maintenance or on-call runbook, distinct from system architecture documentation."
---

# Operational Runbook Handoff

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Determine routine goal, authorized roles, prerequisites, environment, safety boundaries, expected state and escalation triggers.
2. Record exact observable conditions and approved configuration/tool versions; distinguish read-only diagnosis from state changes requiring authorization.
3. Write sequential steps with explicit checkpoints, commands only for approved scope and expected outputs; redact secrets and include non-destructive verification first.
4. Define stop conditions, failure branches, rollback/recovery, communication owner and what not to do. Protect sensitive data and avoid copying production credentials.
5. Dry-run in isolated scenario or tabletop, independently reproduce key step and identify ambiguous instructions. Update runbook with version, owner and review date.
6. Handoff current state, remaining blockers and evidence; operational action only under appropriate authorization.

## Responsibilities
- Junior: document routine steps and expected checks.
- Mid: make procedure repeatable and test safe recovery.
- Senior: review failure modes, permissions and rollback.
- Lead: own escalation and maintenance approval.
- Reviewer: follow runbook independently and identify unclear checkpoints.

## Standards and limits
NIST SP 800-61 Rev.3 https://csrc.nist.gov/pubs/sp/800/61/r3/final for incident-response coordination when applicable; NIST SSDF https://csrc.nist.gov/pubs/sp/800/218/final secure software responsibilities.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Fictional weekly backup-check runbook verifies latest timestamp and synthetic restore before status; failed restore triggers owner escalation, not deletion of backups.

## Failure cases
Instructions say restart production without authorization or expected result; credentials embedded; no rollback.

## Review and completion gate
Versioned role and scope, reproducible checkpoints, failure/rollback, isolated dry-run or tabletop explicitly marked.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

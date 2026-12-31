---
name: crm-pipeline-hygiene
description: "Use when cleaning or reviewing CRM pipeline records, stage consistency, duplicates, follow-up status and ownership."
---

# Crm Pipeline Hygiene

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Identify authorized CRM fields, stage definitions, source-of-truth owner, update scope and privacy restrictions. Work from export or reversible draft where possible.
2. Normalize organization identifiers and contact keys without conflating people; flag likely duplicates with match rationale, not automatic merge.
3. Reconcile stage and evidence: inquiry, qualified, proposal, accepted, won/lost; use verified outcomes, do not equate email sent with delivered or interest.
4. Check overdue follow-ups, opt-outs, bounces, owner assignment, currency/date consistency and stale assumptions. Propose actions based on actual status.
5. Review proposed changes with before/after diff and affected record count; destructive merges/deletions or external communications require scope/authority.
6. Reconcile final totals and record action/hold reasons; protect private information and retention rules.

## Responsibilities
- Junior: audit records and duplicate candidates.
- Mid: normalize field values and validate stage rules.
- Senior: assess matching accuracy and downstream reporting.
- Lead: own CRM governance and approval of merge rules.
- Reviewer: independently verify affected rows and counts.

## Standards and limits
NIST Privacy Framework https://www.nist.gov/privacy-framework (privacy risk guidance); exact selected CRM official field/audit/merge documentation governs actions.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Synthetic CRM shows same organization two aliases, but different contacts; flag organization match while retaining contacts. A bounced proposal remains undelivered.

## Failure cases
Merge based on name alone; mark won because quote sent; delete opt-out evidence.

## Review and completion gate
Before/after report, stage-evidence and duplicate rationale, privacy and approval boundaries, reconciliation.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

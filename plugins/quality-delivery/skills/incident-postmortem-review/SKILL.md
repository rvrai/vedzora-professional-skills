---
name: incident-postmortem-review
description: "Use when analyzing a resolved incident retrospectively, reconstructing causal/impact timeline and assigning preventive follow-up without blame; not active mitigation."
---

# Incident Postmortem Review

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Confirm incident scope, authorized evidence, start/end uncertainty, affected users/services and recovery criteria. Separate incident facts from speculative causes.
2. Reconstruct timeline from timestamps and logs, including detection, escalation, decision, mitigation and verification; redact sensitive data. Clarify timezone and observed versus estimated times.
3. Analyze contributing technical and organizational conditions, what accelerated/delayed recovery and unresolved unknowns; avoid single-person blame or assumed intent.
4. Identify preventive, detection and response improvements with owners, acceptance evidence, deadlines and priorities. Distinguish follow-up action from implemented fix.
5. Review reliability metrics with source and denominator; do not estimate impact or losses without evidence. Share only authorized scope and approval.
6. Track action completion and retest prevention/detection controls; close postmortem only based on agreed evidence, retain open risk decisions.

## Responsibilities
- Junior: compile evidence and timeline.
- Mid: draft causal analysis and action list.
- Senior: challenge systemic contributors and recurrence controls.
- Lead: own action prioritization and stakeholder review.
- Reviewer: independently verify facts and measurable prevention criteria.

## Standards and limits
Google SRE Workbook postmortem culture https://sre.google/workbook/postmortem-culture/ (practitioner guidance); NIST SP 800-61 Rev.3 https://csrc.nist.gov/pubs/sp/800/61/r3/final for applicable security incidents.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic outage caused by mismatched environment endpoint, detected by support not health check. Follow-up central config validation and deployed route tests, owner/date/evidence. Exact user impact unknown.

## Failure cases
Blame engineer; claim zero impact without telemetry; mark proposed alert as fixed; publish confidential logs.

## Review and completion gate
Evidence timeline, scoped impact and confidence, specific accountable actions, verification and outstanding unknowns.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

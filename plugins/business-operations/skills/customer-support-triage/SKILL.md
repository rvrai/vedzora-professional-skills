---
name: customer-support-triage
description: "Use when classifying inbound support cases, preparing responses, escalating defects or coordinating incident/customer follow-up."
---

# Customer Support Triage

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Identify case, user goal, affected service, urgency, entitlement/identity policy and allowed information access. Never ask for secrets, credentials or unnecessary personal details.
2. Read authorized case history; distinguish bug, how-to, account, billing, privacy/security and urgent safety categories. Record actual symptom and environment.
3. Assess impact and urgency based on known severity and affected users, not emotional expression alone. Reproduce with safe synthetic data if authorized.
4. Draft concise response with confirmed facts, immediate safe workaround if available, next action and realistic ownership. Do not promise unapproved refund or resolution date.
5. Escalate security/privacy/safety or high-impact unresolved issue according to policy; include sanitized repro and evidence. External communications require authorization unless established.
6. Track status through actual response/resolution, verify user-visible outcome and document knowledge-base candidate without exposing private case data.

## Responsibilities
- Junior: categorize and capture repro details.
- Mid: draft response/workaround and route escalation.
- Senior: diagnose systemic impact and sensitive risks.
- Lead: own severity and escalation SLA policy.
- Reviewer: verify correct triage and no unsupported commitment.

## Standards and limits
NIST Privacy Framework https://www.nist.gov/privacy-framework for data minimization; NIST incident response SP 800-61 Rev. 3 https://csrc.nist.gov/pubs/sp/800/61/r3/final for security incidents, not all support cases.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Fictional user receives blank redirect after login; ask URL/error without token, reproduce safely, route to engineering while stating status honestly.

## Failure cases
Ask customer for password or raw token; close ticket after workaround without verification; promise refund without authority.

## Review and completion gate
Sanitized triage, specific repro or limitation, authorized response draft and escalation ownership, verified resolution state.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

---
name: project-risk-review
description: "Review project risks, dependencies and mitigations before a delivery decision; not compliance certification or legal/medical/financial advice."
---

# project risk review

## Outcome
Return risk register with cause, event, effect, likelihood/impact rationale, owner and review trigger.

## Workflow
1. Set project scope, deadline assumptions, capacity, dependencies and risk tolerance.
2. Identify specific cause→risk event→effect, then score likelihood and impact separately using evidence-backed bands.
3. Distinguish issue already happening from possible risk.
4. Record mitigation and contingency, owner, trigger, date and residual risk.
5. Identify single points of failure and decisions blocked by unknowns; do not conceal bad news via low averaged score.
6. Escalate irreversible, safety or costly decisions according to approved authority; don't claim risk eliminated without verification.

## Decision rules
| Condition | Decision |
|---|---|
| Risk realized | Move to issue log |
| High impact uncertain likelihood | Escalate uncertainty; verify |
| Mitigation untested | Residual risk stays open |
| Owner missing | Assign accountable decision owner |

## Role guidance
Junior: gather evidence and draft entries. Mid: propose mitigation and triggers. Senior: challenge assumptions and residual risk. Lead: accept/escalate within authority. Independent reviewer: trace evidence and closure criteria.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: vendor test API may expire; backup fixtures and owner notification mitigate demo failure, but integration readiness remains open.
- Negative fixture: Reject marking a risk closed because a mitigation plan exists, or inventing regulatory clearance.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
NIST SP 800-30 Rev.1 (Sep 2012, information-system risk; adapt principles only): https://csrc.nist.gov/pubs/sp/800/30/r1/final

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

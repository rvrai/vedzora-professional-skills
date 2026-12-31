---
name: requirements-acceptance
description: "Turn an evidenced user need into bounded functional requirements and observable acceptance checks; use for PRDs, stories and failure-path criteria."
---

# requirements acceptance

## Outcome
Produce a requirements slice with traceable actors, constraints, examples and tests, including clear non-goals.

## Workflow
1. Identify actor, goal, trigger, source need and existing interfaces.
2. Separate outcome from implementation preference.
3. Record preconditions, behavior, input validation, permission, retry, accessibility and failure behavior.
4. Write criteria as observable given/when/then cases; define any numerical thresholds and who supplied them.
5. Include scope exclusion, dependencies, owner and open issues.
6. Link each acceptance criterion to a test or evidence and mark unresolved decisions.
7. For an existing system, compare against current behavior before changing.

## Decision rules
| Condition | Decision |
|---|---|
| Quantitative threshold missing | Mark TBD with owner; don't invent |
| Permission or stale state | Include refusal/retry case |
| Cross-team dependency | Specify contract and owner |
| Unclear user need | Return to discovery |

## Role guidance
Junior: draft stories and edge cases. Mid: trace to tests and interfaces. Senior: handle dependency and failure boundaries. Lead: confirm scope with owner. Independent reviewer: identify untestable wording and missing negatives.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: saved order draft requires an authenticated clerk; a duplicate retry must return the same draft ID; a guest is rejected.
- Negative fixture: Reject 'works perfectly' as acceptance, or criteria that claim production release without evidence.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
GOV.UK Service Manual, Writing user stories (living guidance): https://www.gov.uk/service-manual/agile-delivery/writing-user-stories ; Scrum Guide Nov 2020: https://scrumguides.org/scrum-guide.html

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

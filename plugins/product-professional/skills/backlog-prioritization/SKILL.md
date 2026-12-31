---
name: backlog-prioritization
description: "Order a product backlog against goals, evidence, capacity and dependencies; use when ranking features or planning a release, not for fabricated precision."
---

# backlog prioritization

## Outcome
Return an ordered queue with rationale, trade-offs, ranges and explicit decision owner.

## Workflow
1. Define product outcome and planning window.
2. Group duplicates; separate required safety/compliance or operational fixes from discretionary work.
3. Identify dependencies and prerequisite sequencing.
4. Use simple ordinal impact, urgency, confidence and effort bands; record source and uncertainty.
5. Compare rankings with alternative assumptions and reserve capacity for discovery/quality where agreed.
6. Do not treat score as final decision: explain overrides and document who accepts them.
7. Cut work into useful slices and distinguish backlog order from a delivery commitment.

## Decision rules
| Condition | Decision |
|---|---|
| Safety blocker | Escalate and sequence before discretionary features |
| Dependency unavailable | Hold downstream item |
| High impact low confidence | Discovery spike |
| Similar candidates | Choose smaller reversible increment |

## Role guidance
Junior: clean items and attach evidence. Mid: estimate relative costs with team. Senior: assess dependencies and scenarios. Lead: approve ordering. Independent reviewer: check unsupported scores and hidden mandatory work.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: stock export is requested; duplicate submission defect affects every order. Put duplicate correction before optional export despite louder request.
- Negative fixture: Reject a ranking that invents revenue or converts rough effort into a guaranteed date.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
Scrum Guide, Nov 2020, Product Goal and ordered backlog: https://scrumguides.org/scrum-guide.html

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

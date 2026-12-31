---
name: ux-journey-mapping
description: "Map user journeys from observed actions, touchpoints and outcomes; use for journey gaps and service workflow analysis, not unverified persona invention."
---

# ux journey mapping

## Outcome
Produce current-state journey with evidence and proposed future-state changes clearly separated.

## Workflow
1. Define scenario, entry and exit, actors and channels.
2. Collect observed steps including handoffs, waiting, failure, accessibility barriers, emotions only if reported, and backstage dependencies if evidenced.
3. Record evidence IDs per stage.
4. Build map columns as stage, user action, touchpoint, outcome, friction, evidence, opportunity.
5. Separate variants when users differ materially; include exception paths and assisted alternatives.
6. Validate with relevant users or label map hypothetical.
7. Compare proposed future state's changes and testable effects; do not remove necessary safety steps for fewer clicks.

## Decision rules
| Condition | Decision |
|---|---|
| Unknown emotion | Leave unknown |
| Different user paths | Separate maps |
| Observed issue | Tie change to evidence |
| Fewer clicks but higher risk | Retain protection, test clearer flow |

## Role guidance
Junior: organize observations. Mid: map journey variants. Senior: assess handoffs and accessibility. Lead: choose next improvements. Independent reviewer: distinguish inferred experience from evidence.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: user requests a library book, gets a hold notice, collects it or cancels; record recovery after failed notification.
- Negative fixture: Reject invented user sentiment or removal of permission checks for a smoother map.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
GOV.UK Service Manual, Creating an experience map (living guidance): https://www.gov.uk/service-manual/user-research/creating-an-experience-map

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

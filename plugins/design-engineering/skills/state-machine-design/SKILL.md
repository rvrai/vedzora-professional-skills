---
name: state-machine-design
description: "Use when specifying lifecycle states, workflow transitions, approvals, recovery, retry or event-driven behavior with explicit guards."
---

# State Machine Design

## Purpose and inputs
Model states as business facts, not UI labels. Persist authoritative transition and associated audit facts under the actual authorization rules.

## Execution
1. Identify entity, owners, external events and invariant; separate lifecycle from derived display flags.
2. Enumerate valid states and transition table: source, event, actor, guard, effects, destination and rejection reason.
3. Specify terminal/reversible states, retry/replay handling, concurrency versioning, partial side effects and recovery/compensation.
4. Enforce guards at authoritative boundary; avoid frontend-only transition control. Record old/new and actor/reason when auditing applies.
5. Test every allowed transition plus forbidden pairs, actor mismatch, stale version, duplicate event and side-effect failure.
6. Verify persisted end state and observed effects; review migration of existing invalid/unknown states without silently inferring correct transitions.

## Responsibilities
- Junior: enumerate transitions and fixture cases.
- Mid: implement guarded transitions and audit result.
- Senior: analyze concurrency, external callbacks and compensation.
- Lead: obtain domain policy and migration decisions.
- Reviewer: execute transition/permission matrix and test unknown/stale states.

## Standards and limits
W3C SCXML 1.0 https://www.w3.org/TR/scxml/ informs event/state semantics, not mandatory notation. OWASP ASVS 5.0.0 https://asvs.owasp.org/downloads/ for applicable business logic and authorization controls.


## Example
Synthetic expense request Draft → Submitted → ManagerReviewed → FinanceApproved; approval is not payment. Rejected returns with reason and actor; stale manager action cannot override a later authorized rejection.

## Failure cases
An 'approved' boolean loses distinction between approval and payment; duplicate callback causes two transition side effects; a hidden button is not authorization.

## Review and completion gate
Transition table, state invariants, guarded persistence/audit, allowed and denied transition tests with persisted evidence, domain policy unknowns explicitly held.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

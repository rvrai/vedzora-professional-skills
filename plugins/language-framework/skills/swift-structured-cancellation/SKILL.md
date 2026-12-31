---
name: swift-structured-cancellation
description: "Implement Swift concurrency task groups, actor isolation and cooperative cancellation with correct lifetime semantics."
---

# swift structured cancellation

## Workflow
1. Check Swift language mode and deployment target.
2. Choose structured task child or group when work belongs to parent; use unstructured Task only with explicit owner/cancel handle.
3. Respect actor isolation and Sendable checks; actors can interleave across await, so recheck invariants before committing updates.
4. Use cancellation checks and cancellable async APIs, don't equate cancellation with undoing remote writes.
5. Avoid blocking actors or detached tasks without clear ownership.
6. Handle throwing groups and cancellation, cleanup resource ownership.
7. Test caller cancellation, stale result and actor boundary with deterministic synchronization.

## Decision rules
| Condition | Decision |
|---|---|
| Parent-scoped parallel work | Structured group/async let |
| Independent UI task | Owned Task with cancellation |
| State read before await | Recheck after suspension |
| Task canceled | Cooperative check plus cleanup |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`try Task.checkCancellation()` inside an async throwing operation observes canceled task status.

Test canceled worker exits and stale result can't overwrite newer state. Reject relying on actor isolation to make across-await read-modify-write atomic.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Swift: Swift concurrency: https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

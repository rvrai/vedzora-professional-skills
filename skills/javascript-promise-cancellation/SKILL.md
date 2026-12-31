---
name: javascript-promise-cancellation
description: "Implement JavaScript Promise orchestration with abort-aware fetch, explicit result handling and cleanup; not broad UI side-effect architecture."
---

# javascript promise cancellation

## Workflow
1. Identify runtime and API support; distinguish Promise rejection from aborting underlying work, which requires supported cancellation signal.
2. Choose Promise.all for fail-fast aggregation, allSettled for individual settlement outcomes, and explicit timeout/AbortController when operation supports it.
3. Bound concurrency for large batches, check response.ok (fetch rejection is not HTTP error handling), clean up timers/listeners.
4. Avoid fire-and-forget unhandled rejections and stale responses; never assume abort reverses remote committed mutations.
5. Test rejected item, aborted request and successful completion with mocks and minimal privileges.

## Decision rules
| Condition | Decision |
|---|---|
| All results mandatory | Promise.all and error path |
| Partial results useful | allSettled and explicit classification |
| Abort supported | Pass signal and handle abort |
| Mutation possibly committed | Verify outcome, do not retry blindly |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`await Promise.allSettled([Promise.resolve(1),Promise.reject(new Error('x'))])` yields fulfilled/rejected entries in input order.

Assert one fulfilled and one rejected; reject reporting aborted mutation as definitely not committed.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
JS: MDN Promise.allSettled: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled ; AbortController: https://developer.mozilla.org/en-US/docs/Web/API/AbortController

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

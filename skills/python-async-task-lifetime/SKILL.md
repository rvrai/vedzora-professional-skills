---
name: python-async-task-lifetime
description: "Implement Python asyncio task lifetime, cancellation and timeout handling with explicit ownership; not Node performance or general concurrency design."
---

# python async task lifetime

## Workflow
1. Identify target interpreter, event-loop owner, task fan-out and cancellation contract.
2. On Python 3.11+, use TaskGroup when child failures should cancel siblings and group lifetime matters; avoid untracked create_task or assuming gather always cancels siblings on exception.
3. Use timeout and cleanup in finally, preserve CancelledError unless suppressing deliberately under documented semantics.
4. Bound work and handle ExceptionGroup where required.
5. Don't block event loop with synchronous IO; offload only when appropriate and verify cancellation limits.
6. Test success, exception, timeout and cleanup with deterministic events rather than fixed sleeps.

## Decision rules
| Condition | Decision |
|---|---|
| Sibling failure must cancel peers | TaskGroup if available |
| Independent results | Collect explicitly and retain errors |
| Cancellation received | Clean up then propagate |
| Older Python | Use compatible explicit ownership |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`async with asyncio.timeout(0): await asyncio.sleep(1)` raises TimeoutError outside the context (3.11+).

Test timeout and sibling cleanup after failure; reject swallowing cancellation and leaked pending tasks.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Python: Python asyncio task docs 3.12: https://docs.python.org/3.12/library/asyncio-task.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

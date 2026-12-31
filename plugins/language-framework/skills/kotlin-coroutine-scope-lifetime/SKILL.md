---
name: kotlin-coroutine-scope-lifetime
description: "Implement Kotlin structured coroutine scopes with cooperative cancellation, supervisor choice and dispatcher awareness."
---

# kotlin coroutine scope lifetime

## Workflow
1. Determine owner of coroutine scope (screen, service, request) and actual kotlinx.coroutines version.
2. Use coroutineScope when children belong to same operation and failure should cancel peers; supervisorScope only when independent failures should not cancel peers and exceptions handled.
3. Prefer suspend API and owner scope; avoid GlobalScope or detached jobs that outlive owner.
4. Cancellation is cooperative; use cancellable suspension/checks, clean up in finally and rethrow CancellationException.
5. Use withContext for dispatcher changes and avoid unbounded blocking on main.
6. Distinguish timeout from operation rollback.
7. Test children failure/cancel and cleanup with supported test dispatcher or deterministic synchronization.

## Decision rules
| Condition | Decision |
|---|---|
| Failure should cancel siblings | coroutineScope |
| Independent children | supervisorScope with explicit errors |
| CPU loop | Check cancellation |
| Blocking API | Appropriate dispatcher; limitations explicit |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`suspend fun twice(x:Int)=coroutineScope { async { x * 2 }.await() }` with kotlinx.coroutines imports.

Test deterministic cancellation and no child after scope exits. Reject broad catch(Exception) returning successful default on CancellationException.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Kotlin: Kotlin coroutines basics: https://kotlinlang.org/docs/coroutines-basics.html ; cancellation: https://kotlinlang.org/docs/cancellation-and-timeouts.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

---
name: java-completablefuture-composition
description: "Compose Java CompletableFuture stages with explicit executors, failure handling and cancellation limits."
---

# java completablefuture composition

## Workflow
1. Inspect Java version, owning executor and blocking boundaries.
2. Use thenApply for synchronous mapping, thenCompose to flatten asynchronous dependencies, thenCombine for independent values; distinguish handle/exceptionally/whenComplete and preserve meaningful errors.
3. Async callbacks without explicit executor use default async facilities; avoid blocking common pool or joining from same bounded executor.
4. Timeouts/cancel complete future but do not universally interrupt/stop underlying tasks; propagate cancellation where supported.
5. Ensure executor shutdown belongs to owner.
6. Test success, rejected execution, exceptional completion, timeout and no nested future.
7. Don't claim deterministic scheduling from asynchronous tests.

## Decision rules
| Condition | Decision |
|---|---|
| Future-returning mapper | thenCompose |
| Pure mapping | thenApply |
| Blocking work | Use suitable bounded executor |
| Cancellation requested | Verify actual work stops separately |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`CompletableFuture.completedFuture(2).thenCompose(x -> CompletableFuture.completedFuture(x*3)).join()` -> 6.

Test thrown mapper yields exceptional completion; reject .join inside saturated single-thread executor waiting on work scheduled to it.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Java/JVM: JDK21 CompletableFuture: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/CompletableFuture.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

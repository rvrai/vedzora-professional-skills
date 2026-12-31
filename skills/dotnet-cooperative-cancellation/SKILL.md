---
name: dotnet-cooperative-cancellation
description: "Implement .NET async cancellation propagation, task ownership and cleanup without blocking threads."
---

# dotnet cooperative cancellation

## Workflow
1. Identify CancellationTokenSource owner, linked request/timeouts and async API support.
2. Pass token down supported operations, call ThrowIfCancellationRequested at appropriate CPU boundaries, dispose owned sources/registrations.
3. Distinguish OperationCanceledException from ordinary failure and preserve cancellation semantics; not all APIs cancel underlying work.
4. Avoid async void except event handlers, synchronous Wait/Result on context-sensitive paths, and unobserved tasks.
5. Test cancellation before start, during work, completion race and cleanup.
6. No automatic retry of potentially committed remote operations.

## Decision rules
| Condition | Decision |
|---|---|
| Operation accepts token | Propagate same token |
| Legacy operation cannot cancel | Document wait vs work distinction |
| Timeout and caller cancellation | Link tokens and dispose |
| Canceled task | Report canceled not successful |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`await Task.Delay(TimeSpan.FromSeconds(10), token);` task observes token cancellation when requested.

Test source cancels before delay and catches appropriate cancellation (not exact concrete subclass unless required). Reject replacing token with CancellationToken.None silently.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
C#/.NET: Microsoft cancellation in managed threads: https://learn.microsoft.com/en-us/dotnet/standard/threading/cancellation-in-managed-threads

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

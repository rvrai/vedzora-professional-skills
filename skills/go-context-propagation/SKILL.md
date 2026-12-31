---
name: go-context-propagation
description: "Implement Go context propagation, deadlines and cancellation through service calls without goroutine leaks."
---

# go context propagation

## Workflow
1. Use context as first parameter where API follows convention; carry caller cancellation and deadline rather than context.Background inside dependency chain.
2. Call cancel on derived context even if operation finishes; use values only for request-scoped metadata, not optional arguments.
3. Select on ctx.Done at blocking edges, close resources and bound worker queues.
4. Verify methods support context and distinguish cancellation from successful remote rollback.
5. Test cancellation by explicit signal/event not arbitrary sleeps, check goroutine completion with bounded test timeout.
6. Preserve ownership of channels; sender/owner closes when appropriate.

## Decision rules
| Condition | Decision |
|---|---|
| Derived timeout | Defer cancel |
| Incoming request | Propagate context |
| Long blocking edge | Observe ctx.Done |
| Uncancelable backend | Document limitation |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`ctx,cancel := context.WithCancel(context.Background()); cancel(); <-ctx.Done()` then `ctx.Err()==context.Canceled`.

Check canceled context reaches mock worker and exits. Reject replacing incoming context with background in database call.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Go: Go context package: https://pkg.go.dev/context ; Go Context blog: https://go.dev/blog/context

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

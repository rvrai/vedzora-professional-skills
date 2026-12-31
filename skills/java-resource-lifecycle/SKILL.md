---
name: java-resource-lifecycle
description: "Implement Java resource ownership and exception handling with try-with-resources and explicit cleanup; not generic SOLID design."
---

# java resource lifecycle

## Workflow
1. Determine which side owns each AutoCloseable resource, duration, transfer rules and failure contract.
2. Use try-with-resources for owned resources, initialize order so dependencies close in reverse; don't close caller-owned stream.
3. Preserve primary exception and inspect suppressed exceptions when cleanup fails; avoid catch-all swallowing or manual finally that overwrites cause.
4. Separate checked/recoverable from fatal failures according to contract.
5. Verify resources closed once on success, operation exception and partial initialization failure; avoid real sensitive files.
6. Inspect compiled target for language requirements.

## Decision rules
| Condition | Decision |
|---|---|
| Owned AutoCloseable | Try-with-resources |
| Borrowed stream | Do not close unless contract says so |
| Operation + close fail | Preserve primary and suppressed |
| Long-lived shared resource | Explicit lifecycle owner |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
Java `try (var in = new java.io.ByteArrayInputStream(new byte[]{1})) { return in.read(); }` inside method returning int and declaring IOException if required.

Test custom AutoCloseable recording close count and throwing on close while body throws. Reject catch(Exception) with no reporting or closing caller-owned resource.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Java/JVM: Java SE21 AutoCloseable: https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/AutoCloseable.html ; try-with-resources: https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

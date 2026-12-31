---
name: cpp-resource-ownership-raii
description: "Implement C++ RAII and clear resource ownership with smart pointers/value semantics; not general OOP refactoring."
---

# cpp resource ownership raii

## Workflow
1. Identify C++ standard and ownership contract at function boundaries.
2. Prefer automatic storage and standard RAII wrappers, unique_ptr for sole dynamic ownership, shared_ptr only genuine shared ownership; avoid manual delete and non-owning pointer confusion.
3. Use reference for guaranteed referred object lifetime and pointer where nullable semantics needed; don't return dangling views/references.
4. Apply move only when transferring ownership, inspect moved-from invariants rather than assuming exact value.
5. For C APIs wrap handles with correct deleter, no mismatch allocator.
6. Test cleanup on success and exception, no double ownership; use existing sanitizers if available.

## Decision rules
| Condition | Decision |
|---|---|
| Single dynamic owner | unique_ptr |
| Multiple genuine owners | shared_ptr with cycle analysis |
| Borrowed value | Reference/pointer with scope |
| Raw resource | Wrap with correct deleter |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`auto p = std::make_unique<int>(7); auto q = std::move(p);` then q owns 7, p null.

Test scope cleanup, null after move, exception path; reject two unique_ptr created from same raw pointer or returning local object's reference.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
C++: C++ Core Guidelines resource management (living): https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

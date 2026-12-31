---
name: rust-ownership-and-result
description: "Implement Rust ownership, borrowing and Result-based failure handling for domain code; not general memory-safety auditing."
---

# rust ownership and result

## Workflow
1. Read edition and compiler constraints, identify owners and lifetimes.
2. Prefer borrow for read-only use, mutable borrow for controlled mutation, move for ownership transfer; avoid excessive clone or unsafe to appease borrow checker.
3. Use Result/Option according to actual failure/absence, propagate with ? where error type conversion fits, avoid unwrap/expect in routine untrusted input.
4. Keep lifetimes minimal and use explicit shared ownership only when needed.
5. Validate resource drops and error paths; never introduce unsafe without justified invariants and specialist review.
6. Run cargo check/test only with already available toolchain and authorized dependencies.

## Decision rules
| Condition | Decision |
|---|---|
| Read borrowed value | &T |
| Mutation with exclusive access | &mut T |
| Recoverable invalid input | Result |
| Compiler lifetime error | Reconsider ownership, not unsafe workaround |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`fn size(s: &str) -> usize { s.len() }` counts UTF-8 bytes (not graphemes); `let n:Result<i32,_>="x".parse();` is Err.

Check borrowed caller retains ownership; invalid parse is Err. Reject unwrap on user input or assume len() counts visible characters.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Rust: Rust Book ownership: https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html ; error handling: https://doc.rust-lang.org/book/ch09-00-error-handling.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

---
name: python-typed-boundaries
description: "Implement Python typed boundaries using precise annotations, Protocols or TypedDicts and runtime validation where needed; not generic resume-like type review."
---

# python typed boundaries

## Workflow
1. Inspect project Python version and current type checker configuration.
2. Annotate public inputs/outputs and optionality based on actual behavior, not aspirations.
3. Use TypedDict for mapping-shaped records and Protocol for structural interfaces only where callers benefit; distinguish runtime checking from annotations.
4. Validate untrusted data at boundary and narrow types rather than casting blindly.
5. Prefer None explicitly for absent state; avoid Any propagation, unnecessary generics and new syntax unsupported by target.
6. Run existing type checker and tests separately; do not claim type safety from successful interpreter execution.

## Decision rules
| Condition | Decision |
|---|---|
| Unknown external value | Validate and narrow at runtime |
| Mapping shape | TypedDict when useful |
| Multiple interchangeable structural providers | Protocol if contract clear |
| No type checker | Mark static verification unrun |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`def as_count(v: object) -> int | None: return v if type(v) is int and v >= 0 else None` (Python 3.10+); rejects bool deliberately.

Accept 4 -> 4; -1, True and '4' -> None. Reject `cast(int, payload)` as validation.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Python: Python 3.13 typing: https://docs.python.org/3.13/library/typing.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

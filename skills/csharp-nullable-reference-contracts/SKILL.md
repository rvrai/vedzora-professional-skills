---
name: csharp-nullable-reference-contracts
description: "Implement C# nullable reference type contracts and flow analysis for real boundary data."
---

# csharp nullable reference contracts

## Workflow
1. Read language version, nullable context and target framework.
2. Annotate optional refs with ?, handle null explicitly and preserve semantic differences from empty.
3. Do not assume nullable reference annotations enforce runtime checks or use null-forgiving ! to silence warnings without proof.
4. Validate external data before domain use; choose guard clauses, Try-patterns, or appropriate attributes only when compiler flow reflects actual contract.
5. Preserve overrides/interfaces and serializer compatibility.
6. Run compiler nullable warnings plus unit fixtures; do not enable warnings globally without scope decision.

## Decision rules
| Condition | Decision |
|---|---|
| Optional value | Annotate and handle |
| Runtime input | Explicit guard |
| Flow analyzer cannot infer | Refactor or use truthful attributes |
| Suppressed warning | Require invariant proof |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`static int? LengthOrNull(string? x) => x?.Length;` (nullable context enabled).

Test null->null, empty->0; reject x!.Length where x may be null.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
C#/.NET: Microsoft C# nullable reference types: https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/nullable-reference-types

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

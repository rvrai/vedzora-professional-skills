---
name: unit-boundary-testing
description: "Write focused unit tests for pure functions and dependency seams, including boundary and negative cases; not browser E2E or concurrency test plans."
---

# unit boundary testing

## Workflow
1. Identify observable contract, valid equivalence classes, boundaries and invalid inputs.
2. Write deterministic fixtures with no network, time, global state or production records; inject clocks/fakes where needed.
3. Assert returned value and required side effect/absence; do not overmock internal implementation.
4. Use table-driven tests for meaningful cases, include empty/zero/null only where contract permits and boundary values around thresholds.
5. Run baseline then mutation or targeted negative check if feasible; ensure failures assert intended behavior.
6. Report exact pass/fail and not-run separately, not coverage percentage as correctness.

## Decision rules
| Situation | Decision |
|---|---|
| Pure calculation | Direct test |
| External dependency | Fake interface/function at boundary |
| Ambiguous contract | Clarify before assert |
| Flaky time/IO | Isolate with deterministic input |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
TypeScript: `const fee=(n:number)=>n>0?2:0;` test [0,0], [1,2], [-1,0] if negative allowed by contract; if invalid must throw per actual contract instead.

Synthetic mutation > to >= must fail zero case; reject tests that only check method called or use live customer records.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Android Developers, testing fundamentals (living): https://developer.android.com/training/testing/fundamentals

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

---
name: functional-collections-and-higher-order-functions
description: "Simplify collection transformations and repeated behaviors using idiomatic higher-order functions, preserving order, evaluation and performance; not a ban on loops."
---

# functional collections and higher order functions

## Workflow
1. Identify intent (transform, filter, group, search, accumulate, side effect).
2. Prefer standard operations for direct expression; use named lambda/function for nontrivial rules.
3. Select map/filter/fold/firstOrNull/any rather than unnecessary intermediate collections where safe; understand collection order and empty behavior.
4. Eager Iterable operations may allocate intermediates; Sequence can fuse stages and short-circuit but adds overhead and some operations buffer; repeated terminal traversal repeats work.
5. Avoid side effects in lazy pipelines and unbounded sequence terminals.
6. Prefer explicit loop when mutation, break, error handling, or performance is clearer.
7. Benchmark realistic input if optimizing; never claim faster without measured evidence.

## Decision rules
| Situation | Decision |
|---|---|
| Simple small collection | Eager readable transform |
| Large bounded pipeline and early termination | Consider sequence, measure |
| Side effect or complex control | Explicit loop |
| Infinite source | Require bounded consuming operation |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Kotlin: `val n = listOf(2, 5, 7).asSequence().filter { it > 3 }.map { it * 2 }.take(1).toList()` yields [10]; lazy pipeline need not transform 7.

Check empty input, order and short-circuit; reject `generateSequence(1){it+1}.count()` or a lambda that performs payment/IO when iterated repeatedly.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Kotlin higher-order functions: https://kotlinlang.org/docs/lambdas.html ; sequences: https://kotlinlang.org/docs/sequences.html

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

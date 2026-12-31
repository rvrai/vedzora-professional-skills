---
name: reusable-api-components
description: "Extract reusable typed local/library API components from duplicated implementation; not network API contract design or speculative frameworks."
---

# reusable api components

## Workflow
1. Compare real call sites and define common stable semantics.
2. Choose simple function, data type, small interface or generic only where it preserves actual type relationships.
3. Separate policy from wiring, avoid hidden global state.
4. Document contract, null/error behavior, ownership and caller-specific customization.
5. Avoid unnecessary framework wrappers and code generation; do not generalize unrelated variation.
6. Keep existing public compatibility or explicitly migrate callers with tests.
7. Verify multiple real consumers and a misuse case; stop if generic complexity exceeds duplication removed.

## Decision rules
| Situation | Decision |
|---|---|
| Same operation + varying type | Typed generic with minimal constraint |
| Independent behavior | Pass function or small interface |
| Only one speculative consumer | Keep local |
| Different error contract | Do not force shared helper |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
TypeScript: `function firstOrUndefined<T>(xs: readonly T[]): T | undefined { return xs[0]; }` preserves output type and empty-case contract; no `any`.

Synthetic [] -> undefined, [7] -> 7, strings retain string type; negative: assigning result to number without narrowing under strictNullChecks should fail.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
TypeScript handbook, Generics: https://www.typescriptlang.org/docs/handbook/2/generics ; Type compatibility: https://www.typescriptlang.org/docs/handbook/type-compatibility.html

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

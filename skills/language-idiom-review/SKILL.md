---
name: language-idiom-review
description: "Review source-level language idioms for Kotlin, Java or TypeScript while preserving semantics and repository conventions; not mechanical style rewrites."
---

# language idiom review

## Workflow
1. Identify project language/runtime and style constraints.
2. Prefer idioms that improve clarity: Kotlin null-safe operators and descriptive scope use, Java records for shallow data carriers when appropriate, TS narrow unions/strict safe types.
3. Avoid dense chaining or scope-function nesting that obscures receiver and side effects; prefer explicit branches when clearer.
4. Avoid forcing immutability claims from read-only references or records that hold mutable contents.
5. Preserve platform interop, equality, evaluation order, default values and serialization.
6. Check compilation and existing lint where available, do not autoformat unrelated files.

## Decision rules
| Situation | Decision |
|---|---|
| Nullable Kotlin value | Handle explicit null semantics |
| Java data carrier | Record only if version/contract allows |
| TS unknown input | Narrow/validate, not cast |
| Idiomatic rewrite increases complexity | Keep clearer original |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
TypeScript: `function nameOf(x: unknown): string | undefined { if (typeof x === 'string') return x; return undefined; }` safe narrowing; no any/cast.

Synthetic nameOf(42) undefined, nameOf('A') 'A'; reject a cast asserting numeric input is string or Kotlin !! without proven invariant.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Kotlin conventions: https://kotlinlang.org/docs/coding-conventions.html ; Java SE21 JLS records/classes: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html ; TypeScript function types: https://www.typescriptlang.org/docs/handbook/2/functions.html

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

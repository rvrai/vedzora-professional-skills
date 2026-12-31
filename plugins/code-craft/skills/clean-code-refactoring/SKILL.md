---
name: clean-code-refactoring
description: "Refactor local code for clarity, cohesive responsibilities, and reduced repetition while preserving observed behavior; not architecture redesign or generic code review."
---

# clean code refactoring

## Workflow
1. Identify concrete confusing behavior, duplication or long branching.
2. Read existing tests and callers; establish behavior baseline.
3. Extract named pure calculations when they have distinct intent, replace magic policy constants with meaningful names, simplify nested guards only if order and side effects stay equivalent.
4. Preserve error types, nullable semantics, ordering and logs when externally relied upon.
5. Keep changes small; inspect diff, run targeted tests, revise once if needed, then broaden verification.
6. Stop expanding abstraction if it adds more indirection than it removes.

## Decision rules
| Situation | Decision |
|---|---|
| Repeated code with same rule | Extract one intention-revealing function |
| Similar syntax with different policy | Keep separate |
| Complex nested state | Use explicit names/guard conditions |
| No baseline | Add characterization before rewrite |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Kotlin: `fun isEligible(quantity: Int, active: Boolean) = active && quantity > 0` isolates one policy; do not factor unrelated rules.

Check eligible(1,true)=true, eligible(0,true)=false, eligible(1,false)=false; reject changing >0 to >=0.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Kotlin coding conventions (living): https://kotlinlang.org/docs/coding-conventions.html

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

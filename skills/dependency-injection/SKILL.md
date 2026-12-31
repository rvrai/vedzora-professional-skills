---
name: dependency-injection
description: "Choose and implement dependency injection for local code construction, substitution and lifecycle scope; not package dependency boundary auditing."
---

# dependency injection

## Workflow
1. Locate hidden dependency construction/service locator and identify caller needs.
2. Prefer constructor injection for required dependencies; use function parameter for single operation; choose manual composition root before framework when wiring is small.
3. Interface only when actual substitution or boundary matters.
4. Scope lifetimes to owners; do not inject activity references into singleton or retain short-lived resources.
5. Keep defaults explicit, qualify ambiguous bindings, avoid circular graph and dependency access inside unrelated code.
6. Build fake/test dependency without real side effects.
7. If using Hilt/Dagger, verify project version/annotations/generated build and lifecycles; no framework migration merely to add injection.

## Decision rules
| Situation | Decision |
|---|---|
| One local pure dependency | Pass function or concrete object |
| Real interchangeable boundary | Inject focused interface |
| Graph large/repetitive | Consider existing framework |
| Lifetime mismatch | Change ownership/scope before use |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Kotlin: `class OrderService(private val clock: () -> Long) { fun timestamp() = clock() }` constructor dependency, no static clock call.

Synthetic `OrderService{42L}.timestamp()==42L`; reject singleton capturing activity context or hidden network client creation in test path.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Android Developers, dependency injection (living): https://developer.android.com/training/dependency-injection

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

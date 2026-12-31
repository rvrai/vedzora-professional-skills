---
name: state-and-side-effect-management
description: "Separate declarative UI rendering, immutable state and effectful operations in actual component code; not broad state-machine modeling or concurrency analysis."
---

# state and side effect management

## Workflow
1. Identify state owner and event boundaries.
2. Derive render data from immutable snapshot; use explicit actions/events and pure transition logic where helpful (MVI/UDF, not mandatory).
3. Trigger effects in designated lifecycle or event handler, inject effect dependencies, contain cancellation and stale responses at owner.
4. Do not launch network requests in render body or use effects to mirror derived state.
5. Model pending/loading distinctly from failure/success; distinguish transient event from persisted state, decide replay/consumption semantics explicitly.
6. For Compose choose effect APIs according to lifecycle and keys; confirm callbacks current and cleanup.
7. Verify re-render, change keys, disposal, duplicate and failure paths.

## Decision rules
| Situation | Decision |
|---|---|
| Derived data | Compute from state, no effect |
| One-time event | Dispatch action with scoped handler |
| Lifecycle dependency changes | Cancel/restart relevant effect |
| Event should survive recreation | Persist state or explicit durable event |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
TypeScript: `type S = { count: number }; const reduce = (s: S, action: 'inc'): S => action === 'inc' ? {count:s.count+1}:s;` pure update, no IO.

Two reducer calls increment twice; same input yields same output without mutation; reject network fetch in render or effect without cancellation.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Android UI layer UDF: https://developer.android.com/topic/architecture/ui-layer ; Compose side effects: https://developer.android.com/develop/ui/compose/side-effects

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

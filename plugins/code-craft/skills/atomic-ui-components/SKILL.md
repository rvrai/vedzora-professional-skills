---
name: atomic-ui-components
description: "Implement typed, composable UI building blocks with stable prop/state/event interfaces and design-token reuse; not visual design-system specification or state-machine architecture."
---

# atomic ui components

## Workflow
1. Read existing components/tokens and find genuinely repeated semantic atom: button, field, text, chip, loading content.
2. Separate primitive from composite and page orchestration; use typed public props, meaningful defaults and event callbacks, slots for variable content, stable identities where needed.
3. Keep component free of network/navigation policy; parent owns business state.
4. Compose rather than create one giant prop-driven universal widget.
5. Make enabled/disabled, error and accessibility semantics explicit, avoid duplicate hardcoded styles.
6. Validate component variants and reuse across two actual callers; preserve screen-specific responsibilities.

## Decision rules
| Situation | Decision |
|---|---|
| Repeated semantic control | Extract typed atom |
| Same style, different behavior | Share token not behavior |
| Composed feature | Compose atoms in feature component |
| Business side effect | Delegate event upward |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Compose example: `@Composable fun RetryButton(enabled: Boolean, onRetry: () -> Unit) { Button(onClick=onRetry, enabled=enabled) { Text("Retry") } }` assumes Material imports; use project tokens/label localization in real app.

Synthetic click invokes callback once when enabled and zero when disabled; reject component directly calling repository or rendering a nonsemantic clickable text as a button.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Android Compose state hoisting (living): https://developer.android.com/develop/ui/compose/state-hoisting

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

---
name: compose-render-performance
description: "Diagnose Jetpack Compose rendering, recomposition and lazy-list performance with measured evidence; not atomic component design."
---

# compose render performance

## Workflow
1. Record device/build variant and observed jank with relevant profiler/trace; use release-like representative conditions where possible.
2. Identify recomposition hotspots, expensive composable calculations, unstable parameters or missing stable item keys.
3. Keep heavy work outside rendering and avoid unconditional logging/network calls; preserve correct state ownership.
4. Use remember and derivedStateOf only when appropriate and measure change, ensure keys capture relevant inputs.
5. Verify lazy-list identity across reorder and process restoration as applicable.
6. Compare equivalent baseline and candidate traces, do not claim performance from fewer recompositions alone.

## Decision rules
| Condition | Decision |
|---|---|
| Expensive stable calculation | Memoize with correct keys if measured |
| Frequently changing state | Read at lowest appropriate render phase |
| Lazy list item identity | Use stable unique keys |
| No baseline trace | Do not claim speedup |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic row reorder retains per-item text; test scrolling in release-like build. Negative: index key moves edited text to wrong item.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Android. Original workflow informed by primary documentation: https://developer.android.com/develop/ui/compose/performance/bestpractices ; https://developer.android.com/develop/ui/compose/lists.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

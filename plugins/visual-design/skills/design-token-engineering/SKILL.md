---
name: design-token-engineering
description: "Create and migrate typed, semantic design tokens and platform aliases; validate token graphs, theme parity, fallbacks and deterministic exports."
---

# Design token engineering

## Establish the source of truth
Inventory current tokens, consuming components, supported themes, platform conventions and version policy. Choose the project's existing source format if valid. For a new portable interchange use DTCG 2025.10, a stable community-group format, not a W3C Recommendation or guarantee of tool support. Review vendor import/export compatibility first.
Distinguish primitive values (palette/scale), semantic tokens (foreground, surface, border/intent) and optional component-level aliases only where component-specific behavior is real. Consumers use semantic roles; do not encode visual values in a role name such as primary-blue-700. Names should be stable, lowercase and conflict-free for every platform exporter.

## Design and build
1. Establish typed dimensions, colors, numbers, typography, elevation and motion; specify units and scaling policy. DTCG typed color/dimension objects differ from opaque CSS strings. Separate logical start/end from physical margins where writing direction matters. For native outputs derive platform values with explicit rounding/scale assumptions; don't replace sp or Dynamic Type with fixed pixels.
2. Define a semantic role inventory with required states. Group by concern, not by one-off screens. Record default fallbacks; never silently substitute an absent destructive role or publish raw defaults for sensitive state indications.
3. Resolve aliases via a directed dependency graph before emission. Reject missing targets, cycles, ambiguous token/group objects, incompatible types and projected-name collisions (case differences, punctuation flattening). Do not allow input data to become executable code or arbitrarily include external paths. Validate explicit themes using the resolver support actually available; a simple project theme map may be separate from DTCG exchange. Preserve meaning across themes.
4. Generate deterministic, sorted outputs for target platforms from canonical sources; compare generated fingerprints and golden fixtures. Keep source and generated directories separate. Don't modify generated files by hand. Pin formatter/mapper versions and record changes. Support alias resolution and platform-native units with tests.
5. For migration, audit current usages, maintain explicit compatibility aliases/deprecations, move one safe role/component at a time and compare resulting states/screens. Avoid breaking consumers while introducing a new naming scheme. Plan an exit for legacy aliases with a migration notice and evidence.

Illustrative DTCG 2025.10 pattern:
```json
{
  "primitive": {
    "space": {
      "$type": "dimension",
      "medium": { "$value": { "value": 16, "unit": "px" } }
    }
  },
  "layout": {
    "cardPadding": { "$type": "dimension", "$value": "{primitive.space.medium}" }
  }
}
```
This sample illustrates interchange, not project policy. A generated CSS value may be `--layout-card-padding: 16px;` or an appropriate relative conversion agreed with the project. Test its resolved behavior, not only JSON parsing.

## Review
Maker inventories and maps roles. Developer generates typed outputs and validates graph/theme/export stability. Senior weighs semantic/component layering and migration effects; reviewer uses bad alias, type, theme and collision fixtures and compares rendered state use; lead determines deprecation and compatibility policy.
Deliver token source, theme coverage matrix, alias graph/errors, versioned export artifact manifest and migration map. Hold on a missing critical role, unresolved alias/cycle, loss of meaning in a target platform or unreviewed breaking token removal. Syntax validation does not certify contrast or accessibility; those require runtime checks by appropriate skills.

## Sources
- [DTCG Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/) — interchange types, groups and aliases; test actual exporter capability.
- [CSS Color 4 candidate recommendation draft 2026-12-04](https://www.w3.org/TR/2026/CRD-css-color-4-20261204/) — CSS color representations; not proof of viewport support.
- [Material Design 3 color system](https://m3.material.io/styles/color/system/overview) — semantic roles as one design-system example.

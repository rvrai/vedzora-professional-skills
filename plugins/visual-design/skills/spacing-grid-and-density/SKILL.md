---
name: spacing-grid-and-density
description: "Design coherent UI spacing and grid systems for dashboards, mobile forms, editorial surfaces and component density; test content fit and semantic grouping."
---

# Spacing, grid and density

## Work from content structure
Identify task, groups, reading order, sticky regions, density need, device input and safe areas. Obtain actual container widths and representative content. Separate a grid's alignment rules from a component's padding and interactive hit area. Do not impose a redesign on unrelated existing sections.

## Decision rules
- Internal group spacing should normally be visibly smaller than separation between unrelated groups (proximity/common region). Similar element roles should align consistently; hierarchy can use a larger gap or weight, not arbitrary boxes.
- Start with a small scale (for example 4, 8, 12, 16, 24, 32, 48 CSS px). These are proposed local tokens, not a universal rule. Allow optical/icon alignment exceptions with a reason. Define inline/block gaps and safe-area insets separately.
- Use grid for correlated two-dimensional alignment; flex for distributing components on one main axis; normal flow for readable sequential content. Keep source order logical; visual reordering must not break keyboard or reading sequence.
- Prefer content-based breakpoints and intrinsic sizing. Don't assume device-model widths. Choose a column structure that maintains readable measure and realistic data-cell widths; avoid forced equal cards if content doesn't fit.
- Compact desktop modes are useful for repeat users comparing many records. Preserve necessary target size, contrast and feedback; density should reduce unnecessary space before shrinking critical text/controls. On touch prefer comfortable target regions. WCAG 2.2 success criterion 2.5.8 AA requires at least 24×24 CSS px or the specified alternatives/exceptions, including spacing; 44×44 is an enhanced AAA criterion (2.5.5), not a universal minimum derived from Fitts's Law. Fit targets to user and task.

Example for a card layout:
```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 17rem), 1fr));
  gap: var(--space-4, 1rem);
}
.card { min-width: 0; padding: var(--space-4, 1rem); overflow-wrap: anywhere; }
```
This pattern doesn't decide reading order, focus, minimum useful card content or the correct breakpoint; test all.

## Execute and review
1. Mark groups and alignments on representative screen(s), then choose columns, margins, gap tokens and alignment references. Specify inset(s) and max-width when reading measure requires them; sticky items must not obscure focused controls.
2. Set component density variants with explicit padding, label sizes, hit regions and spacing tokens. Group actions by intent and frequency. Document why any density or optical exceptions exist.
3. Build a layout stress matrix including exact viewport/container widths, long strings and data, empty/error/loading, increased text size, right-to-left direction where relevant, browser zoom, keyboard and touch. Evaluate at intermediate widths, not just screenshots of favorite breakpoints.
4. For applicable web content check WCAG 1.4.10 reflow at 320 CSS px wide or 256 CSS px tall in the relevant reading direction (with criterion-specific two-dimensional exceptions). Don't hide required data to pass a viewport check. For a legitimately two-dimensional table, place it in a labeled accessible scroll region if appropriate.
5. If overflow occurs, identify whether the semantic grouping, intrinsic size, min-width, fixed height or wrapping drives it; fix that root cause. Compare visual alignment to the user task, then capture chosen widths and actual measurements.

Maker: spacing roles, annotated grid and density alternatives. Developer: intrinsic layout and container measurements, no duplicated magic values. Senior: task-specific density/frequency decisions and reflow exceptions. Independent reviewer: inspect intermediate widths, focus order and tap regions. Lead: approve exceptions; defer unrelated layout rewrites.

Deliver token scale, responsive annotated grid/density matrix, measured widths/height/hit areas where available, relevant screenshots or NOT RUN, and prioritized defects. Hold on colliding controls, hidden focused content, loss of data, or misleading reordering.

## Sources
- [CSS Grid Layout Level 2](https://www.w3.org/TR/css-grid-2/) — content sizing and grid semantics; current implementation may vary.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — 1.4.10, 2.4.11, 2.5.5 and 2.5.8.
- [Apple HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout) — platform-specific safe areas, direction and adaptive layout.

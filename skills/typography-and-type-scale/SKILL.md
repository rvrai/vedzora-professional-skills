---
name: typography-and-type-scale
description: "Build or audit UI typography and type scales, including font selection, semantic hierarchy, script coverage, variable axes, text legibility, and locale expansion."
---

# Typography and type scale

## Identify reading conditions
Ask for the writing systems, target browser/device, content lengths, reading distance, density and accessibility settings. App labels, data tables and editorial reading require different roles. For an existing design, keep its useful typographic identity; fix measured problems first.
Inventory type roles: display, page title, section heading, body, label, helper, caption, code, numeric table. Use a small coherent set of roles; a mathematical scale is a starting hypothesis, not a requirement. Keep semantic heading and label markup independent of visual size.

## Select and tune
- Choose typefaces for glyph clarity at intended size, full language/script coverage, licensing, distinctive characters (I/l/1, O/0 where meaningful), numerals, and font fallback. Verify Devanagari or disjoining/combining marks, Arabic shaping, CJK script variants and emoji where applicable; do not simulate language support by testing English strings.
- Weight and size differ across families. Check variable font axes actually supported; use registered weight/width/optical-size axes intentionally, not guessed coordinates. Prefer optical sizing where verified. Letter spacing in complex scripts can break joining; never globally apply tracking without script-specific testing.
- Establish body size and line height with real content; no universal font size or measure. For Latin prose, 45–80 characters/line may be a useful exploration range, not a success criterion. Compact data labels can differ, but captions still must be readable. Prefer tabular numbers in numeric columns if supported and verify alignment.
- Use position, grouping, weight and semantic headings for hierarchy (visual hierarchy, recognition over recall, similarity). Do not make every title giant, everything bold, or distinguish critical roles through size alone. Avoid illegible all-caps or low-contrast gray.
- In web CSS use relative sizing where it respects user settings; fluid clamps should include appropriate relative components and be tested at zoom. On Apple platforms prefer platform text styles and Dynamic Type where applicable, not a copied web px scale.

Initial example, adjustable after review:
```css
:root { --type-body: 1rem; --type-label: .9375rem; }
body { font: 400 var(--type-body)/1.55 system-ui, sans-serif; }
h1 { font-size: clamp(1.5rem, 1.1rem + 2vw, 2.6rem); line-height: 1.2; }
.data-number { font-variant-numeric: tabular-nums; }
```

## Verify in context
1. Record each role's family, size range, line height, weight/axis, spacing, fallback, script coverage and applicable semantic role.
2. Render shortest/longest real-like strings, localized content, bidirectional presentation and invalid/errors. Compare fallback to loaded font; choose metric-compatible fallbacks where possible, avoid text invisibility, measure layout shift. Use licensed sources and record subset/format licenses; don't assume a font file is redistributable.
3. Check actual web text zoom to 200% without loss of content/function (WCAG 1.4.4) and 320 CSS-pixel layout reflow where applicable (1.4.10). Test user overrides for 1.4.12 (line height 1.5x, paragraph spacing 2x font size, letter spacing 0.12x, word spacing 0.16x) without loss; these are resilience overrides, not mandated default spacing. Respect script exceptions in the criterion. Verify contrast against actual surfaces.
4. Test platform scaling, high-contrast settings and keyboard focus. Check glyph clipping, wrapping, long labels, error messages, table alignment, directionality and reading order. A screenshot alone doesn't establish zoom, focus, font license, or semantic headings.
5. Retune role tokens or layout rather than disabling zoom, letter scaling, or truncating required text.

## Review contract
Maker provides type specimen with language/length/role matrix; developer demonstrates semantic structure and fallback behavior; senior resolves reading/density/brand tradeoffs; independent reviewer tests text overrides and actual resize. Lead decides approved fallback/license scope. Deliver role tokens, actual captures where available, evidence for missed or unsupported scripts, and targeted fixes. Fail if an important string is clipped/lost at required settings or font rights aren't known.

## Sources and scope
- [OpenType 1.9.1 design-variation axis registry](https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg) — font axis semantics and interpolation limits.
- [CSS Fonts Level 4, W3C Working Draft 2026-11-12](https://www.w3.org/TR/2026/WD-css-fonts-4-20261112/) — CSS font and optical-size semantics; check implementation support.
- [WCAG 2.2 (2023 Recommendation)](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — 1.4.4, 1.4.10, 1.4.12.
- [Apple HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography) — guidance for Apple-platform scaling, not a web typography rule.

## Implementation references

- [Advanced type treatments](references/advanced-type-treatments.md) — use when this particular pattern matches the task.

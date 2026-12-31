---
name: responsive-layout
description: "Use when layouts must adapt to screen sizes, zoom, localization, dynamic content or input modes rather than fixed desktop dimensions."
---

# Responsive Layout

## Purpose and inputs
Choose breakpoints from content needs. Preserve order, readability and usable controls through layout changes.

## Execution
1. Identify smallest supported viewport and real content extremes: long labels, translated strings, lists, errors and empty/loading cases.
2. Set container constraints and flexible geometry; let content wrap; reserve fixed dimensions only for explicit invariants.
3. Design priority order in narrow layouts; use keyboard/semantic reading order consistent with visual order.
4. Test 320 CSS px reflow, typical device widths, landscape, browser zoom and text expansion; handle truly two-dimensional content separately.
5. Inspect clipping, overlap, unreachable controls, sticky panels, table scrolling and safe areas using actual rendered screenshots plus keyboard checks.
6. Record visual deviations, distinguish intentional responsive changes, and retest the same matrix after implementation.

## Responsibilities
- Junior: run viewport and long-content matrix.
- Mid: implement fluid layout and component constraints.
- Senior: resolve data-heavy grids, localization and cross-platform order.
- Lead: approve supported device matrix and performance/accessibility targets.
- Reviewer: reproduce worst-width and zoom failures independently.

## Standards and limits
WCAG 2.2 criterion 1.4.10 https://www.w3.org/TR/WCAG22/#reflow (320 CSS px width, exceptions for essential two-dimensional layouts). CSS flexible box layout specification https://www.w3.org/TR/css-flexbox-1/; CSS Grid https://www.w3.org/TR/css-grid-1/ are technical specs, not device breakpoint mandates.
Read [UX foundations](references/ux-foundations.md) for applicable principles and limits.

## Example
Synthetic booking form: two columns become one as content no longer fits; the save button stays in logical order; a long branch label wraps instead of hiding; at high zoom the user can still submit.

## Failure cases
A horizontal scrollbar wraps the entire page because a decorative card has a 900px minimum; an exception for a data table does not justify horizontal scrolling of navigation and form fields.

## Review and completion gate
Viewport and content matrix with screenshots; no unjustified content loss or overlap; keyboard order/zoom verified; exceptions localized and documented.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

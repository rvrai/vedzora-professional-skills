---
name: ui-system-design
description: "Use when creating or evolving a component library, design tokens, reusable screen patterns, or visual hierarchy across multiple screens."
---

# Ui System Design

## Purpose and inputs
Create a coherent interaction system, not just a palette. Inputs: supported platforms, user tasks, existing components and brand constraints.

## Execution
1. Inventory current components and usage variants; trace which states users encounter.
2. Define semantic tokens (surface, text, border, intent, focus) with light/dark/high-contrast mappings; separate primitive values from roles.
3. Specify component contracts: anatomy, content limits, state transitions, accessibility semantics, behavior and platform exceptions.
4. Prototype representative task flows at normal and constrained sizes; use familiar interaction patterns and distinguish critical content without relying on hue.
5. Compare components with actual client requirements, remove duplicate variants that carry no behavioral difference, and version breaking API changes.
6. Document migration, owners, usage and misuse; verify actual implementation through keyboard and responsive fixtures.

## Responsibilities
- Junior: inventory states and implement supplied tokens.
- Mid: design component variants and compose realistic task flows.
- Senior: resolve cross-platform and accessibility tradeoffs; plan token migrations.
- Lead: own governance, versioning and deprecation with adoption checks.
- Reviewer: independently compare states, theme contrast and documented contract.

## Standards and limits
WCAG 2.2: 1.4.1, 1.4.3, 1.4.11, 2.4.7; https://www.w3.org/TR/WCAG22/ (web accessibility normative criteria; platform applicability varies). Nielsen's 1994 practical heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/ (guidance, not conformance).
Read [UX foundations](references/ux-foundations.md) for applicable principles and limits.

## Example
A synthetic inventory dashboard uses warning text plus icon and border, semantic token status.warning, and a read-only permission state with an explanation. In dark theme the same card preserves semantic role and contrast.

## Failure cases
A visual-only token spreadsheet with no focus/error/loading/disabled state is incomplete; changing warning hue to green without changing intent must fail design review.

## Review and completion gate
Inventory and token map; rendered positive/negative states at two themes; semantic component contract; migration/deprecation notes; accessible, responsive results or explicit Not Run.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

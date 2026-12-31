---
name: design-to-code
description: "Use when implementing an approved visual or interaction design in an existing UI codebase; translate a mockup or spec into maintainable accessible behavior."
---

# Design To Code

## Purpose and inputs
Fidelity means task behavior and component integration, not copying pixels or third-party assets without permission.

## Execution
1. Read approved requirements, inspect existing component library, routing, platform and data contracts. Confirm design ownership and asset permissions.
2. Translate anatomy, semantic tokens, constraints, type, sizing and interaction states into a component plan; list unavailable or ambiguous inputs.
3. Reuse native controls and existing components; map layout to adaptive constraints and separate business state from decoration.
4. Implement empty/loading/error/disabled/permission states alongside success; wire real authorized data paths or identify fixtures as synthetic.
5. Compare rendered screens at matched viewport/content/theme against approved source. Review keyboard, focus, semantics, reflow and dynamic text.
6. Add appropriate component/interaction regression tests, attach screenshots and list deviations/independent approval needs.

## Responsibilities
- Junior: implement one component from approved contract and run basic checks.
- Mid: connect state, data and responsive composition.
- Senior: resolve architecture/fidelity/accessibility tradeoffs, isolate reusable components.
- Lead: own integration scope and design signoff.
- Reviewer: verify real rendered task and documented differences, not a static imitation.

## Standards and limits
WCAG 2.2 https://www.w3.org/TR/WCAG22/ 1.4.10, 2.1.1, 4.1.2. HTML Living Standard https://html.spec.whatwg.org/ (living; verify applicable semantics at implementation).
Read [UX foundations](references/ux-foundations.md) for applicable principles and limits.

## Example
For a synthetic branch selector, retain the design's spacing, replace drawn dropdown with native/accessible select, connect loading and permission states, screenshot at 360/1280 widths with actual fixtures.

## Failure cases
Mock API with hardcoded success hides real error path; visual comparison alone cannot certify behavior. Do not reproduce logos or paid design assets from reference sites without rights.

## Review and completion gate
Component plan and completed files; screenshots at matching input conditions; actual interaction tests and accessibility evidence; deviations and unknowns reported.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

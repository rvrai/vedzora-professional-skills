---
name: accessible-interaction
description: "Use when implementing or auditing accessible web navigation, interactive controls, dialogs, forms, keyboard access, focus, contrast or assistive technology behavior."
---

# Accessible Interaction

## Purpose and inputs
Scope the actual user journeys, supported device and target conformance before measuring. Automated scans alone do not establish WCAG conformance.

## Execution
1. Inventory meaningful actions, form fields, headings, landmarks, dialogs and feedback.
2. Prefer native semantics; check meaningful names, roles and states, visible label/name consistency and error association.
3. Walk the task with keyboard only; verify logical traversal, visible unobscured focus, activation, escape behavior and restoration from modal.
4. Measure text/non-text contrast, reflow, zoom and pointer target size with criterion-specific exceptions.
5. Test a representative screen reader and relevant input modality; verify dynamic announcements, validation and reduced motion where applicable.
6. Fix user-blocking failures before cosmetic improvements; record criterion, steps, environment, evidence and retest.

## Responsibilities
- Junior: capture keyboard, contrast and naming evidence.
- Mid: implement semantic widgets and error behavior.
- Senior: validate composite components and assistive technology across routes.
- Lead: define actual conformance scope, owners and exceptions without waiving requirements.
- Reviewer: independently execute representative journeys; mark untested technology explicitly.

## Standards and limits
WCAG 2.2 https://www.w3.org/TR/WCAG22/ criteria 1.4.3, 1.4.10, 2.1.1, 2.4.7, 2.4.11, 2.5.8, 3.3.2, 4.1.2. WAI-ARIA APG https://www.w3.org/WAI/ARIA/apg/ is informative design guidance. AA 2.5.8 minimum 24 CSS px with listed exceptions; 44 CSS px is enhanced AAA 2.5.5, not all controls' universal requirement.
Read [UX foundations](references/ux-foundations.md) for applicable principles and limits.

## Example
Synthetic preferences dialog: keyboard opens via named button, focus enters dialog, Tab remains in modal, Escape closes, focus returns; a screen reader identifies the title and save error.

## Failure cases
Focus silently lands behind a modal; visual screenshot looks correct but keyboard task fails. A 20px icon may need a larger hit area or a documented criterion-specific exception; do not assume it passes.

## Review and completion gate
Criterion-by-criterion observable results, device/browser/AT details, critical flow manual test, retest after fixes; unresolved blocker or missing conformance evidence prevents pass.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

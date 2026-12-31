---
name: browser-accessibility-regression
description: "Use when preventing accessibility regressions in actual browser flows after changes, with automated and manual checks; not replacing broad accessibility design review."
---

# Browser Accessibility Regression

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Identify changed routes/components, baseline accessibility target and supported browser/AT, keyboard/pointer scenarios and synthetic accounts.
2. Write repeatable browser checks for semantic accessible names, roles/states, keyboard focus/order, visible feedback and modal closure. Select representative automatic rules with applicable WCAG version.
3. Compare effective rendered state before/after using same viewport, content and conditions. Add narrow, zoom and long-text scenarios where change affects layout.
4. Include negative control: intentionally omitted label or focus regression in local fixture must fail the corresponding assertion. Do not change real production UI to induce defect.
5. Run automated scanner and manual keyboard, representative screen reader and interaction checks when available. Automated scan alone is not WCAG conformance; document unsupported/untested paths.
6. Fix observed regression and rerun same matrix, retain sanitized evidence and exact build; release only if required criteria satisfied or approved exception documented.

## Responsibilities
- Junior: create keyboard/semantic assertions and evidence.
- Mid: automate regression fixtures and responsive matrix.
- Senior: evaluate AT support and false positives/negatives.
- Lead: define critical accessibility gates.
- Reviewer: independently reproduce keyboard and actual task outcomes.

## Standards and limits
WCAG 2.2 https://www.w3.org/TR/WCAG22/ 2.1.1, 2.4.7, 2.4.11, 4.1.2, 4.1.3; Playwright accessibility guides https://playwright.dev/docs/accessibility-testing (tool version-specific).
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic modal opens via named button, focus enters, Escape closes and focus returns. Missing accessible name in disposable fixture fails test; verify visible focus manually.

## Failure cases
Screenshot passes while keyboard focus behind overlay; scanner green with no manual check; broad suppression hides true failures.

## Review and completion gate
Exact browser/version and criteria matrix, baseline/retest, positive and local negative evidence, manual/automated limitations.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

---
name: document-accessibility-audit
description: "Use when checking accessibility of documents, PDF exports, spreadsheets or presentation files rather than interactive web UI."
---

# Document Accessibility Audit

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Identify output format, audience and accessibility target; obtain editable source when possible. Do not claim compliance from visuals alone.
2. Inspect semantic heading order, lists, table headers, language, descriptive links and meaningful image alternatives. Decorative objects marked appropriately.
3. Evaluate text readability and contrast; in slides check logical reading order and avoid color-only or animation-only meaning. In sheets test keyboard navigation and meaningful tab naming.
4. For PDF inspect tag structure, reading order, text extraction, labels and form fields where applicable; check scanned pages for OCR quality and actual assistive access.
5. Run relevant accessibility checker and manual keyboard/screen reader walkthrough of representative tasks. Record tool/app versions, limitations and actual failures.
6. Correct source, re-export and repeat; check that fixes survive export. State what was not evaluated; no blanket conformance absent full scoped evidence.

## Responsibilities
- Junior: run checker and inspect labels/tables.
- Mid: correct semantic styles and reading order.
- Senior: verify export tagging and assistive-tech paths.
- Lead: set format-specific target and remediation priority.
- Reviewer: independently open final artifact and test key tasks.

## Standards and limits
W3C WCAG2ICT https://www.w3.org/TR/wcag2ict-22/ (informative mapping to non-web tech; verify version); Microsoft official checker https://support.microsoft.com/en-us/accessibility/office-accessibility/rules-for-the-accessibility-checker ; PDF/UA standard differs from WCAG and requires applicable test basis.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Synthetic report includes accessible table headers and descriptive chart alt text; PDF tag order follows heading then table, and chart data is available as text.

## Failure cases
Visually readable scanned PDF has no text/structure; slide reading order starts with footer; checker green but manual task fails.

## Review and completion gate
Actual artifact manual and automated findings, repaired file/export retest, stated target and limits.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

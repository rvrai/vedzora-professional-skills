---
name: document-conversion-fidelity
description: "Use when converting existing approved documents between editable office formats, PDF, HTML or images while preserving content/layout and validating export; not authoring new documents."
---

# Document Conversion Fidelity

## Purpose and inputs
Inputs: source copy, required destination format, fidelity priority, accessibility/metadata restrictions and allowed conversion environment.

## Execution
1. Inspect native document features (fonts, pages, tables, sections, charts, formulas, comments, embedded media) and target format capabilities. Explain unavoidable loss before conversion.
2. Choose local trusted conversion path with installed tools; preserve original and versioned output. Do not execute macros, external links, remote embedded assets or unknown converter scripts.
3. Convert using explicit page size/scale/fonts/locale and permitted features; if converting spreadsheet, decide whether formulas or displayed values survive; preserve semantics where required.
4. Open/render destination and compare page count, text/number content, table cells, links, images, accessibility markers and metadata policy against source. Use samples for large files and state untested scope.
5. Fix critical layout/text defects in a separate copy, rerun checks and deliver correct format with limitations; sharing is separate authority.

## Responsibilities and review

Junior: inventory source pages, fonts, tables and format requirements. Mid: perform isolated conversion and compare values/render. Senior: resolve incompatible formula/layout/accessibility and hidden-content tradeoffs. Lead: approve acceptable loss and audience. Reviewer: reopen actual output and independently compare representative content and scope.

## Example
Spreadsheet to PDF retains displayed numeric values and page headings; it is not an editable formula-preserving file.

## Acceptance and failure cases
Expected text and visible tables match; missing font clips content => fail; macros not executed and original remains unchanged.

## Official references and constraints
https://ecma-international.org/publications-and-standards/standards/ecma-376/
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

### Reference scope clarification
Actual format-specific conversion filter documentation, e.g. https://help.libreoffice.org/latest/en-US/text/shared/guide/convertfilters.html (installed version matters). ECMA-376 specifies OOXML, not conversion fidelity. A same-format save/reopen fixture is not a PDF/office cross-format test.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

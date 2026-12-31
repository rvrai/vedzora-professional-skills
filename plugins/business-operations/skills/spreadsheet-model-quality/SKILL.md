---
name: spreadsheet-model-quality
description: "Use when building or auditing spreadsheets with formulas, validation, summaries, reconciliation between sheets or model handoff."
---

# Spreadsheet Model Quality

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Establish purpose, source tables, unique keys, units, types, date/currency conventions and required totals. Preserve original data separately from transforms.
2. Create clean rectangular input tables, descriptive sheets and distinct calculation/output layers. Define validation and missing-value behavior.
3. Use formulas/references suited to target app; avoid silent hardcoded dependencies, accidental relative references and unexplained hardcoded coefficients.
4. Reconcile counts and totals against source; spot-check formulas across first/middle/last rows; test blanks, duplicate keys, negative values, inserted rows and boundary dates.
5. Check hidden sheets/rows, external links, errors, permissions and sharing; never expose private records or run unknown spreadsheet macros.
6. Reopen actual file in intended app if possible, verify recalculation and export; if cached results or app compatibility unverified, label them.

## Responsibilities
- Junior: inspect input types, keys and formulas.
- Mid: build formula model and reconciliation checks.
- Senior: assess scalable calculations, external dependencies and inconsistent sources.
- Lead: define authoritative data and signoff.
- Reviewer: independently recompute sample totals and edge cases.

## Standards and limits
OASIS OpenDocument 1.3 https://www.oasis-open.org/standards/ (format source); ECMA-376 https://ecma-international.org/publications-and-standards/standards/ecma-376/ (OOXML format); verify exact app formula docs.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Synthetic monthly sales sheet joins order IDs with items, flags unmatched ID, compares totals and adjusts when a new row is inserted.

## Failure cases
VLOOKUP silently selects first duplicate; cached summary looks correct but recalculates incorrectly; hidden private sheet exposed.

## Review and completion gate
Input schema, explicit key rules, formulas verified in target or marked Not Run, independent recomputation and reconciliation.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

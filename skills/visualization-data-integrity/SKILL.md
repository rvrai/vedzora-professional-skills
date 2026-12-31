---
name: visualization-data-integrity
description: "Use when checking the data behind charts or interactive reports: selection, aggregation, missingness, scales, tooltips, filters and accessible tabular equivalence."
---

# Visualization Data Integrity

## Purpose and inputs
Inputs: chart question, source metric contract, transformation/query, axes/units, filter state and accessible data representation. This skill validates numbers rather than styling the chart.

## Execution
1. Match chart mark/series to metric, source grain and unit. Explicitly label periods, denominators and exclusions; distinguish missing buckets from real zero.
2. Recompute a small source fixture independently; compare displayed marks, tooltip and accessible table to same data. Verify filters/sorts and totals use consistent scope.
3. Check bins, rounding, axis domains, truncated baselines and log-scale invalid values; avoid graphical precision beyond source. Explicitly state unavailable/error states.
4. Test duplicate joins, timezone edges, missing series, empty filters, negative values and changes during asynchronous loads; do not show stale values as current.
5. Record source snapshot, transformed fixture, screenshot/table, observed values and uncertainty; have reviewer compare chart and data independently.

## Responsibilities and review
Data analyst owns metric, frontend engineer owns rendering state, senior reviewer validates source-to-mark correctness rather than aesthetic preference.

## Example
A weekly count omits Wednesday data; chart shows a gap, not a zero or interpolation, and table/tooltips agree.

## Failure cases
Positive: every known-answer mark and tooltip match; negative: missing bucket remains missing; stale filter response cannot overwrite current chart.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.w3.org/TR/WCAG22/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

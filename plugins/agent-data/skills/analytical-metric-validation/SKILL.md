---
name: analytical-metric-validation
description: "Use when auditing SQL analytics, KPI definitions, cohort comparisons, weighted aggregates, denominator consistency and dashboard correctness."
---

# Analytical Metric Validation

## Purpose and inputs
Inputs: business question, source grain, time window/timezone, cohort definitions, dimensions, exclusions and metric equation.

## Execution
1. Convert KPI to explicit numerator, denominator and aggregation grain. Define null/zero, inclusion boundaries, currency/units and version; name owner.
2. Inspect joins for cardinality amplification and compare unique keys before/after. Use preaggregation or correctly defined distinct semantics when grain differs.
3. Recalculate from small known-answer fixture and reconcile with source counts. Use weighted rates where denominators differ; distinguish period/cohort definitions.
4. Test zero denominator, empty data, boundary timezone, duplicates, late-arriving and missing values. Validate precision and avoid unsupported causal claims.
5. Document query/version, sample, known limitations and compare dashboard numbers against independent computation.

## Responsibilities and review
Analyst implements and explains; senior challenges definition and joins; independent reviewer reproduces results from fixture.

## Example
Two rows show 1/2 and 9/10; aggregate ratio 10/12 = 83.3%, not plain average 70%. A duplicate join must not add new conversions.

## Failure cases
Positive: aggregate exact known answer; negative: zero denominator returns unavailable; one-to-many join amplifies rows -> fail reconciliation.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.postgresql.org/docs/current/tutorial-agg.html

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

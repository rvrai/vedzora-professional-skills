---
name: data-quality-contract
description: "Use when specifying and validating dataset schema, uniqueness, null semantics, completeness, freshness, range and referential integrity before consumption."
---

# Data Quality Contract

## Purpose and inputs
Inputs: source owner, data dictionary, expected grain, change policy, SLA and downstream use. Define failure behavior before quality percentages.

## Execution
1. Specify dataset grain, keys, field types, units, missing-vs-zero meaning, allowed values, freshness, duplicates and parent references.
2. Profile synthetic and authorized data at field/partition levels; distinguish hard contract failures from monitored anomalies. Establish explicit thresholds with owner.
3. Validate schema and semantics in ingestion/staging before publishing. Quarantine failed partitions with redacted diagnostics; never silently convert missing values or discard rows.
4. Check backward compatibility and monitor drift across batches. Reconcile accepted, rejected and expected record counts; test empty, null, duplicated and delayed cases.
5. Publish dataset version, quality report, restrictions and known missingness; use consumer-facing status if incomplete.

## Responsibilities and review
Data steward owns field semantics; senior approves thresholds and quarantine policy; reviewer reproduces quality report from immutable sample.

## Example
Sample booking table is one row per booking ID: duplicate IDs and negative counts fail, while a legitimately missing cancellation timestamp remains null.

## Failure cases
Positive: valid rows reconciled; negative: conflicting duplicate ID -> quarantine; missing measurement remains unknown rather than zero.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.w3.org/TR/prov-overview/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

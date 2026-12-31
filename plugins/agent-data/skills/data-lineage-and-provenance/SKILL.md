---
name: data-lineage-and-provenance
description: "Use when tracing data origin, transformations, ownership, versions and derived outputs for audit, incident diagnosis or reproducible analysis."
---

# Data Lineage And Provenance

## Purpose and inputs
Inputs: dataset IDs, processing activities, transformation versions, schema and ownership, access constraints and time window.

## Execution
1. Record each source entity's stable ID, version/digest, effective time and permitted use; identify transformation activity and responsible owner/service.
2. Link outputs to input snapshots/partitions, code/config version and transformation/run ID; record missing predecessors explicitly.
3. Keep lineage records separate from raw sensitive data, enforce access, protect integrity and document retention/deletion impact.
4. For audit queries trace both backward to origins and forward to affected products. Validate joins/references and detect orphan/cyclic claims when impossible under policy.
5. Reproduce a derived synthetic number from its pinned input and transformation; compare with stored result and explain mismatch.

## Responsibilities and review
Data owner authorizes collection; senior defines identifiers and versioning; auditor independently verifies trace and cross-scope restrictions.

## Example
A daily synthetic count records exact input partition digest, transform version, output ID and run timestamp, enabling audited backfill.

## Failure cases
Positive: output traces to exact dataset and code; negative: input digest mismatch or missing lineage -> label unverified; cross-tenant lineage query denied.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.w3.org/TR/prov-overview/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

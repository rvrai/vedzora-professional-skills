---
name: data-pipeline-idempotency
description: "Use when designing batch/stream data pipelines, ETL/ELT retries, backfills, partial failure recovery and atomic data publication."
---

# Data Pipeline Idempotency

## Purpose and inputs
Inputs: source offset/watermark, output grain and key, transform version, late-event policy, schedule and target state.

## Execution
1. Define stable event/batch identities and source-of-truth offset. Separate extraction, transform, validation, staging and publication; avoid partially visible output.
2. Choose deterministic transform and upsert/overwrite-partition policy; late arrivals follow documented windows and duplicates collapse only on correct business identity.
3. Commit checkpoint only when output publication and validation succeed; recover on timeout by checking actual output before retry. Preserve source and lineage for backfills.
4. Test duplicate delivery, crash before/after commit, late/out-of-order data, schema change, and backfill coexistence using synthetic batches.
5. Monitor backlog, error/quarantine, freshness and reconciliation; record replay procedure and rollback of corrupt output.

## Responsibilities and review
Senior data engineer owns atomicity and replay semantics; SRE checks recovery and alerting; reviewer verifies crash-boundary tests.

## Example
Import three synthetic events with stable IDs. Crash after writing but before checkpoint; replay yields three output rows, not six.

## Failure cases
Positive: duplicated batch is idempotent; negative: malformed event quarantined without corrupt publish; checkpoint not moved on partial write.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

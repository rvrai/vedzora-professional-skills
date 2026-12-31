---
name: data-orchestration-dag-scheduling
description: "Use when designing scheduled data DAG dependencies, data intervals, backfills, catch-up, late inputs and failure recovery; not generic recurring assistant automation or ETL idempotency."
---

# Data Orchestration Dag Scheduling

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Identify source availability, DAG task dependencies, data interval/timezone, freshness requirements and actual scheduler semantics. Distinguish scheduled run time from covered data window.
2. Draw acyclic dependency graph with task contracts, inputs/outputs, retry boundaries and failure propagation. Explicitly define skip/no-data versus failed status.
3. Design overlap/catch-up/backfill and late-input policy, deterministic interval parameters, concurrency/resource limits and owner; prevent duplicated or out-of-order publication.
4. Plan testing of scheduler graph parsing, timezone boundaries, missing/late sources, failed dependency, retries and backfill overlap using local synthetic scenarios. Actual orchestrator not installed solely for validation unless authorized.
5. Observe freshness, per-task state and lineage evidence; stop uncontrolled retries or external paid compute. Provide safe recovery plan and scope-limited backfill approval.
6. Document DAG/version, scheduling matrix, state transitions and operational owner, with deployed runtime test distinct from design.

## Responsibilities
- Junior: map tasks and data windows.
- Mid: configure dependency and failure scenarios.
- Senior: analyze backfill/concurrency/time semantics and cost.
- Lead: own freshness and recovery policy.
- Reviewer: independently validate graph and late/failure path evidence.

## Standards and limits
Apache Airflow DAGs https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html and Dag Runs https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html (version-specific).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic daily report for Jan 2 covers Jan 1 source window; missing input holds publication, retry after arrival; backfill same interval must not duplicate output. Scheduler not assumed deployed.

## Failure cases
Use wall clock current date during backfill, downstream runs despite failed upstream, unlimited automatic catch-up triggers unexpected compute.

### Reference scope clarification
Route atomic publication, checkpoint and replay semantics to data-pipeline-idempotency; this skill owns scheduler interval, dependency and catch-up admission evidence.

## Review and completion gate
DAG/window matrix, dependency and failure/catch-up tests, freshness/owner/limits, actual runtime status or Not Run.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

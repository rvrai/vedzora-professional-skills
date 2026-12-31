---
name: data-transformation-contract-testing
description: "Use when verifying SQL/dbt/ETL transformations from source tables to derived datasets, including model logic, joins and incremental parity; not generic dataset quality checks or pipeline retry design."
---

# Data Transformation Contract Testing

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Identify model purpose, inputs, output grain/key, transformation rules, source cutoffs and authoritative expected results. Capture actual model/dependency versions.
2. Define transformation-specific tests for filter, join, mapping, aggregation, null semantics, deduplication, time zone and late-arrival behavior. Use known synthetic input rows and independent expected output, not copied production data.
3. Run actual transformation on isolated engine or test schema; assert exact row keys/values and expected metrics, not just non-null constraints. Test invalid assumptions and input edge cases.
4. Compare full rebuild and incremental outputs on same logical data, investigate differences and explicit policy for late/change/deleted records; route orchestration to separate workflow.
5. Verify downstream model compatibility, lineage and source reconciliation; record unrun dependencies or version differences.
6. Deliver model test receipt, fixture/expected outputs and negative controls; no production rebuild or external compute without authorized scope.

## Responsibilities
- Junior: construct synthetic inputs and expected rows.
- Mid: implement transformation assertions and incremental parity.
- Senior: assess time/join/version semantics and late-data policy.
- Lead: own model contract and refresh scope.
- Reviewer: independently recalculate outputs and inspect actual query execution.

## Standards and limits
dbt data tests https://docs.getdbt.com/docs/build/data-tests and unit tests https://docs.getdbt.com/docs/build/unit-tests (project version-specific); actual SQL engine documentation governs operations.
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic order model filters cancelled orders and joins unique customer keys, total 30 for accepted orders. Duplicate dimension creates doubled total; test exact rows and sum, not just schema null check.

## Failure cases
Test only output columns; expected output calculated with same mistaken logic; incremental misses late-arriving changed order.

## Review and completion gate
Versioned model/input/expected fixture, actual transform results, join/filter/late/incremental negative cases and source reconciliation.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

An optional dependency-free synthetic demonstration is in the source repository at `tooling/examples/data-transformation-contract-testing.py`. After reviewing the code, run it explicitly only on authorized synthetic fixtures. Skill packages never contain executable code or automatic hooks; the demo is scoped local evidence, not provider behavior or agent evaluation.

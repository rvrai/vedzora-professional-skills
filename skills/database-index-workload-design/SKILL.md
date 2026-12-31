---
name: database-index-workload-design
description: "Use when selecting and reviewing a database index portfolio from workload/query patterns, read/write tradeoffs and uniqueness needs; not diagnosing one PostgreSQL query plan."
---

# Database Index Workload Design

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Inventory representative query filters, sort/order, joins, cardinality/selectivity, write frequency and target constraints; use sanitized observations or simulated workload.
2. Identify essential primary/unique constraints versus performance-only indexes. Design candidate indexes by actual predicate/order and engine semantics; consider composite ordering, covering/partial index where supported.
3. Evaluate redundancy, write amplification, storage, maintenance and lock/build costs. Avoid indexing every column or assuming new index always helps.
4. Compare isolated synthetic workload and execution plan before/after with consistent data shape, warm/cold and read/write mix; record limitations. Verify index use and equality of query results.
5. Plan deployment and rollback with online build/monitoring constraints for actual engine, route physical change through approved migration owner; no live index create/drop.
6. Deliver workload-to-index matrix, measured evidence, cost/tradeoffs and post-change verification criteria.

## Responsibilities
- Junior: gather query/access patterns.
- Mid: propose index portfolio and test fixture.
- Senior: evaluate engine-specific order, write/storage tradeoffs and deployment.
- Lead: own workload targets and rollout approval.
- Reviewer: independently compare plans/results and duplicate indexes.

## Standards and limits
PostgreSQL indexes https://www.postgresql.org/docs/current/indexes.html ; SQLite query planner https://www.sqlite.org/queryplanner.html ; MongoDB indexes https://www.mongodb.com/docs/manual/indexes/ (engine-specific).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic orders filter by tenant and status sorted by date; compare `(tenant_id,status,created_at)` with separate indexes in local test. Preserve returned rows and measure write overhead before recommending.

## Failure cases
Create redundant index for every field, ignore tenant predicate, drop unique enforcement for speed, claim production latency from tiny sample.

### Reference scope clarification
Route investigation of one PostgreSQL plan to postgres-query-plan-analysis and application search/retrieval index lifecycle to their respective cards; this skill owns the physical DB index portfolio.

## Review and completion gate
Representative workload/query map, index rationale and local measurement/result parity, write/storage risks, approved rollout status.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

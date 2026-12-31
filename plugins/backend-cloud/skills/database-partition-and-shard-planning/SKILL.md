---
name: database-partition-and-shard-planning
description: "Use when considering database partitioning, sharding or distributed data placement for scale, locality, lifecycle and tenant isolation; not general cloud scaling."
---

# Database Partition And Shard Planning

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Establish measured size/growth, query patterns, write hotspots, retention, regional requirements and actual engine capability. Compare single-node/index optimization or partitioning before distributed sharding.
2. Choose candidate partition/shard keys by distribution, query locality, routing and operational boundaries. Analyze skew, hot tenants and cross-partition joins/transactions.
3. Map uniqueness/foreign-key constraints, global ID strategy and data ownership across partitions; distinguish physical partition from security isolation.
4. Plan partition maintenance, rebalancing, migration/dual writes and recovery with versioned metadata. Ensure retention/archive policy doesn't silently delete data; stop irreversible actions pending approval.
5. Validate with synthetic distribution and representative query/cross-tenant scenarios, including skew and routing mismatch; test engine actual planning where available or label model-only.
6. Record decision alternatives, measured/model assumptions, operational dependencies and rollback feasibility. No cloud or database provisioning.

## Responsibilities
- Junior: inventory growth and key distributions.
- Mid: model routing/partition strategy and examples.
- Senior: assess transactions, skew and operational costs.
- Lead: approve scale need and migration risks.
- Reviewer: challenge hot-key and cross-partition failure cases.

## Standards and limits
PostgreSQL partitioning https://www.postgresql.org/docs/current/ddl-partitioning.html ; MongoDB sharding https://www.mongodb.com/docs/manual/sharding/ (distinct mechanisms; verify engine version).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic monthly event table favors date partitions for time range and approved retention; tenant still enforced independently. Large tenant creates hot shard under tenant-only hash proposal; investigate rather than assume even distribution.

## Failure cases
Partition by tenant and assume access control; choose monotonic key with unmanageable hotspot; drop old partition before retention approval.

## Review and completion gate
Scale/access evidence, key/distribution comparison, synthetic skew/routing test, constraints/retention and migration risks, no actual deployment.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

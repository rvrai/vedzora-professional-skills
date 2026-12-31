---
name: warehouse-dimensional-modeling
description: "Use when designing analytics warehouse facts, dimensions, grain, conformed keys and history for trustworthy business reporting; not product metric definitions or operational schema."
---

# Warehouse Dimensional Modeling

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Define business questions, data sources, event grain and time semantics. Distinguish transactional authoritative facts from derived analytical tables and approved privacy scope.
2. Choose fact grain (one row per event/line/snapshot) with explicit additive/semi-additive/nonadditive measures. Map dimensions, surrogate/natural keys and unknown members.
3. Model slowly changing dimension history where required, effective date ranges and late-arriving facts; define join logic and avoid duplication of totals.
4. Set lineage, refresh/freshness and source reconciliation; document missing dimensions/late data and versioning. Avoid treating aggregate schema as exact operational state.
5. Validate synthetic known orders/customers/dates, duplicate joins, dimension history, null/unknown and aggregate reconciliation. Compare output to independent source totals.
6. Deliver grain diagram, model contract and sample query, metric limitations and open privacy/source owner issues; no warehouse deployment.

## Responsibilities
- Junior: map source columns and fact grain.
- Mid: design dimensions/history and reconciliation.
- Senior: resolve additivity, late arrivals and complex joins.
- Lead: own analytical definition and data stewardship.
- Reviewer: verify grain, join cardinality and totals independently.

## Standards and limits
Microsoft Fabric dimensional modeling guide https://learn.microsoft.com/en-us/fabric/data-warehouse/dimensional-modeling-overview (vendor practitioner guidance); dbt official semantic basic concepts https://docs.getdbt.com/docs/build/semantic-models (when used, verify installed version).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic order fact at order-line grain joins one effective customer segment row per line event time; two lines total 30 after join, not 60 due to duplicate dimension versions.

## Failure cases
Fact grain mixes order and lines, dimension join duplicates amounts, current segment applied historically without declared rule.

## Review and completion gate
Grain and measure/dimension map, history/join and late data policy, synthetic totals and negative duplication evidence, explicit scope.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

---
name: postgres-query-plan-analysis
description: "Investigate PostgreSQL slow queries using explain plans, index trade-offs and measured workload context."
---

# postgres query plan analysis

## Workflow
1. Collect exact normalized query, bound parameters, schema and deployed version; establish workload-specific latency and representative distributions.
2. Use EXPLAIN read-only estimate first; EXPLAIN ANALYZE actually executes query, so restrict to safe authorized non-production or appropriate read cases and avoid mutation.
3. Compare estimated vs actual cardinality, scans, joins, sorts, buffers; consider statistics, selectivity, predicates and existing indexes.
4. Test candidate index/query with same result set, workload and measurement method; weigh write/storage costs and explain plan instability.
5. Avoid indexing every column or forcing one plan without evidence.

## Decision rules
| Condition | Decision |
|---|---|
| Estimate inaccurate | Review statistics/data skew |
| Selective repeated predicate | Assess supporting index |
| Query changes output | Reject optimization |
| Mutating query | Do not EXPLAIN ANALYZE live without safe approval |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic local order filter same row IDs before/after index; negative: optimization silently drops null-state rows.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Data. Original workflow informed by primary documentation: https://www.postgresql.org/docs/current/using-explain.html.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

---
name: postgres-online-schema-change
description: "Plan PostgreSQL schema changes with locking, compatibility, backfill, validation and rollback; not generic DB design."
---

# postgres online schema change

## Workflow
1. Read deployed PostgreSQL version, table size, dependencies, replication and lock behavior for actual statements.
2. Prefer expand/backfill/validate/contract when mixed app versions require compatibility; add columns/constraints with version-specific lock semantics, avoid assuming all DDL is online.
3. Plan bounded batches, retry and resumable cursor, separate validation and destructive removal after old callers retire.
4. Check failover, replicas, index creation transaction restrictions, lock timeouts and monitoring.
5. Rehearse on representative synthetic copy, inspect actual lock and rollback path.
6. No production DDL or irreversible cleanup without approval and backup evidence.

## Decision rules
| Condition | Decision |
|---|---|
| Small compatible additive change | Verify actual lock behavior |
| Large backfill | Batch and resume |
| Concurrent index build | Check transaction restrictions |
| Drop data | Separate reversible window and approval |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic orders add nullable field, backfill, validate constraint after app dual-read, preserve count. Negative: drop old column while old app still reads it.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Data. Original workflow informed by primary documentation: https://www.postgresql.org/docs/current/sql-altertable.html ; https://www.postgresql.org/docs/current/explicit-locking.html.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

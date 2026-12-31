---
name: sql-transaction-boundary-review
description: "Implement SQL transaction boundaries with invariant checks, isolation and retry semantics; not schema migration or query tuning."
---

# sql transaction boundary review

## Workflow
1. Identify database dialect/version and transactional invariant (e.g., paired debit/credit without external settlement claims; use neutral inventory example).
2. Keep all related writes and invariant checks in one transaction on same connection.
3. Choose isolation based on observed concurrency anomalies; use constraints/locking or serializable transactions where needed and handle serialization/deadlock retry from beginning with bounded attempts.
4. Avoid long network or user interaction inside transaction. distinguish rollback local DB vs external side effects; use outbox or explicit reconciliation when needed.
5. Test commit, rollback after injected failure, concurrent invariant and replay; never execute production writes without authorization.

## Decision rules
| Condition | Decision |
|---|---|
| Multiple dependent writes | Same transaction/connection |
| Write skew risk | Evaluate isolation/constraint |
| Serialization failure | Retry whole transaction bounded |
| Remote side effect | Do not assume rollback reverses |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
Synthetic inventory move updates source and target together; if second write fails, rollback restores source. SQLite fixture can validate rollback only, not PostgreSQL concurrency.

Reject committing partial transfer or retrying only last statement after serializable failure.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Data/SQL: PostgreSQL transaction isolation: https://www.postgresql.org/docs/current/transaction-iso.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

---
name: concurrency-safety
description: "Use when reviewing concurrent writes, stale async responses, race conditions, retries, locking, transactions, idempotency or ordering."
---

# Concurrency Safety

## Purpose and inputs
State an invariant first. Choose synchronization from actual storage and process model rather than assuming a local lock works across servers.

## Execution
1. Identify shared state, writers/readers, process boundaries, atomicity and required order; capture current failing interleaving.
2. Enumerate competing request, duplicate retry, cancellation, transaction rollback and process restart scenarios.
3. Select mechanism from actual supported guarantees: unique constraint/atomic conditional update, transaction isolation, version compare-and-set or queue; document scope.
4. Address idempotence, conflict reporting, bounded retry/backoff and potential deadlock. For UI responses, bind result to active identity/generation.
5. Add deterministic barrier/latch test for problematic interleaving and negative result; test persistence after failure and across processes where relevant.
6. Measure contention and validate invariant after all competing operations; do not infer safety from sequential happy path.

## Responsibilities
- Junior: reproduce interleaving with deterministic test.
- Mid: implement appropriate owner-side concurrency mechanism.
- Senior: reason through isolation, distributed effects and recovery.
- Lead: establish consistency/availability choices and performance budget.
- Reviewer: run competing-client tests and mutation/negative checks.

## Standards and limits
PostgreSQL transaction isolation documentation https://www.postgresql.org/docs/current/transaction-iso.html (only relevant to installed PostgreSQL version; recheck exact semantics). RFC 9110 method idempotency https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods is protocol semantics, not automatic deduplication of application operations.


## Example
Two synthetic patients request same slot concurrently; enforce unique slot occupancy in authoritative storage and return conflict if occupied. Use synchronized competing requests and check actual stored count equals one.

## Failure cases
Read availability then insert without uniqueness/atomic guard allows both to succeed. A mutex in one app instance does not protect competing instances. A stale UI result from another tenant must not update current screen.

## Review and completion gate
Invariant and race trace; exact isolation mechanism; deterministic contention, duplicate/retry, cancellation and failure tests; stored end-state and explicit environment scope.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

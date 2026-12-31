---
name: database-isolation-invariants
description: "Use when selecting relational database transaction isolation, locking, uniqueness constraints and retry behavior for multi-row business invariants; not general language concurrency."
---

# Database Isolation Invariants

## Purpose and inputs
Inputs: invariant, transaction read/write set, competing actors, installed DB/version, expected isolation and conflict budget.

## Execution
1. Write invariant as an observable database property; identify read-modify-write and predicate/cross-row races. Prefer enforceable constraints or atomic conditional changes where feasible.
2. Compare DB-specific isolation and snapshot semantics, row locks and serializable guarantees; don't infer isolation from a framework transaction annotation.
3. Keep transactions short, define deterministic lock ordering where appropriate, reject invalid states and retry whole transactions on recognized serialization/deadlock conflicts with bounded policy.
4. Avoid irreversible external effects inside retried transaction; hand off through durable intent if needed.
5. Exercise two independent connections with synchronized interleavings, rollback, retry and constraint violations against the actual database.

## Responsibilities and review
Senior database owner chooses isolation with measured tradeoff; reviewer independently checks invariants and conflict handling using real sessions.

## Example
Two concurrent booking requests target one slot; schema constraint plus atomic transaction ensures only one succeeds, not a check-then-write on stale result.

## Failure cases
Positive: sequential updates valid; negative: simultaneous conflicting transactions cannot overbook; retry does not resend external notification.

## Official references and constraints
https://www.postgresql.org/docs/current/transaction-iso.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

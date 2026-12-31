---
name: relational-domain-schema-design
description: "Use when designing relational entities, keys, relationships, constraints and normalization for business data; not migration, query plan, transaction isolation or API contract implementation."
---

# Relational Domain Schema Design

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Derive entities, identity, lifecycle, ownership and required invariants from authorized domain requirements. Capture read/write patterns and expected cardinalities rather than table lists only.
2. Choose candidate keys, nullability, relationship cardinality and associative tables; normalize to avoid contradictory facts, and justify deliberate denormalization. Separate stable identity from mutable display identifiers.
3. Map constraints (primary/foreign/unique/check where engine supports), tenant ownership and deletion/update policies. Do not rely on application checks alone for enforceable invariants.
4. Model optional/many-to-many relationships and temporal/history needs; avoid EAV when typed fields and stable relationships suffice. Compare alternatives and limitations.
5. Create isolated DDL/synthetic fixture and validate referential integrity, duplicate keys, cross-owner linkage and intended deletion semantics; no real migration without authorization.
6. Document schema diagram, constraints, query patterns, evolution decisions and explicit unresolved domain/privacy policy.

## Responsibilities
- Junior: enumerate fields/keys and fixtures.
- Mid: design normalized schema and constraints.
- Senior: resolve ownership/history and denormalization tradeoffs.
- Lead: own model and domain policy acceptance.
- Reviewer: independently check relationships and constraint failures.

## Standards and limits
PostgreSQL constraints https://www.postgresql.org/docs/current/ddl-constraints.html ; SQLite foreign-key support https://www.sqlite.org/foreignkeys.html (engine/version differences; FK activation matters).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Fictional branch and invoice schema uses compound `(tenant_id,id)` FK and unique invoice number within tenant. Synthetic insert referencing another tenant fails; invoice line links to correct invoice.

## Failure cases
Global ID-only FK permits cross-tenant relationship; mutable customer name used as primary key; nullable relationship undermines mandatory ownership.

## Review and completion gate
Domain/entity diagram, key/cardinality/constraint table, actual isolated fixture tests and unresolved deletion/history policy.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

An optional dependency-free synthetic demonstration is in the source repository at `tooling/examples/relational-domain-schema-design.py`. After reviewing the code, run it explicitly only on authorized synthetic fixtures. Skill packages never contain executable code or automatic hooks; the demo is scoped local evidence, not provider behavior or agent evaluation.

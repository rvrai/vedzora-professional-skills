---
name: document-database-aggregate-modeling
description: "Use when choosing document-database aggregate boundaries, embedding versus referencing, schema validation, query patterns or bounded document growth; not relational schema migration or generic data flow."
---

# Document Database Aggregate Modeling

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Identify workload access patterns, ownership/lifecycle, expected aggregate sizes, update frequency and consistency needs. Compare document versus relational fit before picking a product.
2. Choose aggregate boundaries around data read/written together; embed bounded owned child data, reference independently evolving or unbounded entities. Document duplication and update strategy.
3. Define stable IDs, tenant scope, required fields/types, optional/unknown field behavior and validation rules. Plan document size limits and index needs for real operations.
4. Model cross-aggregate updates, transaction requirements and historical versioning; avoid assuming atomic document write protects other documents. Consider eventual consistency explicitly.
5. Design local synthetic examples for allowed queries, validation failure, oversized growth, cross-tenant reference and concurrent updates; verify actual selected engine when available, mark model-only otherwise.
6. Record decision, data shape examples, consistency/index limits and migration path separate from actual deployment.

## Responsibilities
- Junior: map sample documents and access patterns.
- Mid: design aggregate/validation and bounded growth.
- Senior: evaluate duplication, consistency and scale tradeoffs.
- Lead: own data boundary and approved engine choice.
- Reviewer: challenge unbounded arrays and stale references.

## Standards and limits
MongoDB data modeling embedding https://www.mongodb.com/docs/manual/data-modeling/embedding/ and references https://www.mongodb.com/docs/manual/data-modeling/referencing/ (MongoDB-specific; check version/limits); JSON Schema https://json-schema.org/specification (database subset may differ).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic support ticket embeds a bounded status history summary, references separately queryable long comment collection and checks tenant ownership; no promise of cross-document atomicity.

## Failure cases
Embed unbounded messages in single aggregate; reference without tenant check; copy mutable customer profile into many docs without update policy.

## Review and completion gate
Access-pattern and aggregate decision table, sample shape/validator, bounded-growth and denied fixture evidence, consistency and engine limits.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

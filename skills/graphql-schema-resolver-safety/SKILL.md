---
name: graphql-schema-resolver-safety
description: "Use when designing or reviewing typed GraphQL schemas, resolvers, nullability, field authorization, query cost and consumer evolution."
---

# Graphql Schema Resolver Safety

## Purpose and inputs
Inputs: GraphQL contract, clients, data ownership, resolver graph, performance/complexity budget, schema evolution policy.

## Execution
1. Model domain entities and nullability based on real semantics. Distinguish nullable unknown/forbidden/unavailable according to policy; document execution/error behavior.
2. Validate typed operations and authorize every resource/field at resolver/service boundary. Avoid trusting client-provided IDs or root-level auth for nested data.
3. Bound depth/complexity, pagination and batching; avoid N+1 via request-scoped data loaders with authorization-safe keys. Apply rate/resource controls independent of query syntax.
4. Use compatible additive schema changes and deprecations; validate registered client queries and error/partial-data semantics.
5. Test nested forbidden fields, alias/batch cost, invalid variables, null propagation, slow resolvers and old operations.

## Responsibilities and review
Senior GraphQL owner reviews schema and cost; security reviewer checks nested scope; consumer reviewer tests old contracts.

## Example
Sample order query exposes permitted customer fields only; forbidden nested address stays inaccessible even through alternate resolver paths.

## Failure cases
Positive: authorized typed query resolves; negative: forbidden nested object denied; high-cost alias/batch fails resource policy.

## Official references and constraints
https://spec.graphql.org/September2025/
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

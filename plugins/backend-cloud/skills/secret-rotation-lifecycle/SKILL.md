---
name: secret-rotation-lifecycle
description: "Use when planning secure secret creation, distribution, access, expiration, rotation, revocation and incident recovery; not simply scanning a config file."
---

# Secret Rotation Lifecycle

## Purpose and inputs
Inputs: secret owner, exact environment, authorized service consumers, provider/identity, rotation policy, dependency and rollback constraints.

## Execution
1. Inventory secret references and consumers without exposing values. Prefer short-lived identity-based access and dedicated environment scope; restrict secret read/write roles.
2. Plan rotation using supported provider mechanism and staged consumer compatibility; identify dual-validity window only if supported/authorized. Avoid committing tokens or copying them between environments.
3. Validate new reference in an isolated test environment with minimal scope. Switch approved consumers, confirm health/authentication and then revoke old material when policy permits.
4. Handle failures through safe rollback or replacement; do not restore compromised credentials. Audit rotation metadata without secret contents, plan emergency revocation and dependent service recovery.
5. Test expired, revoked, missing and wrong-environment references; require exact approval for live secret changes and verify no secret appears in logs.

## Responsibilities and review
Security owner approves rotation/revocation; senior coordinates dependency order; reviewer verifies old secret invalidation and new service auth without accessing secrets unnecessarily.

## Example
A test API rotates only test credential; production remains untouched. Old key rejected after verified migration; missing key fails closed.

## Failure cases
Positive: test consumer authenticates using new approved reference; negative: old/revoked key refused; production reference unchanged.

## Official references and constraints
https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

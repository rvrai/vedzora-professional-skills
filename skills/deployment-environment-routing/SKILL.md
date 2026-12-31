---
name: deployment-environment-routing
description: "Use when centralizing dev/test/staging/production endpoint selection, runtime flavor configuration, health targets and cross-service environment isolation."
---

# Deployment Environment Routing

## Purpose and inputs
Inputs: deployment inventory, environment identities, public/private endpoints, trust/secret references and health-check contracts.

## Execution
1. Create one explicit deployment environment identity and environment-specific configuration registry. Use a trusted deployment binding, not user-selected arbitrary URL or implicit current browser host.
2. Derive service endpoints, callbacks, origins, health targets and app-specific APIs from validated configuration; forbid deployed localhost fallbacks and cross-environment credentials/data.
3. Separate build-time and runtime values; validate startup required fields, DNS/TLS and environment marker. Fail closed for missing/unknown profiles; local development remains explicit.
4. Test each environment's route/redirect/health chain and data isolation using synthetic identities and actual hosted test endpoints when authorized. Redact credentials and tokens.
5. Deploy a controlled config change through approved stage, monitor readiness, and maintain rollback to previous environment-specific configuration.

## Responsibilities and review
Senior platform owner defines central source; security reviewer tests wrong-origin and credential isolation; reviewer verifies live browser redirects and API probes.

## Example
A hosted test portal uses only test gateway and test identity endpoints; missing test API config produces visible error, never localhost or production fallback.

## Failure cases
Positive: configured test redirect/health reaches intended host; negative: wrong flavor/missing endpoint fails before session transfer; test token cannot access production.

## Official references and constraints
https://12factor.net/config
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

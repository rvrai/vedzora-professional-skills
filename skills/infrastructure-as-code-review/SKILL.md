---
name: infrastructure-as-code-review
description: "Use when reviewing infrastructure-as-code plans, state, dependency edges, provider versions, drift and safe application."
---

# Infrastructure As Code Review

## Purpose and inputs
Inputs: exact repo/change, selected environment/account/region, state backend, provider/version, planned resources, cost and approval scope.

## Execution
1. Establish intended environment and pinned tool/provider versions. Review configuration, secure state storage and locking; never print full sensitive plan/state.
2. Validate syntax, policy, dependencies and resource addressing locally; use approved isolated plan, not apply. Identify create/update/replace/destroy and hidden prerequisite effects.
3. Compare plan to approved scope, estimate cost changes and blast radius, scrutinize public exposure, IAM privileges, encryption and backups. New cost or destructive changes require explicit approval.
4. Test module inputs, drift and state migration with synthetic fixtures or approved sandbox; never alter state manually without a verified recovery procedure.
5. Recheck exact plan hash/version before approved deployment and reconcile actual state. Document rollback limitations and owner.

## Responsibilities and review
Senior infra engineer owns plan impact; security reviewer checks access; owner approves costs and destructive scope; reviewer compares actual change to exact plan.

## Example
A synthetic plan unexpectedly replaces database storage; hold rather than apply, seek non-destructive migration and verify resulting plan.

## Failure cases
Positive: expected sandbox plan only configured change; negative: prod account or replacement detected -> no apply; drift reconciled before deployment.

## Official references and constraints
https://developer.hashicorp.com/terraform/cli/commands/plan
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

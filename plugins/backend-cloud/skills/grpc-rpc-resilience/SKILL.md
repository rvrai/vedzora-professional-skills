---
name: grpc-rpc-resilience
description: "Use when defining gRPC or typed RPC service methods, status handling, deadline propagation, streaming cancellation and compatibility."
---

# Grpc Rpc Resilience

## Purpose and inputs
Inputs: versioned RPC schema, method effect, deadline budget, caller trust, streaming limits, client versions and retry policy.

## Execution
1. Define typed request/response and error mapping; preserve message field compatibility and document optionality. Clarify unary vs streaming behavior and ownership.
2. Use end-to-end deadline propagated to downstream calls; honor cancellation and stop work if client leaves where safe. Define server resource and stream/buffer caps.
3. Retry only explicitly safe/idempotent operations on recognized status and bounded backoff; do not infer write failure from deadline exceeded. Reconcile ambiguous effects.
4. Authenticate service/client and authorize resource operations independent of transport; redact metadata and use approved transport security.
5. Test deadline expiry, stream cancellation, old client decoding, retry policy and service unavailability in local/synthetic environment.

## Responsibilities and review
Senior service owner reviews deadlines and effects; independent reviewer verifies cancellation and ambiguous write behavior.

## Example
A read-only lookup may retry within remaining deadline; timed-out mutation returns unknown and queries durable receipt rather than retrying blindly.

## Failure cases
Positive: unary request follows deadline and typed response; negative: expired deadline cancels downstream; unknown mutation outcome not replayed automatically.

## Official references and constraints
https://grpc.io/docs/guides/deadlines/ ; https://grpc.io/docs/guides/retry/
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

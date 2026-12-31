---
name: distributed-trace-propagation
description: "Use when implementing distributed trace context across services, queues and RPC, parent/child or links, sampling, redaction and correlation."
---

# Distributed Trace Propagation

## Purpose and inputs
Inputs: service call graph, transport boundaries, trace standard/version, privacy policy, sampling plan and trace backend.

## Execution
1. Identify entry points and trust boundaries; adopt standard trace context propagation with validated input and locally generated identifiers on invalid/missing context.
2. Create spans for actual work with parent relation for synchronous calls and links or appropriate context for async messages; propagate deadline separately. Avoid fabricated child spans for work never executed.
3. Record operation, status, duration and bounded diagnostic attributes; never put secrets/patient/customer identifiers or raw payloads in headers/baggage/spans.
4. Configure controlled sampling and handle dropped spans; preserve correlation across retries without conflating attempts. Do not use trace ID as permission or idempotency identity.
5. Test HTTP/RPC/queue propagation, malformed headers, sampling gaps and failed downstream spans; compare actual trace tree with expected causal events.

## Responsibilities and review
Observability engineer owns instrumentation; senior checks causal semantics and cardinality; privacy reviewer validates baggage/redaction.

## Example
Synthetic checkout trace connects API to queue consumer using verified span link; retry has separate attempt span and correlation.

## Failure cases
Positive: request/async work correlated accurately; negative: malformed context replaced safely; no sensitive baggage propagated.

## Official references and constraints
https://www.w3.org/TR/trace-context/ ; https://opentelemetry.io/docs/specs/otel/trace/
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

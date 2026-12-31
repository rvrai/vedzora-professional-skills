---
name: serverless-capacity-and-cost
description: "Use when designing serverless functions, invocation patterns, limits, concurrency, retries, timeout, cold starts, cost and downstream protection."
---

# Serverless Capacity And Cost

## Purpose and inputs
Inputs: expected traffic/events, runtime limits, downstream capacity, latency/SLO, memory/runtime estimates, approved spend ceiling.

## Execution
1. Identify sync vs async invocations and provider-specific timeouts/retry semantics. Keep functions stateless with explicit durable state where needed.
2. Set concurrency/backpressure and batching to protect downstream database/API. Estimate requests, compute duration/memory, transfer, logs, storage and ancillary fees using current provider rates before any spend.
3. Define timeout/deadline, idempotency for async events and poison handling; do not assume function completion equals business commit.
4. Benchmark synthetic local workload or approved sandbox only. Measure latency/cold start and error behavior across bursts, throttles, duplicate events and dependency outage.
5. Set alarms/budget controls, least-privilege access, staged rollout and rollback; no automatic paid provisioning or capacity increase.

## Responsibilities and review
Senior serverless engineer balances reliability and cost; reviewer validates concurrency assumptions and actual limits; owner approves deployment and spend.

## Example
A sample image handler caps concurrent executions to avoid overwhelming database; queue grows predictably under burst, with alert and retry policy.

## Failure cases
Positive: bounded sample burst succeeds; negative: throttling does not lose/repeat business outcome; budget escalation requires approval.

## Official references and constraints
https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

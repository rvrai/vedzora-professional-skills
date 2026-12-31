---
name: message-delivery-contract
description: "Use when designing asynchronous service messaging with queues, topics, ordering, acknowledgments, delivery semantics and consumer concurrency."
---

# Message Delivery Contract

## Purpose and inputs
Inputs: message producers/consumers, business invariant, ordering key, message size, acknowledgment and retry limits. Broker delivery guarantee is not an end-to-end effect guarantee.

## Execution
1. Define event/command meaning, immutable message ID, producer identity, schema version and partition/order key; document who can publish and consume.
2. Choose at-most-once or at-least-once intentional behavior. Treat duplicates, reordering and gaps as expected unless proven otherwise; never claim business exactly-once from broker settings alone.
3. Acknowledge only after durable consumer outcome; use operation-specific idempotency, bounded visibility/lease and backpressure.
4. Test disconnection, duplicate delivery, reordered events, timeout and consumer restarts against synthetic messages. Measure lag, unprocessed age and retry count.
5. Document replay and failure policy, access isolation and staging acceptance criteria.

## Responsibilities and review
Senior owns delivery invariants; reviewer verifies effect and ack boundary under transport failures.

## Example
Sample shipment event delivered twice causes one durable status update; unrelated shipment messages can process concurrently.

## Failure cases
Positive: valid event acknowledged after write; negative: crash before ack redelivers without duplicate effect; out-of-order version handled per policy.

## Official references and constraints
https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

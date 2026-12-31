---
name: transactional-outbox
description: "Use when a service must atomically persist business changes and corresponding asynchronous event intent without unsafe dual writes."
---

# Transactional Outbox

## Purpose and inputs
Inputs: transactional datastore, aggregate mutation, event payload, consumer acknowledgment and recovery strategy.

## Execution
1. Persist business mutation and immutable outbox record in the same supported database transaction. Include stable event ID, aggregate ID/version, creation time and versioned schema.
2. Publish committed records through a bounded relay or CDC; do not publish rolled-back state. Protect claim/lease across workers.
3. Recognize broker-send and outbox-mark are distinct failure points; crash may cause duplicates. Consumers deduplicate durable effects using event identity.
4. Monitor unsent age, backlog, failed records and relay lag; archive only after required delivery evidence and retention checks.
5. Run crash-before-commit, crash-after-publish, concurrent relay and consumer replay fixtures. Validate data state and message counts independently.

## Responsibilities and review
Senior owns atomic commit and replay semantics; database reviewer confirms transaction boundary; consumer reviewer verifies dedup.

## Example
Order insertion and OrderCreated outbox row are committed atomically. A publisher crash after broker acceptance results in possible duplicate delivery but one downstream effect.

## Failure cases
Positive: committed order has event intent; negative: rollback publishes none; repeat relay event preserves one consumer business update.

## Official references and constraints
https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

---
name: dead-letter-replay-control
description: "Use when investigating poison messages, retry exhaustion, dead-letter queues, replay authorization and recovery of failed asynchronous work."
---

# Dead Letter Replay Control

## Purpose and inputs
Inputs: failure classification, owning consumer, event schema/version, attempted effect state, retry budget and approved replay window.

## Execution
1. Capture stable message identity, failure category, attempts and redacted diagnostics; distinguish malformed/permanent, transient and ambiguous side-effect outcomes.
2. Route exhausted/permanent failures to quarantined dead-letter storage with access and retention limits. Avoid infinite retries or hidden message deletion.
3. Verify cause fixed, schema compatible, dependencies healthy and effect state reconciled before replay. Use approved, bounded batch size and old-version interpreter if required.
4. Replay first synthetic or explicitly approved canary; retain identity so downstream dedup works. Pause on new error, rate impact or unknown state.
5. Validate recovered, still-failed and skipped counts against source. Retain replay receipt and escalation owner.

## Responsibilities and review
Operations lead approves replay scope; senior verifies idempotent recovery; reviewer reconciles original and resulting effects.

## Example
A malformed sample event is quarantined. After fix, authorized replay reuses event ID, and duplicate side effects are blocked.

## Failure cases
Positive: fixed transient message replay succeeds once; negative: malformed schema remains held; previously successful ambiguous effect is reconciled before replay.

## Official references and constraints
https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

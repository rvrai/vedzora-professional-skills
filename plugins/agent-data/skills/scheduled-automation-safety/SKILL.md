---
name: scheduled-automation-safety
description: "Use when implementing recurring or event-driven workflows, monitoring loops, reminders, retries, cancellation and bounded background actions."
---

# Scheduled Automation Safety

## Purpose and inputs
Inputs: approved schedule, timezone, trigger event, action scope, dedup key, stop condition, alert bar and owner.

## Execution
1. Document schedule in user's timezone and DST behavior; define what runs, allowed data sources, and what counts as meaningful change. Separate observation from external side effects.
2. Carry explicit approval constraints into each run, validate current context and stop on revoked authorization. Use durable run state and idempotency keys to prevent repeats.
3. Handle overlapping runs with lock/lease and bounded retry; distinguish transient failure, permanent blocker and missed event. Keep receipts and redact sensitive fields.
4. Configure notification threshold, cadence/quiet hours, no-change suppression and terminal condition. Do not perpetuate finished or stale loops.
5. Simulate duplicate trigger, crash after action, cancellation, timezone shift and stale owner scope. Verify only one intended action and visible stop state.

## Responsibilities and review
Workflow owner approves trigger/action/cost; senior checks idempotency and stop conditions; reviewer tests duplicate and revoked authorization cases.

## Example
A daily sample inventory monitor checks status but sends a notification only on material change; expired campaign automatically stops and never sends new outreach.

## Failure cases
Positive: duplicate trigger emits one notification; negative: cancellation prevents next run; unknown action outcome reconciled rather than retried.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

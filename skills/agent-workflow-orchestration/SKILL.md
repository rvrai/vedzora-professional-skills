---
name: agent-workflow-orchestration
description: "Use when coordinating multiple agent or tool steps with dependencies, budgets, independent reviews or resumable handoffs."
---

# Agent Workflow Orchestration

## Purpose and inputs
Inputs are a clear objective, dependency graph, allowed tools, time/cost ceiling, and acceptance criteria. Prefer simple deterministic steps over agent multiplication.

## Execution
1. Define task states, artifact IDs and dependency edges; identify which steps may act and which produce proposals only.
2. Assign disjoint scopes; preserve parent approvals and do not treat a worker result as new authority. Stop on permission conflicts.
3. Set finite attempt/budget limits and a checkpoint with inputs, results, remaining work and version. Use idempotency keys for any approved external action.
4. Reconcile outputs against acceptance tests; independent reviewer challenges assumptions. Escalate disagreements rather than letting workers recursively delegate.
5. Record completion per artifact and unresolved blockers, not counts of spawned agents.

## Responsibilities and review
Senior owns dependency/control graph and authority; worker produces exactly the scoped result; reviewer verifies evidence and identifies stale or conflicting outputs.

## Example
Two workers separately inspect an API contract and UI behavior. Coordinator merges only compatible results and requests a new browser test if findings conflict.

## Failure cases
Positive: complete dependent artifacts in order; negative: worker asks to widen scope or send data -> hold; repeated failure hits retry cap and records blocker.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.nist.gov/itl/ai-risk-management-framework

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

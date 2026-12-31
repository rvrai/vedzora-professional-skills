---
name: project-dependency-scheduling
description: "Use when building a project timeline, milestone plan, delivery dependencies, critical path or schedule recovery rather than prioritizing backlog features."
---

# Project Dependency Scheduling

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Confirm deliverables, acceptance, deadlines, capacity/calendar and scope constraints. Identify estimates vs commitments and dependencies with external owners.
2. Break work into concrete tasks/milestones, define start/finish relationships, resource constraints, duration ranges and handoff checks.
3. Construct feasible schedule respecting actual availability, dependencies and parallelization; identify critical path/slack and uncertain estimates. Include review/testing/approval work.
4. Simulate changed duration, dependency or resource loss; compare sequencing/scope alternatives, avoid hiding contingency or relying on unrealistic overtime.
5. Assign owners, decision dates, evidence of completion and blocker escalation. Track baseline vs current forecast and approved changes.
6. Review schedule periodically; report actual completed items and remaining uncertainty honestly, not percentage from task counts alone.

## Responsibilities
- Junior: map tasks and dependencies.
- Mid: construct feasible timeline and milestones.
- Senior: evaluate critical constraints and recovery options.
- Lead: own resource/commitment tradeoffs and stakeholder approvals.
- Reviewer: independently verify dependency logic and forecast changes.

## Standards and limits
GAO Schedule Assessment Guide https://www.gao.gov/products/gao-16-89g (public-sector scheduling guidance transferable selectively; not mandatory for every small project).
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Synthetic software delivery has API approval before integration tests; two reviews can parallelize, but release waits on both. Delayed API shifts critical milestone; show alternative scope.

## Failure cases
Schedule assumes same person runs simultaneous full-time tasks; claim done when only milestone label changed; no UAT buffer.

## Review and completion gate
Dependency graph, capacity assumptions, critical path and forecast, owner/checkpoint matrix and actual completion evidence.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

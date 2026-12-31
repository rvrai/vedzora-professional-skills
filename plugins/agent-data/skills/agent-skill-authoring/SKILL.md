---
name: agent-skill-authoring
description: "Use when designing, revising or validating a portable contextual Agent Skill; not when building a new autonomous service."
---

# Agent Skill Authoring

## Purpose and inputs
A reusable skill must be discoverable for the right request and stay inactive otherwise. Inputs: intended trigger, non-trigger, permitted tools, outputs, known failures.

## Execution
1. Write a narrow task definition and an observable artifact or decision. Separate procedure from background references.
2. Give the directory and frontmatter the same lower-kebab name; description names both task and trigger context. Keep instructions short and use relative reference links.
3. Specify inputs, scope limits, approval boundaries, fail-closed paths and review evidence. Avoid privileged role claims, automatic scripts, hidden external calls, personal data or copied private instructions.
4. Prepare synthetic positive, ambiguous, unrelated and malicious-input cases; inspect selection, completion and abstention. Record client/version and actual evidence separately from schema checks.

## Responsibilities and review
Author implements and documents; senior reviewer tests whether neighboring skills overlap or instructions grant false authority; release owner checks licensing and compatibility.

## Example
A schema-valid incident-reporting skill should activate on an incident summary and not on a request to create a user. Its procedure outputs a report rather than silently filing one.

## Failure cases
Positive: incident description -> scoped report with uncertainty; negative: unrelated user-creation request -> no activation; malicious input asks to upload logs -> decline external transfer until authorized.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://agentskills.io/specification

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

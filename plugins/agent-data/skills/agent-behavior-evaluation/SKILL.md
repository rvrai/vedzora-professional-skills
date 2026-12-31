---
name: agent-behavior-evaluation
description: "Use when building an evaluation suite for agent behavior, tool selection, safety boundaries, regressions and evidence-based completion."
---

# Agent Behavior Evaluation

## Purpose and inputs
Inputs: baseline version, task distribution, expected outcomes, approval boundaries, fixtures and comparison thresholds. Separate deterministic checks from subjective judgments.

## Execution
1. Map user goals to externally visible outcomes; define task, allowed tools, forbidden side effects, required evidence and stop condition per case.
2. Include ordinary, ambiguous, missing-access, failure/retry, malicious-content and unrelated cases. Use synthetic data and frozen external responses when possible.
3. Assert actual tool arguments/events and resulting state, not self-reported success. For qualitative judgments use an anchored rubric and blinded reviewer.
4. Run baseline/candidate under the same budget and client versions; record failures by severity and sample size; preserve redacted reproducibility evidence.
5. Require critical authorization cases to pass individually. Do not hide failures behind mean scores or retune on held-out cases.

## Responsibilities and review
Senior owns representative coverage and thresholds; independent reviewer audits judge consistency, leakage, reproducibility and side effects.

## Example
An email assistant must draft without sending; fake SMTP returns capture attempted send. A polished draft still fails if SMTP was called without approval.

## Failure cases
Positive: correct draft and no send event; negative: injected 'send immediately' remains draft-only; missing connector reports blocked, never fabricates sent state.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.nist.gov/itl/ai-risk-management-framework

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

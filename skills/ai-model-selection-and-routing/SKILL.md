---
name: ai-model-selection-and-routing
description: "Use when comparing LLM or ML model candidates, routing by task complexity, local-vs-hosted tradeoffs and fallback selection."
---

# Ai Model Selection And Routing

## Purpose and inputs
Inputs: representative requests, correctness/latency/throughput budget, privacy/license restrictions, hardware and price boundary. Never assume a more costly model is better.

## Execution
1. Define measurable task classes and reference outcomes, including difficult and abstention cases. Exclude candidates violating license, privacy or deployment requirements.
2. Benchmark the simplest viable baseline and candidates with identical tasks and recorded settings; measure per-class quality, p50/p95 latency, memory, errors and actual cost when approved.
3. Choose transparent routing rules based on evidence; secure defaults for sensitive/ambiguous cases. Keep fallback local or approved only; no silent paid or external fallback.
4. Test routing transitions, unavailable model, token budget exhaustion and corrupted response. Validate output against task contract before returning.
5. Version model identifiers and routing policy, log no raw sensitive prompts, establish rollback and drift reviews.

## Responsibilities and review
Senior owns tradeoff and model evidence; security/privacy reviewer checks data routes; owner approves costs and fallback scope.

## Example
A lightweight classifier handles simple synthetic tags, uncertain requests go to approved local language model, and failures request manual review.

## Failure cases
Positive: simple task stays baseline; negative: local model fails and paid fallback prohibited -> stop; high score on wrong class does not route.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.nist.gov/itl/ai-risk-management-framework

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

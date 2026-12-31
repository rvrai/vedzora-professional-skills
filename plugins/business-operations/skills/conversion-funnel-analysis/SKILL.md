---
name: conversion-funnel-analysis
description: "Use when diagnosing funnel drop-off across acquisition, signup, onboarding or purchase using aggregate behavior and defined conversions."
---

# Conversion Funnel Analysis

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Define eligible population, event sequence, time window, success and abandonment criteria. Include required safety/consent steps and avoid treating them as expendable friction.
2. Validate event instrumentation and sequencing; identify duplicates, missing events, repeated attempts, cross-device limitations and delayed outcomes.
3. Calculate stage-to-stage and overall rates with numerator/denominator, sample sizes and period. Segment by device, entry channel and appropriate non-sensitive cohorts.
4. Identify biggest material loss with uncertainty, inspect corresponding task journey and compare plausible causes; separate observed correlation from hypothesis.
5. Recommend scoped fixes or ethical test designs with guardrails; route randomized evaluation to experiment design. Preserve opt-out, price transparency, consent and accessibility.
6. Define expected measures and monitor actual positive/negative outcomes; no dark patterns or unauthorized tracking.

## Responsibilities
- Junior: check events and compute rates.
- Mid: segment funnel and diagnose measurable stage issues.
- Senior: address instrumentation bias and ethical tradeoffs.
- Lead: prioritize opportunity and guardrails.
- Reviewer: recompute conversion and inspect path evidence.

## Standards and limits
Google Analytics Funnel exploration docs https://support.google.com/analytics/answer/9327974 (tool-specific, verify project); FTC official dark patterns overview https://www.ftc.gov/reports/bringing-dark-patterns-light (US context, not blanket legal advice).
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Synthetic registration has 100 visitors, 60 start, 30 verify and 24 finish. OTP failure is plausible but confirm error data; preserve identity verification.

## Failure cases
Increase conversion by hiding fees or removing required consent; count events instead of eligible people; claim causation without experiment.

## Review and completion gate
Defined event/eligibility model, reproducible rates, segmented evidence and ethical hypotheses/guardrails.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

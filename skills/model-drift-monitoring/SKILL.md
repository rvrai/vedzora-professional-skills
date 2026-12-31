---
name: model-drift-monitoring
description: "Use when establishing monitoring for deployed model data drift, task quality, calibration, feedback delay, degradation and safe rollback."
---

# Model Drift Monitoring

## Purpose and inputs
Inputs: pinned baseline distribution and model, measurable quality signals, expected population segments, latency, feedback delay and response owners.

## Execution
1. Define observability per prediction, source version, slice and model version without logging private payloads. Establish sample thresholds and delayed-label strategy.
2. Track input distribution and missingness, output distribution/confidence, latency and request failures; monitor measured outcome quality when labels arrive.
3. Distinguish seasonality and sampling noise from consequential degradation; drift statistic alone is not proof of wrong outcomes. Use appropriate window/uncertainty and human review.
4. Create threshold/action table: observe, investigate, reduce exposure or rollback; no automatic model promotion or unsafe retraining on unreviewed feedback.
5. Replay synthetic distribution shifts, missing labels, sparse slices and outage. Verify alert deduplication and task owner response.

## Responsibilities and review
ML lead owns metric/threshold rationale; SRE maintains alerts and rollback; domain reviewer assesses delayed outcomes and subgroup effects.

## Example
Sample support-ticket classifier receives new topic distribution; alert prompts review of labeled cases before changing model.

## Failure cases
Positive: confirmed quality drop alerts with model version; negative: low sample slice is flagged insufficient data, not falsely green; no label -> no accuracy claim.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.nist.gov/itl/ai-risk-management-framework ; https://opentelemetry.io/docs/specs/semconv/gen-ai/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

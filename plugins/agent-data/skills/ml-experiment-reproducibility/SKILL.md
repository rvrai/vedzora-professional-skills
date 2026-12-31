---
name: ml-experiment-reproducibility
description: "Use when designing or reviewing machine-learning experiments, train/validation/test split strategy, leakage controls and trial tracking."
---

# Ml Experiment Reproducibility

## Purpose and inputs
Inputs: prediction task, deployment population/time, source snapshot, features/labels, baseline metric, compute cap and acceptance threshold.

## Execution
1. Define prediction time and labels; remove future information and duplicate entities across splits. Choose grouped/time-aware splits as appropriate, not automatic random split.
2. Establish baseline and freeze held-out test. Fit preprocessing/feature selection only within training/folds; log seeds and environment without claiming seed alone guarantees determinism.
3. Track data digest, code/model config, parameters, hardware/runtime, metrics and artifact digests. Record failed trials and compare under same constraints.
4. Evaluate per-slice performance, uncertainty and calibration where applicable. Avoid tuning on holdout; use independent final assessment.
5. Report limitations, resource use and reproduction command; require data rights and rollback candidate before serving.

## Responsibilities and review
Senior ML scientist owns split and metric rationale; independent reviewer checks leakage and held-out evidence; owner approves costs.

## Example
A churn model trained on events before cutoff excludes future cancellation timestamp. Grouped split ensures customer appears in only one evaluation partition.

## Failure cases
Positive: heldout evaluation isolated; negative: future label feature detected; multiple retries on holdout invalidate final claim.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://scikit-learn.org/stable/common_pitfalls.html ; https://mlflow.org/docs/latest/ml/tracking/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

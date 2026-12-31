---
name: model-serving-readiness
description: "Use when preparing a trained or downloaded model for local or hosted inference deployment, batching, concurrency, resource use, observability and rollback."
---

# Model Serving Readiness

## Purpose and inputs
Inputs: pinned model artifact and license, supported runtime, hardware profile, input/output contract, network and concurrency constraints.

## Execution
1. Verify artifact origin/digest and avoid executing untrusted model repository code. Confirm model/license and runtime/hardware compatibility before provisioning.
2. Set memory budget, max input/output size, batching, timeout, queue backpressure and cancellation. Explicitly configure CPU/GPU placement; don't infer from marketing specs.
3. Startup checks validate artifacts and controlled smoke fixtures. For hosted endpoint enforce authentication, tenant segregation, rate limits and safe error handling.
4. Measure throughput, p95 latency, peak memory and cold startup using representative synthetic loads; test overload/OOM/network outage and version swaps.
5. Stage rollout to approved environment with health/readiness distinction, safe rollback, metrics without private prompt logs, and evidence of model output contract.

## Responsibilities and review
ML engineer owns runtime and resource measurement; SRE reviews saturation/rollback; security reviewer verifies artifact trust and access.

## Example
A 32GB RAM workstation must load one model at a time and pass concurrent limits; OOM cancels queue safely rather than silently calling cloud API.

## Failure cases
Positive: bounded synthetic requests meet contract; negative: input exceeds limit or artifact digest mismatches -> refuse; OOM -> explicit failure and no fallback.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.nist.gov/itl/ai-risk-management-framework ; https://kserve.github.io/website/docs/model-serving/predictive-inference/frameworks/overview

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

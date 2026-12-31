---
name: load-performance-capacity-testing
description: "Use when evaluating performance targets, throughput, latency, resource capacity and scaling under a controlled authorized workload; not for public-target stress testing."
---

# Load Performance Capacity Testing

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Define workload mix, expected traffic ranges, latency/throughput/error budgets, resource limits, environment equivalence and explicit maximum approved concurrency/duration/cost.
2. Measure baseline with small synthetic load and stable fixtures, capture CPU/memory/IO, downstream dependencies and percentile latency. Separate cold/warm and client/server measurement.
3. Ramp only inside authorized isolated test environment and within written bounds; configure cancellation and stop thresholds for errors, costs or resource saturation. Do not stress real/public systems.
4. Analyze p50/p95/p99 with sample size, throughput, saturation and failure correlation; measure bottleneck before choosing optimization. Account for data shape and caching differences.
5. Compare before/after with same workload and limits; test recovery after controlled load drops. Extrapolate capacity only as estimate with stated assumptions.
6. Report resource/cost budget, actual measurement and confidence, bottleneck evidence, remaining limits and safe next experiment. No fake benchmark or unapproved paid run.

## Responsibilities
- Junior: record workload and baseline measures.
- Mid: construct bounded test and compare data.
- Senior: analyze saturation, queueing and workload validity.
- Lead: approve test budget/limits and release targets.
- Reviewer: reproduce metrics, constraints and stop behavior.

## Standards and limits
Grafana k6 official documentation https://grafana.com/docs/k6/latest/ (tool-specific; verify installed version), Google SRE book online chapter https://sre.google/sre-book/monitoring-distributed-systems/ (practitioner guidance; no text reused).
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Fictional local endpoint simulated in memory; compare 1 and 4 bounded workers with same data, report latency samples and errors, stop if cap exceeded. This cannot certify production capacity.

## Failure cases
Unapproved production flood; claim p99 from five requests; ignore errors or cost; compare warm optimized run to cold baseline.

## Review and completion gate
Authorized workload/budget, reproducible run and sample sizes, actual errors/resource data, stop limits and appropriately scoped conclusions.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

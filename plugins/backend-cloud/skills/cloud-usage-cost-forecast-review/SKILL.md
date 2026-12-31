---
name: cloud-usage-cost-forecast-review
description: "Use when estimating future infrastructure spend from usage drivers and unit pricing, comparing workload scenarios or evaluating cost uncertainty; not actual procurement or generic budget allocation."
---

# Cloud Usage Cost Forecast Review

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Establish workload profile, baseline actual usage/cost period, forecast horizon, units and currency. Record official price source date and region/service tier if used; never fabricate current rates.
2. Model workload drivers by component (requests/CPU time, storage volume and growth, egress, logs, managed services, idle capacity), tier/free limits and unit conversions. Include uncertain demands as ranges.
3. Construct baseline/upside/downside and explicit assumptions; identify cost drivers, fixed/minimum fees, peak behavior and one-time migration/overlap costs. Do not assume free tiers or discounts apply.
4. Validate arithmetic against known historical sample, sensitivity and boundary cases; separate forecast versus actual and avoid misleading guarantees. Consider regional/currency/tax exclusions.
5. Recommend cost-saving investigation or architecture alternatives tied to measured drivers without approving cost, subscriptions or instance purchase. Provide stop/owner decision if projected budget exceeded.
6. Deliver formula-backed scenarios, assumptions/price dates, comparison and trigger for reforecast after real data.

## Responsibilities
- Junior: normalize usage and unit inputs.
- Mid: build cost model and scenarios.
- Senior: inspect scaling, tiers, shared cost and uncertainty.
- Lead: own budget constraint and approval.
- Reviewer: independently recalculate baseline/sensitivity.

## Standards and limits
FinOps Foundation Forecasting https://www.finops.org/framework/capabilities/forecasting/ ; official selected provider pricing pages/calculator; AWS pricing https://aws.amazon.com/pricing/ (verify actual service, region and date).
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Synthetic workload costs 0.05 per GB per month at 100 GB plus 15 fixed, forecast 20 baseline and 25 at 200 GB. Rates fictional, omitted egress clearly labelled; no actual cloud estimate claim.

## Failure cases
Use unstated free tier, guarantee monthly spend, calculate per-hour price as per-month without utilization, buy reservation automatically.

## Review and completion gate
Model inputs and unit consistency, dated source or fictional rate labels, reproducible arithmetic and sensitivity, budget decision not executed.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

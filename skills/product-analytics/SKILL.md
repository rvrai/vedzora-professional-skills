---
name: product-analytics
description: "Define or audit product metrics, events and funnels with explicit denominators, cohorts and data quality; not causal inference without a suitable study."
---

# product analytics

## Outcome
Produce metric contract, event schema, quality checks and reproducible result with caveats.

## Workflow
1. Define business question and metric type.
2. Specify numerator, denominator, event names, unit, identity rules, event time, eligibility, date window and exclusions.
3. For funnels deduplicate retries and distinguish user/session/transaction; track missing or delayed events.
4. Include guardrails and segmented outcomes where sample sizes and privacy allow.
5. Reconcile aggregate totals with source and inspect boundaries; distinguish zero from unavailable data.
6. Avoid comparing cohorts from different windows without adjustment.
7. Report uncertainty, assumptions and no causal claim from observational data.

## Decision rules
| Condition | Decision |
|---|---|
| Denominator zero | Return unavailable, not 0% |
| Missing event | Flag coverage and hold comparison |
| Duplicate retry | Use stable transaction identity |
| Small cohort | Aggregate or suppress for privacy |

## Role guidance
Junior: define events and checks. Mid: compute metric with reproducible code. Senior: assess bias and segmentation. Lead: approve interpretation and actions. Independent reviewer: recompute and inspect edge cases.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: 20 distinct starts, 12 confirmed orders, 3 duplicate success messages gives 60% completion, not 75%.
- Negative fixture: Reject a dashboard that excludes failures from its denominator or claims growth caused by a feature solely from correlation.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
GOV.UK Service Manual, Measuring completion rate: https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

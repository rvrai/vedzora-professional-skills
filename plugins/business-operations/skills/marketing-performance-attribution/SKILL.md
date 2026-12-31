---
name: marketing-performance-attribution
description: "Use when measuring campaign effectiveness, comparing marketing channels, attribution, acquisition costs or engagement from authorized analytics data."
---

# Marketing Performance Attribution

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Establish campaign objective, reporting period, channel definitions, cost inclusion and conversion event; document consent/data boundaries and attribution window/model.
2. Inventory actual source reports, tagging conventions and event definitions. Separate clicks/impressions, sessions, leads and sales; deduplicate where authorized identifiers allow.
3. Check denominators and sample sizes, missing tracking, timezone/currency and channel overlap. Reconcile source reports rather than assuming all totals match.
4. Calculate conversion rate, cost per qualified lead or acquisition and value-related metrics only with known costs and outcomes. Distinguish attribution from causal lift; randomized experiments when authorized are separate.
5. Compare cohorts/channel mix, baseline and uncertainty. Avoid claiming ROI from vanity metrics or fabricated revenue.
6. Report decisions and next measurement steps, not spending instructions; no campaign budget changes or tracking installations without approval.

## Responsibilities
- Junior: reconcile metrics definitions and periods.
- Mid: prepare channel/cohort report and math.
- Senior: examine attribution bias, confounding and data gaps.
- Lead: own reporting decision and budget review.
- Reviewer: recompute rates and challenge causal claims.

## Standards and limits
Google Analytics official attribution help https://support.google.com/analytics/answer/10596866 (verify selected GA version/model), Google Search Console/Analytics differences https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console/.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Fictional campaign A has 40 leads at cost 400 and B has 50 at 1000; compare 10 vs 20 per lead but note quality and sales unknown; no causal ROI claim.

## Failure cases
Mix impressions and sessions as denominator; attribute same sale twice; optimize paid spending on click count alone.

## Review and completion gate
Metric definitions, source/time reconciliation, reproducible calculations, attribution assumptions and decision limitations.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

---
name: search-performance-analysis
description: "Use when investigating organic search performance trends, search queries, pages, impressions, clicks and index visibility rather than auditing technical site configuration."
---

# Search Performance Analysis

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Verify authorized property, date range, filters, search type, geography/device splits, time comparison and campaign/seasonality context.
2. Export relevant query/page performance metrics and annotate source granularity, canonical URLs, anonymized queries and missing data. Distinguish clicks and sessions.
3. Decompose change by pages, queries, country/device and impressions/CTR/position metrics, weighting denominators where needed. Avoid simplistic average position conclusions.
4. Check relevant crawl/index/URL inspections and known releases only for implicated pages; route technical defects to technical SEO audit rather than duplicating it.
5. Form plausible hypotheses (seasonality, changed intent, indexing or content relevance), identify disconfirming evidence and prioritize low-risk next tests.
6. Report evidence, data limitations and suggested next review. No fake engagement, backlink spam or unapproved site changes.

## Responsibilities
- Junior: export authorized reports and reconcile filters.
- Mid: segment trends and investigate pages/queries.
- Senior: evaluate data bias and alternative explanations.
- Lead: prioritize interventions with actual business aims.
- Reviewer: reproduce trends and challenge causation.

## Standards and limits
Google Search Central Search Console https://developers.google.com/search/docs/monitor-debug/search-console-start/ and https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console/ (platform reports; freshness and coverage limits).
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Fictional article clicks fell with stable impressions and lower CTR on mobile; inspect page/query split and changed search display; no conclusion of ranking collapse solely from aggregate.

## Failure cases
Clicks fall after release but reporting date incomplete; conclude penalty without evidence; compare GSC clicks directly with sessions.

## Review and completion gate
Authorized report scope, reproducible segmented evidence, plausible alternatives and bounded next action, no guaranteed rankings.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

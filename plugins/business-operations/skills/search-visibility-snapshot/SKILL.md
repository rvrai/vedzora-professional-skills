---
name: search-visibility-snapshot
description: "Use when measuring reproducible observations of search result visibility for defined query/location/device contexts; not Search Console performance diagnosis or personalized ranking promises."
---

# Search Visibility Snapshot

## Purpose and inputs
Inputs: agreed target queries and public property, search surface, geography/device/language, observation period and authorized methods.

## Execution
1. Define exact queries and observation types: presence, displayed result URL/title, feature type and observed position. Treat one result page as a contextual sample, not global rank.
2. Use permitted manual or approved query tools; avoid mass scraping or circumventing access limits. Record observed timestamp, region/language/device, logged-in/personalization context where known.
3. Distinguish organic, paid, local/maps and other result modules; compare like-for-like, exclude unrelated ads or answer boxes from organic rank calculation.
4. Reconcile observations with separately authorized Search Console aggregate data; don't infer precise user counts or steady trends from sparse snapshots.
5. Report coverage and uncertainty, date, visible source URL and meaningful deltas, not fake exact rankings or guaranteed SEO results.

## Responsibilities and review

Junior: record exact query/time/context and displayed results. Mid: classify organic/paid/local modules and comparable observations. Senior: assess personalization, location and sparse sample limits. Lead: choose measurement scope and authorized method. Reviewer: independently confirm result class and uncertainty, not guaranteed rank.

## Example
A synthetic result snapshot for one local query has a map pack then three organic links; record organic position separately from displayed page order.

## Acceptance and failure cases
Comparable repeated snapshots retained; unknown geography or missing result marked uncertain; paid advertisement never reported as organic ranking.

## Official references and constraints
https://developers.google.com/search/docs/monitor-debug/search-console-start/
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

### Reference scope clarification
Search-serving context guidance https://developers.google.com/search/docs/fundamentals/how-search-works (location, language, device and feature context). Search Console report is separate aggregate evidence, not a direct observation of one result page.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

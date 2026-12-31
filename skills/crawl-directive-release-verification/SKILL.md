---
name: crawl-directive-release-verification
description: "Use when implementing or releasing specific robots, meta/X-Robots-Tag, sitemap and canonical directive changes on a website; not surveying SEO symptoms."
---

# Crawl Directive Release Verification

## Purpose and inputs
Inputs: authorized URL set, publication state, indexing intention, redirect map, render variants and exact deployment candidate.

## Execution
1. Inventory canonical public, duplicate, draft/private and retired URLs with intended status/index behavior. Access control remains independent; robots directives are not privacy protection.
2. Define consistent directives: crawl permission, indexing hints, canonical link, redirect and sitemap inclusion according to intended page state. Verify nonindex directives are discoverable where required rather than blocking crawler from seeing them.
3. Generate sitemap only from valid public canonical URLs, use absolute HTTPS addresses and accurate lastmod only when meaningful content changed. Avoid canonical targets with errors or accidental cross-environment hosts.
4. Test actual representative HTTP responses and rendered headers/meta in authorized staging; assert draft/private exclusion, redirect final target, canonical self/duplicate relationships, trailing-slash/locale variants and status.
5. After approved release, verify deployed exact URLs and sitemap; separate crawler hints from actual search-engine indexing evidence and wait for fresh verified inspection.

## Responsibilities and review

Junior: inventory intended URL classes and response fixtures. Mid: implement scoped directive matrix and tests. Senior: inspect contradictory signals, access control and release boundaries. Lead: approve exact deployment and rollback. Reviewer: independently fetch exact candidate/live URLs when authorized; distinguish signals from actual indexing.

## Example
Published article returns 200 with self-canonical and sitemap inclusion; unpublished article is excluded and access-controlled; legacy article redirects only to relevant public replacement.

## Acceptance and failure cases
Public canonical fixture passes; private/draft never in sitemap or publicly accessible; accidental localhost/staging canonical fails release gate.

## Official references and constraints
https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls ; https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

### Reference scope clarification
Official sitemap build guidance: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap . Sitemap and canonical signals are not guaranteed indexing.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

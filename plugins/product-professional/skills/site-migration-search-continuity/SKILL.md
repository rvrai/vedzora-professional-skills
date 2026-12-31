---
name: site-migration-search-continuity
description: "Use when planning a domain, CMS or URL structure migration with search visibility preservation, per-URL redirects and post-move validation."
---

# Site Migration Search Continuity

## Purpose and inputs
Inputs: approved old/new domains, actual public URL inventory, migration scope and staging/production access, performance baseline.

## Execution
1. Build old-to-new URL mapping from authorized sitemap/export/traffic records; choose relevant replacements, preserve content intent and define intentional removal rather than blanket home redirects.
2. Test target content/status and canonical before mapping permanent redirects. Avoid chains, loops, mixed environment hosts and private/draft destination exposure.
3. Update internal links, canonicals, hreflang where applicable and fresh sitemap; preserve required access/security policies. Plan certificate/DNS and rollback with separate authorization.
4. Sample high-value and edge URLs using synthetic or approved test environment; verify target status, content parity, redirect count, index directives and tracking continuity.
5. After approved move, monitor old/new properties, indexed coverage and actual traffic with timestamped evidence. Allow lag; do not promise immediate rankings or treat sessions as proof of indexing.

## Responsibilities and review

Junior: inventory old/new URLs and prior baseline. Mid: build per-URL mapping and test response/canonical chain. Senior: review content parity, cutover, rollback and index-monitoring limits. Lead: approve migration/release boundary. Reviewer: independently sample redirect targets and post-move evidence; unknown indexing stays unknown.

## Example
Old article /tutorial-a maps to equivalent new article, while obsolete campaign page has documented retired status rather than redirect to unrelated homepage.

## Acceptance and failure cases
Relevant redirect resolves to public canonical target; redirect loop or staging host => hold; missing equivalent handled explicitly.

## Official references and constraints
https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

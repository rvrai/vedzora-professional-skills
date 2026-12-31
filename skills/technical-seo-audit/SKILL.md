---
name: technical-seo-audit
description: "Audit a site's technical discoverability and indexing signals against official search guidance; not guaranteed ranking or manipulative SEO."
---

# technical seo audit

## Outcome
Return prioritized findings with reproducible URLs, observed behavior, scope, risk and verification steps.

## Workflow
1. Define allowed domain, crawl scope and public versus private pages.
2. Inspect representative pages for status, redirects, title/description, canonical, index directives, robots, sitemap, renderability and internal links.
3. Compare canonical hints versus observed search-engine state; identify contradictory directives and duplicate URLs.
4. Use authorized Search Console data if available, no invented traffic or rank.
5. Check mobile output and performance with timestamped method.
6. Preserve private/draft noindex/access control; robots is not access control.
7. Recommend changes with rollback and recheck; user approval required for live edits.

## Decision rules
| Condition | Decision |
|---|---|
| Private page | Do not index or expose |
| Canonical mismatch | Inspect source and actual redirects |
| Search Console unavailable | Label indexed status unknown |
| Spam tactic | Reject; propose genuine quality |

## Role guidance
Junior: collect URL/status evidence. Mid: audit signals and links. Senior: assess architecture/duplication. Lead: prioritize safe remediation. Independent reviewer: resample and confirm scope.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: duplicate query URL canonicalizes to clean page; private draft returns 403 with no public sitemap entry.
- Negative fixture: Reject cloaking, copied spun pages, guaranteed ranking, or robots-only protection for private data.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
Google Search Central SEO Starter Guide and spam policies (living): https://developers.google.com/search/docs/fundamentals/seo-starter-guide ; https://developers.google.com/search/docs/essentials/spam-policies

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.

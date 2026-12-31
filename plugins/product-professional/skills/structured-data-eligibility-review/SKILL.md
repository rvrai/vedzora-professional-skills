---
name: structured-data-eligibility-review
description: "Use when implementing or testing JSON-LD structured data for search discovery and rich-result eligibility; not general technical SEO auditing."
---

# Structured Data Eligibility Review

## Purpose and inputs
Inputs: public canonical page, visible factual content, intended search feature, current official feature requirements and content owner.

## Execution
1. Choose the applicable Schema.org type and current search-provider supported feature; distinguish generic schema validity from rich-result eligibility.
2. Map properties only to verified visible content on the same page; use actual business/product identifiers, currency and availability. Do not invent ratings, reviews, FAQ, certification or availability.
3. Generate safe JSON-LD with proper serialization and canonical identifiers; do not construct script via unescaped user input. Keep markup synchronized with published content and locale.
4. Validate syntax and applicable required fields, compare rendered markup to visible page and test canonical public URL in approved tools. Do not expose drafts/private records or assume a valid result guarantees display.
5. Monitor enhancement errors and content drift; only approved live changes, rollback if markup misrepresents visible facts.

## Responsibilities and review

Junior: inventory visible page facts and applicable schema fields. Mid: create serialized markup and test parity. Senior: review provider eligibility, serialization security and stale fields. Lead: approve scoped release. Reviewer: independently validate exact deployed markup/content and distinguish eligibility from actual appearance.

## Example
A real public product page lists stock and price; JSON-LD uses exactly those values, no fabricated rating or price range.

## Acceptance and failure cases
Valid public page and markup agree; unsupported/missing required property => hold; fictional 5-star review or private information never included.

## Official references and constraints
https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data ; https://schema.org/
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

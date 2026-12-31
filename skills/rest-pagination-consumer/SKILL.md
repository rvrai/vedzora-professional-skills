---
name: rest-pagination-consumer
description: "Implement bounded REST pagination consumption with cursor/link handling, deduplication and completeness evidence; not generic API contract design."
---

# rest pagination consumer

## Workflow
1. Read provider's exact pagination fields, link semantics, page-size limits, ordering and consistency model.
2. Follow documented next link or opaque cursor rather than synthesizing new offsets if not supported.
3. Track seen cursor/page IDs to detect cycles, impose caller-approved bounds and respect rate limits.
4. Handle empty page with next cursor, duplicate rows, partial failures and stable key dedup per contract; preserve ordering where meaningful.
5. Don't treat count as exhaustive without actual traversal completion, and distinguish snapshot vs changing dataset.
6. Avoid automatically following credential-bearing links to unrelated domains.
7. Test zero/one/multi page, duplicate/cycle and failed next request.

## Decision rules
| Condition | Decision |
|---|---|
| Opaque cursor | Use as supplied |
| Repeated cursor | Stop and report cycle |
| Partial response failure | Mark incomplete |
| Next URL changes origin | Verify approved destination before auth |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
Synthetic pages A:[1,2], B:[2,3], terminal -> distinct [1,2,3] preserving order; if B->A cycle stop incomplete.

Negative: stop merely at first empty page while next cursor exists or carry credentials to arbitrary link.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
REST/API: GitHub REST pagination example (provider-specific, recheck actual API): https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

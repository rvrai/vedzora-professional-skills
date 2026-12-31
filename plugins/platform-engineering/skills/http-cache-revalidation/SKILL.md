---
name: http-cache-revalidation
description: "Design or diagnose HTTP cache behavior, ETags, revalidation and content visibility; not SEO or authentication design."
---

# http cache revalidation

## Workflow
1. Inventory resource types and intended audience, cache layers (browser/CDN/origin), headers and validators.
2. Choose cache policy by mutability and data sensitivity; private/user-specific responses must not cross accounts or accidentally be stored in shared caches.
3. Understand no-cache as requiring revalidation, not no-store.
4. For immutable versioned assets use explicit versioning and appropriate TTL, for mutable resources choose validator and revalidation.
5. Respect Vary keys and authorization context.
6. Verify 200/304 behavior, cache key isolation, update and purge behavior as applicable, and actual headers through each layer.
7. Never purge production without approval.

## Decision rules
| Condition | Decision |
|---|---|
| User-specific sensitive response | Avoid shared storage, verify private/no-store as appropriate |
| Versioned static asset | Long cache if immutable |
| Mutable resource | Validator/revalidate |
| Cache invalidation required | Approve scoped purge |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic ETag v1 with If-None-Match returns 304; v2 returns 200/new body; negative: shared cache serves one account's private dashboard to another.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Frontend/backend. Original workflow informed by primary documentation: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching ; https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Conditional_requests ; normative HTTP caching RFC 9111: https://www.rfc-editor.org/rfc/rfc9111.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

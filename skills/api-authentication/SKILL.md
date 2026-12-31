---
name: api-authentication
description: "Use when designing or auditing authentication middleware, protected APIs, sessions, access tokens, logout, credential handling or service-to-service identity."
---

# Api Authentication

## Purpose and inputs
Authentication establishes principal and context; authorization still needs explicit checks for each action. No protected route may trust an unauthenticated identity header.

## Execution
1. Inventory all routes/methods and classify intentional public endpoints versus protected operations; include alternate versions, WebSockets, downloads, internal callbacks and new routes.
2. Select existing trusted identity/session mechanisms and document credential handling, expiry, revocation, audience, issuer and replay expectations; verify provider docs for chosen protocol.
3. Apply fail-closed default for protected routes; centralize credential validation, derive identity server-side, and keep tokens out of URLs and logs. Separate machine credentials and user sessions.
4. For cookies, verify Secure/HttpOnly/SameSite policy and CSRF protection appropriate to deployment; for bearer tokens, validate cryptographic signature/issuer/audience/lifetime and allowed algorithm via maintained library.
5. Test unauthenticated, malformed, expired, wrong audience/issuer, revoked when supported, and direct access to each protected route. Ensure no data or side effect and consistent safe response. Test login/logout and legitimate access.
6. Verify route coverage against actual runtime registration and test environment, document intentional exceptions, and re-run on new route additions.

## Responsibilities
- Junior: route/access inventory and synthetic credentials fixtures.
- Mid: integrate trusted middleware and route protection.
- Senior: evaluate identity trust, session lifecycle, CSRF and token boundary.
- Lead: own identity architecture and operational key rotation/exception policy.
- Reviewer: independently exercise routes with missing or invalid identity.

## Standards and limits
OWASP API Security Top 10 2023 API2 https://api-security.owasp.org/editions/2023/en/0x11-t10/; NIST SP 800-63B-4 https://pages.nist.gov/800-63-4/sp800-63b.html (digital identity guidance; required applicability depends on policy); RFC 8725 JWT BCP https://www.rfc-editor.org/rfc/rfc8725.html for JWT; ASVS 5.0.0 https://asvs.owasp.org/downloads/.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A synthetic account can access profile and logout. A protected report endpoint denies missing or expired token, wrong audience and invalid session after logout according to session policy. A health endpoint returns only minimal non-sensitive status when intentionally public.

## Failure cases
UI redirects unauthenticated visitors but API handler returns protected data directly; middleware omitted on newly added method; accepting token algorithm from untrusted input without allowed policy.

## Review and completion gate
Complete route registry and classifications, trusted auth config with secrets redacted, positive and negative route matrix, actual session/identity evidence, explicit exceptions.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).

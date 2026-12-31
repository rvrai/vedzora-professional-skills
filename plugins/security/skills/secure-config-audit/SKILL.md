---
name: secure-config-audit
description: "Use when checking deployed environment security settings, HTTPS, TLS, CORS, browser headers, production debug behavior, admin exposure or configuration drift."
---

# Secure Config Audit

## Purpose and inputs
Evaluate effective runtime configuration at the actual authorized environment rather than trusting source defaults. Do not change production settings or DNS without approval.

## Execution
1. Record deployment flavor, exact endpoints/build, reverse proxy boundaries and expected public/private surfaces. Compare approved configuration to effective state; never expose secret values.
2. Verify HTTPS certificate and expected redirects, TLS policy, secure cookies, and mixed-content behavior. Consider HSTS rollout safety and subdomain readiness before broad enforcement.
3. Check explicit CORS origin/method/header policy for credentialed requests; reject unexpected origins. CORS is a browser read control, not access control; check CSRF separately.
4. Inspect context-appropriate security headers (CSP including frame policy, nosniff, referrer and permissions policies where relevant); test actual response, not merely middleware configuration. Evaluate CSP report-only vs enforced.
5. Confirm production debug/error behavior disables internal stack traces, unsafe dev endpoints, default credentials and diagnostic leaks. Admin routes remain server-authorized even if not linked.
6. With approved scoped requests, verify headers, redirects, denied origins and error response in each deployment flavor; distinguish local development exceptions from hosted environments. Document drift, rollback and retest.

## Responsibilities
- Junior: collect sanitized runtime header and route evidence.
- Mid: align effective headers/CORS/debug policy with approved config.
- Senior: reason through proxy, cookie/CSRF and CSP tradeoffs.
- Lead: own environment governance and safe rollout/rollback.
- Reviewer: independently verify effective hosted response and denied requests.

## Standards and limits
ASVS 5.0.0 https://asvs.owasp.org/downloads/; OWASP API8 security misconfiguration https://api-security.owasp.org/editions/2023/en/0x11-t10/; Fetch Standard CORS https://fetch.spec.whatwg.org/ (living); RFC 6797 HSTS https://www.rfc-editor.org/rfc/rfc6797.html; CSP Level 3 https://www.w3.org/TR/CSP3/ (working specification; verify actual support).
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
Synthetic staged origin accepts credentialed cross-origin request only from explicit test client; unknown origin receives no allowed credentialed response; unauthenticated direct admin request is denied independently. An intentional server error returns safe correlation ID without stack.

## Failure cases
Wildcard origin plus credentialed intent; report-only CSP mistaken for enforced; dev server URLs or stack traces in public API; hidden /admin route treated as protected.

## Review and completion gate
Environment/config matrix, actual sanitized runtime response and TLS verification, denied origins/role/error tests, rollout and rollback notes, no claimed check from static defaults alone.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).

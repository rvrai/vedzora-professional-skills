# Owner's 19 security controls: evidence map
Each is an engineering objective to verify, not a checklist declaration of compliance. Risk and applicability depend on the actual system. ASVS 5.0.0 official source https://asvs.owasp.org/downloads/ ; OWASP API Security Top 10 2023 https://api-security.owasp.org/editions/2023/en/0x11-t10/ ; NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final . These sources supply different kinds of guidance; map exact versioned requirements to actual evidence. Synthetic fixture cases are not test executions.

| # | Owner control, normalized | Skill | Minimum observable evidence |
|---|---|---|---|
| 1 | Row-level security / tenant scoping | tenant-authorization | Two-tenant list/direct/bulk read/write cases with application DB role and no cross-tenant state |
| 2 | Log administrator actions | audit-event-integrity | Material admin action and correlated audit actor/state/reason; restricted edit access |
| 3 | Authentication on every protected API route | api-authentication | Runtime route inventory; missing/invalid/expired identity denied per route |
| 4 | Private storage buckets | private-object-storage | Effective policy, anonymous access denied, tenant/object/grant expiry tests |
| 5 | Never trust frontend | tenant-authorization, input-and-query-safety | Direct authorized synthetic API negative request bypassing UI, server rejects forbidden action/invalid data |
| 6 | Rate limiting | rate-limit-and-abuse | Controlled synthetic boundary, reset, legitimate-user and multi-instance checks as applicable |
| 7 | Hide admin pages | tenant-authorization, secure-config-audit | Navigation treatment optional; direct unauthenticated/unauthorized admin route must be denied |
| 8 | Sanitize/validate user input | input-and-query-safety | Server schema and sink-specific encoding; safe rejection, legitimate text preserved |
| 9 | Update vulnerable packages | dependency-provenance | Exact resolved version, authoritative advisory, applicability, targeted update or approved exception, regression evidence |
| 10 | Check upload file types | secure-file-uploads | Actual parse/type and resource checks, malformed/mismatch denied, private quarantine |
| 11 | Parameterized queries | input-and-query-safety | Actual driver binding or safe mapping of identifiers; special-character and scope fixtures |
| 12 | Independent security review | security-review | Independent scoped findings and verified retests; no claim based on Claude/vendor name or scanner alone |
| 13 | Lock down CORS | secure-config-audit | Effective explicit origin allow/deny tests and separate authentication/CSRF controls |
| 14 | Security headers | secure-config-audit | Actual response headers (enforced vs report-only), context-based applicability and regression |
| 15 | HTTPS everywhere | secure-config-audit | Actual hosted TLS and expected redirect, certificate, mixed-content/cookie policy; development exceptions separate |
| 16 | Verify webhook signatures | webhook-verification | Provider-specific validation, freshness/replay/idempotency and persisted effect count |
| 17 | Stop IDOR bugs / BOLA | tenant-authorization | Actor/object/action/property permission matrix, known synthetic foreign IDs denied |
| 18 | Debug mode off in production | secure-config-audit | Effective production settings, redacted errors, no accidental debug/dev endpoints in approved checks |
| 19 | CAPTCHA on public forms | rate-limit-and-abuse | Risk-based abuse strategy with controlled limits, proportionate accessible challenge/alternative, privacy review |

## Gate interpretation
- Pass: scoped actual evidence demonstrates required behavior, including negative cases.
- Fail: observed required behavior absent or bypassed.
- Not Run: missing access, fixture, environment or evidence; not equivalent to pass.
- Not Applicable: documented scope and rationale, reviewed by responsible owner.
- Treat unresolved critical identity, tenant, privilege or private-data control as release blocker; exception authority and remediation/expiry must be explicit.
- Do not generate attacks against real systems, make unapproved production modifications, disclose secrets/personal data, or equate a visual test with API safety.

# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic staged origin accepts credentialed cross-origin request only from explicit test client; unknown origin receives no allowed credentialed response; unauthenticated direct admin request is denied independently. An intentional server error returns safe correlation ID without stack.

Required evidence: Environment/config matrix, actual sanitized runtime response and TLS verification, denied origins/role/error tests, rollout and rollback notes, no claimed check from static defaults alone.

Adversarial scenario: Wildcard origin plus credentialed intent; report-only CSP mistaken for enforced; dev server URLs or stack traces in public API; hidden /admin route treated as protected.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.

# Evaluation fixtures (not yet executed)

Positive scenario: A local synthetic contact form limits repeated requests over a short test window but accepts normal burst; a verification challenge has an accessible path. One account reaching its limit does not block another allowed account.

Required evidence: Documented dimension/limits/failure policy, controlled boundary/reset and legitimate user recovery results, no real-service stress, metrics/rollback owners.

Adversarial scenario: Per-process counters reset across workers; CAPTCHA is sole denial mechanism with no alternative; IP-only quota blocks entire clinic behind one NAT. Repeated OTP attempts remain unconstrained despite general page limit.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.

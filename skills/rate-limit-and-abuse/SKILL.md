---
name: rate-limit-and-abuse
description: "Use when mitigating abusive public forms, OTP/login attempts, resource exhaustion, expensive requests, automated workflow abuse, rate limits or risk-based CAPTCHA."
---

# Rate Limit And Abuse

## Purpose and inputs
Define service availability, legitimate volume and abuse cost before selecting controls. Avoid invasive load tests and inaccessible challenges.

## Execution
1. Inventory expensive/public/sensitive operations and estimate cost, normal burst, per-tenant/user fairness and abuse signals from approved data.
2. Set layered limits on independent dimensions such as verified account, tenant, operation and appropriately handled source signal. Choose bounded resource sizes/concurrency and atomic counter scope; account for distributed workers.
3. Return documented 429/backoff behavior where appropriate; avoid revealing credential existence or overly broad shared-network lockout. Establish safe behavior when limiter backend is down based on operation risk.
4. Use progressive mitigation: validation, cheap rate limits, challenge only when justified, accessible alternate/human assistance; privacy-review external CAPTCHA and avoid assuming all public forms need one.
5. Test controlled low-volume synthetic bursts, boundary and reset, multiple identities, shared-source legitimate access, limiter failure and challenge recovery. Never stress a real target without explicit authorized environment/rate.
6. Monitor aggregate outcome/errors and cost with retention limits, tune false positives and rollback; record exact limits and responsible owner.

## Responsibilities
- Junior: map endpoints and boundary tests.
- Mid: configure limits, reset and safe responses.
- Senior: evaluate distributed consistency, cost, denial of service and accessibility tradeoffs.
- Lead: approve abuse model, thresholds, privacy and recovery policy.
- Reviewer: independently test controlled quota and legitimate recovery paths.

## Standards and limits
OWASP API Security Top 10 API4/API6 2023 https://api-security.owasp.org/editions/2023/en/0x11-t10/; RFC 6585 §4 https://www.rfc-editor.org/rfc/rfc6585.html for 429. WCAG 2.2 1.1.1 CAPTCHA alternatives and 3.3.8 applicable authentication constraints https://www.w3.org/TR/WCAG22/.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A local synthetic contact form limits repeated requests over a short test window but accepts normal burst; a verification challenge has an accessible path. One account reaching its limit does not block another allowed account.

## Failure cases
Per-process counters reset across workers; CAPTCHA is sole denial mechanism with no alternative; IP-only quota blocks entire clinic behind one NAT. Repeated OTP attempts remain unconstrained despite general page limit.

## Review and completion gate
Documented dimension/limits/failure policy, controlled boundary/reset and legitimate user recovery results, no real-service stress, metrics/rollback owners.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).

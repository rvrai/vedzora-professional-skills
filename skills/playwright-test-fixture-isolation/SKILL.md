---
name: playwright-test-fixture-isolation
description: "Design repeatable Playwright test fixtures, isolated browser contexts and retry discipline; not user journey test design."
---

# playwright test fixture isolation

## Workflow
1. Read existing Playwright version, fixtures, projects and environment.
2. Create fresh browser context per test where defaults allow, isolate user/storage/database fixtures and avoid shared mutable accounts.
3. Use setup/teardown and stable test data; ensure cleanup runs on failure.
4. Prefer scoped assertions and deterministic waits over sleep; preserve traces/screenshots only as needed, redact personal data.
5. Distinguish retries from passing first run; investigate flaky tests rather than hiding failures.
6. Do not test production with live customer data or execute destructive scenarios without explicit authorization.

## Decision rules
| Condition | Decision |
|---|---|
| Shared mutable state | Isolate/reset fixture |
| Retry passes | Report flaky, investigate |
| Unstable timing | Use observable condition |
| Production target | Require explicit safe authorization |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic parallel tests use separate browser contexts and mock carts; failure in one does not contaminate other. Negative: reuse same cart account and mask race with retries.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: QA. Original workflow informed by primary documentation: https://playwright.dev/docs/test-fixtures ; https://playwright.dev/docs/browser-contexts ; https://playwright.dev/docs/test-retries.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

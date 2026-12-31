---
name: browser-journey-testing
description: "Use when validating deployed or local web user journeys through a real browser, including authentication, UI integration, redirects, failures and role permissions."
---

# Browser Journey Testing

## Purpose and inputs
Test the agreed environment and real user-visible outcomes. Use synthetic data and least-privilege accounts; do not touch external production records without authorization.

## Execution
1. Record base URL, environment label, build identity if available, synthetic accounts, supported browser and approved task scope.
2. Prepare deterministic fixture and expected observable checkpoints; use semantic role/label selectors rather than arbitrary timing or brittle DOM position.
3. Execute actual navigation, inputs and actions; verify resulting URL, visible state and authoritative result when authorized, not just an HTTP 200.
4. Test failure and recovery: bad input, denied role, expired session, slow/failed request, refresh and back navigation as applicable.
5. Capture sanitized screenshot/trace and exact repro; check console/network errors where relevant without storing auth tokens; clean up approved synthetic fixtures.
6. Re-run repaired flow with fresh state, record pass/fail/not run by test case; don't infer deployed verification from local tests.

## Responsibilities
- Junior: record browser/version and execute scripted checkpoints.
- Mid: automate stable journey selectors and fixture isolation.
- Senior: test role boundaries, session/redirect/retry and browser differences.
- Lead: own environment access, scope and release gate.
- Reviewer: replay actual route from fresh session and inspect negative evidence.

## Standards and limits
Playwright documentation https://playwright.dev/docs/best-practices (tool guidance; match installed version, not a normative standard). WCAG 2.2 https://www.w3.org/TR/WCAG22/ when accessibility in scope. NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.8 runnable verification.


## Example
In an isolated synthetic app, admin selects branch and opens its dashboard. Assert hosted expected URL, branch identity and expected visible dashboard after OTP; another tenant is blocked. Test session expiry returns safe login, not stale page.

## Failure cases
A test clicks Submit then asserts button hidden but no success record; redirect points to localhost from a public test site; browser console shows unhandled error while test says passed. Fail accordingly.

## Review and completion gate
Environment/build identity, test matrix with actual URL and user outcome, sanitized evidence, positive and permission/failure results, explicit unrun paths and cleanup status.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

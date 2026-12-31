---
name: flaky-test-triage
description: "Use when diagnosing non-deterministic or intermittently failing automated tests, distinguishing product race from harness/environment instability."
---

# Flaky Test Triage

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Capture exact failed run, version, test order, seed, environment, timing and logs. Do not immediately rerun until evidence preserved.
2. Reproduce using bounded repeated runs in isolated test environment, same configuration; classify intermittent failure, persistent defect, timeout or infrastructure issue. Avoid paid-run churn.
3. Compare execution ordering, clock/timezone, shared state, dependency health, asynchronous event conditions and randomized data. Test one factor at a time with controls.
4. Fix root cause: isolate fixtures, use condition-based wait, deterministic clock/seed or correct product concurrency. Retry only if documented and doesn't obscure failure.
5. Run original trigger and nearby negative controls, track failure count/attempts and confidence; quarantine only with owner, impact, expiry and alternate acceptance coverage.
6. Report exact evidence and residual flakiness. A passing rerun is not proof of fix, and disabling failing tests is not acceptance.

## Responsibilities
- Junior: preserve logs and test identity.
- Mid: isolate order/fixture/time dependencies.
- Senior: distinguish product race from harness weakness.
- Lead: own quarantine/expiry and release influence.
- Reviewer: reproduce trigger, verify failure-rate evidence and retest.

## Standards and limits
Playwright best practices https://playwright.dev/docs/best-practices and retries https://playwright.dev/docs/test-retries (if applicable); NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.8.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic test assumes prior test seeded same record and fails when run alone. Replace with per-test fixture, verify independent order and no stale dependency.

## Failure cases
Add unconditional sleep/retries or skip test; mark first rerun green as resolved; use costly CI repetition without bounded plan.

## Review and completion gate
Failure trace, bounded reproduction counts/config, explained root cause, isolated retest/negative controls, documented quarantine if needed.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

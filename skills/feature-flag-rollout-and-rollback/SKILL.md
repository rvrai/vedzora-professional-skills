---
name: feature-flag-rollout-and-rollback
description: "Use when designing controlled feature exposure, kill switch, canary or rollback strategy for a change without assuming a deployment or flag flip is authorized."
---

# Feature Flag Rollout And Rollback

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Identify intended feature, affected cohorts, dependencies, irreversible operations and minimum compatibility; confirm flag authority, default and environment scope.
2. Choose flag semantics/server ownership; ensure authorization remains independent of feature visibility. Define stable cohort assignment and privacy-safe evaluation.
3. Specify measurable rollout stages, success/error/latency guardrails, stop conditions, rollback/disable behavior and data compatibility for both old/new code paths.
4. Test flag off/on, wrong environment/default, unavailable service, role/tenant boundaries, concurrent sessions and rollback in isolated synthetic environment. Check state transitions and irreversible migrations separately.
5. Prepare operational runbook, monitoring and owner approvals; no production flag change, deployment or cost without specific authority. Verify rollback artifact exists and can be restored in scope.
6. After authorized rollout, observe actual selected cohort/metrics, stop per criteria and report outcome; retire flags when ownership-approved and safe.

## Responsibilities
- Junior: document flag states and fixture cases.
- Mid: implement safe default and state tests.
- Senior: analyze cohort, backward data compatibility and rollback failure.
- Lead: approve stage gates/owners and risk decisions.
- Reviewer: independently confirm both state paths and disable behavior.

## Standards and limits
OpenFeature specification https://openfeature.dev/specification/ (flag evaluation semantics where used); Google SRE Workbook canarying https://sre.google/workbook/canarying-releases/ (practitioner guidance, apply actual policy).
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic UI new search enabled for test role; server access rules unchanged. Disable restores old path, old records readable, metrics compared. Migration incompatible with old path held for separate plan.

## Failure cases
Feature flag hides button but API unauthorized access allowed; flag off cannot undo destructive migration; production cohort exposed without approval.

## Review and completion gate
Flag state/cohort table, approved guardrails, off/on/error/rollback tests and exact artifact/environment evidence; real rollout status explicit.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

---
name: ci-quality-evidence-review
description: "Use when interpreting CI test/build results, artifact evidence, skipped checks, coverage or failed gates for an exact candidate rather than editing CI workflow configuration."
---

# Ci Quality Evidence Review

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Identify exact commit/build/artifact digest, required checks, workflow event and matrix. Confirm branch and environment match reviewed change.
2. Collect actual job outcomes, test counts, failures, skipped/filtered cases, reruns, tool versions and artifact metadata. Never rely on overall green icon alone.
3. Compare executed suite to acceptance matrix and changed risk; inspect dependency setup, mocks, disabled assertions and coverage denominator. Label job cancelled, skipped, flaky or unrun accurately.
4. Validate report links/retention and artifact digest/attestation where available; redact secrets. Do not assume artifact belongs to latest commit unless evidence binds it.
5. Reproduce unresolved failures locally or authorized CI where cost allows; avoid repeated paid runs or unapproved workflow changes. Hold release if critical check is missing.
6. Report pass/fail/not run by check with exact evidence, owner and next action; independent review must distinguish quality evidence from deployment approval.

## Responsibilities
- Junior: reconcile required check/job rows.
- Mid: inspect logs and exact artifact provenance.
- Senior: challenge skipped tests, branch mismatches and coverage validity.
- Lead: own release evidence gate and exceptions.
- Reviewer: independently cross-check exact commit/report and negative gate.

## Standards and limits
GitHub Actions workflow artifacts https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts ; NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.8.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic PR shows green unit job, skipped browser suite, artifact generated for previous commit. Mark unit pass scoped, browser not run, artifact wrong revision, hold overall acceptance.

## Failure cases
Treat skipped job as pass; quote historical coverage as present; rerun paid CI repeatedly; claim deployed verification from local lint.

## Review and completion gate
Exact commit/run/check/artifact matrix, counts and skipped/retry evidence, required gate status, blockers and cost-aware next action.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

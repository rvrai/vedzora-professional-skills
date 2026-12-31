---
name: code-review
description: "Use when assessing proposed code changes, pull requests, patches or regression risks for actionable defects; not for style-only rewrites."
---

# Code Review

## Purpose and inputs
Review requirements and exact diff. Findings must identify reproducible defect, affected behavior and evidence. Do not assume a green pipeline proves correctness.

## Execution
1. Read approved scope, relevant project conventions, baseline and diff; identify changed public behavior, permissions, persistence and external effects.
2. Trace affected callers/branches and data flow to distinguish actual new regressions from historical issues.
3. Inspect failure paths, boundaries, risky input, concurrency, auth, performance and backward compatibility proportionate to change.
4. Examine tests, reproduce likely defects with focused authorized tests or concrete static path; state when unavailable.
5. Report actionable findings by severity, file/line, scenario, expected vs actual and targeted correction. Separate question/uncertainty from confirmed defect.
6. Recheck revised diff and tests; verdict accepts only scoped evidence and outstanding material defects/risks are listed.

## Responsibilities
- Junior: examine changed files and run focused tests.
- Mid: trace callers, data boundaries and missing negative tests.
- Senior: analyze security, migration and race risks; validate findings.
- Lead: coordinate independent review, own release/exception decisions.
- Reviewer: reproduce material findings or withdraw unsupported claims.

## Standards and limits
NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.7 (review/analyze human-readable code), PW.8 (test executable code); OWASP ASVS 5.0.0 https://asvs.owasp.org/downloads/ where applicable; neither is satisfied by a review label alone.


## Example
Patch adds GET /orders/{id}; caller filters UI list but handler retrieves any order by ID. Show role A retrieving synthetic order owned by B; cite handler and missing scope; block until actual server-side guard and test pass.

## Failure cases
Comment on variable naming while missing unauthorized data read; reporting potential bug as confirmed without path; requiring unrelated rewrite blocks scope unnecessarily.

## Review and completion gate
Exact diff/commit, ordered attributable findings with evidence, targeted positive/negative regression result, open blockers and clear scoped verdict.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

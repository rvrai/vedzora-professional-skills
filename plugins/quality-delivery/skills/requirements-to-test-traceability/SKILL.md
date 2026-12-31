---
name: requirements-to-test-traceability
description: "Use when constructing test evidence matrices linking functional requirements and risks to actual acceptance scenarios and execution results, not drafting the product requirements themselves."
---

# Requirements To Test Traceability

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Read approved requirements/acceptance version, roles and risk classification. Assign stable IDs and preserve source wording/authority, not improvised requirements.
2. Map each requirement to observable positive, negative, permission, data and edge-case scenarios proportionate to risk; identify shared coverage without counting duplicate case as distinct functional proof.
3. Specify environment/build, fixture, expected behavior, authoritative evidence and owner for each test. Separate unit, contract, integration, browser and manual context.
4. Run approved cases, record pass/fail/not run/NA with reason, exact test identity and evidence. Verify execution coverage rather than planned count.
5. Identify uncovered requirements, stale evidence, blocked dependencies and changed requirements; don't use overall percentage without known denominator and weighting.
6. Report scoped readiness with critical blockers, evidence links and action owners; change approval and release authority remain separate.

## Responsibilities
- Junior: populate IDs and case matrix.
- Mid: map functional/negative scenarios and results.
- Senior: challenge risk coverage and evidence validity.
- Lead: own scope, blocker policy and waivers.
- Reviewer: independently trace critical requirement to actual observed execution.

## Standards and limits
NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.8 ; OWASP ASVS 5.0.0 https://asvs.owasp.org/downloads/ for versioned technical controls where relevant.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic booking requirements include non-overlap, denied tenant, expiry and valid booking; only valid test executed. Matrix says 1 pass, three not run, no release-ready assertion.

## Failure cases
Count lint as four functional passes; mark unrun as pass; replace original requirement with easier version; generic percentage without denominator.

## Review and completion gate
Versioned requirement-to-case map, actual execution evidence incl critical negative scenarios, explicit unrun/NA/blockers and no unsupported readiness.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

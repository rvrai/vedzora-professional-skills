---
name: property-based-test-design
description: "Use when verifying general invariants over many generated inputs, including parsing, transformation, collection or arithmetic logic, beyond a small list of examples."
---

# Property Based Test Design

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. State a meaningful invariant independent of implementation: preservation, round trip, monotonicity, idempotence, bounds or equivalence under documented domain.
2. Specify valid/invalid domain partitions, generator limits and input distribution; use synthetic data and deterministic seed. Ensure generated cases include meaningful boundaries.
3. Implement oracle from simple trusted rule or inverse operation; do not reuse same production logic as expected result. Include ordinary example tests for interpretation.
4. Run bounded cases in isolated local process; record seed/count and minimize failure preserving reproducibility. Avoid large unbounded allocations or external targets.
5. Challenge invariant with known incorrect implementation or deliberately invalid case to show test sensitivity. Separate expected rejection from unexpected exception.
6. Report tested property and domain, seed, counterexample and limitations; no proof over unbounded domain from finite samples.

## Responsibilities
- Junior: write generator and sample properties.
- Mid: build independent oracle and failing edge case.
- Senior: assess distribution, preconditions and false properties.
- Lead: prioritize high-risk invariants and test budget.
- Reviewer: reproduce seed/counterexample and confirm test detects defect.

## Standards and limits
Hypothesis official documentation https://hypothesis.readthedocs.io/en/latest/ (match installed version; no dependency required for simple deterministic fixture); Python random documentation https://docs.python.org/3/library/random.html for reproducible local seeds.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic quantity normalization outputs non-negative sorted unique integers; generated valid lists checked for order, membership and idempotence. A broken duplicate-retaining variant fails.

## Failure cases
Invariant says function equals itself; generator excludes zeros/duplicates; random failing case has no seed; claim mathematical proof from 100 trials.

## Review and completion gate
Explicit invariant, domain/seed/count, independent oracle, reproducible failing/minimized case, negative control and scoped limitations.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

A dependency-free local synthetic demo is at [reviewable Python example](examples/test_demo.py.txt). The exact optional standalone demo is available in the full source checkout: run `python tooling/examples/property-based-test-design.py` explicitly after review. The packaged skill contains source text only and does not execute it. It demonstrates this particular invariant only, not a complete compliance test or behavioral evaluation of the skill.

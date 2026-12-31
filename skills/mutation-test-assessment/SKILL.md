---
name: mutation-test-assessment
description: "Use when evaluating whether existing tests detect meaningful behavior changes through isolated mutation experiments, not rewriting production code."
---

# Mutation Test Assessment

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Choose high-risk function/guard and baseline test suite; verify baseline passes on exact commit. Define intended invariants and eligible mutation scope.
2. Create isolated disposable variant or use approved tool; choose semantically meaningful mutation such as boundary comparison, omitted null guard, wrong calculation. Never mutate shared production or deploy.
3. Run scoped tests with same configuration; classify killed, survived, timeout, invalid compile or equivalent only with justification.
4. Investigate surviving mutants to identify missing behavioral assertions. Add test targeting observable behavior, not mutant implementation details.
5. Re-run baseline and mutated variant; confirm new test passes correct behavior and fails incorrect variant, preserve original files unchanged after experiment.
6. Report exact mutated operator/location, outcome and evidence; score valid relevant mutants only with denominator and separately record excluded equivalents/timeouts.

## Responsibilities
- Junior: run baseline and isolated mutants.
- Mid: strengthen observable assertions.
- Senior: choose meaningful mutation set, assess equivalents.
- Lead: allocate risk-based testing budget.
- Reviewer: confirm same baseline, survivor reasoning and cleanup.

## Standards and limits
Stryker mutation testing docs https://stryker-mutator.io/docs/ (tool-specific; verify installed version), PIT https://pitest.org/ (Java tool). No comprehensive mutation score guarantee from focused samples.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic discount eligibility uses >= threshold. A boundary mutation > survives original above/below tests; add exact threshold test to kill mutation while baseline still passes.

## Failure cases
Treat compile error as killed behavioral mutation; edit shared file and accidentally commit mutation; inflate score by deleting hard cases.

## Review and completion gate
Baseline green, isolated mutant definitions and results, surviving-case improvements, baseline retest and verified no original changes.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

A dependency-free local synthetic demo is at [reviewable Python example](examples/test_demo.py.txt). The exact optional standalone demo is available in the full source checkout: run `python tooling/examples/mutation-test-assessment.py` explicitly after review. The packaged skill contains source text only and does not execute it. It demonstrates this particular invariant only, not a complete compliance test or behavioral evaluation of the skill.

---
name: systematic-fault-isolation
description: "Use when diagnosing a reproducible defect across layers, unknown root cause, intermittent behavior or regression beyond a straightforward Git bisect or single-stack profiler."
---

# Systematic Fault Isolation

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Confirm expected versus observed behavior, exact environment/build, scope and first reproducible scenario. Preserve current state and avoid speculative changes.
2. Capture minimal sanitized evidence: input, outputs, timestamps, relevant logs/errors and affected boundaries. Separate observed fact from hypothesis.
3. Enumerate plausible causes ranked by evidence; design smallest discriminating test per hypothesis, changing one variable where possible. Use authorized isolated environment and synthetic data.
4. Trace from visible symptom through actual interface, state, dependency and authoritative storage; test failure conditions and inspect first divergence, not later symptom.
5. Reproduce root cause with focused fixture before correction when practical; implement bounded fix and compare correct/incorrect behavior. Don't weaken assertions or suppress error as substitute.
6. Rerun exact repro plus nearby negative and regression cases, state root cause confidence and remaining uncertainty; stop when acceptance evidence achieved rather than recursive analysis.

## Responsibilities
- Junior: reproduce and capture evidence.
- Mid: design discriminating tests and bounded fix.
- Senior: trace cross-layer causality and eliminate competing causes.
- Lead: own scope, risk and recovery priorities.
- Reviewer: independently reproduce defect and retest change.

## Standards and limits
NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.8 ; stack-specific official diagnostic docs and actual logs define evidence. Git bisect https://git-scm.com/docs/git-bisect can support a historical regression, not all faults.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic web page blank after login. Compare hosted redirect and configured server endpoint; first divergence points to localhost URL in effective deployed config. Fix environment resolver and verify hosted route, test wrong-flavor fail closed.

## Failure cases
Change CSS because screenshot blank while network redirect wrong; hide exception; test only happy response unrelated to observed problem.

## Review and completion gate
Exact repro, hypotheses with discriminating evidence, scoped root-cause correction, original and nearby regression evidence or explicit hold.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

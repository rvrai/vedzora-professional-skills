---
name: dependency-boundary-review
description: "Use when auditing package/module dependency direction, circular imports, coupling, public interfaces, component ownership or layering violations."
---

# Dependency Boundary Review

## Purpose and inputs
Dependencies should follow documented authority and ownership, not simply existing folder placement. Assess runtime as well as static graph.

## Execution
1. Build a package/module graph including source imports, dynamic calls, database access, build-time and runtime dependencies.
2. Map domain ownership, stable public interface and permitted dependency edges; distinguish dependency inversion from arbitrary interface proliferation.
3. Identify cycles, cross-domain internal imports, transitive platform coupling and data-owner violations; use source evidence.
4. Assess blast radius and migration options; prefer a clear owner/public interface or events only where the semantics justify them.
5. Propose smallest seam and add boundary tests/lints; keep business constraints at owner, not duplicated in callers.
6. Recompute graph and test relevant runtime flows; record dependency changes and deliberate exceptions.

## Responsibilities
- Junior: enumerate edges and import evidence.
- Mid: refactor an illegal import behind owned interface.
- Senior: solve cycles and runtime coupling without hidden global state.
- Lead: define boundary governance and exception expiry.
- Reviewer: independently confirm graph, permitted edges and changed runtime paths.

## Standards and limits
NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final (secure component provenance and integration practices). SPDX specification https://spdx.github.io/spdx-spec/v2.3/ addresses dependency metadata, not architectural coupling; use repository boundary rules for allowed directions.


## Example
A synthetic billing UI imports a public invoice query interface instead of private finance storage internals; ownership remains finance, and contract tests verify unchanged access behavior.

## Failure cases
Moving files but retaining dynamic cross-module access is a false boundary fix. Circular dependency replaced by untyped service locator can preserve the same coupling.

## Review and completion gate
Before/after dependency graph, source-backed findings, documented ownership and permitted-edge tests, targeted runtime regression result.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

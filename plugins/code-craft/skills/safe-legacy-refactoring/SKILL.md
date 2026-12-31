---
name: safe-legacy-refactoring
description: "Plan incremental behavior-preserving change to poorly tested legacy code, including seam creation and characterization; not code review or architecture wholesale rewrite."
---

# safe legacy refactoring

## Workflow
1. Identify externally observed outputs, consumers, migration constraints and behavior quirks.
2. Establish baseline via existing tests, synthetic fixtures and characterization checks; don't enshrine harmful/security bugs as desired acceptance.
3. Create seam around one variable dependency or calculation without changing external contract.
4. Separate restructuring from deliberate behavior changes in distinct steps.
5. Avoid shotgun renames, unnecessary code-gen or unapproved schema/interface changes.
6. Compare old/new results on bounded fixtures and boundary values, preserve flags/rollback where appropriate.
7. Review diff, run targeted and broad checks; hold incompatible migration or unresolved discrepancy.

## Decision rules
| Situation | Decision |
|---|---|
| No tests | Characterize first |
| Observed unsafe bug | Record separately, fix with approved behavior change |
| External schema affected | Plan compatible migration |
| Parity mismatch | Stop and investigate |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Java: replace nested conditional with local pure `static boolean allowed(int n, boolean enabled) { return enabled && n > 0; }` only after old behavior fixture includes zero/negative and disabled.

Synthetic compare old/new across n=-1,0,1 and enabled true/false; reject changing old inclusive condition while claiming no behavior change.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Java SE21 JLS method behavior: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html ; Kotlin coding conventions: https://kotlinlang.org/docs/coding-conventions.html

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

---
name: release-readiness
description: "Assess code-change release readiness with reproducible evidence, risk-based gates, rollback and owner authorization; not generic review or publishing."
---

# release readiness

## Workflow
1. Identify exact commit/build/config and intended environment; list acceptance requirements and link evidence from compile/build, lint, scoped tests, broader regressions and relevant integration tests.
2. Distinguish assertions, simulations and actual environment tests, never count skipped tests as passes.
3. Review unresolved defects, security/permission checks, migrations, dependencies and operational readiness; explicitly label blockers and unknowns.
4. Verify rollback strategy and monitoring triggers, release owner and appropriate approvals.
5. Iterate on failures with smallest correction and recheck impact; stop on missing evidence or new risk rather than claim ready.
6. Do not deploy without explicit authority.

## Decision rules
| Situation | Decision |
|---|---|
| Build/test failure | Hold and fix |
| Scoped pass only | Claim scoped verification, not release |
| Runtime configuration unverified | Hold environment readiness |
| Rollback/approval missing | Hold irreversible action |

## Role guidance
- Junior: identify relevant code, document current behavior, propose one scoped change and test it.
- Mid: compare alternatives, implement the smallest reusable design, verify callers and negative cases.
- Senior: challenge semantic drift, failure behavior, interop and performance assumptions.
- Lead: confirm trade-offs, owner/acceptance boundaries and integration impact.
- Independent reviewer: check source/diff/test provenance and whether the change actually improves the stated concern; re-run available evidence without assuming author conclusions.

## Synthetic example and evaluation
Synthetic release evidence ledger: commit abc123, unit 12/12, browser 0 run, migration pending -> HOLD for production; no confidence percentage.

Accept synthetic release only after intended build, required checks and rollback verified; reject promoting lint-only evidence or fabricating final deployment status.

Fixtures are illustrative; only claim execution when the exact language/runtime and test results are available. Preserve the existing project's conventions and permission boundaries. Review -> targeted verification -> correct -> recheck; stop on unresolved material discrepancy.

## Reference and limits
Android Developers testing fundamentals: https://developer.android.com/training/testing/fundamentals ; NIST SP800-30 Rev1 for risk review context: https://csrc.nist.gov/pubs/sp/800/30/r1/final

Reference checked 2026-12-31; original operational guidance, not a copied standard or universal mandate. Recheck applicable language/framework version and local project constraints.

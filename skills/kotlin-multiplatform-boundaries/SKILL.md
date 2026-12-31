---
name: kotlin-multiplatform-boundaries
description: "Implement Kotlin Multiplatform source-set sharing and platform implementations while preserving mobile platform-specific APIs."
---

# kotlin multiplatform boundaries

## Workflow
1. Inspect existing target/source-set graph and dependency versions; keep shared business models and pure logic in commonMain where cross-platform libraries support targets.
2. Use interfaces and dependency injection for varying behavior; choose expect/actual only when appropriate and verify actual declarations for every target.
3. Keep platform SDK imports and lifecycle integration in platform source sets.
4. Avoid premature UI sharing or assuming Android JVM libraries work on iOS.
5. Test common logic on supported targets, platform integrations separately; compare time zone, locale and failure behavior.
6. Document missing toolchain or unsupported target rather than marking all builds passed.

## Decision rules
| Condition | Decision |
|---|---|
| Shared pure domain logic | Move with common-compatible dependencies |
| Platform SDK behavior | Implement platform boundary |
| One declared expect | Verify actual for all targets |
| Target toolchain missing | Mark target build unverified |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic shared parser with Android/iOS platform clock adapters yields identical parsing; negative: commonMain directly imports Android Context.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Cross-platform. Original workflow informed by primary documentation: https://kotlinlang.org/docs/multiplatform-expect-actual.html.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

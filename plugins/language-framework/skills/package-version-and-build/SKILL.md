---
name: package-version-and-build
description: "Plan package build metadata, dependency compatibility and version changes without publishing or introducing untrusted dependencies."
---

# package version and build

## Workflow
1. Inspect package manager, lockfile, version conventions, metadata and existing release process.
2. Define public surface and whether change is breaking, additive, or compatible fix; apply ecosystem-specific versioning (SemVer if adopted; Python PEP440 conventions when required) rather than assuming universal rules.
3. Preserve exact dependency constraints and verify reproducible build in existing environment; distinguish lockfile update from dependency upgrade.
4. Inspect wheel/archive contents, tests, license and accidental secrets; pin toolchain where project supports it.
5. Never upload, publish, tag or perform paid install without explicit approval.
6. Test clean consumer install only in permitted environment with existing deps; document missing build tool.

## Decision rules
| Condition | Decision |
|---|---|
| Breaking public API | Version according to adopted policy |
| Compatible fix | Patch if SemVer applies |
| Unresolved dependency build | Hold, don't fabricate success |
| Publish | Separate owner approval |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
Synthetic package public function removed -> breaking change under SemVer 1.x+; artifact must include module and metadata, no private .env.

Reject bumping patch for documented breaking API or publishing to test registry without permission.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Build/Packaging: Python Packaging projects: https://packaging.python.org/en/latest/tutorials/packaging-projects/ ; Versioning: https://packaging.python.org/en/latest/discussions/versioning/ ; SemVer 2.0.0: https://semver.org/spec/v2.0.0.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.

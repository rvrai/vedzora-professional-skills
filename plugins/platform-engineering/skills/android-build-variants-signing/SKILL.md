---
name: android-build-variants-signing
description: "Configure Android Gradle build types, product flavors, variant artifacts and signing without exposing keys or promoting production."
---

# android build variants signing

## Workflow
1. Inspect wrapper/AGP/JDK compatibility, variant names, dimensions and application IDs, manifests and generated build configuration.
2. Distinguish debug, staging and production endpoints/keys; avoid shipping debug data or secrets.
3. Define signing from authorized secret store, never plaintext in repo; verify package ID, version code, certificate digest and artifact type (APK/AAB) independently.
4. Build exact variant with project wrapper and test applicable target, record commit/command/result.
5. Do not upload, rotate signing keys, deploy or publish without explicit approval.
6. Flag test-only and unsigned outputs.

## Decision rules
| Condition | Decision |
|---|---|
| Dev variant | Use isolated app ID and endpoints |
| Release candidate | Verify signing and manifest flags |
| Missing key | Hold signed release |
| Build variant ambiguous | Inspect task list/config before running |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic staging package suffix and endpoint differ from production, artifact signed with test certificate. Negative: staging artifact mislabeled as production or plaintext key.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Android. Original workflow informed by primary documentation: https://developer.android.com/build/build-variants ; https://developer.android.com/studio/publish/app-signing.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

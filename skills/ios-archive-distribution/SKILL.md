---
name: ios-archive-distribution
description: "Prepare and verify Xcode archive/TestFlight distribution candidate with signing, provisioning and version evidence; not App Store publishing."
---

# ios archive distribution

## Workflow
1. Inspect scheme, configuration, target bundle IDs, deployment target, build number, entitlements and signing team; verify compatibility of extension targets and provisioning.
2. Build and archive selected release configuration on authorized macOS/Xcode environment, record exact archive and export validity.
3. Test physical/simulator behavior separately; verify dSYMs and symbols where needed.
4. Treat beta upload, distribution and App Store submission as external actions requiring approval.
5. No secrets in logs, no automatic account changes, no false TestFlight claim from simulator build.
6. Document blocker if signing, Xcode or Apple credentials unavailable.

## Decision rules
| Condition | Decision |
|---|---|
| Simulator passes | Not archive evidence |
| Invalid entitlement | Hold and inspect matching profile |
| Missing authorized Apple credentials | Prepare local candidate only |
| Upload not approved | No TestFlight submission |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic archive with bundle/version and test signing records passes local checks; negative: simulator debug build is reported as uploaded TestFlight release.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: iOS. Original workflow informed by primary documentation: https://developer.apple.com/documentation/xcode/distributing-your-app-for-beta-testing-and-releases ; https://developer.apple.com/documentation/xcode/testing-a-release-build.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

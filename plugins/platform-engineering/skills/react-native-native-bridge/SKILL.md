---
name: react-native-native-bridge
description: "Implement or review a React Native JavaScript/native module boundary in the project's actual architecture."
---

# react native native bridge

## Workflow
1. Check React Native version, New Architecture status and installed module conventions; distinguish legacy NativeModules from TurboModules/Codegen when supported.
2. Define typed boundary payload and mismatch/error behavior; marshal values without leaking platform handles or sensitive fields.
3. Keep expensive work away from UI thread, handle module lifecycle and cancellation; respect runtime threading docs.
4. Verify both Android and iOS native implementation and JS contract where claimed.
5. Mock boundary for JS logic and exercise actual platform integration separately, including missing module, rejection and disposal.
6. Do not generate boilerplate or introduce a new native bridge when pure JS API suffices.

## Decision rules
| Condition | Decision |
|---|---|
| Pure JS task | Avoid native bridge |
| Legacy architecture existing | Use compatible legacy route |
| New architecture supported | Use typed supported module contracts |
| Platform implementation missing | Mark platform unavailable |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic module returns device-independent mock timestamp, rejects invalid request; negative: assumes native module exists on iOS because Android works.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Cross-platform. Original workflow informed by primary documentation: https://reactnative.dev/docs/legacy/native-modules-intro ; https://reactnative.dev/docs/turbo-native-modules-introduction.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

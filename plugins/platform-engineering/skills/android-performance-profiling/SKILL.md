---
name: android-performance-profiling
description: "Investigate Android runtime bottlenecks and memory/resource behavior with profiling and representative build evidence."
---

# android performance profiling

## Workflow
1. Define user-observed symptom, device/OS/build, reproduction and baseline.
2. Use appropriate Android Studio profiler or system trace, distinguishing debug overhead from release-like performance.
3. Inspect CPU, memory allocation/retention, network and rendering separately; avoid profiling real sensitive data.
4. Compare targeted change under identical workload, warmup and repeated measurements; report variability and trace scope.
5. Test lifecycle cleanup and correctness after optimizing.
6. Do not claim battery/latency improvement without comparable evidence, nor run costly prolonged device profiling without authorization.

## Decision rules
| Condition | Decision |
|---|---|
| Memory growth | Inspect retained objects/lifecycle |
| Jank | Correlate frames with work |
| Debug-only trace | Limit claims |
| Optimization changes correctness | Reject |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic local scroll workload before/after, equal dataset and build; negative: remove permission checks to speed loading or compare different devices as proof.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Android/QA. Original workflow informed by primary documentation: https://developer.android.com/studio/profile.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

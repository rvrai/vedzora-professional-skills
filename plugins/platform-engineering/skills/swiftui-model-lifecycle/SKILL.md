---
name: swiftui-model-lifecycle
description: "Implement or debug SwiftUI model identity, observation and lifecycle of stateful views; not framework-independent state design."
---

# swiftui model lifecycle

## Workflow
1. Find deployment target, Swift/Xcode versions, and whether Observation or ObservableObject model conventions apply.
2. Identify ownership; use State for view-owned state, binding for controlled edits, and environment injection where explicitly scoped.
3. Avoid recreating owned reference model on each render; verify identity changes and task cancellation.
4. Keep UI state on appropriate actor and handle async result freshness.
5. Test nested edits, navigation recreation, and error/loading recovery.
6. No migration to newer Observation API if unsupported deployment target or project restrictions; preserve existing code style.

## Decision rules
| Condition | Decision |
|---|---|
| Supported Observation | Use project observation conventions |
| Legacy target | Preserve ObservableObject pattern |
| Child modifies owner state | Use explicit binding or callback |
| Async task outlives view | Cancel or guard stale result |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic settings editor preserves draft across rerender, parent receives update; negative: new model every body evaluation resets values.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: iOS. Original workflow informed by primary documentation: https://developer.apple.com/documentation/swiftui/managing-model-data-in-your-app ; https://developer.apple.com/documentation/swiftui/managing-user-interface-state/.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

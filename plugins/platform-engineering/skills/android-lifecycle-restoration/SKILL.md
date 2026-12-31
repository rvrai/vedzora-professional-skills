---
name: android-lifecycle-restoration
description: "Repair Android Activity/Fragment/ViewModel state restoration through recreation, backgrounding and process loss; not generic UI state design."
---

# android lifecycle restoration

## Workflow
1. Inventory state owners and actual lifecycle callbacks; distinguish configuration recreation, process death and navigation back-stack behavior.
2. Retain screen state in an appropriate ViewModel, save only small serializable restoration keys using SavedStateHandle or saved instance state, and rehydrate durable data from its authoritative store.
3. Discard ephemeral handles, context references and stale request results; collect UI flows only at appropriate lifecycle states.
4. Check Fragment view binding cleanup independently of Fragment lifetime.
5. Test rotation, background/foreground, system-driven recreation and process death separately.
6. Do not infer process-death safety from rotation test.

## Decision rules
| Condition | Decision |
|---|---|
| Rotation only | ViewModel retention may suffice |
| Process death | Restore durable keys and rehydrate |
| Fragment view destroyed | Release binding and view collectors |
| Sensitive or large payload | Do not put into saved-state bundle |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic draft with ID 42 restores from disk after process recreation; no duplicate submit and old view collector inactive. Negative: ViewModel-only state survives rotation but is lost after process death.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Android. Original workflow informed by primary documentation: https://developer.android.com/guide/components/activities/activity-lifecycle.html ; https://developer.android.com/topic/libraries/architecture/saving-states.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

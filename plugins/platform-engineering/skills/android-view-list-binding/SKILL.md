---
name: android-view-list-binding
description: "Implement or debug RecyclerView and legacy View list adapter binding, item identity and recycled state; not visual layout design."
---

# android view list binding

## Workflow
1. Inspect model identity, view types, click handlers and binding reset.
2. Use ListAdapter/DiffUtil for immutable list snapshots where compatible; item identity must be stable and content equality include rendered properties.
3. Reset every conditional visibility/text/accessibility field when rebinding; never capture a stale adapter position in click listener.
4. Handle NO_POSITION, nested lists and listener cleanup.
5. If using payloads, verify full bind provides identical visible state.
6. Avoid expensive work in bind; test reorder, insert/remove, rapid update and recycled holder with hidden fields.

## Decision rules
| Condition | Decision |
|---|---|
| Stable domain key | Compare identity separately from content |
| Mutable list | Submit fresh snapshot |
| Partial payload | Keep full bind equivalent |
| Stale position | Resolve current item or ignore |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic rows A/B reorder and A transitions hidden→visible; click resolves current item. Negative: recycled holder retains previous item's visible badge.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Android. Original workflow informed by primary documentation: https://developer.android.com/develop/ui/views/layout/recyclerview.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

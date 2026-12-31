---
name: react-hydration-diagnostics
description: "Diagnose React server/client hydration mismatches in SSR applications; not general side-effect management."
---

# react hydration diagnostics

## Workflow
1. Identify exact server-rendered markup, client initial render, React version and framework boundaries; reproduce with controlled inputs and clean cache.
2. Search for date/random/locale/DOM-only dependencies, invalid HTML nesting, browser extension injection and differing fetched data.
3. Make initial render deterministic or isolate truly client-only behavior deliberately.
4. Avoid suppressHydrationWarning as blanket fix; avoid two sources of truth.
5. Capture hydration warning or mismatch and prove same markup on baseline/candidate before checking interactive transitions.
6. Do not hide broken content behind client-only rendering unless justified and measured.

## Decision rules
| Condition | Decision |
|---|---|
| Different time zone/random render | Serialize deterministic input |
| Browser-only capability | Defer after initial hydration |
| Invalid DOM structure | Correct markup |
| Isolated unavoidable mismatch | Consider narrowly scoped escape hatch |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic SSR initial count=0 matches hydration snapshot then increments on user action. Negative: server renders current time and client renders another value at hydration.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Frontend. Original workflow informed by primary documentation: https://react.dev/reference/react-dom/client/hydrateRoot.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

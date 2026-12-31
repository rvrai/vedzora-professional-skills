---
name: design-handoff-specification
description: "Create implementation-ready design specifications, token/component/state annotations, asset manifests, responsive behavior contracts and independent acceptance matrices without implementing unrelated code."
---

# Design handoff specification

## Establish what is handed off
Ask for requested scope, target design/implementation version, device/platform, accessibility target, user roles, data contract, existing system tokens/components and what is already approved. Identify unknowns and required domain sign-offs; do not fill in clinical, financial, policy or security rules from visual examples. Handoff provides decisions and acceptance evidence, not permission for public deployment or code rewrites.
For a design artifact, preserve approved version and source link; use a revision ID and dated change notes. Distinguish screenshots, static mockups, prototype behavior, implementation and actual runtime evidence.

## Spec contents
- Goal, core user tasks, target scope/no-go areas, top risks and assumptions.
- Each screen/flow: route or state ID, inputs (role/tenant/context), responsive/intrinsic behavior, safe areas, navigation/history/back semantics and selection/focus vs action. Identify conditional content and server-provided states.
- Each component: semantic role, design token names, variant, padding/size/typography/colors, content constraints, hit region, accessible name/state relationship, required behavior by keyboard/pointer/touch, disabled/pending/error/empty/no-permission/stale states, motion and reduced-motion fallback, approved copy. Name library only where actually used/licensed.
- Each asset: exact file/reference ID, type, dimensions/aspect ratio, crop/variants, alt/purpose, license/permission, intended visibility and performance budget. Never attach unreviewed third-party graphics or customer data.
- Each operation: trigger, allowed role, expected authoritative effect, unknown/failure handling, validation constraints and approval gate. UI visibility does not authorize API behavior; include test scenarios but backend/security owners must confirm actual implementation.
- Responsive rules use task/content fit, not screenshots as fixed pixel geometry. Document breakpoints, wrap/truncate exceptions, reflow, user text resizing and accessibility settings, data overflow for valid two-dimensional layouts where applicable.

## Workflow
1. Inspect the actual source/revision or use the provided spec; gather missing requirements from authorized context. Mark unverified constraints separately and suggest a bounded decision. Don't invent assets or point to a guessed external URL.
2. Assemble concise screen maps, annotations and token/component/style/state tables. Link the canonical design version rather than duplicating a stale screenshot. Provide sample data as synthetic clearly marked examples. A standalone handoff should identify dependencies and what is explicitly excluded.
3. Make acceptance criteria testable: fixture inputs, preconditions, action, expected visible and semantic result, expected backend effect only if authoritative, fail/negative path, viewport/device, evidence type and reviewer.
4. Review with appropriate roles. Maker owns visual spec; mid-level implementer checks practical platform/scale assumptions; senior resolves interactions/state/data-system contracts; lead approves scope and exception policy; independent reviewer checks negative tests and exact revision. If team unavailable, self-review labeled as not independent. Do not claim another reviewer ran a test when they did not.
5. On change, revise the source, update affected acceptance matrix, record unresolved differences and prioritize. Avoid drift between tokens, documents and implementation; verify actual final version against handoff separately.

Original example acceptance row:
`filter-chip / compact phone / keyboard focus / toggle filter -> visible selected marker + accessible pressed/selected state as appropriate; content reflects actual filter; error preserves previous valid state with notice; review focus remains understandable. Evidence: actual screenshot plus semantic tree and data response; if simulated, label fixture-only.`

## Deliverables and gate
Return structured screen/state index, token map, asset manifest, implementation notes, acceptance matrix and unresolved decisions. Provide visual artifact only if requested and authorized. Trace each acceptance criterion to an actual evidence artifact or NOT RUN. Hold when consequential workflow authority, domain review, rights, necessary responsive behavior or acceptance details are unknown. Handoff complete does not mean implementation complete or deploy approved.

## Sources
- [DTCG Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/) — token interchange if used.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — criterion-specific acceptance for web.
- [W3C APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) — semantic and interaction patterns.
- [Apple HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout) — Apple adaptation guidance only.

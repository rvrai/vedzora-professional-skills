---
name: component-state-design
description: "Specify the visible and semantic states, transitions, error recovery and acceptance tests of interactive UI components, including asynchronous and permission-limited states."
---

# Component state design

## Inventory and ownership
Identify the component's purpose, semantic element, data/auth source, user events and failure paths. Reuse established patterns. Determine which state is authoritative (server, local presentation, pending request), which events are allowed, and where access checks really occur. Never infer permission or operation success from a visual state.
Prefer a state table before drawing. Define separate axes where necessary: availability, value, async lifecycle, validation, focus, expanded/open and selected. Avoid combining unrelated states into impossible variants. Specify precedence when, for example, focus and error appear together.

## Practical state decisions
| Scenario | Design behavior |
|---|---|
| Available action | Label, default, hover for pointer, visible focus, active press; native button when suitable |
| Unavailable by prerequisite | Disable or omit deliberately, present reason and path to enable when meaningful; don't rely solely on inaccessible tooltip |
| Pending mutation | Preserve readable button label/context, prevent duplicate intent when appropriate, report progress honestly, no premature success |
| Failed mutation | Explain failure at relevant scope, preserve input and offer safe retry/recovery; if result unknown, reconcile before repeating |
| Empty data | Distinguish true empty from loading, filtered-empty, denied, error and offline |
| Selection | Distinguish focus from selection; communicate semantics with native control or relevant ARIA state |
| Destructive action | Clarify consequence and applicable confirmation/undo; never weaken existing authorization or required confirmation |
Visual conventions (similarity, recognition, feedback loops) should correspond to function. An unknown state is not neutral success. Do not use color alone for error or selection.

## Execute
1. Write transitions: before, event/guard, effect, next, user feedback. Include network timeout, out-of-order results, stale response, cancel, logout and navigation. Test pending-to-failure-to-retry and success whose server commit is uncertain.
2. Design visible and accessible presentation for each reachable state: copy, icon/shape, focus ring, hit area, value, relation between status and control, keyboard/pointer/touch behavior. Color contrast must be checked against real surfaces. Prefer native HTML; use ARIA APG as a pattern guide only when native behavior insufficient. Dialogs require appropriate focus management, escape when safe, and return behavior; no focus hijacking on background status changes.
3. Define layout behavior when content updates: reserve space for status where practical, don't obscure focused content with spinner or toast. Make important errors persist where relevant; announce async updates through suitable status semantics without repeatedly reading every update. WCAG 4.1.3 concerns applicable status messages.
4. Implement test cases from the table in approved environment only. Confirm visible state, accessible name/role/value, keyboard focus, user event eligibility and server outcome where the operation actually happens. Do not substitute a fixture/mock for evidence of real backend success.
5. If invalidation occurs, clear stale authority but preserve permitted unsaved edits. Avoid unsafe retries or auto-activation; document fallback when unavailable.

Example state sequence for an original local note-save mock:
`idle -> editing -> submitting -> confirmed` on authoritative response; on failure `submitting -> error`; timeout `submitting -> uncertain` (check operation status before retry); cancel while editing returns idle or asks about unsaved edits.
A disabled-looking button with active keyboard click is not disabled. An overlay spinner that blocks cancel is not appropriate if cancellation is promised.

## Review
Maker writes transition/state matrix and visuals. Developer checks actual reachable transitions and semantics. Senior resolves pending/permission/race tradeoffs. Reviewer independently verifies negative paths and stale/duplicate responses; lead approves destructive or material state changes. Deliver state matrix, component states and event/evidence test table. Hold when application permits a prohibited action, misreports outcome, loses data or hides critical failure.

## Sources
- [W3C ARIA Authoring Practices patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) — native and ARIA interaction semantics, not full accessibility certification.
- [APG button](https://www.w3.org/WAI/ARIA/apg/patterns/button/) and [modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) — semantics and keyboard/focus patterns.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — applicable 1.4.1, 2.1.1, 2.4.7/2.4.11, 4.1.2 and 4.1.3.

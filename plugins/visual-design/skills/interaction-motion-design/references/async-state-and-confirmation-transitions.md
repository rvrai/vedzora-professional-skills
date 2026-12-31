# Skeleton handoff, button to progress and hold-to-confirm
All transitions communicate real asynchronous state; never fake latency, invent progress or accept a consequential operation merely because its graphic completed.

## State contract
Idle → pending → confirmed / failed / uncertain. An idempotency/duplicate guard belongs to the underlying request, not only the animation. On network timeout, distinguish not known from definitely failed; reconcile before retrying irreversible operations.
- Skeleton handoff: reserve approximate final layout; keep essential page content present, mark busy as appropriate, announce one useful status and show real error/empty state. No indefinite shimmer.
- Button to progress: stable button width; progress only determinate if measured total exists. Otherwise concise status label and optional activity graphic. Accessible live status must not announce each frame.
- Hold to confirm: if appropriate for accidental pointer activation, provide equally usable ordinary confirm action (including keyboard) and cancel on pointer release/cancel/escape. Do not substitute for required consent, authentication, authorization or approval.
- Toggle squash: brief inner graphic compression, checked state reflects true backing state; rollback on failed persistence.
- Liquid heart: an optional shape treatment for confirmed favorite state; use checked/pressed state and label rather than color only.

```html
<button type="button" data-state="idle">Save draft</button>
<p role="status" id="save-status"></p>
```
```js
// Illustrative state machine; preserve focus and action semantics.
if (state === "idle") {
  state = "pending";
  status.textContent = "Saving draft";
  try {
    const receipt = await saveOnce();
    state = receipt.confirmed ? "confirmed" : "uncertain";
  } catch (e) { state = isDefiniteFailure(e) ? "failed" : "uncertain"; }
  renderStatus(state); // no artificial countdown or premature green check
}
```
Real app must provide accessible control state and recover/reconcile path. If changing disabled state would lose focus, design tested focus/status behavior instead.

## Browser acceptance
Simulate slow success, definite failure, timeout after commit, stale response, double-click, keyboard-only activation, pointer cancel/hold release and reduced motion. Assert exactly one action, faithful state text, no layout jump, retry only after appropriate reconciliation. Confirm keyboard equivalent and no hidden permission bypass. Check screen-reader live status once per meaningful state.

Sources: [WAI ARIA Button pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/), [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/).

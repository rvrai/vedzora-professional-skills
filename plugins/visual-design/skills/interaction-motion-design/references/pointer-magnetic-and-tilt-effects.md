# Cursor, magnetic and velocity tilt effects
Fine-pointer interaction may decorate an inner layer, not move the interactive hit target or replace the native cursor with an essential indicator. Keyboard focus, touch and reduced-motion should preserve task and state feedback.

## Pattern selection
- Magnetic button: inner decoration shifts slightly toward pointer; button bounds, label and pointer hit area stay still.
- Velocity tilt: optional card art tilts based on bounded pointer delta. Avoid calculating speed from unnecessary persistent tracking, sensitive inputs or unbounded samples.
- Cursor spotlight: background follows local position for emphasis only. Do not use for access-sensitive navigation, text legibility or necessary feedback.

```js
// Illustrative pseudocode: only decorate the non-interactive child.
if (supportsFinePointer() && !reducedMotion()) {
  button.onPointerMove = event => {
    const { dx, dy } = localClampedOffset(event, button, 4);
    queueOneAnimationFrame(() => ornament.translate(dx, dy));
  };
  button.onPointerLeave = () => ornament.translate(0, 0);
}
// clean up listeners/frame on unmount, capability change or hidden view
```
```css
button .ornament { pointer-events: none; }
button:focus-visible { outline: 2px solid var(--focus-ring); }
@media (prefers-reduced-motion: reduce), (pointer: coarse) {
  button .ornament { transform: none !important; transition: none; }
}
```

## Browser acceptance
Compare DOM bounds before and during movement. Click original corners; target does not move. Switch mouse/touch and keyboard; focus visible and action successful. Trigger rapid movement/leave/cancel; ornament returns to neutral and no queued frame survives dispose. Test 200% zoom, low-powered device, reduced-motion changed live, pointer disabled and JS absent. Verify no event coordinates sent or retained unless separately authorized. Measure actual paint/input performance.

Sources: [Pointer Events](https://www.w3.org/TR/pointerevents/), [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/), [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/).

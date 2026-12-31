---
name: interactive-webgl-and-shader-delivery
description: "Implement and audit benign interactive WebGL decorative and educational scenes with fallback, GPU resource limits, context recovery and accessible browser behavior."
---

# interactive webgl and shader delivery

## Workflow
1. Start from complete DOM content and a static visual fallback; decide whether CSS/SVG/Canvas 2D already meets the need. WebGL is useful for a genuine 3D object or procedural surface, not every background.
2. Keep canvas decorative where suitable (aria-hidden only if no meaningful content); if interactive, provide semantic controls, text alternatives and equivalent keyboard/touch actions. Avoid collecting pointer data beyond necessary input. No shader effects that compromise crucial contrast or risk harmful flashes.
3. Bound drawing buffer dimensions for device budget (do not blindly use full devicePixelRatio), shader iteration, texture counts, geometry, render targets and concurrent scenes. Query actual limits and choose quality tier; avoid blocking readback and resource recreation every frame.
4. Compile known trusted shader source, surface failure and use fallback. Handle context loss and restoration by recreating owned resources; cleanup buffers, textures/programs and pending callbacks on dispose. Suspend when hidden/offscreen, reduce motion or use on-demand redraw.
5. Verify real load and render traces on representative integrated GPU/phone, measure frame time, memory estimates, input responsiveness, initial render and quality tier. Avoid promising device-independent performance.
## Original pseudocode
```js
let active = false, frame = 0;
const motion = matchMedia("(prefers-reduced-motion: reduce)");
function stop() { active = false; cancelAnimationFrame(frame); }
function tick() {
  if (!active || document.hidden || motion.matches) return stop();
  drawDecorativeScene(); frame = requestAnimationFrame(tick);
}
canvas.addEventListener("webglcontextlost", e => {
  e.preventDefault(); stop(); showStaticFallback();
});
canvas.addEventListener("webglcontextrestored", () => {
  if (rebuildOwnedResources()) showStaticOrStartAsAppropriate();
});
```
Actual integration owns listener cleanup, visibility/motion updates and renderer creation checks. For meaningful interactive scenes, reduced-motion can render on user demand, preserving interaction without continuous animation.
## Browser acceptance and review
Force no WebGL, compile failure, context loss/restoration, repeated mount/unmount, hidden tab, resize, DPR, keyboard/touch, reduced-motion turned on while running and low-power rendering. Assert fallback visible, core actions functional and no runaway frame loop. Designer defines value and fallback; developer profiles and proves lifecycle; senior reviewer approves actual measured device budgets.

## Primary references
- [Khronos WebGL 2.0 specification](https://registry.khronos.org/webgl/specs/latest/2.0/)
- [WebGL 1.0 context lifecycle](https://registry.khronos.org/webgl/specs/latest/1.0/)
- [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/)

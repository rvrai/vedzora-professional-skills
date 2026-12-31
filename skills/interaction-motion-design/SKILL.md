---
name: interaction-motion-design
description: "Design and audit meaningful interactive motion, website transitions, scroll scenes, tab-bar and microinteractions; choose timing, easing, accessible fallbacks and performance tests."
---

# Interaction and motion design

## Motion must earn its place
Identify what the interaction communicates: relationship, response, progress, orientation, confirmation or atmosphere. Separate state transitions from decorative motion. Start with a useful static/keyboard/touch interaction; animate the presentation, never the only route to essential content or required consent. Avoid vestibular triggers, motion-based disorientation and sensory clutter. Honor prefers-reduced-motion and applicable OS settings, including changes while page is open. Provide visible non-motion state indicators and equivalent actions. Check the actual target platform and assets: avoid copied artistic sequences or protected media.
Use motion to help users understand a change, not to disguise latency. Show actual status immediately when applicable, keep a consistent current state, and do not imply a completion that was not confirmed.

Choose timing according to actual travel distance, expected interaction, device refresh and input. A short low-travel transition (~120–240ms as an initial prototype guess) may suffice; longer sequences require task-specific evidence and must not delay use. Springs can express responsive physical feedback, but tune damping and limits; no bounce or overshoot that makes adjacent controls ambiguous. Easing describes how progress unfolds; ease-out often supports entrances, ease-in exits, but these aren't laws. Linear interpolation can be appropriate for truthful progress. Rapid input should interrupt or converge to the latest state, not queue old animations.

## Seven website patterns (original operational interpretations)
| Pattern | Useful implementation | Decline or fallback |
|---|---|---|
| Section transitions | Connect related sections with subtle color/surface or opacity change on natural scroll | Never block reading; static sections always present; no forced snap |
| Page transitions | Preserve orientation with a restrained crossfade or shared element; route/history/focus remain authoritative | No indefinite overlays on slow navigation, no intercepted browser back; immediate navigation fallback |
| Parallax | Small decorative relative motion on separate non-interactive layers | No moving readable text/control or required input target, disable for reduce-motion, lightweight static fallback |
| Scroll animations | Reveal optional ornament using controlled progression based on scrolling (keep meaningful content visible) | Do not hide required content until JS or scroll; no scroll-jacking or fabricated progress |
| Cursor interactions | Decorative shading or emphasis within stationary control hitbox for fine pointer | Keyboard focus and touch show equivalent state; no moving hit target, no replacing native cursor for functional cues |
| Media showcase | Use approved image/video with reserved aspect ratio, caption/control and requested motion | No autoplay audio or inaccessible media; respect pause/stop, bandwidth, still image fallback |
| Micro-interactions | Focus/hover/press, feedback, controlled state change | No excessive looping, fake success, or required gesture-only input |

## Ten transition ideas (interpret; do not reproduce source artwork)
- Toggle squash: compress graphic briefly on activation, then show true checked state; don't distort the label/hitbox or fake success.
- Hold to confirm: progress while holding and cancel on release before completion; provide keyboard-accessible explicit confirmation alternative. This cannot substitute for required consent or security authorization; don't use a hold where a normal explicit confirm is more accessible.
- Magnetic button: decorate the inside surface in response to fine pointer; hit area remains stationary. Don't pull a moving target away from the user; disable effect on coarse pointer or reduced motion.
- Tap pill glide: animate selected background between stationary options; state/label changes on actual selection; reduced motion switches immediately.
- Skeleton handoff: reserve layout dimensions while fetching real data and switch to content on actual response; expose error/empty/timeout; no fake loading delay or shimmering if motion reduction.
- Button to progress: stationary or reserved-width control changes from action to accurate submitting/progress indicator; accessible status, duplicate-request guard, timeout/retry/uncertain states.
- Origin-aware menu: optional subtle scale/opacity from trigger anchor; overlay positions, keyboard focus, escape, selection and return focus follow menu semantics; no edge clipping/offscreen trap.
- Search expand: animate optional chrome while preserving input value and focus; show labels, results and escape/back semantics; don't move focus every animation frame.
- Velocity tilt: decorative small controlled tilt with constrained input; disable for touch/reduced-motion or when reading content. No motion-dependent functionality or data collection beyond approved input.
- Liquid heart: decorative small shape/color change after an actual saved/favorite state; keep state visible in non-color cue and accessible name; do not promise persistence before confirmed.

## Six nav treatment ideas
Sliding Pill: selected background moves between static destinations; Liquid Swell: bounded local shape expands within selected item; Floating Notch: optional cutout beneath active item, never covers content; Icon Fill: outline/filled states plus label; Expanding Label: reveal optional text without moving the hitboxes or hiding other destination names; Bubble Float: a decorative selected marker rises within reserved space, not the actionable target. All six need instant non-motion fallback, readable selected/focus states, large text/RTL validation, back/history/deep-link behavior and semantic distinction between tab panels and route navigation. See official [Apple tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) and [Material 3 tabs](https://m3.material.io/components/tabs) for platform-specific patterns, not assets to copy.

## Implementation and evidence
1. Specify event/state, start/end visuals, affected properties, duration/easing, interruption, focus, alternate input, reduced-motion behavior and no-script fallback. Prefer compositor-friendly transform/opacity where suitable; not guaranteed GPU composition. Avoid layout thrashing, high-cost blur or excessive per-frame JS; profile actual targets.
2. Build only the necessary effect with tested CSS, platform APIs or already authorized animation tools. Feature detect View Transitions/scroll timeline support and preserve complete operation when unavailable. Clean up pending callbacks and stop decorative loops offscreen/when hidden. Keep a single state authority.
3. Measure real device/browser, refresh rate, frame-time distribution/dropped frames, memory/load and input latency. At 60Hz ~16.7ms/frame is a rough total frame budget, not universal; adapt to target refresh/device. 24fps+ may be a specific video deliverable, not acceptable as a blanket UI smoothness metric. Core Web Vitals field guide: LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at the 75th percentile per segment are useful targets; local trace cannot prove field status. Set user-specific performance budget and compare before/after.
4. Inspect keyboard/touch, reduced motion, rapid reverse/failure/back, unavailable JS/media/network, zoom/large type and actual state semantics. Verify pause/stop/hide where WCAG 2.2 SC 2.2.2 applies, flash threshold 2.3.1 and motion actuation alternatives 2.5.4. SC 2.3.3 animation from interactions is AAA; respect motion reduction as good practice even without that conformance target.
5. Deliver clips/screens only when authorized and from actual state changes. If static sample only, label NOT ANIMATION TESTED; if no real performance trace, say not measured.

Original minimal selected-state decoration:
```css
.destination { position: relative; } /* hit area stays fixed */
.destination::before {
  content: ""; position: absolute; inset: .25rem;
  border-radius: .75rem; background: var(--selected-bg);
  opacity: 0; transform: scale(.96); pointer-events: none;
  transition: opacity 140ms ease-out, transform 140ms ease-out;
}
.destination[aria-current="page"]::before { opacity: 1; transform: none; }
.destination > span { position: relative; }
@media (prefers-reduced-motion: reduce) {
  .destination::before { transition: none; transform: none; }
}
```
Actual foreground contrast, labels and focus ring are separate tests.

Designer specifies the state and meaningful cues; developer implements interruptible motion/fallback; senior owns performance/motion-sensitive risk; reviewer checks actual behavior/evidence for static fallback and rapid interaction. Lead decides when to drop decorative effects to protect core task. Hold if required content/input depends on motion or progress is fabricated.

## Sources and scope
- [Media Queries 5, W3C Working Draft](https://www.w3.org/TR/mediaqueries-5/), [CSS Easing 1](https://www.w3.org/TR/css-easing-1/), [CSS Animations 1](https://www.w3.org/TR/css-animations-1/), [View Transitions 1](https://www.w3.org/TR/css-view-transitions-1/) — technical specs; verify browser implementation.
- [Apple HIG motion](https://developer.apple.com/design/human-interface-guidelines/motion) — device/platform guidance.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — relevant time, flash, animation, motion input, focus and keyboard criteria.
- [web.dev Core Web Vitals](https://web.dev/articles/vitals) — Google field guidance, not a universal motion benchmark.

## Implementation references

- [Route and section transitions](references/route-and-section-transitions.md) — use when this particular pattern matches the task.
- [Scroll and parallax scenes](references/scroll-and-parallax-scenes.md) — use when this particular pattern matches the task.
- [Pointer magnetic and tilt effects](references/pointer-magnetic-and-tilt-effects.md) — use when this particular pattern matches the task.
- [Async state and confirmation transitions](references/async-state-and-confirmation-transitions.md) — use when this particular pattern matches the task.
- [Fluid shapes and morphing](references/fluid-shapes-and-morphing.md) — use when this particular pattern matches the task.

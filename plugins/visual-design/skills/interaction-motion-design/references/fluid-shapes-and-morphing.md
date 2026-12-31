# Fluid shape morphs and bounded spring feedback
A fluid morph is an ornamental transition between defined states, not proof of state change. Use transform/opacity or compatible SVG shape interpolation when available. Complex path morphs can have expensive paints, so benchmark.

## Select by use
- Liquid Swell: a small circular/rounded selected underlay grows and settles without changing hit targets.
- Liquid heart: original blob or symbol changes fill/scale after confirmed favorite status. Keep stable outline/text and aria-pressed.
- Toggle squash: squeeze nonessential graphic along one axis; keep label readable.
- Shared shape morph: only interpolate shapes with compatible command topology or use opacity crossfade. Do not stretch text or create path artifacts.
- Spring feedback: use small controlled overshoot if appropriate to brand. Stop or retarget on rapid reversals; honor reduction. Avoid making progress "bounce" deceptively.

```css
.state-graphic { pointer-events: none; transform: scale(.92);
  transition: transform 160ms cubic-bezier(.2,.8,.2,1), opacity 140ms; }
button[aria-pressed="true"] .state-graphic { transform: scale(1); }
@media (prefers-reduced-motion: reduce) {
 .state-graphic { transition: none; }
}
```
This creates bounded local movement only, without deriving confirmation from animation event.

## Browser acceptance
Toggle on/off rapidly, keyboard, touch, failed persistence, resize, large text, reduced-motion, low-power profiling. Check semantic state remains correct and stable throughout; path handles no visible invalid intermediates; no extra paint-heavy layers or persistent loops. For unsupported SVG morph fall back to instant shape or crossfade with fixed layout. Do not copy proprietary animation artwork or branded shape assets.

Sources: [CSS Easing 1](https://www.w3.org/TR/css-easing-1/), [CSS Animations 1](https://www.w3.org/TR/css-animations-1/), [SVG 2](https://www.w3.org/TR/SVG2/), [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/).

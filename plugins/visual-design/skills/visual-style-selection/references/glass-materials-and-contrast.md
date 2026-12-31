# Translucent glass surface design
Use glass only when showing context beneath a surface improves orientation, depth or visual atmosphere. A glass card is not a shortcut to premium design.

## Practical selection
- Opaque container: recommended for forms, dense data, clinical/high-consequence screens, unstable photography and low-powered devices.
- Translucent small bar: suitable over predictable imagery when visual hierarchy benefits and text remains legible for all possible underlying content.
- Frosted overlay: use controlled blur, tint and stable backdrop; avoid nested transparent layers and uncontrolled luminance.
- Spatial highlighted material: decorative in hero or low-risk panel; avoid gloss that looks like focus state or false affordance.

```css
.panel { background: #f7f8fa; color: #152435; border: 1px solid #a6b2bd; }
@supports (backdrop-filter: blur(10px)) {
  .panel.decorative-glass {
    background: rgb(247 248 250 / 90%);
    backdrop-filter: blur(10px);
  }
}
@media (prefers-reduced-transparency: reduce), (forced-colors: active) {
  .panel.decorative-glass {
    background: #f7f8fa; backdrop-filter: none;
  }
}
```
This is an illustrative light theme only. Provide solid theme tokens and a tested dark/forced-colors strategy. Unsupported preference queries do not excuse inaccessible fallback; all base combinations need contrast measurement.

## Acceptance
Test minimum contrast for actual composited backgrounds: lightest/darkest imagery, avatar/highlight, scrolling background, hover/pressed/focus, high contrast and dark theme. WCAG 2.2 AA normal text generally 4.5:1, large text 3:1, relevant nontext contrast 3:1; check applicable exceptions and definitions. Do not measure only design hex values while transparency changes underlying luminance. Check render paint cost, unsupported filters and reduced-transparency when implemented. Keep keyboard target stable. Capture before/after actual browser evidence and list untested backgrounds.

Sources: [Filter Effects Module Level 2](https://www.w3.org/TR/filter-effects-2/), [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/), [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/), [Apple adopting Liquid Glass](https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass?changes=_2_11) (native platform, inspiration not web equivalence).

---
name: color-science-and-palette
description: "Design and evaluate semantic UI color palettes, convert between display color spaces, tune OKLCH ramps, and verify foreground/background contrast across themes and states."
---

# Color science and palette

## Start from the task
Collect brand anchors, rendered surfaces, text roles, semantic states, target displays and themes. Determine whether this is a new palette or a constrained repair. Preserve brand identifiers unless changing them was requested. If the actual rendered background is unknown (transparency, image, video, gradient), do not publish a contrast pass.

## Model and select
- Distinguish encoded sRGB channels from linear-light calculations. HSL is convenient but equal changes in its lightness do not imply equal perceived change. Use Oklab for perceptual distances; OKLCH makes lightness, chroma and hue separately tunable. Hue is unstable or meaningless near zero chroma; don't enforce hue continuity there.
- A palette starts with neutrals and semantic text/surface/border pairs, not a rainbow. Create bounded lightness ramps; adjust chroma for target gamut rather than clipping channels independently. Test each output color in sRGB, then optionally Display-P3. Keep the portable fallback first. Do not assume a CSS working draft or a design tool's color conversion matches the target renderer.
- Use sequential palettes for ordered magnitude, diverging palettes with an explicit meaningful center, and distinguishable categorical colors for unrelated groups. Never encode a critical distinction solely with hue. Recognition, similarity and hierarchy should remain apparent through text, icons, line styles or geometry.
- Color associations vary with culture, industry and experience. Test their intended meanings rather than assigning universal psychological effects. An accented call to action can be distinct without making competing actions illegible.

## Contrast and theme decisions
For WCAG 2.2 AA web targets, verify ordinary text at 4.5:1 and qualifying large text (at least 18pt or 14pt bold) at 3:1 under SC 1.4.3, respecting its exceptions. Verify meaningful component/state boundaries and graphical information at 3:1 under SC 1.4.11 where applicable. Prefer comfortable contrast beyond minima for difficult contexts. Inactive-control exemptions are not an excuse to make important explanatory text illegible. SC 1.4.1 requires a meaningful non-color signal.
For opaque sRGB pairs, channel c in [0,1] linearizes to c/12.92 when c<=0.04045; otherwise ((c+0.055)/1.055)^2.4. L=0.2126R+0.7152G+0.0722B; ratio=(Lmax+0.05)/(Lmin+0.05). Do not round up a failing ratio. Resolve alpha and the actual compositing/color-space path before measuring; check the worst meaningful text background across image crops and interaction states. Do not treat OKLCH lightness or APCA as a substitute for these WCAG criteria.

## Execution
1. Inventory actual roles: surface, raised surface, primary/secondary text, link, focus, actionable boundary, primary action, success/warning/error/info. Include hover, selected, disabled, loading, error and theme variants.
2. Produce neutral and accent ramp candidates using controlled perceptual changes. Map to semantic aliases and define fallback policy. Avoid accidental reuse of destructive and primary-action color.
3. Generate an explicit pair matrix (foreground/background, state/theme, expected minimum, computed ratio, non-color cue). Where rendering cannot be obtained, separate computed candidate pairs from NOT RUN runtime checks.
4. Inspect actual screens in light, dark, high contrast or forced colors where supported, color-vision simulations and zoom. Simulations are diagnostic, not proof of experience for all users. Verify gradients, images and translucency at their actual extremes.
5. Compare tasks and hierarchy with the original product: users must distinguish links, states and selection without guesswork. Record residual gaps; propose smallest fix first.

Example portable CSS (illustrative values; test the actual pair):
```css
:root { --accent: #05635c; --on-accent: #fff; }
@supports (color: oklch(45% .09 180)) {
  :root { --accent: oklch(45% .09 180); }
}
button.primary { background: var(--accent); color: var(--on-accent); }
```
If actual colors fall outside the intended display gamut, reduce chroma or adjust lightness and verify again.

## Review contract
Designer: supply role inventory and candidate ramps; developer: implement aliases, not ad hoc hex overrides; senior: review gamut/semantic tradeoffs and cross-theme exceptions; reviewer: independently sample rendered pairs and inspect non-color signals. Lead establishes the contrast policy and justified exceptions.
Deliver a palette table, pair matrix, selected CSS or platform resources, state/theme captures if available, and evidence status. Block on unreadable required text, missing state distinction, or unmeasured required image-overlay contrast; don't claim accessibility from a palette alone.

## Sources and scope
- [WCAG 2.2, W3C Recommendation 2023-10-05](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — web success criteria 1.4.1, 1.4.3, 1.4.11; choose applicable criteria.
- [CSS Color Level 4, W3C candidate recommendation draft 2026-12-04](https://www.w3.org/TR/2026/CRD-css-color-4-20261204/) — color spaces, compositing context and gamut mapping; draft/implementation differences matter.
- [Material Design 3 color system](https://m3.material.io/styles/color/system/overview) — vendor semantic color pattern, not a general accessibility certification.

# Advanced typographic treatments
Start with semantic HTML text and a usable type hierarchy. Decorative typography must not create missing characters, hide content or depend on unavailable fonts.

## Techniques and choices
- Optical sizing: use variable font optical-size support when present; inspect readability at target sizes. No guarantee every font supports the axis.
- Tabular figures: useful in aligned changing metrics; proportional figures generally suit prose. Slashed zero can distinguish code identifiers if font implements feature, but avoid making code semantics depend on styling.
- Hanging punctuation: visual alignment for short editorial quote blocks when supported; ensure quotes remain actual text and no clipping.
- Balanced headings: allow natural wrapping; feature detect heading text wrapping where appropriate, don't insert forced spaces or line breaks that break translation.
- Outline/gradient display type: reserve for decorative large heading only when contrast holds throughout fill and fallback is plain text. Avoid for essential tiny text.
- Pairing: limit unnecessary font families; compare x-height, width, tone and script coverage. Choose font weights for real screen rendering, not thin small text.
```css
h1 { font-optical-sizing: auto; text-wrap: balance; }
.metric { font-variant-numeric: tabular-nums; }
code { font-variant-numeric: slashed-zero; }
blockquote { hanging-punctuation: first last; }
```
These features are progressive enhancements. For unsupported behavior, browser ignores declarations; provide readable defaults. Respect existing branding and font licenses.

## Acceptance
Test fonts loaded and blocked (fallback), narrow/long localized strings, 200% zoom and text-only changes, digits 0/O in code, tabular metrics update without confusing jumps, line-height and user spacing override, punctuation clipping and contrast on decorative headings. Ensure real DOM text accessible and selected/readable, no pseudo-element essential strings. Capture actual browser typography comparison. Compare layout shift during font load and minimize unnecessary font payload.

Sources: [CSS Fonts 4](https://www.w3.org/TR/css-fonts-4/), [CSS Text 4](https://www.w3.org/TR/css-text-4/), [OpenType variation axis registry](https://learn.microsoft.com/en-us/typography/opentype/spec/dvaraxisreg), [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/).

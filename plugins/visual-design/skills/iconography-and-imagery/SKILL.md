---
name: iconography-and-imagery
description: "Choose, design, license and test UI icons, illustrations and photographs; define semantic roles, crop variants, optical consistency and accessible asset behavior."
---

# Iconography and imagery

## Brief and asset rights
Collect intent, brand, medium, platform, asset provenance, target sizes, languages and contexts. An icon conveys one function or idea; an illustration establishes context; a photograph depicts a real or illustrative subject. Choose the simplest medium that supports the task. Do not copy proprietary interface artwork, brands, protected character assets or fetched images unless authorized and licensed for the intended use. Don't imply a generated photo depicts real customers, places or results. For real people, use consent/provenance appropriate to the purpose.

## Icon system choices
- Use recognizable semantic metaphors: search, close, help, forward/back and download should not vary arbitrarily between screens. Unfamiliar terms require text labels or discoverable hints; a tooltip alone is not safe for touch or essential actions.
- Set consistent grid, stroke weight, optical bounds, corner shape and filled/outlined conventions; align visible mass to adjacent text, not just bounding box. Verify at actual small sizes and zoom; simplify details that disappear. Document filled selection variants; use semantic selected/pressed state rather than appearance alone.
- Keep image-only controls accessible via the containing control's name, e.g. native button with text label or concise accessible name. An adjacent label can make decorative icon content hidden. Use informative alt text based on purpose; purely decorative image uses empty alt where appropriate. A chart/diagram requires sufficient equivalent information, not just its file name.
- For bidi layouts flip directional navigation symbols only when semantics are directional; don't mirror all universal media symbols or language-dependent marks indiscriminately.

## Media workflow
1. Inventory existing rights-cleared assets (file, creator/source, permission/license, modifications, permitted redistribution, factual claim status). If unknown, use original simple placeholders or source licensed candidates, not copied vendor screenshots. No new posting or external transactions.
2. Define original layout intent for visuals: hero subjects and safe text/crop zones, thumbnails and landscape/portrait variants, optional image focal point, explicit dimensions/aspect ratio. Text-over-image must preserve contrast at all expected crops; supply opaque scrim, alternative placement or no overlay when unsure. Avoid embedding required UI text inside decorative images.
3. Choose SVG for approved vector assets/icons; optimize complexity without changing semantics, sanitize untrusted SVG before insertion (no scripts, external resource references, event handlers or unsafe markup). For raster choose suitable modern formats with fallback, responsive sizes and quality budget; avoid layout shift by reserving dimensions. Never load external tracking or unknown scripts as an asset.
4. Test light/dark/high contrast settings, color-vision differences, hidden/unavailable images, long labels, keyboard/touch, responsive cropping, locale direction and alt text. An icon library license is not automatically a rights grant for every bundled brand or illustration.
5. Produce original asset spec and manifest, then confirm actual visible/useful output. Don't assert quality from a filename or generated label.

Example original markup:
```html
<button type="button">
  <svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 20 20">
    <path d="M5 10h10 M10 5v10" fill="none" stroke="currentColor" stroke-width="2"/>
  </svg>
  Add item
</button>
```
The plus icon is decorative because the button's visible label gives the action. A real component still needs focus, hit-area and state tests.

## Review
Maker provides original/authorized assets with roles and variations; developer implements semantic wrappers, dimensions and safe source handling; senior reviews context, visual consistency and performance; reviewer independently verifies accessible labels, failure modes and rights manifest; lead approves asset sourcing and external use.
Deliver asset manifest, role/crop/size table, visual tests and status. Hold if asset rights are unclear, required content disappears without media, or image-only controls are unlabeled.

## Sources
- [W3C WAI Images Tutorial](https://www.w3.org/WAI/tutorials/images/) — decorative, informative, functional and complex image alternatives.
- [Apple HIG Icons](https://developer.apple.com/design/human-interface-guidelines/icons) — platform icon guidance, not permission to reproduce Apple's assets.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — applicable 1.1.1, 1.4.3/1.4.11, 2.5.3 and 4.1.2.

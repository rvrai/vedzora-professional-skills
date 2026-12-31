---
name: visual-style-selection
description: "Select and justify a visual language for interfaces, websites and products, comparing familiar aesthetic styles with accessibility, task suitability and implementation cost."
---

# Choose visual style by evidence

Use when starting a UI concept, brand refresh, or critique of an incoherent visual language. Select style before investing in decoration; style must support content and task, not dictate functionality.

## Process
1. Record audience, brand attributes, primary task, platform conventions, environmental conditions (bright sun, low vision, high-frequency operation), density and performance budget.
2. Sketch two distinct concepts with identical real or synthetic content and hierarchy. Keep navigation and interaction behavior comparable.
3. Select a dominant visual language and at most a small set of subordinate effects. Establish materials, type, color, shape, spacing, elevation, motion and imagery as reusable rules.
4. Compare designs on task recognition, readability, trust, state visibility, device cost and maintenance. Test keyboard, zoom, dark mode and reduced-motion. Avoid scoring a style by visual novelty alone.
5. Record the selected option, rejected alternatives and rationale, then prototype the riskiest surface before broad adoption.

## Style decision matrix
| Language | Strong use | Failure mode and response |
|---|---|---|
| Skeuomorphism | Familiar instrument or physical process where affordance transfers | Texture hides state; retain semantic labels, crisp control boundaries, and scalable vector cues |
| Neumorphism | Decorative low-risk panels with subtle raised surfaces | Raised/unpressed can be indistinguishable; give actionable controls visible outlines, contrast and focus |
| Glassmorphism | Small layered context panel over meaningful scenery | Unpredictable contrast and blur cost; use solid fallback and stable contrast backing |
| Flat / minimal | High-frequency tasks requiring fast scanning | Anonymous controls and overcompressed hierarchy; explicit labels, borders and states |
| Material-inspired | Cross-device systems needing predictable component and elevation semantics | Mechanical imitation; adapt token mapping and platform expectations |
| Editorial | Storytelling, publishing, art direction with strong type | Reading order and small-screen clipping; preserve logical document order and measure |
| Brutalist / neo-brutalist | Distinctive direct campaign or expressive creative brand | Excess visual noise and inaccessible motion/contrast; limit emphatic elements |
| Spatial / depth-led | Layered navigation and content with clear context | Overlapping layers obscure focus; preserve stable control positions and solid fallbacks |
| Bento / modular grid | Overview where independent groups need rapid access | Forced tile equality misrepresents priorities; size and order groups according to importance |
| Retro / pixel-inspired | Entertainment or historical branding | Tiny pixel fonts harm readability; reserve texture/display lettering for ornament |
| Organic / illustrated | Education, wellness, welcoming product narrative | Decoration competes with evidence; pair with plain labels and rights-cleared assets |
| Swiss / grid-led | Data-rich, typographic and professional information design | Grid rigidity prevents localization; adapt breakpoints and expansion |

Styles are descriptive design families, not mutually exclusive certification categories. Color meaning varies culturally: validate in context. Familiarity (Jakob), similarity and visual hierarchy are useful hypotheses; they are not universal mandates. Avoid recreating a reference brand's distinctive identity or assets.

## Example
For a clinic scheduling console choose restrained grid-led/flat surfaces, visible state labels, compact spacing, and one accent for primary actions. Reserve expressive glass or depth for an optional marketing hero with solid-background and reduced-motion alternatives. A children's exhibit may instead favor illustration and large expressive headings while retaining accessible inputs and text.

## Review levels and evidence
Designer: produce two original concept boards with sources and actual sample content. Senior reviewer: challenge coherence, distinguish actionable surfaces, verify accessibility in each chosen material, and evaluate mobile/fallback behavior. Engineering reviewer: establish GPU/blur/media budgets and browser fallback. Deliver decision matrix, token proposal, asset rights register and annotated original prototypes; block approval when contrast or control visibility is unknown.

## Reference reading
- [Apple Human Interface Guidelines: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles/) — platform conventions and hierarchy; guidance not formal web compliance.
- [Apple: Adopting Liquid Glass](https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass?changes=_2_11) — platform material guidance; do not copy assets or assume CSS equivalence.
- [Material 3 component catalog](https://m3.material.io/components/) and [color system](https://m3.material.io/styles/color/system/overview) — examples of coherent component and semantic color roles.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — assess applicable contrast, focus, motion and reflow requirements.

## Implementation references

- [Glass materials and contrast](references/glass-materials-and-contrast.md) — use when this particular pattern matches the task.

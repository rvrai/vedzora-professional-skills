---
name: visual-qa-and-critique
description: "Conduct evidence-based visual QA and prepublish critique of UI/screens, verifying polish, layout, metadata, states, accessibility and real runtime behavior without fabricating claims."
---

# Visual QA and critique

## Establish baseline before judgment
Inspect the actual requested screen(s), build/version, route, viewport/device, browser/platform, theme and meaningful states. Use permitted sources and synthetic content. Check design against user intent and existing system rather than imposing current trends. If only screenshot/static mock exists, report what is visible and list untested behavior explicitly. Never claim browser, performance, metadata or accessibility checks from an image alone.
Triage in priority order: critical task/security/accuracy; accessibility and state/failure gaps; layout/hierarchy and responsiveness; brand/style and polish. Assign severity by consequences and reach, not visual taste. Aesthetic-usability can help perceived quality but cannot compensate for inaccessible or broken work.

## 17 design-polish prompts (contextual, not absolutes)
Compare each with actual requirements:
1. Fewer alignment lines: converge to a clear grid without hiding meaningful table boundaries.
2. Meta tags and preview image: for public shareable routes verify actual title/canonical and Open Graph metadata with approved preview image and accessible caption where appropriate; don't publish drafts or private identifiers to public previews.
3. 24 fps or more: if the requested output is video and specifies 24fps+ verify decoded frame rate/movement; UI motion budget instead uses actual device refresh/frame time and interaction responsiveness, not 24fps as a universal target.
4. Shades of same hue: useful for a tonal ramp, but contrast and semantics can require differing hues; verify accessibility.
5. Buttons one line: concise copy is often useful; necessary labels must wrap/expand or layout adapt rather than clip at narrow widths/zoom.
6. Eased gradients: use controlled stops and appropriate interpolation when useful; inspect seams, gamut, actual overlay contrast; no gradient requirement.
7. Slashed zero in code: prefer distinguishable zero/O and test font feature support (e.g. font-variant-numeric: slashed-zero); don't change semantic character.
8. Fade overlaps as group: coherent overlay transitions may fade related content; don't hide focused content or make overlapping targets unclickable. Reduced-motion fallback.
9. Highlights stick out: key state/action distinct beyond color; avoid false emphasis or misleading urgency.
10. Use design system: honor tokens/components and document justified departures; never force redesign merely to match a system.
11. Keep focus ring: visible keyboard focus against all relevant backgrounds, not clipped or obscured.
12. Nothing scrolls sideways: test accidental page overflow and reflow; legitimate two-dimensional data or intentional carousel may scroll with visible cues, accessible operation and alternative where needed.
13. No thin small text: choose legible weight/size, contrast and user scaling according to target; not a universal ban on a font weight.
14. Urgency in words: use precise factual deadlines/status/recovery; don't manufacture urgency.
15. Full screens in svh: use viewport units deliberately. svh provides stable smaller viewport; dvh follows changing browser chrome; min-block-size and content flow may be safer than fixed height. Test keyboard/safe areas and fallback.
16. Tint shadows on color: coherent subtle shadow tint can support separation; confirm actual theme contrast and performance, not decorative mandate.
17. Hang quote marks: optical alignment of editorial quotes may improve edges; preserve semantic punctuation and reading order; test script/font behavior and browser support. Avoid clipping.

## QA protocol
1. Build matrix of viewport/container, input, themes, content variants, states, text settings and media failure. Include at least actual representative phone and desktop for web if applicable, intermediate width, long labels, empty/error/loading/denied, history/back, keyboard focus and reduced motion. Avoid synthetic screenshot claiming it was a real screenshot.
2. Reproduce observed issue exactly; record route, device, state, expected/outcome, evidence, affected task and minimal remediation. Compare against scope and relevant current criterion/standard only when applicable; note unsupported/non-tested distinction.
3. Run manual checks for visible text, control reachability, reflow, tab order, actual contrast, accessible name/role/value and motion. Visual diffs and automated tooling supplement, not replace, relevant manual tests. For public pages check share metadata against published, authorized content. For previews/drafts ensure no private data is exposed.
4. Measure runtime motion/layout performance where permitted (actual traces and sample environment), confirm repair does not worsen other states. Don't infer field Core Web Vitals from local lab passes.
5. Validate proposed change, report before/after if measured, and leave unresolved issues visible. Do not make destructive changes or publish as part of a critique without authorization.

Report finding: ID, criterion/heuristic, evidence, reproduction, severity, proposed fix, retest result (PASS, FAIL, NOT RUN, NOT APPLICABLE), scope limits. Separate visual-quality preferences from task/accessibility failures.
Maker supplies change and exact screens; developer supplies implementation/state evidence; senior adjudicates scope and severity; independent reviewer reproduces negative cases and reruns affected tests; lead decides ship/hold/record exception without masking critical failures.
Hold on failed core task, unsafe/error states, critical missing text or inability to verify mandatory scope. An untested screenshot can be a useful review but not a completed functional release.

## Sources
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — focus, contrast, reflow, scale, time and interaction criteria where applicable.
- [CSS Values and Units 4, W3C Working Draft 2024-03-12](https://www.w3.org/TR/css-values-4/) — small/large/dynamic viewport unit semantics.
- [CSS Fonts 4, W3C Working Draft 2026-11-12](https://www.w3.org/TR/2026/WD-css-fonts-4-20261112/) — slashed-zero/font feature semantics, test browser support.
- [Open Graph protocol](https://ogp.me/) — optional social preview technology; not an accessibility or search ranking certificate.
- [CSS Color Level 4 candidate recommendation draft 2026-12-04](https://www.w3.org/TR/2026/CRD-css-color-4-20261204/) — color interpolation/gamut; implementation support varies.
- [web.dev Vitals](https://web.dev/articles/vitals) — field performance measures; lab data is not equivalent.

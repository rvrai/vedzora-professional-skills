---
name: visual-composition
description: "Establish or critique a page's visual hierarchy, grouping, framing, balance, contrast and focal points; improve comprehension without sacrificing usability."
---

# Visual composition

## Frame the task
Identify the primary user action, information needed before it, likely repeat behavior and consequences of error. Preserve meaningful navigation and branding. Distinguish marketing discovery, transaction forms, operational dashboards, and reading surfaces; each calls for a different allocation of space and emphasis.
Ask what a reader should notice first, what must remain available second, and what can be deferred. A primary visual focal point should support task priority, not merely decorate the hero.

## Pattern choices
- Hierarchy uses scale, weight, alignment, placement, whitespace, contrast, imagery and meaningful labels. Make one clear dominant element per meaningful context, not one dominant element for an entire complex dashboard. Distinct actions should not compete for the same visual priority (Von Restorff effect as a hypothesis).
- Proximity and common region communicate relationships. Put captions with their controls or media, errors near affected fields, and related facts in a logical group. Similar treatments suggest similar functions; do not make decorative pills look actionable.
- A symmetrical layout communicates order; an asymmetric layout can create movement and distinct focal points. Evaluate optical balance (visual mass, image cropping, text length) instead of enforcing a mathematical golden ratio. White space supports reading, but excess spacing can hinder comparison.
- Progressive disclosure should reveal detail without obscuring required instructions, price, risk, consent, or meaningful choices. Reduce redundant visual decisions, not legitimate alternatives. Aesthetic-usability is a perception effect, not proof of effectiveness.
- Set focal crop, safe text zones, meaningful content in media and quiet background. Verify contrast over the full crop, text zoom, fallback if media is unavailable and the reduced-motion/forced-colors experience.
- Avoid false familiarity: familiar layout and interaction cues aid recognition (Jakob's Law). Do not replace recognizable affordances with brand spectacle; keep status/error feedback immediate and clear.

## Workflow
1. Draw a low-detail information hierarchy (must know, supporting context, optional) and assign roles to blocks before colors or animation.
2. Prepare two genuinely different composition proposals only when there is a real tradeoff, e.g. task-first compact vs narrative-led spacious. Label expected effect, accessibility cost and context, not arbitrary scores.
3. Check screenshot/actual design at intended viewport sizes, grayscale or reduced color, long localized labels and alternate media crops. Identify the first meaningful information and action. Check whether visual emphasis and reading order support the same task.
4. Test representative users' information-finding tasks when possible; e.g. locate pending invoices and distinguish status before selecting action. Record correct answers, mistakes and timing only when measured. A heuristic critique is not a user study.
5. Repair highest-impact misalignment using spacing, group boundaries, semantic type size, restrained contrast and text equivalents. Recheck required warnings, destructive actions and primary focus.

## Review & deliver
Maker proposes annotated hierarchy and options; developer verifies meaningful order and actual responsive behavior; senior decides tradeoffs among brand, task and density; independent reviewer checks first-use and repeated task evidence including negative states. Lead decides material departures from existing identity.
Output an annotated composition, ranked fixes with rationale, actual captures where available and evidence status per task. Do not claim a design is validated if no device/task test occurred. Fail if focus/reading priority hides a critical action, status or required warning; a beautiful static screenshot never overrides a blocked task.

## Sources and scope
- [Apple Human Interface Guidelines: Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles/), platform design guidance.
- [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) — heuristic evidence, not universal performance requirements.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — 1.3.1 relationships, 1.3.2 meaningful sequence, 1.4.3/1.4.11 contrast, 2.4.3 focus order as applicable.

---
name: navigation-and-component-patterns
description: "Choose interface controls and navigation patterns using verified public design references, semantic behavior, platform convention and component-specific tests for keyboard, touch and accessibility."
---

# Navigation and component patterns

Use when selecting a component or reviewing custom interaction proposals. First choose behavior, then style. Prefer native semantics or maintained accessible primitives; reinvent only if the actual need is unmet.

## Selection registry
| Pattern / official example source | Appropriate use and reject when | Acceptance checks |
|---|---|---|
| [Buttons](https://m3.material.io/components/buttons/overview) / [APG button](https://www.w3.org/WAI/ARIA/apg/patterns/button/) | Perform an action; use link for navigation | Accessible action name; Enter/Space where native; focus and loading states |
| [Menus](https://m3.material.io/components/menus/overview) / [APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) | Compact list of related actions; not a substitute for obvious primary controls | Trigger state, keyboard navigation according to chosen menu pattern, Escape and focus return |
| [Tabs](https://m3.material.io/components/tabs) / [Radix Tabs](https://www.radix-ui.com/primitives/docs/components/tabs) | Related panels within same context; not a collection of cross-site destinations | Selected state, labelled tabpanel, arrow navigation and activation model, focus visibility |
| [Navigation bar](https://m3.material.io/components/navigation-bar/guidelines) / [Apple tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars) | Stable top-level destinations; do not silently relocate key actions | Current destination announced, predictable order, deep linking/back behavior where applicable |
| Toggle/switch: [APG pattern catalog](https://www.w3.org/WAI/ARIA/apg/patterns/) | Immediate binary state; use checkbox for selection, radio for exclusive options | On/off labels independent of color, keyboard and meaningful feedback if persistence fails |
| [Bottom sheets](https://m3.material.io/components/bottom-sheets/overview) / [Apple sheets](https://developer.apple.com/design/human-interface-guidelines/sheets) | Contextual choices on compact screens; avoid hiding essential information | Clear close path, keyboard/touch equivalence, drag alternative and focus policy if modal |
| Cards: [Material catalog](https://m3.material.io/components/) | One coherent content group; not every paragraph needs a card | Reading order, distinct action boundaries, avoid nested interactive controls |
| Forms: [GOV.UK components](https://design-system.service.gov.uk/components/) / [WAI forms](https://www.w3.org/WAI/tutorials/forms/) | Collect meaningful information with labels, instructions, errors | Input purpose, validation message associated with field, preservation on failure |
| [Modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | Decision or focused task that genuinely blocks background interaction | Initial focus, modal semantics, escape/close handling, focus return and safe destructive default |
| [Combobox example](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-list/) | Searchable long option list; native select preferable for simple short choices | Keyboard selection, no accidental selection on focus, label, result and empty feedback |
| Accordion: [APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) | Group independently expandable supporting details; essential instructions remain visible | Heading-button semantics, expanded state, keyboard access, no hidden essential task |
| Tooltip: [APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) | Short supplementary description, not essential interactive content | Keyboard and hover reachability, dismissibility; durable label if necessary |

## Cross-component execution
1. Write task and information architecture; map actions versus destinations, single/multiple choice, immediate versus submitted updates and focus ownership.
2. Choose pattern by semantic contract and platform conventions. Verify the official example for the target version, not a third-party screenshot. For implementation options consult [React Aria](https://react-aria.adobe.com/) or Radix only if compatible with current dependencies.
3. Prototype default, hover where available, pressed, focused, selected, disabled, loading, error, empty and long translated text where applicable. Disabled state has explicit explanation where user needs it. Never force unavailable controls into successful-looking state.
4. Test keyboard-only, screen-reader announcements, touch, zoom, narrow layout, RTL if relevant, slow network and error recovery. Apply actual WCAG 2.2 requirements and documented platform constraints, not a blanket claim that a library guarantees conformance.
5. Record pattern, reference URL, version/date reviewed, departure rationale, usage/no-use, interaction/state diagrams, and evaluation evidence. Sources are examples; do not redistribute screenshots, branding or code outside their licenses.

## Motion variants
Navigation style can use sliding pill, liquid swell, floating notch, icon fill, expanding label or bubble float. Treat each as optional decoration around the same stable tab/navigation semantics. Keep label/current-state indication distinct, targets fixed and reduced-motion alternative. See the interaction-motion-design skill for implementation checks. If the floating indicator obscures labels or changes hit area, discard it.

## Senior review
Maker selects controls with decision evidence; senior design reviewer validates conventions and layout; accessibility reviewer verifies semantics and focus; developer validates chosen primitive behavior. Examples: settings "Email notifications" uses switch for immediate persisted preference; search results use filter checkboxes to allow multiple choices; site sections use links while in-page views may use tabs. Reject a custom hover-only dropdown that cannot be opened from keyboard, or a tab animation that moves selection before navigation succeeds.

## Reference scope
The linked Material, Apple, GOV.UK, APG, React Aria and Radix live examples are public guidance accessed December 2026; they are platform/library-specific, not uniform requirements. [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) is the applicable web accessibility baseline when scoped to web; test the actual end-to-end design.

## Implementation references

- [Animated tabs and menu affordances](references/animated-tabs-and-menu-affordances.md) — use when this particular pattern matches the task.

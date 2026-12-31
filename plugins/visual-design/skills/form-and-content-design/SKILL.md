---
name: form-and-content-design
description: "Design concise, accessible form flows, help/error/progress states and action copy; align field presentation with actual data contracts and validation."
---

# Form and content design

## Begin with intent and requirements
Inventory task, required fields, purpose of each collection, legal/privacy constraints, data contract and authorized validation. Clarify when information is optional, why sensitive fields are needed, what happens after submission, and who can see data. Avoid collecting unnecessary data or inventing policies/consent. For sensitive forms user may need professional review of exact wording; draft factual copy only and don't claim compliance.
Give each UI message one function: orient, instruct, identify, explain, confirm or recover. Use plain language and concrete actions. Keep visible labels meaningful for first-time users, not placeholders or emoji. Avoid manipulative urgency, shame, preselected broad consent or hidden fees/conditions.

## Design decisions
- Use control type according to value: native select/combobox for bounded choices when appropriate, radios for a small exclusive set, checkboxes for separate boolean choices, date picker plus direct typed entry with locale context. Keep required validation explicit; don't conflate empty/unknown/zero. Use correct input types and autocomplete for applicable fields while preserving user-configured input support.
- Recognition over recall: show relevant choices, examples and constraints near fields. Hick/Miller are heuristics for complexity, not fixed option counts or grouping size; surface search/filter and sensible categories when useful. Progressive disclosure can hide irrelevant detail but not important conditions.
- Label field, helper, required status, error and units separately. Associate labels/instructions with the actual control, indicate errors with text plus non-color cues, summarize multiple errors with meaningful jump targets, preserve valid permitted input. Avoid exposing private submitted values in error logs or screenshots.
- Forgive harmless presentation where contract permits (e.g. trimming surrounding spaces in a non-secret display label); do not normalize passwords, identifiers or signed content unless contract explicitly permits. Server validation and authorization remain authoritative; client guidance doesn't weaken them. Don't turn Postel's Law into permissive security parsing.
- Use action copy describing next operation ("Save draft", "Review request", "Submit application"), not fake progress or unclear "Continue" when irreversible submission follows. Keep review/correction before material or irreversible action as applicable. Provide cancellation/back where feasible. Do not add checkbox acknowledgments merely to simulate safety; real consent, clinical sign-off and approval rules must remain.
- Multi-step flows need current step and optional progress if total is meaningful; don't invent remaining time or claim success before backend confirmation.

## Workflow
1. Produce field schema table: name, user intent, required/optional, allowed type/format, source of truth, permission/retention, validation and error copy. Identify dynamic fields, conditional show/clear/preserve rules and localized labels.
2. Build a content flow from empty/editing to validation/submitting/success/error/timeout, including revisiting/cancel and unavailable. Keep input state safe from accidental loss. Use true server result for success status.
3. Design readable group order with related info placed together. Check keyboard and screen reader, visible labels, touch, 200% text zoom and text spacing, mobile keyboard/viewport, locale and accessible errors. Distinguish client validation feedback from server response and authoritative checks.
4. Test invalid values, pasted inputs, whitespace, duplicates, stale data, timeout/uncertain result, partial completion, permission denied, double click and consent decline. Ensure any retry reconciles unknown submission first. Use safe synthetic values only.
5. Document exact messages and each trigger, actual observed state versus planned. Review error recovery by reproducing a real correction if possible, not just clicking a mock.

Original form example: booking contact field label "Email address", help "We use this address for booking updates.", invalid copy "Enter an email address in the expected format.", action "Request booking". Do not imply confirmed appointment until booking is authoritative. If the service contract uses multiple formats or data collection restrictions, adapt accordingly.

## Review
Maker maps task, fields and message purpose; developer implements schema and semantic associations; senior reviews privacy/validation/recovery; independent reviewer tests input, correction, consent decline and stale outcome; lead/qualified domain owner confirms high-stakes policy. Deliver field matrix, exact copy, transition table and evidence. Hold on unjustified broad collection, ambiguous consequential consent, invalid hidden data submitted, lost inputs or invisible errors.

## Sources
- [W3C WAI forms tutorial](https://www.w3.org/WAI/tutorials/forms/), [labels](https://www.w3.org/WAI/tutorials/forms/labels/) and [instructions](https://www.w3.org/WAI/tutorials/forms/instructions/) — accessible field and error guidance.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — applicable 3.3.1–3.3.4, 3.3.7, 2.5.3, 4.1.2 and 4.1.3.
- [GOV.UK Design System components](https://design-system.service.gov.uk/components/) — public form/error examples, not universal rules.

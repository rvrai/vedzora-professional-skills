---
name: usability-review
description: "Use when evaluating a product flow, onboarding, navigation or interaction usability; distinguish observed task failures from design taste."
---

# Usability Review

## Purpose and inputs
Assess a realistic task, with success criteria and context. Heuristics provide hypotheses; actual task evidence determines impact.

## Execution
1. Define target user, task, constraints and measurable success/failure; avoid assuming observed behavior if no participants were tested.
2. Walk current journey from entry to completion, including interruption, wrong input, permissions and recovery.
3. Identify critical decision points and test recognition, labels, errors, feedback, familiar conventions, hierarchy and unnecessary choices.
4. Record issue with reproducible step, expected outcome, observed consequence, severity and evidence type; identify root cause or hypothesis separately.
5. Propose options ranked by affected task, frequency if measured, impact and change cost; preserve meaningful consent/security/review.
6. Retest successful and failed paths; if only expert review occurred, state that user-validation is still pending.

## Responsibilities
- Junior: document task walkthrough and observations.
- Mid: set acceptance criteria, critique interaction and offer alternatives.
- Senior: reconcile expert findings, analytics and user study limits.
- Lead: prioritize issues by risk and measurable outcome.
- Reviewer: challenge severity and independently reproduce top task blockers.

## Standards and limits
Nielsen usability heuristics https://www.nngroup.com/articles/ten-usability-heuristics/ (practitioner guidance). WCAG 2.2 https://www.w3.org/TR/WCAG22/ (normative where applicable). See foundation reference; psychological findings are hypotheses, not universal rules.
Read [UX foundations](references/ux-foundations.md) for applicable principles and limits.

## Example
In a synthetic invoice edit journey, a confirmation appears only after server success; validation explains wrong quantity beside the field, keeping other entered data. Observe whether a new user finds Save and returns to draft after failure.

## Failure cases
Do not hide mandatory payment authorization in the name of reducing choices; do not label a visually attractive flow usable without completing it. A reviewer click-through is not a user study.

## Review and completion gate
Task report with observations/hypotheses labelled, severity reasoning, proposed changes, retest evidence; no fabricated participant metrics.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

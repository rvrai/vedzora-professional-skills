---
name: service-slo-error-budget
description: "Use when defining service-level indicators, objectives, error budgets, burn-rate alerts and release policies for real user-facing reliability."
---

# Service Slo Error Budget

## Purpose and inputs
Inputs: service user journeys, measurable events, SLO window, eligible population, latency thresholds, ownership and error classifications.

## Execution
1. Choose observable user-centric good/total events and exact denominator; define exclusions, missing telemetry and partial failures. Availability of server is not always availability of user journey.
2. Set feasible SLO and reporting window with owner. Calculate allowable bad events and remaining budget from same denominator, not averaged component uptime.
3. Track burn rate as observed bad fraction relative to allowed fraction; select fast/slow alert windows and action severity with operational cost/noise tradeoff.
4. Define release/incident policy on budget consumption, agreed exceptions, response owner and recovery verification; no automatic destructive actions.
5. Recompute synthetic known-answer sample; test zero traffic, missing data, denominator changes and burst vs sustained failures. Report actual SLO separately from forecast.

## Responsibilities and review
Service owner approves SLO; SRE defines alerts and policy; independent reviewer validates event definitions and calculations.

## Example
For 99.9% target over 100,000 eligible events, 100 bad events allowed. Observing 150 means budget exhausted; zero events is not 100% success.

## Failure cases
Positive: known answer matches 100 allowable errors; negative: no events returns insufficient data; missing telemetry cannot be counted as good.

## Official references and constraints
https://sre.google/workbook/implementing-slos/
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

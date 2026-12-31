---
name: observability-signal-design
description: "Design and validate correlated metrics, logs and traces for diagnosing engineering systems; not audit-log security or generic analytics."
---

# observability signal design

## Workflow
1. Define operational question and service boundaries before instrumentation.
2. Use appropriate signals: counters for events, gauges for current state, histograms for distributions, traces for request relationships, logs for diagnostic context.
3. Choose bounded dimensions, avoid PII, credentials and high-cardinality IDs in metric labels.
4. Propagate correlation context per supported SDK, handle sampling and exporter failure, separate test and production telemetry.
5. Validate with synthetic request/error and demonstrate trace/log/metric correlation.
6. Document alert threshold and missing data behavior; do not infer zero errors from missing telemetry.

## Decision rules
| Condition | Decision |
|---|---|
| Per-request identity | Trace or bounded log context, not metric label |
| Latency distribution | Histogram with justified buckets |
| Exporter disconnected | Report unavailable, not zero |
| Sensitive payload | Redact/omit |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic failed request creates one error counter increment, appropriate span status and sanitized diagnostic log. Negative: API key or unique user email as metric label.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: DevOps. Original workflow informed by primary documentation: https://opentelemetry.io/docs/concepts/signals/ ; https://opentelemetry.io/docs/concepts/observability-primer/.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

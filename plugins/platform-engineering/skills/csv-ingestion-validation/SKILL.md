---
name: csv-ingestion-validation
description: "Implement robust CSV/tabular import with explicit parsing, field schema, quarantine and reconciliation; not generic analytics or query safety."
---

# csv ingestion validation

## Workflow
1. Identify delimiter, quotation, encoding, header and source contract; use a real parser rather than split by comma.
2. Validate types, required values, duplicate keys and row-level constraints before persisting.
3. Preserve source line/record provenance, distinguish empty from null, avoid silent numeric/date coercion and leading-zero loss.
4. Define atomic reject-all versus explicit partial import, deduplicate/replay idempotently, quarantine invalid rows with minimal sensitive data.
5. Reconcile counts received/accepted/rejected/skipped and byte hash; no live writes without scoped approval.
6. Handle malformed quotes, embedded newlines, BOM, duplicate headers.

## Decision rules
| Condition | Decision |
|---|---|
| Quoted delimiter | Use parser |
| Identifier has leading zeros | Keep string |
| Invalid row | Quarantine or reject per contract |
| Replayed batch | Idempotent detection |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic CSV `id,name\n001,"a,b"` preserves ID and name; negative: malformed rows blocked, not silently truncated.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Data. Original workflow informed by primary documentation: https://docs.python.org/3/library/csv.html.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.

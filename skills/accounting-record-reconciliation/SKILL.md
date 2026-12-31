---
name: accounting-record-reconciliation
description: "Use when reconciling supplied financial records, invoices, statements or ledger extracts for educational or internal reporting support, without moving funds or giving tax advice."
---

# Accounting Record Reconciliation

## Purpose and scope
Apply this workflow only to the stated task and authorized material. Distinguish review/draft from external action, approval or release. Use fictional fixtures for evaluation.

## Execution
1. Confirm period, currency, authorized records, entity and accounting convention supplied by responsible finance owner. Preserve source extracts and data privacy.
2. Normalize dates/reference/amount signs, distinguish payments/refunds/fees/transfers and tax fields according to documented records; don't classify unknown transaction by guess.
3. Match by references then amount/date tolerance requiring documented rationale; flag partial, duplicate, unmatched and reversals. Never force totals to zero with fabricated adjustment.
4. Reconcile opening plus movement to closing and compare ledger/statement totals; prepare exception table and supporting record IDs. Use only approved synthetic/authorized data.
5. Separate confirmed match, proposed classification, unresolved exception and owner review. Record assumptions and no actual journal posting or transaction unless independently and specifically authorized under applicable rules.
6. Provide reconciliation report and questions for qualified finance reviewer; do not assert tax/compliance or account treatment from generic template.

## Responsibilities
- Junior: organize sources and match on verified keys.
- Mid: calculate reconciliations and exceptions.
- Senior: investigate partials and ambiguous treatment.
- Lead: responsible finance owner approves policy and postings.
- Reviewer: independently recompute totals and inspect exceptions.

## Standards and limits
IFRS Foundation standards https://www.ifrs.org/issued-standards/list-of-standards/ (applicability depends on entity/accounting regime; no reproduced text); official entity ledger policy and qualified reviewer govern actual accounting.
References specify relevant guidance or technical format. Recheck current rules and applicability for the actual organization, jurisdiction and tool; do not claim compliance from this document alone.

## Example
Fictional opening 1000, approved receipts 400, payments 250, fee 10 gives closing 1140. Statement shows 1130, flag unexplained 10 rather than create balancing transaction.

## Failure cases
Automatic match by amount alone incorrectly merges duplicate invoice; claim reconciled with unexplained adjustment; post real journal record without authority.

## Review and completion gate
Sources, reproducible reconciliation arithmetic, exception table, no unresolved difference disguised, finance review status.
Explicitly report Not Run, blocked or unavailable evidence. Do not invent source data, user authorization, outcomes or approvals. See [evaluation fixtures](evals/cases.md).

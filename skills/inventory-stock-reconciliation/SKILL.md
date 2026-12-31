---
name: inventory-stock-reconciliation
description: "Use when reconciling sellable inventory against physical stock, reservations, adjustments, returns and warehouse/site scope; not data pipeline or generic accounting reconciliation."
---

# Inventory Stock Reconciliation

## Purpose and inputs
Inputs: authorized inventory snapshots and event ledger, item/warehouse identity, stock unit, reservation rules, cutoff time and signed adjustment procedure.

## Execution
1. Define on-hand, reserved, damaged/quarantine, available and in-transit per location; document actual availability formula. Do not double-count transfers or returned goods before inspection.
2. Capture count and ledger cutoff; separate physical count, posted transactions, pending movements and timing differences. Reconcile unit conversions and unique event IDs.
3. Compute expected balance and discrepancies by item/location. Investigate duplicates, missing receipt/dispatch, pending reservation, transaction date and failed transfer; don't silently invent balancing entries.
4. Prepare adjustment proposal with evidence, reason and affected quantities; require authorized approval for stock mutation. Preserve audit trail and previous/new state.
5. Verify corrected inventory and open reservations, report remaining discrepancies and recount plan; no unapproved restock/refund/purchase.

## Responsibilities and review

Junior: align count snapshot, identifiers and cutoff. Mid: reconcile event ledger and sellable balance. Senior: evaluate delayed/duplicate movement, reservations and unit mismatch. Lead: approve correction policy and owner. Reviewer: recalculate sample balances, ensure discrepancies remain visible and no unauthorized adjustment.

## Example
Fixture: 10 start +5 receipt −3 dispatch =12 physically expected; 4 reserved and 1 damaged yields 7 available if categories disjoint.

## Acceptance and failure cases
Known expected quantities match; conflicting counts held; duplicate movement does not silently inflate availability or trigger adjustment.

## Official references and constraints
https://ref.gs1.org/standards/epcis/
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

### Reference scope clarification
GS1 EPCIS covers event visibility/interchange, not a universal on-hand/reservation formula; use approved merchant warehouse rules and authoritative counts.

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

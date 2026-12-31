---
name: cloud-cost-allocation-and-budgeting
description: "Use when reconciling cloud spend by account/workload/team, allocating shared costs and drafting budget alerts or owner reporting; not purchasing or configuring billing services."
---

# Cloud Cost Allocation And Budgeting

## Purpose and scope
Apply only to the authorized workload, environment, data and task. Separate evidence-based recommendations from actual provisioning, billing decisions, data movement or release. Use synthetic fixtures for validation.

## Execution
1. Define provider/billing scope, period, currency and cost basis (e.g. billed vs amortized) with finance owner. Obtain only authorized exports or fictional inputs.
2. Inventory line items by account/project, resource, tag/label and usage category. Validate exact source and distinguish usage, credits, refunds, taxes and commitment treatment; do not mix cost bases.
3. Map direct resource costs to owner, allocate shared cost by approved transparent rule and retain unallocated/unknown bucket. Reconcile allocated total to authoritative bill; rounding difference explicit.
4. Define period budget and warning thresholds, responsible owner, follow-up and escalation. Budget alert is not necessarily hard cost stop; no automatic deletion or purchase.
5. Compare actual-to-budget by owner and service, identify missing tags or anomalous allocations; show absolute values and denominators, not unsupported savings.
6. Deliver reconciliation, cost owner map, budget draft and evidence limitations. No changing cloud billing settings, reservations, subscriptions or resources without specific authorization.

## Responsibilities
- Junior: clean billing input/tag inventory.
- Mid: reconcile and allocate with documented rules.
- Senior: evaluate shared allocation/credits and cost basis.
- Lead: approve budget/owner and spending decisions.
- Reviewer: independently recompute totals and test unmatched costs.

## Standards and limits
FinOps Foundation allocation https://www.finops.org/framework/capabilities/allocation/ and budgeting https://www.finops.org/framework/capabilities/budgeting/ (practitioner guidance). AWS Billing and Cost Management https://docs.aws.amazon.com/cost-management/latest/userguide/what-is-costmanagement.html where applicable.
Recheck actual provider/tool version and applicable policy before acting. References do not establish compliance, financial accuracy or legal authorization by themselves.

## Example
Fictional month has direct A 100, B 200 and shared 60 split 1:2, unknown 20; reconcile A 120, B 240, unknown 20 = bill 380; don't claim unknown costs allocated.

## Failure cases
Hide untagged 20 to make team budget look met; mix cash bill and amortized cost; assume budget alert automatically prevents spend.

## Review and completion gate
Source/cost basis, allocation rule and owner, reconciliation to bill, unallocated balance and draft alert/escalation; no spending action.
Record Not Run, blocked, hypothetical assumptions and unresolved evidence explicitly; never invent costs, policy, actual runtime verification or authorization. See [evaluation fixtures](evals/cases.md).

An optional dependency-free synthetic demonstration is in the source repository at `tooling/examples/cloud-cost-allocation-and-budgeting.py`. After reviewing the code, run it explicitly only on authorized synthetic fixtures. Skill packages never contain executable code or automatic hooks; the demo is scoped local evidence, not provider behavior or agent evaluation.

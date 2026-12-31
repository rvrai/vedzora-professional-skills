---
name: commerce-order-state-review
description: "Use when designing or reviewing authorized checkout, order, payment confirmation, fulfillment, cancellation and return/refund state transitions; not executing real purchases or financial advice."
---

# Commerce Order State Review

## Purpose and inputs
Inputs: business state diagram, order/line IDs, payment provider evidence, stock reservation rules, cancellation/return eligibility, approval scope.

## Execution
1. Model order and line states separately from authorization/capture/refund/payment provider states and physical fulfillment. Never treat an initiated checkout as purchased or a refund request as refunded.
2. Define valid transitions, actor permission and audit receipt, idempotency and inventory reservation/release. Reconcile async provider notification with trusted current payment state.
3. Validate amounts/currency and quantities against authoritative order snapshot; no client-trusted total or negative/inconsistent quantities. Avoid exposing payment credentials.
4. Exercise synthetic declined, timeout/unknown, duplicate receipt, cancellation race, partial fulfillment and partial return. Hold ambiguous effects pending reconciliation; don't retry financial mutations blindly.
5. Require separate approval for actual purchase, charge/refund, cancellation or inventory change; verify provider and merchant receipt when authorized.

## Responsibilities and review

Junior: reconcile synthetic order/line/provider state IDs. Mid: implement transition matrix and idempotency cases. Senior: challenge async payment/fulfillment/cancellation races. Lead: confirm seller policy and approval boundaries. Reviewer: verify resulting state and duplicate event tests, not provider receipt alone.

## Example
A mock order has payment authorized but not captured, so UI shows pending confirmation; return requested state does not assert money received.

## Acceptance and failure cases
Valid synthetic state transition commits once; duplicate notification no double fulfillment; explicit cancellation request doesn't prove actual refund.

## Official references and constraints
https://docs.stripe.com/api/payment_intents/object
Use only applicable current source/provider requirements. Source links do not imply product endorsement, current price, ranking, legal advice or compliance certification.

### Reference scope clarification
Also consult the actual provider API refund state documentation, e.g. https://docs.stripe.com/api/refunds (Stripe-specific; no legal refund eligibility or approval implied).

## Review and completion gate
Produce the scoped decision or artifact, source dates/actual evidence, limitations and pending decisions. Check [evaluation cases](evals/cases.md) against resulting state; use authorized synthetic fixtures and require separate permission for publishing, sending, changing records, purchase/refund or other external effects. Mark behavior Not Run without actual evidence; never treat an accepted-looking form or formatted result as verified completion.

---
name: rest-mutation-retry-client
description: "Handle ambiguous REST mutation outcomes and safe retries on the caller/client side; use the persistent idempotent-write-api skill for server-side deduplication instead."
---

# REST mutation retry client

## Inputs and contract
Use when mobile/web/worker clients retry a state-changing request after network
loss, timeout or a transient response. Identify documented operation semantics,
server idempotency support, error contract, retry limits and user-visible
confirmation. Do not assume that repeat POST/PATCH is safe without evidence.

## Workflow
1. Assign a stable logical operation identity at the initiating user action.
   Persist only the minimal needed key and validated intent within the authorized
   user/tenant scope; do not reuse it for a different logical action.
2. Distinguish unsent, server-rejected, acknowledged, and submitted-but-unknown
   states. A disconnected client or cancelled local request does not prove the
   server rolled back. Show uncertainty and an understandable next action.
3. Retry an operation only when the server's documented idempotency contract
   supports the same operation identity or when the effect is known absent.
   Otherwise query the authoritative receipt/status before offering retry.
4. Apply bounded backoff with jitter, honor applicable Retry-After and retry
   budgets; do not retry validation, authorization, conflicting intent or
   permanent failures. Stop when scope/session changes and reconcile separately.
5. Check that duplicate taps and app restart do not create new operation keys
   for the same intent. Never silently resubmit a payment or order with an
   uncertain outcome.
6. Use synthetic fixtures to test a response lost after commit, app restart,
   server unsupported key, conflict, delayed receipt, and switched tenant.
   Review both user-visible state and persisted server effect with the owner.

## Example
A fictional grocery reservation returns a timeout after submission. The UI
shows "Confirming reservation" and queries the original receipt. If the API
supports documented idempotency, retry with the same operation key and payload;
otherwise do not fire another write blindly. An authoritative receipt transitions
to confirmed; a conflict requires user-understandable recovery.

## Review duties
Contributor reproduces the transport and UI state; senior reviews ambiguous
outcomes and supported protocol. Independent reviewer verifies one server effect,
not just response status. Lead confirms retry policy for sensitive operations.

## Acceptance and limits
See [synthetic cases](evals/cases.md). Client tests do not establish actual
server atomicity; pair with the server idempotency skill in an isolated system.
Unrun tests remain Not Run. Never perform real payment or data mutation to test.

## Official references
- HTTP semantics, retry and idempotency: https://www.rfc-editor.org/rfc/rfc9110.html
- Fetch AbortSignal cancellation: https://fetch.spec.whatwg.org/

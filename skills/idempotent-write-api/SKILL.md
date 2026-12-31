---
name: idempotent-write-api
description: "Use when implementing persistent idempotency for an API mutation that may be retried after client/network uncertainty; not merely documenting HTTP status conventions."
---

# Idempotent Write Api

## Purpose and inputs
Inputs: operation, authenticated actor/resource scope, stable request identity, canonical payload, atomic outcome, expiration and response contract.

## Execution
1. Define which writes need deduplication. Scope key to actor/tenant and operation; bind it to validated canonical request fingerprint, never trust globally supplied key alone.
2. Atomically claim key with business write/outcome when transaction supports it; otherwise persist an explicit pending/effect reconciliation state. Define concurrent request and timeout behavior.
3. Return documented original outcome on matching retry; reject key reused with differing payload. Do not mistake HTTP method semantics for custom operation safety.
4. Set retention at least as long as supported retry period; define stale-key policy and safe redaction. Avoid storing unneeded sensitive body bytes.
5. Test concurrent calls, post-commit response loss, conflicting key reuse, actor isolation and persistence restart.

## Responsibilities and review
Senior backend engineer owns atomic effect; reviewer tests actual stored outcomes, not status codes alone.

## Example
Two synthetic reservations with same tenant/key/payload produce one booking. Same key with different payload is rejected; another tenant cannot receive the first response.

## Failure cases
Positive: identical replay returns same receipt, one resource; negative: conflicting payload rejected; concurrent requests cannot create duplicates.

## Official references and constraints
https://www.rfc-editor.org/rfc/rfc9110.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.

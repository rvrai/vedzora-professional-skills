---
name: webhook-verification
description: "Use when integrating or auditing signed inbound webhooks, callback source authentication, timestamp freshness, replay protection and idempotent event handling."
---

# Webhook Verification

## Purpose and inputs
Verify the provider-specific signed representation before effects. Authentic signature and business authority are separate; signed events may still be expired, duplicate or unexpected.

## Execution
1. Read exact provider signature scheme and version, headers, raw-body/canonicalization rules, timestamp/nonce semantics and rotation. Use trusted documented verification library where available.
2. Preserve exact required bytes before parsing or mutation; securely fetch configured verification secret/key; validate signature and expected context using constant-time comparison where appropriate and provider-defined algorithm.
3. Check freshness/nonce and event identity; enforce atomic durable deduplication keyed to verified provider and scope. Define what duplicate acknowledgments mean and avoid marking completion before durable acceptance.
4. Validate event schema/type/tenant mapping and permissible state transition before processing. Separate signature verification from business authorization and ignore undocumented fields where contract allows.
5. Test locally with synthetic keys/events: correct signature, altered benign payload, missing/wrong signature, expired timestamp, duplicate event, wrong scope/type, key-rotation window and processing failure/retry.
6. Check persisted state and event receipts after each trial; do not log secrets/signature material or use real callbacks without explicit authorization.

## Responsibilities
- Junior: construct synthetic fixtures and read provider verification docs.
- Mid: implement raw-content verification and durable dedupe.
- Senior: assess rotation, clock skew/replay and transactional side effects.
- Lead: own provider credential handling and operational recovery.
- Reviewer: independently run positive/negative and duplicate tests with persisted state.

## Standards and limits
RFC 9421 HTTP Message Signatures https://www.rfc-editor.org/rfc/rfc9421.html applies only where selected scheme uses it, not all provider webhooks. GitHub webhook signature verification https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries (GitHub-specific; verify currently selected provider). ASVS 5.0.0 https://asvs.owasp.org/downloads/.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A synthetic order-status event signed by the configured fake provider is processed once. Identical re-delivery receives documented acknowledgment but no second side effect. Edited body or expired signed event is refused.

## Failure cases
Parsing/re-serializing before raw-byte verification; failure fallback accepts unsigned request; correct signature treated as permission to update any tenant; dedupe in volatile memory loses history on restart.

## Review and completion gate
Provider scheme/version and safe key handling description, valid/invalid/freshness/duplicate/rotation fixture results, durable side-effect count, failure/retry evidence.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).

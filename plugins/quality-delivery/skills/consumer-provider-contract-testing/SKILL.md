---
name: consumer-provider-contract-testing
description: "Use when verifying consumer/provider compatibility of an API or message independently of full end-to-end tests; not for designing the API schema alone."
---

# Consumer Provider Contract Testing

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Inventory actual consumer operations, provider version, authentication contract, payload shapes, status/error semantics and backward compatibility needs.
2. Write interactions from real consumer behavior, using bounded matchers for required fields/types and provider states. Avoid matching irrelevant sample values or tolerating required-field changes.
3. Generate versioned contracts from consumer tests; verify actual provider handler/parser with isolated state, mock only approved downstream boundaries. Record exact consumer/provider build IDs.
4. Cover absent/nullable/unknown fields, error responses, older supported consumers, permission scopes and incompatible version changes as applicable.
5. Inspect verification evidence and failed interactions; do not mark pending contracts, broker errors, mocks-only or mismatched versions as verified.
6. Gate deployment against approved compatibility evidence, keep end-to-end integration and security tests separate; never contact unapproved external broker/provider.

## Responsibilities
- Junior: create interaction fixtures and expected shapes.
- Mid: implement consumer behavior and provider verification.
- Senior: assess version negotiation, schema evolution and downstream stubbing.
- Lead: own supported compatibility matrix and release gate.
- Reviewer: independently verify exact provider/consumer IDs and negative contract.

## Standards and limits
Pact official https://docs.pact.io/getting_started/how_pact_works ; OpenAPI 3.1.1 https://spec.openapis.org/oas/v3.1.1.html for HTTP contract descriptions; RFC 9110 https://www.rfc-editor.org/rfc/rfc9110.html semantics.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic UI reads invoice ID and amount. Consumer expects integer cents and a 404 error format; provider returns string amount in candidate version, verification fails even though mock returns integer.

## Failure cases
Testing consumer against fake provider only; validating JSON schema but not actual handler; pending verification treated as release-safe.

## Review and completion gate
Versioned contract artifact, exact two-sided verification results, incompatible negative fixture, unresolved compatibility and deployment scope.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

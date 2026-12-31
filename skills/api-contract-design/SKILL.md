---
name: api-contract-design
description: "Use when designing or changing an HTTP API, request/response schema, error format, authentication boundary, versioning or compatibility contract."
---

# Api Contract Design

## Purpose and inputs
An API contract is observable behavior for consumers. Validate input, enforce authorization at the server, and avoid exposing internal details.

## Execution
1. Identify operation, actors, allowed resources, idempotency and success/failure semantics before naming routes.
2. Specify request/response schema, status codes, authentication, object scope, pagination/filtering, data types and precise limits.
3. Define a stable versioned error model with actionable safe details and correlation IDs; do not include secrets or internal traces.
4. Document retry/timeout semantics. For idempotent writes, scope keys appropriately and reject conflicting payload reuse.
5. Assess compatibility for old consumers, schema expansion, enum/field changes and migration; draft contract tests and valid/invalid examples.
6. Validate authorization, malformed input, race/replay, version compatibility and real deployed test environment before declaring contract complete.

## Responsibilities
- Junior: document schema examples and run known cases.
- Mid: implement validation, error mapping and consumer tests.
- Senior: assess authorization, replay/compatibility and data ownership.
- Lead: own lifecycle and migration policy.
- Reviewer: independently exercise malformed, forbidden and old-client requests.

## Standards and limits
RFC 9110 HTTP semantics https://www.rfc-editor.org/rfc/rfc9110.html; RFC 9457 problem details https://www.rfc-editor.org/rfc/rfc9457.html; OpenAPI 3.1.1 https://spec.openapis.org/oas/v3.1.1.html; OWASP ASVS 5.0.0 https://asvs.owasp.org/downloads/ for applicable controls. RFC 9413 cautions indiscriminate tolerance.


## Example
Synthetic POST /reservations uses authenticated branch scope, validates UUID and slot, returns 201 on create, 409 on unavailable slot, 403 or scoped 404 for forbidden resource per policy. Identical request key/replay returns documented original outcome.

## Failure cases
Changing a public enum value breaks old clients; trusting a client-supplied orgId permits cross-tenant access. Sending generic 200 with an error object contradicts the status contract.

## Review and completion gate
Versioned schema, examples and compatibility assessment; positive, malformed, auth/object, replay, error status contract tests against real endpoint if available; no unsupported 'verified'.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

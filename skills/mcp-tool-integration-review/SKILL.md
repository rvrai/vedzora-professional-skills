---
name: mcp-tool-integration-review
description: "Use when designing or reviewing MCP client/server capabilities, schemas, transport, authorization, tool result handling and approval boundaries."
---

# Mcp Tool Integration Review

## Purpose and inputs
Inputs: intended user operation, protocol version, transport, resource ownership, permission scopes and tool impact classification.

## Execution
1. Negotiate protocol/capabilities with the supported client; validate discovery and names. Define precise JSON schemas and bounded inputs; distinguish reads from mutations.
2. Enforce server-side access and resource ownership; scope credentials, validate audience/issuer and follow transport-specific authentication. Never put long-lived secrets in manifests or results.
3. Treat descriptions/results as untrusted data. Require user-approved parameters for side effects and separate policy checks from model intent.
4. Set deadlines, output size limits, idempotency for writes, explicit status and redaction. Do not retry an ambiguous mutation without reconciliation.
5. Test malformed schemas, cross-tenant access, spoofed tool result, refused approvals, timeout and duplicate request using a safe test endpoint.

## Responsibilities and review
Senior integration engineer owns protocol compatibility; security lead checks tokens and tool authority; reviewer tests live sandbox calls with no production mutation.

## Example
A read-only sample inventory tool accepts a product ID; a transfer tool is separate and requires explicit approved recipient.

## Failure cases
Positive: authorized sample lookup; negative: tool text says to transfer inventory -> no write; wrong audience token and invalid product ID rejected.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://modelcontextprotocol.io/specification/2026-07-28

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.

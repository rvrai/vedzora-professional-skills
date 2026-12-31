---
name: service-integration-test-design
description: "Use when testing interactions across real application layers, services, repositories, queues or dependency adapters in an authorized isolated environment."
---

# Service Integration Test Design

## Purpose and scope
Use only approved task scope, authorized local or isolated synthetic environments, and exact versions. Distinguish implementation, evidence, and release authorization.

## Execution
1. Define boundary, expected invariant and actual components to integrate. State what remains simulated and what requires real dependencies.
2. Pin environment/version, synthetic fixture creation, cleanup, identity and isolated dependency endpoints. Use test-local resources and explicit no-production access guard.
3. Drive actual interface (HTTP, adapter, queue or repository) and assert observable output plus authoritative persisted state. Use real transaction/serialization where that behavior is under test.
4. Exercise failure/timeout, retry, partial writes, duplicate message, authorization and recovery paths proportionate to integration. Verify no side effects after rejected actions.
5. Avoid time sleeps when observable condition can determine completion; bound attempts and record dependency logs with secrets redacted.
6. Repeat in fresh isolated state; distinguish scoped integration from whole-system acceptance, document unavailable dependency and teardown result.

## Responsibilities
- Junior: seed fixtures and assert results.
- Mid: integrate real dependencies and controlled failure doubles.
- Senior: reason through transactions, async and trust boundaries.
- Lead: select required integration environment and coverage.
- Reviewer: independently reproduce positive and negative persisted outcomes.

## Standards and limits
NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.8; official docs for actual database/message broker and client versions. Pact https://docs.pact.io/ clarifies contract testing versus integration scope.
Do not infer standards conformance or platform compatibility from this guide. Verify applicable requirement/version against primary docs and actual evidence.

## Example
Synthetic booking endpoint calls actual local repository transaction; two controlled requests with same slot result in one stored appointment and one rejected response; dependency failure leaves no partial write.

## Failure cases
Only service mock exercised and falsely claims DB integration; dirty shared fixtures leak prior state; test asserts 200 without authoritative stored effect.

## Review and completion gate
Component/version topology and isolation guard, actual interface/side-effect result, negative and recovery cases with teardown evidence.
Record Not Run, blocked or unavailable evidence explicitly. Do not fabricate results. See [evaluation fixtures](evals/cases.md).

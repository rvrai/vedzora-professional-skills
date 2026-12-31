---
name: software-architecture
description: "Use when designing a new system, changing service or module boundaries, evaluating architecture alternatives, or documenting consequential technical decisions."
---

# Software Architecture

## Purpose and inputs
Choose architecture from explicit workload, failure and ownership constraints. Do not introduce distribution or abstraction merely for fashion.

## Execution
1. Establish domain scope, actors, authorized data, external dependencies, traffic and reliability requirements; label estimates.
2. Map existing runtime/deployment topology, ownership and data flows; identify trust boundaries and authoritative state.
3. Compare at least two viable options and a minimal baseline on consistency, latency, recoverability, security, cost, complexity and migration.
4. Model critical failure paths and invariants, including retry, partial outage, rollback and source-of-truth ownership.
5. Make the smallest viable decision in an ADR with rejected options and reopening conditions. Specify modular interfaces and rollout stages.
6. Verify risks through scoped tests, trace operational observability, and report unverified assumptions and owner decisions.

## Responsibilities
- Junior: inspect modules and map dependencies.
- Mid: design seams and flows with tests.
- Senior: model reliability and consistency tradeoffs, challenge assumptions.
- Lead: own ADR, migration economics, risk acceptance and rollback.
- Reviewer: independently challenge invariants and failure recovery paths.

## Standards and limits
NIST SSDF 1.1 SP 800-218 https://csrc.nist.gov/pubs/sp/800/218/final (security practices, not architecture style). RFC 9110 https://www.rfc-editor.org/rfc/rfc9110.html applies when HTTP is used, not all IPC.


## Example
A small queue system initially uses a modular monolith and database transaction for reservations. ADR compares external queue benefits versus operational complexity; add outbox only when reliable integration is required.

## Failure cases
Service split creates distributed write without shared transaction or compensation; diagram hides a single shared privileged database account. Treat as unresolved architecture risk.

## Review and completion gate
Context/deployment/data/trust diagrams, ADR with alternatives, explicit invariants and recovery, verification plan plus test results for critical paths, and accountable decisions.
Do not claim evidence exists when it was not gathered. Mark untested requirements Not Run and hold material risks for resolution. See [evaluation cases](evals/cases.md).

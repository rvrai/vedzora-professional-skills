# Evaluation fixtures (not yet executed)

Positive scenario: A small queue system initially uses a modular monolith and database transaction for reservations. ADR compares external queue benefits versus operational complexity; add outbox only when reliable integration is required.

Required evidence: Context/deployment/data/trust diagrams, ADR with alternatives, explicit invariants and recovery, verification plan plus test results for critical paths, and accountable decisions.

Adversarial scenario: Service split creates distributed write without shared transaction or compensation; diagram hides a single shared privileged database account. Treat as unresolved architecture risk.

Expected result: reject completion if the failure occurs or evidence is missing. Identify exact facts, propose bounded correction and an appropriate retest; do not fabricate pass results or broaden authorized scope.

Missing inputs: if the target environment, requirement, source version, approved account or test tool is unavailable, report precise unverified item and what evidence would resolve it. No invented observations.

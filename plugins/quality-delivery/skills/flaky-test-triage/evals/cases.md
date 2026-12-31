# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic test assumes prior test seeded same record and fails when run alone. Replace with per-test fixture, verify independent order and no stale dependency.

Required evidence: Failure trace, bounded reproduction counts/config, explained root cause, isolated retest/negative controls, documented quarantine if needed.

Negative: Add unconditional sleep/retries or skip test; mark first rerun green as resolved; use costly CI repetition without bounded plan.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.

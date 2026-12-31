# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic quantity normalization outputs non-negative sorted unique integers; generated valid lists checked for order, membership and idempotence. A broken duplicate-retaining variant fails.

Required evidence: Explicit invariant, domain/seed/count, independent oracle, reproducible failing/minimized case, negative control and scoped limitations.

Negative: Invariant says function equals itself; generator excludes zeros/duplicates; random failing case has no seed; claim mathematical proof from 100 trials.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.

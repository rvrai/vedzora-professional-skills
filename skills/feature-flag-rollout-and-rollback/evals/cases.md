# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic UI new search enabled for test role; server access rules unchanged. Disable restores old path, old records readable, metrics compared. Migration incompatible with old path held for separate plan.

Required evidence: Flag state/cohort table, approved guardrails, off/on/error/rollback tests and exact artifact/environment evidence; real rollout status explicit.

Negative: Feature flag hides button but API unauthorized access allowed; flag off cannot undo destructive migration; production cohort exposed without approval.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
